# Humanly Onboarding Service

A real-time WebSocket service for conversational user onboarding powered by LLMs (OpenAI GPT-4 or Anthropic Claude).

## Features

- **Real-time WebSocket communication** — instant bidirectional chat
- **LLM-powered conversation** — natural, adaptive onboarding flow
- **Structured data extraction** — converts conversation to profile JSON
- **CSV storage** — saves profiles with sequential customer IDs
- **Built-in test client** — beautiful web UI included
- **Multi-provider support** — works with OpenAI or Anthropic

---

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements-service.txt
```

### 2. Configure API Key

```bash
cp .env.example .env
# Edit .env and add your API key:
# OPENAI_API_KEY=sk-...
# or
# ANTHROPIC_API_KEY=sk-ant-...
```

### 3. Start the Service

```bash
python onboarding_service.py
```

The service will start on `http://localhost:8000`

### 4. Test It

**Option A: Built-in client**
```
Open http://localhost:8000 in your browser
```

**Option B: Standalone client**
```
Open onboarding_client.html in your browser
```

---

## API Reference

### WebSocket Endpoint

```
ws://localhost:8000/ws/onboard
```

### Client → Server Messages

```json
// Send user message
{
  "type": "message",
  "content": "I'm Sarah from Austin"
}

// Quit conversation
{
  "type": "quit"
}
```

### Server → Client Messages

```json
// Agent reply
{
  "type": "message",
  "content": "Nice to meet you, Sarah! What brought you to Humanly?"
}

// Onboarding complete
{
  "type": "complete",
  "customer_id": "CUST-00042",
  "profile": {
    "name": "Sarah",
    "city": "Austin",
    "state": "TX",
    "age": 28,
    "hobbies": "Yoga, Rock Climbing, Photography",
    ...
  }
}

// Error
{
  "type": "error",
  "message": "Failed to extract profile"
}
```

### HTTP Endpoints

```bash
# Health check
GET http://localhost:8000/health

# Test client UI
GET http://localhost:8000/
```

---

## Configuration

### Environment Variables

```bash
# LLM Provider (auto-detected from available keys)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Optional: Override default models
OPENAI_MODEL=gpt-4o
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
```

### Command Line Options

```bash
# Custom host and port
python onboarding_service.py --host 0.0.0.0 --port 8080

# Enable auto-reload for development
python onboarding_service.py --reload
```

---

## Output

Profiles are saved to `onboarded_customers.csv` with these fields:

```
customer_id, name, gender, birthday, age,
hobbies, personalities, marital_status,
city, state,
spheres, group_size_preference, spontaneity,
life_stage, social_wishes, social_goal, what_brought_them,
onboarded_at
```

---

## Integration Examples

### JavaScript/TypeScript

```javascript
const ws = new WebSocket('ws://localhost:8000/ws/onboard');

ws.onopen = () => {
  console.log('Connected');
};

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  
  if (data.type === 'message') {
    displayAgentMessage(data.content);
  } else if (data.type === 'complete') {
    console.log('Profile created:', data.customer_id);
    saveProfile(data.profile);
  }
};

function sendMessage(text) {
  ws.send(JSON.stringify({
    type: 'message',
    content: text
  }));
}
```

### Python Client

```python
import asyncio
import websockets
import json

async def onboard():
    uri = "ws://localhost:8000/ws/onboard"
    
    async with websockets.connect(uri) as websocket:
        # Receive opening message
        response = await websocket.recv()
        data = json.loads(response)
        print(f"Agent: {data['content']}")
        
        # Conversation loop
        while True:
            user_input = input("You: ")
            
            await websocket.send(json.dumps({
                "type": "message",
                "content": user_input
            }))
            
            response = await websocket.recv()
            data = json.loads(response)
            
            if data['type'] == 'message':
                print(f"Agent: {data['content']}")
            elif data['type'] == 'complete':
                print(f"Profile created: {data['customer_id']}")
                break

asyncio.run(onboard())
```

### React Component

```jsx
import { useEffect, useState } from 'react';

function OnboardingChat() {
  const [ws, setWs] = useState(null);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');

  useEffect(() => {
    const websocket = new WebSocket('ws://localhost:8000/ws/onboard');
    
    websocket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      
      if (data.type === 'message') {
        setMessages(prev => [...prev, { sender: 'agent', text: data.content }]);
      } else if (data.type === 'complete') {
        console.log('Profile:', data.profile);
      }
    };
    
    setWs(websocket);
    
    return () => websocket.close();
  }, []);

  const sendMessage = () => {
    if (!input.trim() || !ws) return;
    
    setMessages(prev => [...prev, { sender: 'user', text: input }]);
    ws.send(JSON.stringify({ type: 'message', content: input }));
    setInput('');
  };

  return (
    <div>
      <div className="messages">
        {messages.map((msg, i) => (
          <div key={i} className={msg.sender}>
            {msg.text}
          </div>
        ))}
      </div>
      <input 
        value={input} 
        onChange={e => setInput(e.target.value)}
        onKeyPress={e => e.key === 'Enter' && sendMessage()}
      />
      <button onClick={sendMessage}>Send</button>
    </div>
  );
}
```

---

## Deployment

### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements-service.txt .
RUN pip install --no-cache-dir -r requirements-service.txt

COPY onboarding_service.py .
COPY .env .

EXPOSE 8000

CMD ["python", "onboarding_service.py", "--host", "0.0.0.0"]
```

```bash
docker build -t humanly-onboarding .
docker run -p 8000:8000 humanly-onboarding
```

### Cloud Platforms

**Heroku:**
```bash
heroku create humanly-onboarding
git push heroku main
```

**Railway / Render:**
- Connect your repo
- Set environment variables (OPENAI_API_KEY or ANTHROPIC_API_KEY)
- Deploy

**AWS / GCP / Azure:**
- Deploy as a container or serverless function
- Ensure WebSocket support is enabled
- Configure environment variables

---

## Architecture

The service is built on top of `onboarding_agent_interactive.py`, which provides:
- **LLMClient** — unified interface for OpenAI and Anthropic
- **ONBOARDING_SYSTEM** — the interactive, conversational system prompt
- **EXTRACTION_SYSTEM** — profile extraction from natural conversation
- **save_customer()** — CSV storage with sequential customer IDs

The WebSocket service wraps this with:
- Real-time bidirectional communication
- Session management
- Error handling and reconnection
- Built-in web UI

```
┌─────────────┐         WebSocket          ┌──────────────────────────────┐
│   Client    │ ◄─────────────────────────► │  FastAPI Server              │
│  (Browser)  │                              │                              │
└─────────────┘                              │  ┌────────────────────────┐  │
                                             │  │ onboarding_agent_      │  │
                                             │  │ interactive.py         │  │
                                             │  │                        │  │
                                             │  │  • LLMClient           │  │
                                             │  │  • System Prompts      │  │
                                             │  │  • Profile Extraction  │  │
                                             │  │  • CSV Storage         │  │
                                             │  └────────────────────────┘  │
                                             └──────────────┬───────────────┘
                                                            ▼
                                                   ┌─────────────────┐
                                                   │ CSV Storage     │
                                                   │ (customers.csv) │
                                                   └─────────────────┘
```

---

## Troubleshooting

**WebSocket connection fails:**
- Check firewall settings
- Ensure the service is running
- Verify the URL (ws:// not http://)

**LLM errors:**
- Verify API key is set in .env
- Check API key has sufficient credits
- Review rate limits

**Profile extraction fails:**
- Check conversation logs
- Ensure conversation reached completion
- Verify LLM response format

---

## License

MIT
