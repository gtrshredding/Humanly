# Humanly — P0 Architecture Document

Version: 1.0 | Date: March 2026
Classification: Confidential — Internal Use Only
Scope: MVP (P0) components only. P1/P2/P3 items are referenced for context but not specified here.

---

## 1. Overview

This document defines the detailed architecture for all P0 (must-have) components of the Humanly platform. P0 represents the minimum viable system required to deliver the core promise: a social operating system that helps people connect in real life.

### 1.1 P0 Design Principles

Every P0 decision is governed by four constraints from the BRD:

1. IRL-First — every feature must move people toward real-life interaction, not away from it.
2. Safety by Default — identity verification and trust scoring are non-negotiable from day one.
3. Privacy Compliant — GDPR and CCPA compliance is built in, not bolted on.
4. Graph-Centric — the social graph is the foundation; every other system reads from or writes to it.

### 1.2 P0 Component Summary

| # | Component | Azure Services | BRD Pillar |
|---|---|---|---|
| 1 | Client Layer | Mobile (iOS/Android), Web, Bots | Pillar 17 |
| 2 | Edge and Gateway | Azure Front Door, CDN, API Management | Pillar 18 |
| 3 | Identity and Auth | Azure AD B2C, Key Vault | Pillar 13 |
| 4 | Social Graph Engine | AKS, Cosmos DB Gremlin API | Pillar 9, 18 |
| 5 | Sphere and Community Service | AKS, Cosmos DB Core API | Pillar 7 |
| 6 | User Profile Service | AKS, Cosmos DB Core API, Redis | Pillar 17 |
| 7 | Gathering Service | AKS, Cosmos DB Core + Geo API | Pillar 3, 11 |
| 8 | Check-In and Presence Engine | AKS, Cosmos DB Geo, Redis, Event Hubs | Pillar 10, 15 |
| 9 | Living Map Engine | AKS, SignalR, Stream Analytics, Event Hubs | Pillar 8 |
| 10 | AI Layer (Graph + Semantic) | Cosmos DB Gremlin, Azure AI Search | Pillar 9 |
| 11 | Real-Time Infrastructure | Event Hubs, Stream Analytics, SignalR, Service Bus | Pillar 8, 10 |
| 12 | NoSQL Data Layer | Cosmos DB (3 APIs), Redis Cache | Pillar 18 |
| 13 | Trust and Safety Engine | AKS, Azure Policy, Key Vault | Pillar 13, 14 |
| 14 | Observability and DevOps | Azure Monitor, App Insights, Azure DevOps | Pillar 18 |

---

## 2. Client Layer

### 2.1 Scope (P0)
- Mobile App — iOS and Android (React Native or Flutter)
- Web App — React / Next.js (progressive web app)
- Messaging Bots — WhatsApp, Telegram, SMS (for GTM cold-start)

Wearables (Apple Watch, smart glasses) are P3. The architecture must not preclude them — API contracts and data models must be wearable-ready from day one.

### 2.2 Key Requirements
- All clients communicate exclusively through Azure API Management. No direct service calls.
- Clients handle proximity detection on-device (edge processing) and send only aggregated signals to the backend.
- The mobile app must support offline-first browsing of the map and profile data with background sync.
- Bot interface must support natural language commands: "Organize a board game night tonight with people my age nearby."

### 2.3 Azure Services
| Service | Role |
|---|---|
| Azure Front Door | Global anycast routing, WAF, DDoS protection, SSL termination |
| Azure CDN | Static asset delivery, media caching |
| Azure API Management | Single entry point, rate limiting, JWT validation, versioning |

---

## 3. Identity and Auth

### 3.1 Scope (P0)
Progressive identity verification levels L0 through L2 must ship at launch. L3 and L4 are P1.

| Level | What Is Verified | Unlocks | Method |
|---|---|---|---|
| L0 | Email and phone | Browse map, explore communities | Email/SMS OTP |
| L1 | Real name, face, age | Check-in, join open gatherings, create profile | Selfie + ID match (automated) |
| L2 | Community membership | Community-specific features, see members | Verification by community leader |

### 3.2 Azure Services
| Service | Role |
|---|---|
| Azure AD B2C | Social login (Google, Apple), MFA, custom user flows for progressive verification |
| Azure Key Vault | Secrets, certificates, API keys — zero hardcoded credentials |

