# Architecture Overview

MemoryOS is structured as a decoupled monorepo. It explicitly separates the **Data Engine** from the **Control Plane**.

## 1. The Data Engine (Powered by Cognee)
We utilize the open-source library **Cognee** to handle the brutal complexity of unstructured data ingestion. 
* **Parser Layer**: Chunks documents and URLs.
* **Extraction Layer**: Uses Groq/Gemini via LiteLLM to extract JSON nodes and edges (Knowledge Graph).
* **Storage Layer**: Writes to LanceDB (Vectors), SQLite (Properties), and NetworkX (Graph Topology).

## 2. The Control Plane (MemoryOS)
MemoryOS is our proprietary orchestration layer built on top of the data engine.
* **FastAPI Backend (`apps/api`)**: Exposes REST endpoints that wrap Cognee's Python SDK. It handles asynchronous task delegation, dummy JWT multi-tenant isolation, rate-limit error catching, and metric telemetry.
* **Memory Doctor (`services/analytics`)**: Provides deterministic scanning workflows. While Cognee provides a base `improve()` function, MemoryOS adds an auditing UI so humans can review duplicates/conflicts *before* the automated destruction of graph nodes.
* **Time Machine (`services/timeline`)**: Appends a deterministic event-log to SQLite whenever the graph mutates, giving agents chronological context.

## 3. The Visualization Layer (Next.js)
* Built with Next.js 14 App Router and Tailwind CSS.
* Utilizes `react-force-graph-3d` for WebGL rendering of the memory topology.
* Implements safety limits (truncating renders at 500 nodes) to prevent browser memory leaks during demonstration.
