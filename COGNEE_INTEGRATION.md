# Cognee Integration

MemoryOS leverages **Cognee** (v1.2.2) as the foundational engine for knowledge extraction and storage. This document clarifies the boundary between what Cognee provides natively and what MemoryOS builds on top as the **Control Plane**.

## 🧠 Cognee: The Engine (What It Does)

Cognee handles the complex pipeline of turning raw text into a queryable semantic graph. Its responsibilities in this project include:

1. **Parser & Chunking**: Breaking down input text and URLs into manageable context blocks.
2. **LLM Orchestration (LiteLLM/Instructor)**: Generating structured graph outputs (Nodes and Edges) using language models (Groq/Gemini).
3. **Database Bridging**:
   * Storing node embeddings in **LanceDB** (Vector).
   * Storing node properties in **SQLite** (Relational).
   * Storing edge topologies in **NetworkX** (Graph).
4. **Hybrid Search**: Executing `cognee.search()` to find semantic vectors and traverse connected graph neighborhoods.
5. **Base Optimization**: Providing the `cognee.improve()` API, which runs native deduplication algorithms based on vector similarity and topological connections.

## 🎛️ MemoryOS: The Control Plane (What We Added)

While Cognee is the black-box engine, **MemoryOS** acts as the observability and operational layer.

1. **Memory Galaxy (Real-time Visualization)**
   * Cognee natively stores data in a disconnected set of databases. MemoryOS extracts, unifies, and renders this into a **3D force-directed graph** in the browser, providing complete spatial awareness of the active memory pool.

2. **Memory Doctor (Auditing & Diagnostics)**
   * Cognee's `improve()` function acts automatically on the backend. MemoryOS introduces an auditing layer that runs *diagnostic scans* **before** taking action. 
   * It specifically scans for semantic contradictions (e.g., conflicting functional relationships like `lives_in`) and flags them in a UI report, ensuring human-in-the-loop oversight before automated repair.

3. **Memory DNA (Metadata Rules Engine)**
   * MemoryOS injects an overlay layer tracking metrics like *Access Frequency*, *Decay*, and *Trust*. 

4. **Time Machine (Event Sourcing)**
   * MemoryOS implements a deterministic event timeline (`memory_events.db`). Every interaction with Cognee is wrapped in an event logger, allowing the user to scrub backward and forward through the agent's memory formation history.

## ⚙️ Configuration Overrides

MemoryOS wraps the standard Cognee initialization in `cognee_service.py` to allow dynamic model swapping at runtime without server restarts:
* Automatically maps `.env` variables to `os.environ` before initializing the client.
* Intercepts `LLM_PROVIDER="groq"` requests and seamlessly translates them to OpenAI adapter standards via LiteLLM to bypass native provider limitations.
