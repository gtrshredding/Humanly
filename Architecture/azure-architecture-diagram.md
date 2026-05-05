# Humanly — Azure Architecture Diagram

```mermaid
graph TB
    subgraph Clients["Clients"]
        MOB["Mobile App - iOS / Android"]
        WEB["Web App - React / Next.js"]
        BOT["Messaging Bots - WhatsApp / Telegram"]
        WEAR["Wearables - Apple Watch / Smart Glasses"]
    end

    subgraph Edge["Edge and Delivery"]
        AFD["Azure Front Door - Global LB + WAF"]
        CDN["Azure CDN - Static Assets and Media"]
    end

    subgraph Gateway["API Gateway"]
        APIM["Azure API Management"]
    end

    subgraph Auth["Identity and Auth"]
        B2C["Azure AD B2C - Progressive Verification L0-L2"]
        KV["Azure Key Vault"]
    end

    subgraph Services["Microservices - AKS"]
        US["P0 - User Service - Profiles, Identity Validation"]
        SS["P0 - Social Graph Service - Connections, Spheres"]
        GS["P0 - Gathering Service - Events, Calendar Sync"]
        MS["P0 - Map Service - Living Map, Event Hotspots"]
        CI["P0 - Check-In Engine - 4 Modes, Intent, Open Table"]
        SPH["P0 - Sphere Service - Community Definition"]
        NS["P1 - Notification Service - Nudges, Alerts"]
        CS["P1 - Content Service - Anchored Stories, Place Walls"]
        RS["P2 - Reward Service - Badges, Points, Streaks"]
        LS["P3 - Localization Service - Cultural Sphere DNA"]
    end

    subgraph AI["AI Layer - Five-Stack Intelligence"]
        AUTOPILOT["P1 - AI Auto-Pilot - Azure ML Recommendations"]
        CUPID["P2 - AI Cupid - Azure OpenAI Orchestration"]
        COMPANION["P3 - AI Companion - Azure OpenAI Conversational"]
        SRCH["P0 - Azure AI Search - Semantic Interest Matching"]
        GDB["P0 - Graph Intelligence - Cosmos DB Gremlin API"]
        COGS["P1 - Azure AI Services - Vision, Moderation, NLP"]
    end

    subgraph Realtime["Real-Time and Messaging"]
        SIGNALR["Azure SignalR Service - Live Map, Presence"]
        EH["Azure Event Hubs - Check-in and Behavioral Stream"]
        SB["Azure Service Bus - Async Messaging"]
    end

    subgraph Data["Data Layer - NoSQL"]
        COSMOS_DOC["P0 - Cosmos DB Core API - Users, Profiles, Gatherings, Spheres"]
        COSMOS_GRAPH["P0 - Cosmos DB Gremlin API - Social Graph, Weak Ties"]
        COSMOS_GEO["P0 - Cosmos DB Geospatial - Check-ins, Heatmap"]
        REDIS["P0 - Azure Cache for Redis - Sessions, Presence"]
        BLOB["P1 - Azure Blob Storage - Media, Photos, Stories"]
        ADLS["P3 - Azure Data Lake Gen2 - Behavioral Data, ML Training"]
    end

    subgraph Stream["Stream Processing"]
        ASA["Azure Stream Analytics - Heatmap Aggregation"]
        ADF["Azure Data Factory - ETL, ML Feature Store"]
    end

    subgraph Ops["Observability and DevOps"]
        MON["Azure Monitor + App Insights"]
        DEVOPS["Azure DevOps - CI/CD"]
        POLICY["Azure Policy + Defender for Cloud"]
    end

    Clients --> AFD
    AFD --> CDN
    AFD --> APIM
    APIM --> B2C
    APIM --> Services
    B2C --> KV
    Services --> AI
    Services --> Realtime
    Services --> Data
    EH --> ASA
    ASA --> COSMOS_GEO
    ASA --> REDIS
    AUTOPILOT --> ADLS
    ADF --> ADLS
    ADF --> AUTOPILOT
    CUPID --> COSMOS_DOC
    COMPANION --> COSMOS_DOC
    GDB --> COSMOS_GRAPH
    SRCH --> COSMOS_DOC
    Services --> SB
    SB --> NS
    SIGNALR --> MS
    Services --> MON
    AI --> MON
    Data --> MON

    %% P0 - Green highlights
    style B2C fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style US fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style SS fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style GS fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style MS fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style CI fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style SPH fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style SRCH fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style GDB fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style COSMOS_DOC fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style COSMOS_GRAPH fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style COSMOS_GEO fill:#1a7a3c,color:#fff,stroke:#0f5c2c
    style REDIS fill:#1a7a3c,color:#fff,stroke:#0f5c2c
```

