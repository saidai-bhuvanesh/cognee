# System Design — MemoryOS

MemoryOS manages the lifecycle of agentic semantic memory through a decoupled Next.js (frontend) + FastAPI (backend) monorepo architecture.

## 📁 1. Project Folder Structure

```text
hangover/
├── apps/
│   ├── api/                   # Backend Application (FastAPI)
│   │   ├── config.py          # Environment settings loader
│   │   └── main.py            # API routing layer (JWT Dummy Auth, Limits)
│   └── web/                   # Frontend Application (Next.js)
│       ├── public/            # Static images and icons
│       └── src/
│           ├── app/           # Next.js page routing
│           └── components/    # Reusable React UI widgets
├── services/                  # Backend Business Logic
│   ├── agents/                # MAS (Multi-Agent System) Simulation
│   ├── analytics/             # Memory Doctor logic (diagnostics)
│   ├── graph/                 # Memory Galaxy logic (graph building)
│   ├── memory/                # Interfacing with Cognee Engine (ingestion)
│   └── timeline/              # Event logging and DB interface
├── docker-compose.yml         # Scalability signaling (Postgres, Qdrant)
└── backend/                   # Python Virtual Environment
```

## 🔄 2. Memory Lifecycle (Control Plane vs Engine)

1. **Acquisition**: Agents submit raw text to the MemoryOS API. The API verifies the JWT tenant token.
2. **Cognification (Engine)**: The request is passed to Cognee. The text is analyzed using LLMs to extract nodes/edges.
3. **Graphing (Control Plane)**: The nodes are constructed into a network topology. MemoryOS truncates the payload to 500 nodes to prevent UI rendering crashes and sends it to the browser.
4. **Repair (Control Plane)**: Memory Doctor asynchronously scans the graph for anomalies—detecting conflicting functional edges and duplicate entities—and coordinates graph pruning/merging via Cognee's `improve()` API.

## 🎭 3. Multi-Agent Workflow

MemoryOS acts as a shared contextual pool. In the `AgentWorkspace.tsx` architecture:
* **Shared Pool**: Instead of isolated context windows, agents read from and write to the singular Cognee backend.
* **Concurrent Memory**: Agents utilize the same graph for immediate retrieval, benefiting from the observations of peer agents. (Note: Current local SQLite limits true concurrent writes; production requires PostgreSQL as denoted in the `docker-compose.yml`).
