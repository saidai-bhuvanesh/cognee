# 🛠️ 5-Minute Technical Walkthrough (Reference Guide for Judges)

Use this guide when judges ask for a deeper dive or technical breakdown after the initial 3-minute pitch.

---

### 1. Ingestion & Cognee Foundation (1 Min)
* **Visuals:** Demonstrate `IngestionConsole.tsx`.
* **Talking Points:**
  * Unstructured input is processed through our FastAPI backend and stored in our staging buffers.
  * We offload the heavy graph ontology extraction (the `cognee.add()` and `cognee.cognify()` routines) to an asynchronous background task queue.
  * This architecture isolates user-facing critical path latencies from LLM network latencies.

### 2. Graph Topology & The Control Plane (1 Min)
* **Visuals:** Drag, pan, and zoom the 3D force-directed graph in the **Memory Galaxy**.
* **Talking Points:**
  * Cognee serves as our data storage layer (storing vectors in LanceDB and relations in SQLite/NetworkX).
  * MemoryOS functions as the **Control Plane**. We extract raw topology maps, calculate node centrality, and overlay custom **Memory DNA** metrics (trust weight, decay curves, and freshness).

### 3. Multi-Agent Shared Memory (1.5 Mins)
* **Visuals:** Navigate to the **Agent Workspace** and play steps.
* **Talking Points:**
  * In standard RAG, agents operate in isolated context windows, leading to data drift.
  * MemoryOS implements a **Shared Memory Pool**. Multiple concurrent agents (Architect, Dev, QA) query and mutate a unified graph state.
  * Enforced at the boundary by our `verify_tenant_access` (`X-Tenant-Auth`) API middleware for tenant isolation.

### 4. Self-Healing Diagnostics & Memory Doctor (1.5 Mins)
* **Visuals:** Run the scan and repair cycles in **Memory Doctor**.
* **Talking Points:**
  * Anomaly detection uses hybrid evaluation: vector similarity (cosine score > 0.70) combined with topological constraint audits (cardinality violations on functional relationships like `lives_in`).
  * Auto-Repair orchestrates a graph-reconciliation transaction: executing a structural entity merge, recalculating edges, and updating the active schema.
