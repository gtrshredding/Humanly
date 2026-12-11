from __future__ import annotations
"""
Humanly Onboarding Service — WebSocket API
===========================================
A FastAPI WebSocket service that hosts the onboarding agent as a real-time
conversational API.

Setup
-----
  pip install fastapi uvicorn websockets python-dotenv
  cp .env.example .env  # add your API key

Usage
-----
  # Start the service
  python onboarding_service.py

  # Or with custom settings
  python onboarding_service.py --host 0.0.0.0 --port 8000

  # Then open the test client
  open http://localhost:8000

API
---
  WebSocket endpoint: ws://localhost:8000/ws/onboard
  
  Client → Server messages:
    {"type": "message", "content": "<user text>"}
    {"type": "quit"}
  
  Server → Client messages:
    {"type": "message", "content": "<agent reply>"}
    {"type": "complete", "customer_id": "CUST-XXXXX", "profile": {...}}
    {"type": "error", "message": "<error description>"}
"""

import json
import uuid
import argparse
from typing import Optional

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

# Import from the interactive onboarding agent
from onboarding_agent_interactive import (
    LLMClient,
    ONBOARDING_SYSTEM,
    EXTRACTION_SYSTEM,
    save_customer,
)

# ─────────────────────────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────────────────────────

DONE_SIGNALS = [
    "you're all set", "you are all set",
    "welcome to humanly", "profile is ready",
    "good to go", "you're good to go", "you are good to go",
    "see you inside", "see you out there",
    "you're in", "you are in",
    "onboarding is complete", "all set",
    "let's get you out there", "let's get started",
    "ready to explore", "ready to go",
]

OUTPUT_CSV = "onboarded_customers.csv"


# ─────────────────────────────────────────────────────────────────────────────
# Profile extraction
# ─────────────────────────────────────────────────────────────────────────────

def extract_profile(llm: LLMClient, conversation: list[dict]) -> Optional[dict]:
    """Extract structured profile from conversation transcript."""
    transcript = "\n".join(
        f"{'User' if m['role'] == 'user' else 'Humanly'}: {m['content']}"
        for m in conversation
    )
    
    try:
        raw = llm.chat(EXTRACTION_SYSTEM, [
            {"role": "user", "content": f"Extract the profile from this conversation:\n\n{transcript}"}
        ])
        raw = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
        return json.loads(raw)
    except Exception as e:
        print(f"Profile extraction error: {e}")
        return None


# ─────────────────────────────────────────────────────────────────────────────
# FastAPI app
# ─────────────────────────────────────────────────────────────────────────────

app = FastAPI(title="Humanly Onboarding Service")

# CORS middleware — restrict origins in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global LLM client (initialized on startup)
llm_client: Optional[LLMClient] = None
OUTPUT_CSV = "onboarded_customers.csv"


@app.on_event("startup")
async def startup_event():
    """Initialize LLM client on startup."""
    global llm_client
    try:
        llm_client = LLMClient()
        print(f"✅ LLM client initialized: {llm_client.provider} / {llm_client.model}")
    except Exception as e:
        print(f"❌ Failed to initialize LLM client: {e}")
        raise


@app.get("/")
async def root():
    """Serve a simple test client."""
    return HTMLResponse(content=TEST_CLIENT_HTML)


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "llm_provider": llm_client.provider if llm_client else None,
        "llm_model": llm_client.model if llm_client else None,
    }