### 3.3 Key Design Decisions
- Custom B2C user flows enforce the progressive verification model. Users cannot skip levels.
- Identity tokens carry the user's current verification level as a claim, consumed by all downstream services.
- Selfie + ID matching at L1 uses Azure AI Services (Face API) — result stored as a boolean flag, raw biometric data is never persisted.
- Key Vault references are used in all AKS workloads via the Secrets Store CSI driver.

---

## 4. Social Graph Engine

### 4.1 Scope (P0)
The social graph is the technical moat. Everything else depends on it.

Graph entities (nodes):
- User
- Sphere (community type)
- Place (physical location)
- Interaction (check-in, gathering, meeting)

Graph relationships (edges):
- User → User: `CONNECTED_TO` (weight: pending | consolidated)
- User → Sphere: `MEMBER_OF`, `CHECKED_INTO`
- User → Place: `VISITED`, `CHECKED_INTO`
- Sphere → Sphere: `INTERCONNECTED_WITH`
- User → Interaction: `PARTICIPATED_IN`

### 4.2 Graph Operations (P0)
| Operation | Description |
|---|---|
| Friends of Friends traversal | 2-hop traversal to surface mutual connections |
| Community Bridge Detection | Identify users who belong to multiple spheres |
| Weak Tie Identification | Surface low-weight edges with high potential |
| Cluster and Sphere Discovery | Group users by shared sphere membership |
| Cross-Sphere Interconnection | "Someone from your gym is also in your coworking space" |

### 4.3 Connection Consolidation
Online connections start as `PENDING` edges with weight 0. After both users confirm an in-person meeting (via geo-verified check-in), the edge is promoted to `CONSOLIDATED` with weight 1+. Only consolidated edges are used for trust scoring and strong-tie recommendations.

### 4.4 Azure Services
| Service | Role |
|---|---|
| Azure Kubernetes Service (AKS) | Hosts the Social Graph Service microservice |
| Cosmos DB Gremlin API | Graph store — nodes, edges, weights, traversal queries |
| Cosmos DB Core API | Sphere metadata, community definitions |

### 4.5 Sphere Ontology (P0)
The system ships with a pre-defined ontology for the following sphere types. Each encodes the social DNA of that environment — interaction types, verification method, and default visibility rules.

| Sphere Type | Interaction Types | Verification |
|---|---|---|
| Church / Faith | Service, connect group, prayer circle, volunteer mission | Community leader |
| Coworking Space | Sprint, feedback circle, lunch hang, skill exchange | Membership |
| Gym / Sports | Training partner, group session, post-workout social | Membership |
| Neighborhood | Block party, shared table, park revival, favor exchange | Residence |
| University | Study hang, rooftop jam, club meeting | Enrollment |
| Company | Team lunch, cross-department mixer, mentorship | Employer |
| Hotel / Hostel | City exploration, dinner group, local tips | Stay |

---

## 5. User Profile Service

### 5.1 Scope (P0)
Three of the five profile layers ship at P0. Content and Social Footprint layers are P1/P2.

| Layer | P0? | Description |
|---|---|---|
| Identity Layer | Yes | Name, photo carousel (5-6 images), age range, city, primary facets |
| Activity Layer | Yes | Last 7 days and next 7 days of real-life activity |
| Relational Layer | Yes | What viewer and viewed have in common — people, spheres, places, interests |
| Content Layer | P1 | Anchored stories, check-in notes, place wall messages |
| Social Footprint Layer | P2 | Private streaks, paths, growth metrics |

### 5.2 Relational Layer
This is the most important profile layer. The profile is not static — it is dynamically generated per viewer based on the social graph. When User A views User B's profile, the system runs a graph query to surface shared nodes: mutual connections, shared spheres, common places visited, overlapping interests.

### 5.3 Onboarding Engine (P0)
The onboarding must extract maximum signal from minimal interaction. P0 phases:

| Phase | What Is Gathered | How |
|---|---|---|
| Spark | Name, city, what brought them here | Conversational, welcoming |
| Identity Sketch | Age, primary spheres, 3 identity facets | Interactive, visual |
| Social Style | Energy preferences, group size comfort, spontaneity tolerance | Personality quiz feel |
| Life Context | Life stage, social satisfaction, what they wish they had more of | AI-guided conversation |

