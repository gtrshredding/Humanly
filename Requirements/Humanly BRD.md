# Humanly — Vision2Tech (Full version Platform)

Version: 3.0 | Date: March 12, 2026
Prepared for: Humanly Engineering & Product Team
Prepared by: Juani Suarez (CEO & Founder) with synthesis and enhancement by Manus AI
Classification: Confidential — Internal Use Only

Note: Tables, examples, and suggestions marked with (Suggestion) or (Example) throughout this document are recommendations and inspiration for the tech team to evaluate — not validated product decisions.

## Executive Brief
This document distills the complete Humanly vision (90% at least) into 18 Pillars organized across four strategic layers. It serves as the single source of truth for the engineering team to translate vision into architecture, systems, and code.

## Pillars Architecture — Overview

| Layer | Pillars | Purpose |
| ---| ---| --- |
| I. Identity & Narrative | 1–5 | Why Humanly exists, the movement it ignites, and the general principles that govern everything |
| II. Product Philosophy | 6–12 | What the platform does and the principles governing the user experience |
| III. Intelligence & Systems | 13–17 | How the platform thinks, learns, protects, earns trust, and presents itself |
| IV. Technical Foundations | 18 | How the platform is architected and what makes it defensible and difficult to replicate |

| # | Pillar | Key Components |
| ---| ---| --- |
| 1 | Brand Narrative, Vision & Promise | Core promise; the 300-year problem; product constraint: real life over screen time |
| 2 | The Movement & Manifesto | Cultural movement beyond a product; community values; behavioral design patterns |
| 3 | The Full Spectrum of Social Life | Micro-moments and macro-moments; every type of social interaction; flexible data model |
| 4 | City Initiators & Community Network | Ambassadors, catalysts, curators, partners per city; multi-niche local network |
| 5 | The Curated Experience | Filtering: saturation, scam, spam, overload; curated by community, network, AI, and system itself |
| 6 | Multi-Niche, Multi-Use-Case Universality | Contextual polymorphism; for everyone, carefully adapted; universal + niche + community + context layers |
| 7 | Spheres & Communities | Sphere Ontology; social DNA of each environment type; sphere interconnection; alive communities |
| 8 | The Full Pulse of the City & Your Worlds — In Your Hands | Heat map + radar + compass; visualization layers; browsing people and worlds; no more FOMO |
| 9 | Revolutionary AI — Three Modes | Auto-Pilot (ambient); Cupid (orchestration); Companion (coach); five-layer AI stack |
| 10 | Check-In System | Temporary vs. fixed check-ins; intent signaling; four check-in modes; network rings & visibility |
| 11 | Dating — A Natural Byproduct | Not a feature, an emergent property; five pathways to romantic connection; in-situ discovery |
| 12 | Social Footprint, Gamification & Growth Journeys | Private dashboard; streaks, paths, tags, badges; anti-dark-pattern gamification |
| 13 | Safety, Privacy & Progressive Trust | Progressive verification; soft trust score; tags, badges & rewards; emergency safety |
| 14 | Data Ownership & Ethical AI | User data ownership; transparency dashboard; granular consent; ethical AI principles |
| 15 | IRL-First Architecture | Geo-verification; connection consolidation; anti-chat-trap design |
| 16 | Human-Centered Onboarding | Deep understanding from day one; comprehensive data collection; progressive revelation |
| 17 | UX/UI, App Anatomy & Living Profile | Adaptive design; five core screens; Living Profile; content layer; hybrid bridge design |
| 18 | Platform Architecture & Technical Moat | Data flywheel; core technical systems; North Star Metrics; localization |

# LAYER I — IDENTITY & NARRATIVE

## Pillar 1: Brand Narrative, Vision & Promise
### 1.1 The Core Promise
Humanly is not a directory, not a database of meetups, not an entertainment listing. It carries a fundamentally different promise: to help humanity reclaim what has been eroded over the past 300 years — the natural, organic, meaningful, unforced, and safe ways of being together.

The tagline crystallizes this: "The social operating system that makes real life flow again." The three brand pillars are **Human-Centered, AI Powered, and Purpose Driven**. The problem is framed as a civilizational arc: "For 300 years — from the Industrial Revolution to the digital era — we've been slowly disassembled from the invisible social rhythms, shared dynamics, and belonging that once held society together." \[1\] \[2\]

For the tech team, this is a product constraint, not marketing copy. Every feature, screen, notification, and algorithm must pass one test: Does this move people toward real-life, meaningful human connection — or does it create another digital trap? If a feature increases screen time without a corresponding increase in real-world social activity, it violates the brand promise.

## Pillar 2: The Movement & Manifesto
### 2.1 Beyond a Product — A Cultural Movement
Humanly is building a global movement of people going back to real life, to being human again. This movement has its own values and pillars, woven into the UX/UI, branding, and behavioral design — guiding people toward healthy, human ways of connecting rather than toxic or polarizing dynamics. The post-seed roadmap includes a milestone at month 9 to "Launch Humanly publicly as a movement before the platform." The website reinforces this with "…and hello to the movement of us."