@app.websocket("/ws/onboard")
async def onboard_websocket(websocket: WebSocket):
    """
    WebSocket endpoint for onboarding conversations.
    
    Client sends:
      {"type": "message", "content": "<user text>"}
      {"type": "quit"}
    
    Server sends:
      {"type": "message", "content": "<agent reply>"}
      {"type": "complete", "customer_id": "CUST-XXXXX", "profile": {...}}
      {"type": "error", "message": "<error>"}
    """
    await websocket.accept()
    session_id = str(uuid.uuid4())
    print(f"🔌 Client connected: {session_id}")
    
    conversation: list[dict] = []
    turn_count = 0
    max_turns = 30  # Match interactive agent's generous cap
    
    try:
        # Send opening message (using interactive agent's natural opening)
        opening = llm_client.chat(ONBOARDING_SYSTEM, [
            {
                "role": "user",
                "content": (
                    "[System: A new user just opened the Humanly app for the first time. "
                    "Start the conversation — greet them and open naturally. "
                    "Do not mention this system note.]"
                ),
            }
        ])
        # Don't add the system note to conversation history
        conversation.append({"role": "assistant", "content": opening})
        
        await websocket.send_json({
            "type": "message",
            "content": opening,
            "session_id": session_id,
        })
        
        # Conversation loop
        while turn_count < max_turns:
            # Receive user message
            data = await websocket.receive_text()
            message = json.loads(data)
            
            if message.get("type") == "quit":
                print(f"👋 Client quit: {session_id}")
                await websocket.close()
                return
            
            if message.get("type") != "message":
                continue
            
            user_content = message.get("content", "").strip()
            if not user_content:
                continue
            
            # Add to conversation
            conversation.append({"role": "user", "content": user_content})
            turn_count += 1
            
            # Get LLM response
            reply = llm_client.chat(ONBOARDING_SYSTEM, conversation)
            conversation.append({"role": "assistant", "content": reply})
            
            # Send response
            await websocket.send_json({
                "type": "message",
                "content": reply,
            })
            
            # Check if onboarding is complete
            if any(signal in reply.lower() for signal in DONE_SIGNALS):
                print(f"✅ Onboarding complete: {session_id}")
                
                # Extract profile
                profile = extract_profile(llm_client, conversation)
                
                if profile:
                    customer_id = save_customer(profile, OUTPUT_CSV)
                    print(f"💾 Saved profile: {customer_id}")
                    
                    await websocket.send_json({
                        "type": "complete",
                        "customer_id": customer_id,
                        "profile": profile,
                    })
                else:
                    await websocket.send_json({
                        "type": "error",
                        "message": "Failed to extract profile. Please try again.",
                    })
                
                await websocket.close()
                return
        
        # Max turns reached
        await websocket.send_json({
            "type": "error",
            "message": "Maximum conversation length reached. Please start over.",
        })
        await websocket.close()
    
    except WebSocketDisconnect:
        print(f"🔌 Client disconnected: {session_id}")
    except Exception as e:
        print(f"❌ Error in session {session_id}: {e}")
        try:
            await websocket.send_json({
                "type": "error",
                "message": f"Server error: {str(e)}",
            })
        except:
            pass


# ─────────────────────────────────────────────────────────────────────────────
# Test client HTML
# ─────────────────────────────────────────────────────────────────────────────