Behavioral micro-signals (scroll speed, pause patterns, first taps) are captured silently from the first session and fed into the semantic layer.

### 5.4 Trust Score (P0)
The trust score is computed by the system and never displayed publicly. It is used internally to gate access to higher verification levels and filter recommendations.

Inputs:
- Verification level achieved
- Check-in history (showed up to committed gatherings)
- Post-interaction binary feedback received
- Account age and activity consistency

Design constraints: asymmetric (user never sees their own score), behavioral not judgmental, no star ratings.

### 5.5 Azure Services
| Service | Role |
|---|---|
| AKS | Hosts User Service microservice |
| Cosmos DB Core API | User profiles, onboarding data, trust score metadata |
| Azure Cache for Redis | Active session cache, profile hot-path reads |

---

## 6. Gathering Service

### 6.1 Scope (P0)
The gathering data model must be flexible enough to represent the full spectrum of social interactions — not just events.

### 6.2 Flexible Event Model
Every gathering is described across five dimensions:

| Dimension | Range |
|---|---|
| Formality | Spontaneous drop-in → Structured event |
| Scale | 1-on-1 → Small group (3-8) → Large gathering (50+) |
| Duration | 15-minute micro-moment → Multi-hour experience |
| Purpose | Social / fun → Professional → Civic / service → Spiritual |
| Recurrence | One-time → Ritual (weekly/monthly) → Always-on |

### 6.3 Calendar Sync (P0)
- Users connect their calendar (Google, Apple, Outlook) at onboarding.
- The system reads availability windows — never event content.
- Availability is used by the gathering service to surface relevant opportunities and by the AI layer (P1) for scheduling optimization.

### 6.4 Meeting Proposal Interface (P0)
When two users express mutual interest, the flow is:
1. Platform generates 2-3 real-life meeting options based on shared interests, availability, and nearby places.
2. The other person selects one or proposes an alternative.
3. A 48-hour time-limited logistics chat window opens for coordination only.
4. After the meeting, both users confirm it happened (geo-verified).
5. The connection edge is promoted from `PENDING` to `CONSOLIDATED` in the graph.

### 6.5 Azure Services
| Service | Role |
|---|---|
| AKS | Hosts Gathering Service microservice |
| Cosmos DB Core API | Gathering documents, RSVP records, availability windows |
| Cosmos DB Geospatial | Event location data, geo-queries for nearby gatherings |

---

## 7. Check-In and Presence Engine

### 7.1 Scope (P0)
The check-in system is the primary mechanism by which users write presence into the social graph. Every check-in is a node + edge creation event.

### 7.2 Check-In Types
| Type | Description |
|---|---|
| Temporary | Tied to a specific time and place. Expires when the user leaves. |
| Fixed | Ongoing affiliation — "I am part of this neighborhood / church / coworking space." Always-on. |

### 7.3 Four Check-In Modes (P0)
| Mode | Signal |
|---|---|
| Solo Receptive | "I am here, open to connect" |
| Solo Active | "I am here doing X — join me if you want" |
| Group Receptive (Open Table) | "We are here, we have space — join us" |
| Group Active | "We are doing X — one more person needed" |

### 7.4 Geo-Verification
Users can only check in if they are physically present at the location. Verification uses device GPS cross-referenced with the place's registered coordinates (within a configurable radius, default 100m). This is enforced server-side — the client sends a signed location token, not raw coordinates.

### 7.5 Intent Signaling
Every check-in carries an intent payload:
- Topic or activity ("open to talking about graphic design")
- Duration ("just for 15 minutes")
- Audience ("anyone from my coworking sphere")
- Visibility ring (close circles / friends of friends / open)

### 7.6 Network Rings and Visibility
Every check-in includes a visibility configuration. Users choose one of five rings at check-in time — never by default:

| Ring | Audience |
|---|---|
| Close Circles | Verified connections only |
| Friends and Family | Direct connections |
| Friends of Friends | 2-hop graph neighbors |
| Specific Communities | Members of selected spheres |
| Open to Everyone | All users within proximity |

### 7.7 Azure Services
| Service | Role |
|---|---|
| AKS | Hosts Check-In Service microservice |
| Cosmos DB Geospatial | Check-in events with geo coordinates, TTL for temporary check-ins |
| Azure Cache for Redis | Real-time presence state, active check-in lookup |
| Azure Event Hubs | Check-in event stream — feeds the map and graph engines |

