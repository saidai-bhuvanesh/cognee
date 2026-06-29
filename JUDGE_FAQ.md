# Hackathon Judge FAQ

This document prepares the team for rigorous technical scrutiny by hackathon judges.

## 🛡️ Defending Originality: MemoryOS vs Cognee

**Q: "If Cognee does all the graph extraction and vector storage, what exactly did your team build?"**
**A:** "Cognee is a headless, black-box data engine. It's the equivalent of a MySQL database. You wouldn't say an enterprise application is 'just a UI wrapper around MySQL.' We built the **Control Plane** (MemoryOS). We engineered the 3D topology extraction mapping, the Multi-Tenant API security layer, the deterministic Time Machine logging layer, and the Memory Doctor auditing suite. Cognee gives us raw vectors and edges; MemoryOS gives us actionable, observable, and self-healing agentic memory."

## 🏗️ Architecture & Scalability Defenses

**Q: "Every memory write requires a call to an LLM. How does this possibly scale to thousands of users?"**
**A:** "We designed MemoryOS specifically to detach the user-critical path from the extraction path. When text is ingested, it's immediately written to a fast local buffer. The heavy LLM graph extraction (the Cognee `cognify` step) is offloaded to a background task queue (demonstrated via our Redis architecture). The agent can function on short-term RAG, while the high-fidelity graph is processed asynchronously."

**Q: "You are using SQLite and local LanceDB. This won't scale in production."**
**A:** "We selected local file-based databases explicitly to make the repository easy for judges to run locally with zero cloud dependencies. However, the architecture strictly adheres to standard interface patterns. See our included `docker-compose.yml`, which demonstrates the immediate swap to AWS RDS PostgreSQL and Qdrant without code rewrites."

## 🧠 Diagnostic & Memory Doctor Defenses

**Q: "How does the Memory Doctor actually decide two things are duplicates? Is it just keyword matching?"**
**A:** "It uses a combination of semantic vector similarity and topological context. It compares the cosine similarity of the node embeddings. But similarity alone isn't enough. The Doctor also looks at the *edges*. If both 'John Doe' nodes share an identical `lives_in -> New York` edge, the confidence of a duplicate skyrockets. That is the power of hybrid graph-vector diagnostics."

**Q: "Is your demo fake? I see 'Simulation Mode' on the screen."**
**A:** "No, the UI is accurately rendering the graph state. However, because LLM extraction can take 2+ minutes depending on Groq API limits, we use a backend endpoint (`/api/demo/seed-conflict`) to rapidly inject deterministic nodes directly into the graph engine before the pitch. This guarantees the judging panel sees the repair workflow without waiting for a 3-minute LLM extraction queue."

## 🔐 Multi-Tenant & Security Defenses

**Q: "If multiple agents or users are in the system, how do you prevent data leakage?"**
**A:** "Our FastAPI layer implements an `X-Tenant-Auth` dependency. In a production environment, this decodes a JWT to enforce logical segregation, ensuring a user cannot traverse an edge they do not own, physically isolating the subgraphs."