TEST_CLIENT_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Humanly Onboarding</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            width: 100%;
            max-width: 600px;
            height: 700px;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 24px;
            text-align: center;
        }
        .header h1 { font-size: 24px; margin-bottom: 8px; }
        .header p { font-size: 14px; opacity: 0.9; }
        .messages {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            background: #f7f7f7;
        }
        .message {
            margin-bottom: 16px;
            display: flex;
            animation: fadeIn 0.3s ease-in;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .message.agent { justify-content: flex-start; }
        .message.user { justify-content: flex-end; }
        .message-content {
            max-width: 75%;
            padding: 12px 16px;
            border-radius: 16px;
            line-height: 1.5;
            font-size: 15px;
        }
        .message.agent .message-content {
            background: white;
            color: #333;
            border-bottom-left-radius: 4px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        .message.user .message-content {
            background: #667eea;
            color: white;
            border-bottom-right-radius: 4px;
        }
        .input-area {
            padding: 20px;
            background: white;
            border-top: 1px solid #e0e0e0;
            display: flex;
            gap: 12px;
        }
        #messageInput {
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 24px;
            font-size: 15px;
            outline: none;
            transition: border-color 0.2s;
        }
        #messageInput:focus {
            border-color: #667eea;
        }
        button {
            padding: 12px 24px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 24px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s;
        }
        button:hover { background: #5568d3; }
        button:disabled {
            background: #ccc;
            cursor: not-allowed;
        }
        .status {
            padding: 12px;
            text-align: center;
            font-size: 13px;
            color: #666;
            background: #f0f0f0;
        }
        .status.connected { background: #d4edda; color: #155724; }
        .status.error { background: #f8d7da; color: #721c24; }
        .profile-card {
            background: white;
            padding: 20px;
            border-radius: 12px;
            margin: 16px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        .profile-card h3 {
            color: #667eea;
            margin-bottom: 16px;
            font-size: 18px;
        }
        .profile-field {
            margin-bottom: 12px;
            font-size: 14px;
        }
        .profile-field strong {
            color: #333;
            display: inline-block;
            width: 140px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌟 Welcome to Humanly</h1>
            <p>Let's get to know you</p>
        </div>
        <div id="status" class="status">Connecting...</div>
        <div id="messages" class="messages"></div>
        <div class="input-area">
            <input 
                type="text" 
                id="messageInput" 
                placeholder="Type your message..."
                disabled
            />
            <button id="sendBtn" disabled>Send</button>
        </div>
    </div>

    <script>
        const messagesDiv = document.getElementById('messages');
        const statusDiv = document.getElementById('status');
        const input = document.getElementById('messageInput');
        const sendBtn = document.getElementById('sendBtn');
        
        let ws = null;
        let isComplete = false;

        function connect() {
            const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
            const wsUrl = `${protocol}//${window.location.host}/ws/onboard`;
            
            ws = new WebSocket(wsUrl);
            
            ws.onopen = () => {
                statusDiv.textContent = 'Connected';
                statusDiv.className = 'status connected';
                input.disabled = false;
                sendBtn.disabled = false;
                input.focus();
            };
            
            ws.onmessage = (event) => {
                const data = JSON.parse(event.data);
                
                if (data.type === 'message') {
                    addMessage('agent', data.content);
                } else if (data.type === 'complete') {
                    isComplete = true;
                    addMessage('agent', '✅ Your profile is complete!');
                    displayProfile(data.customer_id, data.profile);
                    input.disabled = true;
                    sendBtn.disabled = true;
                    statusDiv.textContent = `Profile saved: ${data.customer_id}`;
                    statusDiv.className = 'status connected';
                } else if (data.type === 'error') {
                    addMessage('agent', `⚠️ ${data.message}`);
                    statusDiv.textContent = 'Error occurred';
                    statusDiv.className = 'status error';
                }
            };
            
            ws.onerror = (error) => {
                console.error('WebSocket error:', error);
                statusDiv.textContent = 'Connection error';
                statusDiv.className = 'status error';
            };
            
            ws.onclose = () => {
                if (!isComplete) {
                    statusDiv.textContent = 'Disconnected';
                    statusDiv.className = 'status error';
                    input.disabled = true;
                    sendBtn.disabled = true;
                }
            };
        }
        
        function addMessage(sender, content) {
            const msgDiv = document.createElement('div');
            msgDiv.className = `message ${sender}`;
            
            const contentDiv = document.createElement('div');
            contentDiv.className = 'message-content';
            contentDiv.textContent = content;
            
            msgDiv.appendChild(contentDiv);
            messagesDiv.appendChild(msgDiv);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        function sendMessage() {
            const text = input.value.trim();
            if (!text || !ws || ws.readyState !== WebSocket.OPEN) return;
            
            addMessage('user', text);
            ws.send(JSON.stringify({ type: 'message', content: text }));
            input.value = '';
        }
        
        function displayProfile(customerId, profile) {
            const card = document.createElement('div');
            card.className = 'profile-card';
            
            let html = `<h3>Profile: ${customerId}</h3>`;
            
            const fields = [
                ['Name', profile.name],
                ['Location', `${profile.city || ''}, ${profile.state || ''}`],
                ['Age', profile.age],
                ['Gender', profile.gender],
                ['Hobbies', profile.hobbies],
                ['Personality', profile.personalities],
                ['Spheres', profile.spheres],
                ['Life Stage', profile.life_stage],
            ];
            
            fields.forEach(([label, value]) => {
                if (value) {
                    html += `<div class="profile-field"><strong>${label}:</strong> ${value}</div>`;
                }
            });
            
            card.innerHTML = html;
            messagesDiv.appendChild(card);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        sendBtn.addEventListener('click', sendMessage);
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') sendMessage();
        });
        
        // Connect on load
        connect();
    </script>
</body>
</html>
"""


# ─────────────────────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Humanly Onboarding Service")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind to")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind to")
    parser.add_argument("--reload", action="store_true", help="Enable auto-reload")
    args = parser.parse_args()
    
    import uvicorn
    
    print("\n🌟 Humanly Onboarding Service")
    print("=" * 60)
    print(f"  WebSocket endpoint : ws://{args.host}:{args.port}/ws/onboard")
    print(f"  Test client        : http://{args.host}:{args.port}/")
    print(f"  Health check       : http://{args.host}:{args.port}/health")
    print("=" * 60)
    print()
    
    uvicorn.run(
        "onboarding_service:app",
        host=args.host,
        port=args.port,
        reload=args.reload,
    )


if __name__ == "__main__":
    main()