---

## 8. Living Map Engine

### 8.1 Scope (P0)
The map is the most visually differentiating P0 feature. It is a real-time radar, compass, and heatmap — not a static event listing.

### 8.2 Six Visualization Layers (all P0)
| Layer | What It Shows | Privacy Rule |
|---|---|---|
| Heat | Where social energy is building | Aggregated — minimum user threshold enforced |
| Pulse | Real-time activity spikes | Aggregated — animated ripples, no individual data |
| Sphere | Community zones on the map | Colored zones by sphere type |
| People | Who is nearby and discoverable | Anonymized presence indicators only |
| Opportunity | What you could join right now | Highlighted pins with brief descriptions |
| Rhythm | Recurring patterns and rituals | "Every Tuesday at 7pm this cafe comes alive" |

### 8.3 Privacy Controls (P0, non-negotiable)
- No exact location is ever visible without explicit user consent.
- Heat and Pulse layers require a minimum of N users (configurable, default 5) before rendering.
- Individual presence is shown only within the user's configured visibility ring.
- All aggregation happens server-side in Azure Stream Analytics before reaching the client.

### 8.4 Contextual Actions
Every entity on the map has contextual action buttons driven by the user's relationship to that entity:
- Viewing a cafe: "3 people you'd click with are here" → Check in / Send a vibe / Ask AI to introduce
- Viewing a community: "Your connect group meets Wednesdays" → RSVP / Browse members / Message leader

### 8.5 Data Flow
```
Device GPS (on-device) → signed location token
→ Azure Event Hubs (check-in and location stream)
→ Azure Stream Analytics (aggregation, privacy threshold, geo-clustering)
→ Cosmos DB Geospatial (persisted heatmap data)
→ Azure Cache for Redis (live presence hot cache)
→ Azure SignalR Service (push to connected clients)
→ Map Service (AKS) → Client
```

### 8.6 Azure Services
| Service | Role |
|---|---|
| AKS | Hosts Map Service microservice |
| Azure Event Hubs | Ingests high-throughput location and check-in events |
| Azure Stream Analytics | Real-time aggregation, privacy threshold enforcement, geo-clustering |
| Azure SignalR Service | WebSocket push for live map updates and presence changes |
| Cosmos DB Geospatial | Persisted heatmap data, geo-indexed check-in events |
| Azure Cache for Redis | Live presence cache, sub-millisecond map reads |

---

## 9. AI Layer — P0 Components

Only two of the five AI layers are P0. The remaining three (ML, Auto-Pilot, GenAI) are P1/P2/P3.

### 9.1 Layer 2 — Graph Intelligence (P0)
Powered by Cosmos DB Gremlin API. No separate ML model required at P0 — graph traversal queries deliver immediate value.

| Capability | Implementation |
|---|---|
| Friends of Friends | 2-hop Gremlin traversal from user node |
| Community Discovery | Cluster detection on sphere membership edges |
| Social Bridge Identification | Users with edges spanning multiple sphere clusters |
| Cross-Sphere Interconnection | "Someone from your gym is also in your coworking space" |

### 9.2 Layer 5 — Semantic Understanding (P0)
Powered by Azure AI Search with semantic ranking enabled.

| Capability | Implementation |
|---|---|
| Interest Inference | "I'm into design" → tags: design, creativity, visual arts |
| Semantic Matching | Match users whose stated interests overlap semantically, not just lexically |
| Onboarding Signal Extraction | Parse free-text onboarding responses into structured interest vectors |
| Sphere Recommendation | Match user interest vectors to sphere ontology entries |

### 9.3 Shared Data Layer
Both AI layers read from and write to the same Cosmos DB instances used by all other services. There is no separate AI data store at P0.

---

## 10. Real-Time Infrastructure

### 10.1 Event Flow (P0)
All real-time events follow a single pipeline:

```
Client action (check-in, location update, social interaction)
→ Azure Event Hubs (partitioned by city/region)
→ Azure Stream Analytics (aggregation, filtering, privacy enforcement)
→ Cosmos DB Geospatial (persistence)
→ Azure Cache for Redis (hot cache)
→ Azure SignalR Service (push to subscribed clients)
```