For the tech team, the movement dimension means the platform must include infrastructure for values-based community governance from day one — Private ([https://app.clickup.com/t/86e0cbx62](https://app.clickup.com/t/86e0cbx62))

## Pillar 3: The Full Spectrum of Social Life
### 3.1 Everything — Not Just Events
Through Humanly, people access the full spectrum of social life — everything from sharing a meal to receiving advice, from having fun to finding a missing tennis partner, from collaborating in a brainstorming to just companionship. This is not limited to entertainment, concerts, nightlife, or dating. It covers everything.
As Core 1 of the website states: "Moving beyond just typical events, structured plans, or paid experiences — Humanly unlocks a wide range of real-life interactions at the right time, in the right way: tuning into your context, your needs, your goals, your mood, and who you are."
### 3.2 Micro-Moments and Macro-Moments
Humanly serves both micro-moments — the small routines of your day and week (grabbing coffee, walking the dog, commuting, a lunch break) — and macro-moments — major life transitions (moving to a new city, getting married, starting a new job, retiring, becoming a parent). The AI operates on both temporal scales simultaneously.
### 3.3 Implications for the Data Model
For the tech team, this means the data model for "social opportunities" must be extraordinarily flexible — not a simple "event" schema. (Suggestion — the system should support interactions across dimensions like these:)

| Dimension | Spectrum |
| ---| --- |
| Formality | Spontaneous drop-in → Structured event |
| Scale | 1-on-1 → Small group (3–8) → Large gathering (50+) |
| Duration | 15-minute micro-moment → Multi-hour experience |
| Purpose | Social/fun → Professional → Civic/service → Spiritual |
| Recurrence | One-time → Ritual (weekly/monthly) → Always-on |

## Pillar 4: City Initiators & Community Network
### 4.1 A Living Network Per City
Every city in Humanly is powered by a dedicated, multi-niche community network. This is not a passive user base — it is an active ecosystem of people who shape the social life of a city through Humanly. They create gatherings, publish civic missions, promote challenges, and curate the best experiences — then amplify them both inside Humanly and across social channels.
### 4.2 Key Roles
The community network (beyond the platform) includes several distinct roles (in the platform there is only two type of users: common individual users and organizations)
•Ambassadors: Constantly creating things, shaping the social life of a city, publishing and promoting gatherings, civic missions, and challenges both inside Humanly and on platforms like Instagram.
•Catalysts: People who spark new dynamics — starting rituals, bridging communities, hosting first-\['pzxtime events that others then sustain.
•Curators: People who recommend and curate the best experiences, places, and things to do in a city — the kind of local knowledge that no AI, no Google Maps, and no internet search can provide. This curated intelligence lives inside the community.
•Partners: Local businesses, venues, organizations (small, medium, and large) that enhance the Humanly experience in each city — from cafes that host open tables to churches that activate their communities.
### 4.3 Incentives
These special users and partners receive a range of benefits: referral marketing benefits, soft rewards like points and tags, and in some cases direct compensation. The tech team must build the infrastructure for role management, reward tracking, and partner onboarding per city from day one.

## Pillar 5: The Curated Experience
### 5.1 The Anti-Saturation Principle
Everything in Humanly is curated. This is a foundational design principle that touches every layer of the platform. In a world drowning in saturation, scam, spam, overload, and clunky experiences from social media and the web, Humanly takes the opposite approach: every piece of data, content, recommendation, experience, and connection that reaches a user has been filtered and curated for quality, relevance, and safety.
### 5.2 Multi-Layer Curation
Curation in Humanly is not a single filter — it is a multi-layer system:

| Layer | What It Curates | How |  |
| ---| ---| ---| --- |
| Community | Experiences, recommendations, local knowledge | Ambassadors, curators, and community leaders validate and surface quality content |  |
| Network | People, connections, introductions | Trust scores, verification levels, and social vouching ensure quality interactions |  |
| AI | Recommendations, matches, timing, nudges | The AI filters for relevance, context, mood, and compatibility — not engagement metrics |  |
| System | Content, listings, places, events | Automated quality checks, spam detection, scam prevention, and compliance |  |

The result: when something appears on your screen in Humanly, you can trust that it is real, relevant, safe, and worth your time. This is a core differentiator against every legacy social platform.

# LAYER II — PRODUCT PHILOSOPHY

## Pillar 6: Multi-Niche, Multi-Use-Case Universality
### 6.1 For Everyone, Carefully Adapted
Humanly is both multi-niche and multi-use-case. It is not just for Gen Z, or nomads, or remote workers, or CEOs, or students, or churches, or gyms. It is for everyone. The key is that Humanly is carefully adapted to every use case and every niche — the same core platform behaving differently depending on who, where, when, and why.
The website demonstrates this through diverse examples across the 12 Cores: a young pregnant mom, a product manager who is also a percussionist, a person who just moved, a student, a church newcomer, a freelancer, a dog owner, a retired elder. \[1\]
### 6.2 Contextual Polymorphism
(Suggestion — the platform requires contextual polymorphism at four layers:)

| Layer | What It Does | Example |
| ---| ---| --- |
| Universal | Core features for all users | Map, check-in, AI, profile |
| Niche Adaptation | Adjusts language, categories, and defaults per user's niches | Church user sees "Service," "Connect Group"; coworking user sees "Sprint," "Lunch Hang" |
| Community | Custom features for specific communities | A university adds "Study Hang"; a gym adds "Training Partner Match" |
| Context | Real-time adaptation to current situation | Time of day, location, energy level, who is nearby |

## Pillar 7: Spheres & Communities
### 7.1 Deep Understanding of Every Environment
Humanly is carefully intertwined inside the cities and communities and spheres where social life actually happens — churches, gyms, coworking spaces, cafes, third places, concerts, events, conferences, companies, neighborhoods, hotels, hostels, clubs, sport clubs, universities, gated communities, and everything in between. Each environment has been studied to understand its unique social DNA, so that Humanly can maximize the potential of social life inside each one.
As Core 3 of the website states: "Humanly deeply understands every sphere & community you're part of — tunes into their unique cultures, dynamics, codes, and latent potential — and awakens their full social expression. Interactions flow naturally, rhythms are visible, entry points are fluid, collaboration emerges, and social life gains depth, meaning, and flow."
The goal is the end of passive memberships and isolated silos — and the beginning of fully lived, interconnected belonging.
### 7.2 Private ([https://app.clickup.com/t/86e0cc1ch](https://app.clickup.com/t/86e0cc1ch))
The system needs a Sphere Ontology — a structured knowledge base encoding the social DNA of different environment types. (Suggestion — the ontology should capture at minimum:)

| Sphere Type | Typical Interaction Types | [](https://app.clickup.com/t/86e0cc11y) |
| ---| ---| --- |
| Church/Faith | Service, connect group, prayer circle, volunteer mission, mentorship | Verified by community leader |
| Coworking | Sprint, feedback circle, lunch hang, skill exchange | Verified by membership |
| Gym/Sports | Training partner, group session, post-workout social | Verified by membership |
| Neighborhood | Block party, shared table, park revival, favor exchange | Verified by residence |
| University | Study hang, rooftop jam, club meeting | Verified by enrollment |
| Company | Team lunch, cross-department mixer, mentorship | Verified by employer |
| Hotel/Hostel | City exploration, dinner group, local tips | Verified by stay |

### 7.3 Sphere Interconnection
The critical innovation is that Humanly interconnects these spheres. Then, it weaves all your worlds into one fully navigable, discoverable living social network. "Someone from your gym is also in your coworking space and is looking for a running partner." This cross-pollination is what transforms isolated communities into a living social fabric.

## Pillar 8: The Full Pulse of the City & Your Worlds — In Your Hands
NO FOMO ANYMORE. EVEN IF YOU DONT JOIN ANYTHING YOU STILL KNOW EVERYTHING THAT IS GOING ON AROUND THE WORLD (AND YOUR WORLDS) AROUND YOU.
### 8.1 Beyond a Map
As Core 7 states: "Humanly's living map is a real-time radar, compass, and heatmap that reveals the hidden rhythms of people, communities, places and possibilities around you. It shows where energy is building, who's nearby, and which spaces are open — so you can move in sync with the city's flow, knowing exactly where to go and feeling part of it all — even without joining."
The map shows dynamics, patterns, social energy, people, trends, and conglomerations. You don't have FOMO anymore because you know everything happening around you — in general and in your own worlds and spheres. Even if you don't join, you still know.
### 8.2 Visualization Layers
(Suggestion — the Map synthesizes multiple data streams into a single spatial interface:)

| Layer | What It Shows | Visual Treatment |
| ---| ---| --- |
| Heat | Where social energy is building now | Warm color gradients around active areas |
| Pulse | Real-time activity spikes | Animated ripples from active locations |
| Sphere | Your communities on the map | Colored zones matching sphere identity |
| People | Who is nearby and discoverable | Anonymized presence indicators (not exact locations) |
| Opportunity | What you could join right now | Highlighted pins with brief descriptions |
| Rhythm | Recurring patterns and rituals | Subtle patterns ("every Tuesday at 7pm, this cafe comes alive") |

Privacy is absolute: no exact location visible without explicit consent. Heat and pulse layers are aggregated (minimum user threshold). Individual presence shown only within configured visibility rings.
### 8.3 Browsing People and Worlds
You can explore not just things happening but people around you — people inside communities you belong to, for instance. You can browse a church and see every member, every team, each connect group. The same with college, coworking spaces, neighborhoods. You can browse and explore everything, and you have action points and recommendations to interact — not just browse.
(Suggestion — every entity on the map should have contextual actions:) Viewing a cafe: "3 people you'd click with are here" → Check in, Send a vibe, Ask AI to introduce. Viewing a community: "Your connect group meets Wednesdays. 12 members. 3 people you know." → RSVP, Browse members, Message leader.

## Pillar 9: Revolutionary AI — Three Modes of Social Intelligence
### 9.1 A Living Social Nervous System
As Core 8 states: "This isn't just AI you talk to. It's a living social nervous system — sensing our social pulse, anticipating latent opportunities, and orchestrating the right dynamics for us. It watches your energy, reads the room, and at the perfect moment acts on your behalf — so connection happens without effort, friction, or cringe."
Humanly AI works in three signature modes:
### 9.2 The Three AI Modes
Auto-Pilot: "The co-pilot for our collective flow. It respectfully learns your moods, rhythms, and needs. It adjusts how visible you are, what opportunities reach you, and when to let things unfold. Running quietly in the background, it weaves people, places, and timing into effortless collective rhythms — so the right moments appear naturally in our paths."
Cupid: "When you feel like initiating — a walk, a game, a dinner — Cupid weaves the right people, time, dynamics, and place, making it happen beyond what you 2could arrange alone."
Companion: "More than an assistant, Companion understands where we are in life and offers gentle nudges, paths, and encouragement. It helps us grow toward our social goals and step out of harmful cycles — from solitude into friendship, from screen addiction into real experiences, and beyond."
(Suggestion — for the engineering team, these represent three distinct system architectures sharing a common data layer:)

| Mode | System Type | User Interaction | Architecture |
| ---| ---| ---| --- |
| Auto-Pilot | Ambient intelligence | Invisible — user sees results, not the engine | Recommendation + context engine + scheduling optimizer |
| Cupid | Orchestration engine | User-initiated ("I want to do X") → AI handles logistics | Multi-agent planning: matches people, places, times |
| Companion | Conversational AI + coach | Direct conversation | LLM-based agent with full social history and goals |

### 9.3 The Five-Layer AI Stack
The Executive Brief describes: "A multi-layer AI architecture (ML, graph, predictive, GenAI, semantic) that is a full system, not just a feature." Multi-patent applications filed. \[3\]
(Suggestion — the five layers:)
Layer 1 — Machine Learning (Behavioral): Classical ML for user preferences, social compatibility prediction, and recommendation optimization.
Layer 2 — Graph Intelligence: Social graph engine understanding network topology — clusters, bridges, weak ties, community structures. Powers "friends of friends," community discovery, and social bridge identification.
Layer 3 — Predictive Intelligence: Time-series models predicting where social energy will build, which gatherings reach critical mass, and when users are most open to connection.
Layer 4 — Generative AI: LLM-based systems powering the Companion, personalized nudges, contextual ice-breakers, and movement content.
Layer 5 — Semantic Understanding: NLP and knowledge-graph systems understanding meaning behind inputs — recognizing that "I'm into design" and "I love creating beautiful things" express similar interests.

## Pillar 10: Check-In System — Presence, Intent & Visibility
### 10.1 Two Types of Check-In
There are two fundamentally different types of check-ins:
•Temporary Check-In: You check into a momentary situation — "I am at this concert," "I am right now in this cafe," "I am at this church service today." These are tied to a specific time and place and expire when you leave.
•Fixed Check-In: Something continuous and always-on — you are part of this neighborhood, you are part of this church, you serve on this team, you belong to this coworking space. These represent ongoing affiliations.
As Core 9 describes, users move through three modes of presence: "Just explore — invisibly sensing the vibe. Check in — signaling presence, activity and intent. Become discoverable — visible to the right people and experiences."
### 10.2 Intent Signaling & Social Modes
When you check in, you also signal intent: "I am at this coffee place and willing to connect regarding graphic design, just for 15 minutes." The check-in captures not just where you are but what you're open to, when, with whom, and how.
### 10.3 Four Check-In Modes

| Mode | Description | Example |
| ---| ---| --- |
| Solo Receptive | "I'm here, I'm open to..." | "I'm at the cafe, open to meeting someone for a design chat" |
| Solo Active | "I'm here, I'm doing this — join if you want" | "I'm at the park sketching — come draw with me" |
| Group Receptive / Open Table | "We are here, we have space — join us" | "We're at this table in the coworking cafe, two seats open, come sit with us" |
| Group Active | "We are here, we are already doing this — join if you want" | "We're playing board games at the community center — one more player needed" |

### 10.4 Network Rings & Visibility Control
Every check-in includes visibility settings through network rings: close circles only, friends and family, friends of friends, people from specific communities, or open to everyone. Users also control age ranges, relevancy filters, and sphere-specific visibility. Every time, you control your visibility, your network rings, and your social vibe — always intentional, never by default.

## Pillar 11: Dating — A Natural Byproduct
### 11.1 Not a Feature — An Emergent Property
Dating in Humanly is not a separate swiping feature bolted onto a social platform. It is a natural byproduct of the entire social operating system. When you bring people together in real-life contexts — shared dinners, community events, neighborhood rituals, coworking sessions — romantic connections emerge organically, the way they always did before dating apps.
### 11.2 Five Pathways to Romantic Connection

| Pathway | How It Works |  |
| ---| ---| --- |
| Organic Discovery | You meet someone at a gathering, a shared table, a community event. No algorithm involved — just real life facilitated by the platform.<br><br>Humanly even helps you connect/mingle in REALTIME with people even inside an event, gathering where you are already participating in that very moment, and creating post-event things. |  |
| AI Cupid | You tell Humanly what you're looking for. Cupid identifies compatible people across your spheres and orchestrates natural encounters — not matches on a screen, but real-life situations where you'd naturally connect. |  |
| Profile Browsing | You explore people in your communities, neighborhoods, and spheres. You see what you have in common. If mutual interest exists, the next step is a meeting proposal — not a chat |  |
| In-Situ Discovery | You're at a party, a nightclub, a concert, a cafe. Through Humanly, you can see who else is there and who you'd click with — discovering singles in real-time, in the real place you're already at |  |
| Community-Mediated | A trusted community leader or mutual friend facilitates an introduction. The oldest form of matchmaking, now supported by technology |  |

### 11.3 The Meeting Proposal Interface
When two people express mutual interest, the next step is not a chat window. It is a meeting proposal: the platform suggests real-life meeting options based on shared interests and availability. The other person chooses one or suggests an alternative. Then you meet. Once you meet in person, that connection consolidates inside Humanly. (Suggestion — a minimal logistics chat window, time-limited to 48 hours, can support coordination without becoming a chat trap.)
### 11.4 How Dating Differs from Dating Apps

| Dimension | Dating Apps | Humanly |
| ---| ---| --- |
| Discovery | Algorithmic swiping on profiles | Real-life encounters, shared context, in-situ discovery |
| First Interaction | Text chat (often endless) | Meeting proposal → real-life meeting |
| Context | None — two strangers matched by algorithm | Rich shared context (same community, same event, mutual friends) |
| Safety | Self-reported profiles | Progressive verification, trust scores, community vouching |
| Outcome | Often stays digital | Designed to move to real life immediately |

## Pillar 12: Social Footprint, Gamification & Growth Journeys
### 12.1 The Social Footprint
There is a social footprint — a mix between a social passport and a fitness tracker for your social life. Not toxic, not comparative — it is a healthy, private metric showing your social journey: how much you've been connecting, growing, exploring, contributing.
As Core 11 states: "Humanly turns social life into a journey you can grow, track, and celebrate — through streaks, paths, and a living 'Social Footprint.' Not a score to compare — but a mirror to see how far you've come."
(Suggestion — the Social Footprint as a private dashboard structured around six dimensions:)

| Dimension | What It Measures |
| ---| --- |
| Breadth | Diversity of interactions (different spheres, people, activity types) |
| Depth | Strength of connections (repeated interactions, deepening relationships) |
| Consistency | Regularity of social activity (weekly rhythm, monthly patterns) |
| Courage | Stepping outside comfort zone (new gatherings, meeting strangers, first hosting) |
| Contribution | Giving back (hosting, volunteering, mentoring, welcoming newcomers) |
| Exploration | Discovering new places, communities, and parts of the city |

### 12.2 Streaks, Paths & Growth Journeys
Streaks, paths, and growth journeys are designed to encourage healthy social behavior — not addictive scrolling, but real-life engagement. The guiding principle: every gamification mechanic rewards real-life behavior, not app behavior. A streak is "weeks you had at least one real-life interaction," not "days you opened the app."
(Example — proposed path types:)

| Path | Description |
| ---| --- |
| The Newcomer | For people new to a city: first check-in → first gathering → first repeat connection → first hosting |
| The Connector | For community bridgers: meet someone from a different sphere → introduce two people → host cross-community event |
| The Neighbor | For neighborhood engagement: check in to 5 local spots → attend neighborhood gathering → start a neighborhood ritual |

Celebrations are communal: "You and 47 others helped make Capitol Hill the most connected neighborhood this month."
### 12.3 Tags, Badges & Rewards
Users earn tags and badges that reflect their social journey and contributions — visible on their profile as markers of trust, engagement, and community role. These are not vanity metrics but functional signals: a "Verified Host" badge unlocks the ability to host private gatherings; a "Community Catalyst" tag signals someone who actively creates experiences; a "Newcomer Welcome" badge shows someone who helps new arrivals settle in.
When Humanly uses a premium user's data for advertising or ML training, the user is asked first and earns soft rewards — points, tags, or credits applied toward their premium subscription. This creates a transparent value exchange where users benefit from the data they contribute.

# LAYER III — INTELLIGENCE & SYSTEMS

## Pillar 13: Safety, Privacy & Progressive Trust
### 13.1 Progressive Identity Verification
When you sign up, you are asked progressively — not all at once — for different verification depending on the experiences you want to unlock. The level of verification required is proportional to the level of intimacy and risk of the interaction.
(Suggestion — verification levels:)

| Level | What Is Verified | What It Unlocks | Method |
| ---| ---| ---| --- |
| 0: Basic | Email, phone, basic questions. | Browse map, explore communities | Email/SMS verification |
| 1: Identity | Real name, face, age | Check in, join open gatherings, create profile | Selfie + ID match (automated) |
| 2: Community | Membership in a community | Community-specific features, see members | Verification by community leader |
| 3: Residence | Physical address | Neighborhood-specific gatherings, civic missions | Utility bill or address verification |
| 4: Social Vouching | Endorsement by trusted members | Private gatherings, host events | Minimum N verified connections vouch |
| 5: Track Record | History of positive interactions | Host home gatherings, lead initiatives | Accumulated trust score |

/

### 13.2 The Trust Score — Soft, Healthy, Non-Toxic
Humanly has a trust score, but it is designed to be the opposite of a Black Mirror scenario. It is soft, careful, healthy, and limited. After you meet someone, you indicate whether you'd meet again — yes or no — and if no, why. Over time, through ML, the system learns about your circles, movements, and patterns.
Key design principles: Asymmetric visibility — the score is used by the system, never displayed publicly. Behavioral, not judgmental — computed from objective signals (showed up, completed verification, received positive feedback, active for X months), not subjective star ratings. Post-interaction feedback is binary with an optional private note. Progressive unlocking — the trust score maps to verification levels, creating a natural safety gradient: first you hang out in public group settings; once validated, you unlock more private gatherings.
### 13.3 Tags, Badges & Trust Rewards
Tags and badges serve a dual purpose in the safety system. They are both recognition and functional trust signals. A "Verified Neighbor" tag means the system has confirmed your residence. A "Trusted Host" badge means you have a track record of positive home gatherings. A "Community Leader" tag means a sphere administrator has granted you elevated permissions.
These are earned through real-life behavior, not purchased or gamed. They unlock progressively higher levels of platform capability and social access, reinforcing the safety architecture through positive incentives rather than punitive restrictions.
### ~~13.4 Emergency Safety~~
~~There is an emergency button — one-tap, accessible from any screen. (Suggestion — it silently alerts designated contacts and/or emergency services with location; a "Did you get home safe?" check after evening gatherings; anonymous reporting system for concerning behavior.)~~
### 13.5 Moderation Philosophy
Moderation in Humanly is minimal and sistem+community-driven, not heavy-handed or centralized at all. The platform relies on behavioral design (Pillar 2), the progressive trust system (above), and minimal AI-assisted detection as a final additional safety net. Community leaders and curators handle community-level verification. The soft trust score + the user filters + limited content availability naturally filters problematic behavior without requiring a moderation bureaucracy.

## Pillar 14: Data Ownership, Transparency & Ethical AI
### 14.1 User Data Ownership
Users own their data. This is a core value, not just legal compliance. From day one, every user's data, identity, profile, and network inside Humanly belongs to them.
Key principles: Data Transparency Dashboard — accessible in one tap, showing what data Humanly holds, how it was collected, and how it is used. Granular Consent — users grant and revoke consent for specific data uses independently. Data Portability — users can export their complete data in a standard format at any time. Algorithmic Transparency — when the AI recommends someone, the user can ask "Why?" and receive a clear explanation.
### 14.2 Data Value Exchange
When Humanly uses a premium user's data for advertising or ML training, the user is asked first and receives value back — points, tags, rewards, or credits applied toward their premium subscription. If an ad is placed and generates revenue, a portion is shared back with the user through subscription discounts. This creates a transparent, fair data economy.
### 14.3 Ethical AI Principles
(Suggestion — proposed principles for the tech team:)

| Principle | What It Means |
| ---| --- |
| Augmentation, Not Replacement | The AI helps people connect; it does not become the connection itself |
| Diversity Preservation | The recommendation engine must not create filter bubbles — actively surface cross-community opportunities |
| Consent-First | No AI action affecting visibility or social presence without user consent |
| Bias Monitoring | Regular audits for racial, socioeconomic, age, and gender biases in recommendations |
| Addiction Prevention | The AI monitors for unhealthy platform dependency and encourages real-life engagement over screen time |

## Pillar 15: IRL-First Architecture
### 15.1 Real Life Is the Product
Humanly is designed to move people into connecting in real life. Every architectural decision reinforces this principle. You can make connections online through Humanly, but those connections remain pending until you actually meet in person — and the system knows this through geo-verification technology.
### 15.2 Geo-Verification & Presence
You can check into a place only if you are physically there. You can observe from a distance — browsing as an explorer — but you cannot check in and interact unless you are present. The same applies to communities: you can explore and get some level of insight, but full participation requires verified presence and/or membership.
### 15.3 Connection Consolidation
Online connections remain in a "pending" state until a verified in-person meeting occurs. After the meeting, both users confirm it happened, and the connection consolidates inside Humanly — becoming a real, weighted edge in the social graph.
### 15.4 Anti-Chat-Trap Design
When two people want to connect — whether for dating, collaboration, or friendship — the next step is not an open-ended chat. It is a structured meeting proposal with time, place, and context. (Suggestion — if a logistics chat is needed, it should be time-limited (e.g., 48 hours) to prevent the platform from becoming another messaging app.)

## Pillar 16: Human-Centered Onboarding — Deep Understanding from Day One
### 16.1 Beyond Basic Registration
When you begin registration, you are not just asked for the basic stuff — email, phone, age, location, interests. Humanly is designed for something deeper: a comprehensive, anthropological understanding of who you are, where you are in life, and where you want to be. The onboarding gathers rich data through special ways of really getting to know you — understanding you even beyond what you explicitly say, detecting the gap between stated and revealed preferences.
### 16.2 Comprehensive Intelligence from Minimal Interaction
The onboarding must extract maximum signal from early interactions — because a new user in a new city has no history. This means semantic inference (when a user says "I just moved from Buenos Aires and I'm into design," the system infers language, cultural interests, life transition, and social need), behavioral micro-signals (how fast they scroll, what they pause on, what they tap first), and honest signal detection — understanding the gap between stated and revealed preferences and gently surfacing it.
This is not about collecting less data — it is about being intelligent with the data collected from the very first interaction, so the AI can deliver value from day one. The platform collects data comprehensively and uses it to build a deep understanding of each user.
### 16.3 Proposed Onboarding Architecture
(Suggestion — a proposed example for the tech team to evaluate and refine:)

| Phase | Timing | What Is Gathered | How It Feels |
| ---| ---| ---| --- |
| Spark |  | Name, city, what brought them here | Emotional, welcoming |
| Identity Sketch |  | Age, primary spheres, 3 facets of identity | Interactive, visual |
| Social Style |  | Energy preferences, group size comfort, spontaneity tolerance | Feels like a personality quiz |
| Life Context |  | Life stage, social satisfaction, what they wish they had more of | Conversational, guided by AI |
| Behavioral Calibration |  | Implicit signals from browsing, check-in patterns | Invisible — no explicit asks |
| Deep Understanding |  | Social graph, interaction feedback, rhythm patterns | Continuous learning |

## Pillar 17: UX/UI, App Anatomy & Living Profile
### 17.1 Design Philosophy
The UX/UI is revolutionary on two fronts. On one hand, it is super simple, focused, clean, and seamless. On the other hand, it is adaptive — it adapts to you, your context, your niches, your communities, the moment. In terms of visual design, it blends 5 elements:
(1) Apple's liquid glass design language,
(2) Apple Intelligence general look and feel,
(3) social media like: micro-interactions and emoticons but new ones for the IRL world
(4) IRL imagery — good, curated, real-life photos,
(5) Rich micro-animations/interactions and wow-factor moments throughout.
### 17.2 Hybrid Bridge Design
This app is designed as a hybrid bridge between the current mobile interface paradigm we have today and the one we are moving into: conversational AI, spatial computing, smart glasses, and ambient IRL experiences adapted to you and your moments.

The architecture, interaction patterns, and data model should be designed so that the same social intelligence can be delivered through a phone screen today and through smart glasses tomorrow — without requiring a fundamental rebuild.
### 17.3 Adaptive UI
(Suggestion chart below: — the adaptive UI requires a UI Context Engine that subtly adjusts the experience:)

| Adaptation | How It Manifests |
| ---| --- |
| Color Temperature | Warmer in evening/social; cooler in professional/daytime |
| Language & Tone | "Hang" and "Jam" for casual; "Session" and "Circle" for professional/spiritual |
| Information Density | Minimal for browsing; detailed for intentional planning |
| Interaction Types | Prioritized based on current sphere and stated intent |

### 17.4 The Living Profile — Identity, Not Vanity
Your profile is not a typical narcissistic, hedonistic profile like Instagram. It is a living expression of who you are: the circles you belong to, what you're doing in the next 7 days, what you've been doing in the last 7 days, and the things you have in common with the viewer. It captures your DNA, and instead of follower lists, others see what you share in common — people, places, paths, trips, and spheres — with gentle nudges for how to connect. Enough to make people say, "I get who this person is" and spark interaction.
The profile picture is a carousel of 5–6 images inside the circular profile window — not a single static photo.
Profile Data Layers:
Identity Layer: Name, photo carousel, age range, city, primary facets ("Designer. Runner. Believer. New to Seattle.").
Activity Layer: What the user has done in the last 7 days and is signed up for in the next 7 days.
Relational Layer: People, spheres, places, interests, and paths in common with the viewer. This is the most important layer — the profile is built on relational identity, dynamically generated based on the relationship between viewer and viewed.
Content Layer: Profiles include content, but **strictly bounded to real-life activity**: (1) stories/notes about gatherings, happenings, or events; (2) check-in stories ("I'm here, I'm up to this, join us"); (3) wall-of-messages on places and experiences (warm reflections, not reviews). Content must always be anchored to a real-life entity — no free-floating posts.
**Social Footprint Layer** (private): Streaks, paths, growth metrics — visible only to the profile owner (detailed in Pillar 12).

| Dimension | Legacy Social Networks | Humanly |
| ---| ---| --- |
| Primary Content | Self-curated posts, photos | Shared context, common ground, real-life activity |
| Vanity Metrics | Followers, likes, comments | None visible |
| Temporal Focus | Archive of past content | Living present + next 7 days + last 7 days |
| Viewer Experience | "Look at this person's life" | "Here's what you have in common" |
| Connection Prompt | "Follow" button | Contextual nudges ("You both love hiking and are free Saturday") |

### 17.5 Platform Anatomy — The Five Core Screens
The core platform anatomy — "Meet the interface into real-life":
01\. Home — Home is not a feed — it's mission control for your real life. A clear view of your day with what matters now: the people, places, and opportunities nearby, the plans you've made, timely updates from your spaces, and gentle nudges toward what's next — and best — for you.
02\. Map — The living social pulse map. A real-time radar, compass, and heatmap that reveals the hidden rhythms of people, communities, places and possibilities around you (detailed in Pillar 8).
03\. You — The Living Profile. It captures your DNA, and instead of follower lists, others see what you share in common — people, places, paths, trips, and spheres — with gentle nudges for how to connect (detailed in section 17.4 above).
04\. Worlds — Communities and spheres navigation layer. Your gateway into every sphere you belong to and every community you can discover (detailed in Pillar 7).
05\. Action Key — The creation and initiation interface. The button that lets you spark new experiences, gatherings, check-ins, and connections — the entry point for making things happen.
(Suggestion — these are not five separate apps — they are five views into a single unified social graph. Home is a personalized, time-aware projection. Map is a spatial projection. You is an identity projection. Worlds is a community-scoped projection. Action Key writes new nodes and edges into the graph.)

# LAYER IV — TECHNICAL FOUNDATION

## Pillar 18: Platform Architecture & Technical Moat
### 18.1 The Data Flywheel
The tech moat is not any single AI capability — it is the integration of all five AI layers (Pillar 9) with the unique data asset accumulated over time: more users → more check-ins, interactions, and feedback → better AI predictions, matching, and map accuracy → more valuable experiences → higher retention and word-of-mouth → more growth.

A competitor can copy the UI but cannot copy the accumulated social graph, trained models, and community relationships. Multi-patent applications filed. \[3\]
### 18.2 Core Technical Systems
The platform should be architected around the following core systems. (Suggestion — the tech team should validate this list and identify any gaps:)

| System | Purpose |
| ---| --- |
| Social Graph Engine | Stores and queries relationships between users, spheres, places, and interactions |
| Context Engine | Synthesizes users/spaces/spheres state (location, time, mood, intent, history) into a real-time context vector |
| Recommendation Engine | Generates personalized suggestions for people, places, and experiences |
| Map & Spatial Engine | Powers the living map with real-time social pulse data |
| AI Orchestration Layer | Manages the three AI modes (Auto-Pilot, Cupid, Companion) |
| Trust & Verification Engine | Progressive identity verification and trust scoring |
| Notification & Nudge Engine | Timely, contextual, non-intrusive nudges |
| Community Management System | Sphere creation, member management, event scheduling |
| Check-In & Presence Engine | Manages all check-in types, intent signaling, Open Tables, geo-verification |
| Content & Media System | Manages anchored content (stories, notes, place walls), media storage |
| Analytics & Metrics Engine | Tracks North Star Metrics and operational KPIs |

Side note for the tech team: The platform architecture should be designed with future wearable and spatial computing integration in mind (Apple Watch, smart glasses, AirPods). An ambient social OS that delivers contextual nudges through wearables is a natural evolution. API and data architecture decisions made now should not preclude this path.
### 18.3 Privacy-Compliant Architecture
The platform collects rich data to power its AI — this is essential and should be done comprehensively. However, all data collection must be fully compliant with privacy regulations (GDPR, CCPA, and local equivalents) and aligned with the user trust principles in Pillar 14.
Key architectural principles: Comprehensive but Compliant Collection — collect the data needed to deliver the full Humanly experience while ensuring every data point has a clear purpose, explicit user consent, and compliant handling. Edge Processing — where possible, sensitive computations (e.g., proximity detection) should happen on-device. Encryption — end-to-end for direct messages, at-rest for all personal data, anonymization for aggregate data. User-Configurable Retention — users can set how long their history is retained.
### 18.4 North Star Metrics
The North Star is not a single metric but a tiered framework:
**Tier 1 — Daily Habit Formation:** Humanly must become a daily-use, habit-forming app — but not addictive. Target: approximately 4 meaningful app sessions per day (morning social landscape check, midday check-in, evening browse, post-interaction reflection). Purposeful engagement, not screen addiction. We encourage usage even beyond people connecting IRL by: gamification, trust score, machine learning improvement for you, badges/rewards/exposition, etc, enhanced possibilities around you and your IRL life:
Thus, Motivating them to check in, consolidate relationships in the app, documenting it thru the app,

trust score: everytime they check in or arrange an IRL thing through the app instead of outside of it, the app learns more about you, it helps build your trust score, recommendations, exposition, badges, etc.

**Tier 2 — Real-Life Activation:** The core measure: how many times, and in how many ways, does Humanly help people get out of isolation and into vivid real-life social life? Not just friendships and fun — working, connecting, collaborating, everything. (Suggestion — metric: "Weekly Real-Life Activations per User" — verified in-person interactions per user per week.)

**Tier 3 — Standard Digital Product KPIs:** DAU/MAU ratio, retention curves (D1, D7, D30), session duration, funnel conversion, NPS. Secondary to Tiers 1 and 2, but essential for operational health.
The analytics infrastructure must track real-world outcomes (verified check-ins, consolidated connections, gathering attendance), not just digital engagement.
### 18.5 Localization Architecture
Localization has to go very deep — very local and global at the same time. Not just language translation. The Sphere Ontology and the entire social model must adapt to fundamentally different social structures across cultures. "Neighborhood" means something different in Buenos Aires, Tokyo, and Lagos. The role of "church" varies dramatically.

The data model must be flexible enough to accommodate these differences without requiring code changes — localization at the cultural and social level, not just the language level.
### 18.6 Go-to-Market Context
Humanly solves the cold start challenge by building local initiator communities (Pillar 4), key partnerships, pre-set experiences, and multi-city rollout inside existing environments — so it launches already alive.
Growth Mechanisms: Humanly will not live only inside an app. A messaging bot (WhatsApp, Telegram, SMS) allows users to interact with Humanly through their existing chat apps — "Hey Humanly, organize me a board game night tonight with people my age nearby." Additionally, even when users set privacy filters, nearby people can still see a blurred version of their profile — enough to know someone interesting is there, creating curiosity and pull without violating privacy.
Post-seed roadmap: Month 1–3: Finalize MVP, build founding team, begin community seeding. Month 4–6: Alpha in 2 cities. Month 7–8: Beta with community partners. Month 9: Launch as a movement before the platform. \[3\]

# ENGINEERING PRIORITIES
The 18 Pillars are a philosophy, not a feature list. (Suggestion — the following priorities should guide MVP development:)

| Priority | What to Build | Why |
| ---| ---| --- |
| P0 | Social Graph Engine + Context Engine | Foundation for everything else |
| P0 | Sphere (Christian)/Community definition |  |
| P0 | Identity Verification (Levels 0–2). | Safety is non-negotiable from day one |
| P0 | Identity validation |  |
| P0 | Profile System with Relational Layer | Enables the "what do we have in common" experience |
| P0 | Event creation/management/display |  |
| P0 | Calendar syncing on availability |  |
| P0 | Check-In System (all 4 modes + intent signaling + Open Table) | Primary mechanism for users to write presence into the graph (interested in going, committed to go, checkin) |
| P0 | Living Map (basic version) | Most visually compelling and differentiating feature (event hotspots) |
| P1 | AI Auto-Pilot (basic recommendations) | Delivers immediate value to users |
| P1 | Community Seeding Tools (Initiator/Ambassador infrastructure) | Required for GTM — community leaders must onboard their communities |
| P1 | Anchored Content System | Stories, notes, check-in stories, place walls |
| P2 | AI Cupid Mode | Orchestration engine for creating experiences |
| P2 | Social Footprint, Tags, Badges & Gamification | Drives retention and long-term engagement |
| P2 | Sphere Ontology & Niche Adaptation | Enables multi-niche universality |
| P2 | Dating Pathways (including in-situ discovery) | Natural byproduct of the social OS |
| P2 | Curation Engine (multi-layer filtering) | Core differentiator against legacy platforms |
| P3 | AI Companion (conversational) | Requires significant LLM infrastructure |
| P3 | Deep Localization (cultural, not just language) | Required for international expansion |
| P3 | Analytics & Metrics Engine (North Star dashboards) | Required for data-driven iteration |

# REFERENCES
\[1\]: U.S. Surgeon General (2023). Our Epidemic of Loneliness and Isolation. [https://www.hhs.gov/surgeongeneral/priorities/connection/index.html](https://www.hhs.gov/surgeongeneral/priorities/connection/index.html)
\[2\]: Haidt, J. (2024 ). The Anxious Generation. Penguin Press.
\[3\]: Humanly Executive Brief (2026). [https://decks.visible.vc/UeHVnHyxxu](https://decks.visible.vc/UeHVnHyxxu)
\[4\]: WHO (2023 ). Commission on Social Connection. [https://www.who.int/groups/commission-on-social-connection](https://www.who.int/groups/commission-on-social-connection)
\[5\]: Chen, A. (2021 ). The Cold Start Problem. Harper Business.
\[6\]: Granovetter, M. S. (1973). "The Strength of Weak Ties." American Journal of Sociology, 78(6), 1360–1380.
\[7\]: Eyal, N. (2014). Hooked: How to Build Habit-Forming Products. Portfolio.
\[8\]: Fogg, B. J. (2009). "A Behavior Model for Persuasive Design." Proceedings of the 4th International Conference on Persuasive Technology.

This document is a living artifact. It should be updated as the vision evolves, technical decisions are made, and new insights emerge from user research and market feedback.
\*Prepared by Manus AI in collaboration with Juani Suarez, CEO & Founder of Humanly.\*March 12, 2026