---

## Azure Services Mapping

| Layer | Azure Service | Purpose |
|---|---|---|
| Edge | Azure Front Door + WAF | Global routing, DDoS, SSL termination |
| Edge | Azure CDN | Static assets, media delivery |
| Gateway | Azure API Management | Rate limiting, auth, versioning |
| Auth | Azure AD B2C | Progressive identity verification, MFA |
| Auth | Azure Key Vault | Secrets, certificates |
| Compute | Azure Kubernetes Service (AKS) | All microservices |
| AI — GenAI | Azure OpenAI Service | Companion, Cupid, nudges |
| AI — ML | Azure Machine Learning | Behavioral models, compatibility, predictions |
| AI — Semantic | Azure AI Search | Interest matching, semantic inference |
| AI — Graph | Cosmos DB Gremlin API | Social graph engine, weak ties, community clusters |
| AI — Vision/NLP | Azure AI Services | Content moderation, image analysis |
| Real-time | Azure SignalR Service | Live map, presence, check-in streams |
| Real-time | Azure Event Hubs | High-throughput behavioral event ingestion |
| Messaging | Azure Service Bus | Async inter-service communication |
| Data (NoSQL) | Azure Cosmos DB — Core API | Users, profiles, gatherings, spheres |
| Data (NoSQL) | Azure Cosmos DB — Gremlin API | Social graph, connections |
| Data (NoSQL) | Azure Cosmos DB — Geospatial | Check-ins, heatmap, location events |
| Cache | Azure Cache for Redis | Sessions, real-time presence, leaderboards |
| Storage | Azure Blob Storage | Media, photos, stories |
| Data Lake | Azure Data Lake Storage Gen2 | Raw behavioral data, ML training |
| Stream | Azure Stream Analytics | Real-time heatmap aggregation, privacy thresholds |
| ETL | Azure Data Factory | Pipelines, ML feature store |
| Observability | Azure Monitor + App Insights | Metrics, traces, alerts |
| DevOps | Azure DevOps | CI/CD |
| Compliance | Azure Policy + Defender for Cloud | GDPR, CCPA, security posture |

---

## Key Design Decisions

- Cosmos DB is the primary NoSQL store across three APIs (Core/SQL for documents, Gremlin for the social graph, geospatial queries for the map layer) — single globally distributed service, multi-model.
- The social graph (Pillar 9 Layer 2) lives in Cosmos DB Gremlin API, enabling traversal queries for "friends of friends," sphere interconnection, and weak-tie discovery.
- Azure Stream Analytics enforces privacy thresholds on the heatmap — individual presence is never exposed below the minimum user threshold (Pillar 8).
- Edge processing for proximity detection runs on-device; only aggregated signals are sent to Event Hubs (Pillar 18.3).
- All microservices run on AKS with independent scaling — the AI layer (especially OpenAI and ML) scales separately from transactional services.
- The architecture is wearable/spatial-computing ready: SignalR + Event Hubs support ambient, low-latency delivery to Apple Watch and future smart glasses (Pillar 18.2).