### 10.2 Azure Event Hubs
- Partitioned by city/region for horizontal scale.
- Three event types at P0: check-in events, location updates, social interactions.
- Retention: 24 hours at P0 (extended at P1 for ML training).

### 10.3 Azure Stream Analytics
- Enforces privacy thresholds before any data reaches the map layer.
- Geo-clustering: groups nearby check-ins into heatmap cells.
- Outputs to both Cosmos DB (persistence) and Redis (live cache).

### 10.4 Azure SignalR Service
- Manages WebSocket connections for live map updates and presence changes.
- Connection groups are scoped by city and visibility ring — users only receive updates relevant to their current context.

### 10.5 Azure Service Bus
- Handles async inter-service messaging at P0.
- Used for: check-in → graph update, gathering confirmation → connection consolidation.
- Dead-letter queue monitored by Azure Monitor alerts.

---

## 11. NoSQL Data Layer

### 11.1 Cosmos DB — Three APIs, One Service

All three Cosmos DB APIs are provisioned under a single globally distributed account with multi-region writes enabled from day one.

#### Core API (Document Store) — P0 Collections
| Collection | Contents | Partition Key |
|---|---|---|
| users | Profile documents, onboarding data, trust score metadata | `/userId` |
| gatherings | Gathering documents, RSVP records, availability windows | `/cityId` |
| spheres | Sphere definitions, ontology data, community metadata | `/sphereType` |

#### Gremlin API (Graph Store) — P0
| Entity | Description |
|---|---|
| Nodes | Users, Spheres, Places, Interactions |
| Edges | CONNECTED_TO, MEMBER_OF, CHECKED_INTO, PARTICIPATED_IN |
| Edge weights | 0 = pending, 1+ = consolidated IRL connections |

#### Core API — Geospatial (Location Store) — P0
| Collection | Contents | Index |
|---|---|---|
| checkins | Check-in events with GeoJSON coordinates, TTL for temporary | Geospatial + TTL |
| heatmap | Aggregated heatmap cells by city grid | Geospatial |
| presence | Active presence records with expiry | TTL = check-in duration |

### 11.2 Azure Cache for Redis
| Use Case | TTL |
|---|---|
| Active user session | 24 hours sliding |
| Live presence state | Duration of check-in |
| Map hot-path reads | 30 seconds |
| Profile relational layer cache | 5 minutes |

### 11.3 Consistency Model
- Core API: Session consistency for profile reads/writes.
- Gremlin API: Eventual consistency for graph traversals (acceptable for recommendations).
- Geospatial: Strong consistency for check-in writes (geo-verification must be authoritative).

---

## 12. Trust, Safety and Privacy

### 12.1 Trust Score Engine (P0)
The trust score is a system-internal signal. It is never exposed to users.

Computation inputs:
- Verification level (L0-L2 at P0)
- Check-in reliability (committed vs. showed up ratio)
- Post-interaction binary feedback (would meet again: yes/no)
- Account age and activity consistency

The score maps to verification level thresholds — it is the mechanism that gates progression from L2 to L3+ (P1).

### 12.2 Privacy Architecture (P0)
| Principle | Implementation |
|---|---|
| Comprehensive but Compliant | Every data point has a declared purpose and explicit consent |
| Edge Processing | Proximity detection runs on-device; only signed tokens sent to backend |
| Encryption at Rest | All Cosmos DB collections encrypted with customer-managed keys via Key Vault |
| Encryption in Transit | TLS 1.3 enforced at Front Door and API Management |
| E2E for Messages | 48h logistics chat uses end-to-end encryption |
| Granular Consent | Users grant/revoke consent per data use category independently |
| Data Portability | Export endpoint available from day one (GDPR Article 20) |
| Transparency Dashboard | In-app view of all data held, collection source, and usage |
| User-Configurable Retention | Users set their own history retention window |

### 12.3 Azure Services
| Service | Role |
|---|---|
| Azure Policy | Enforces GDPR/CCPA guardrails across all resources |
| Microsoft Defender for Cloud | Continuous security posture assessment |
| Azure Key Vault | Customer-managed encryption keys, secrets rotation |
| Audit Logs (Azure Monitor) | All data access events logged and retained for 90 days |

---

## 13. Observability and DevOps

### 13.1 Observability Stack (P0)
| Service | Role |
|---|---|
| Azure Monitor | Platform metrics, alerts, dashboards |
| Application Insights | Distributed tracing across all AKS microservices |
| Log Analytics Workspace | Centralized log aggregation, KQL queries |

All microservices emit structured JSON logs and OpenTelemetry traces. Correlation IDs are propagated across service boundaries via API Management.

### 13.2 Key Alerts (P0)
- Check-in geo-verification failure rate > 1%
- Graph traversal p99 latency > 500ms
- Event Hubs consumer lag > 10,000 events
- Cosmos DB RU consumption > 80% provisioned
- SignalR connection drop rate > 5%
- Any Azure Policy compliance violation

### 13.3 CI/CD (P0)
| Component | Tooling |
|---|---|
| Source control | Azure DevOps Repos (or GitHub with Azure DevOps Pipelines) |
| Build pipelines | Azure DevOps Pipelines — build, test, container image push |
| Deployment | AKS rolling deployments with automated rollback on health check failure |
| Infrastructure as Code | Bicep (preferred) or Terraform — all Azure resources defined as code |
| Secret management | Key Vault references in all pipeline variable groups — no plaintext secrets |

### 13.4 North Star Metrics (P0 Tracking)
| Tier | Metric | How Tracked |
|---|---|---|
| Tier 1 | Daily Habit — ~4 meaningful sessions per day | App Insights custom events |
| Tier 2 | Weekly Real-Life Activations per User — verified IRL interactions per week | Geo-verified check-in + consolidation events |

---

## 14. Service Dependency Map

```
Client
  └── Azure Front Door + CDN
        └── Azure API Management
              ├── Azure AD B2C (auth)
              └── AKS Microservices
                    ├── User Service ──────────────── Cosmos DB Core (users)
                    │                                  Redis (session)
                    ├── Social Graph Service ────────── Cosmos DB Gremlin
                    │                                  Cosmos DB Core (spheres)
                    ├── Sphere Service ──────────────── Cosmos DB Core (spheres)
                    ├── Gathering Service ───────────── Cosmos DB Core (gatherings)
                    │                                  Cosmos DB Geo (locations)
                    ├── Check-In Service ────────────── Cosmos DB Geo (checkins)
                    │                                  Redis (presence)
                    │                                  Event Hubs (stream)
                    ├── Map Service ─────────────────── Cosmos DB Geo (heatmap)
                    │                                  Redis (live cache)
                    │                                  SignalR (push)
                    └── Trust Score Service ─────────── Cosmos DB Core (users)

Event Hubs → Stream Analytics → Cosmos DB Geo + Redis → SignalR → Client
Azure Service Bus → async inter-service (graph updates, connection consolidation)
Azure AI Search → User Service, Gathering Service (semantic matching)
```

---

## 15. Infrastructure Sizing — P0 Baseline

| Resource | P0 Baseline | Notes |
|---|---|---|
| AKS | 3-node system pool + 2-node user pool (Standard_D4s_v3) | Auto-scale to 10 nodes |
| Cosmos DB | 4,000 RU/s per container, autoscale enabled | Multi-region: primary + 1 read replica |
| Redis Cache | C2 Standard (6GB) | Upgrade to P1 Premium at P1 for geo-replication |
| Event Hubs | Standard tier, 4 throughput units | Scale to Premium at P1 |
| SignalR | Standard tier, 1 unit (1,000 concurrent connections) | Scale per city launch |
| Azure Front Door | Standard tier | Upgrade to Premium for WAF custom rules at P1 |
| API Management | Developer tier for alpha, Standard for beta/launch | |

---

## 16. What Is Explicitly Out of Scope for P0

| Feature | Priority | Reason |
|---|---|---|
| AI Auto-Pilot recommendations | P1 | Requires behavioral ML training data |
| Community Seeding Tools | P1 | GTM tooling, not core platform |
| Anchored Content System | P1 | Stories, notes, place walls |
| AI Cupid Mode | P2 | Multi-agent orchestration complexity |
| Social Footprint and Gamification | P2 | Retention mechanic, not core value |
| Dating Pathways | P2 | Emergent from social OS, not built separately |
| AI Companion (conversational) | P3 | Significant LLM infrastructure |
| Deep Localization | P3 | International expansion phase |
| Analytics North Star Dashboard | P1 | Metrics tracked at P0, dashboard at P1 |
| Wearables | P3 | Architecture must support, not implement |
