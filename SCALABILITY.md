# Scalability Roadmap

The current demonstration version of MemoryOS is optimized for rapid local iteration. To transition to a production-ready enterprise deployment handling millions of agent memory nodes, the following roadmap is executed via our `docker-compose.yml` and architectural design.

## Phase 1: Database Migration (The Storage Layer)
The current local ephemeral databases (`sqlite`, `lancedb`) cannot support high-concurrency horizontal scaling. MemoryOS resolves this via configuration overrides:

1. **Relational Data**: Swapping SQLite for **PostgreSQL**. This allows for connection pooling and robust row-level locking for concurrent agent writes.
2. **Vector Data**: Swapping LanceDB for **Qdrant**. This is critical for scaling cosine similarity nearest-neighbor searches beyond 100,000 vectors.
3. **Graph Data**: NetworkX is currently used in-memory. For production, `GRAPH_DATABASE=neo4j` enables deep-traversal queries across massive graphs without crashing the application memory.

## Phase 2: Asynchronous Processing (The Extraction Layer)
LLM-based graph extraction is the primary bottleneck. A single document can take minutes to parse.
* MemoryOS decouples the API web servers from extraction workers using **Redis**. If the system experiences a spike in agent memory writes, the cluster autoscales the worker nodes to process the LLM calls in parallel without blocking the API endpoints.

## Phase 3: Frontend Visualization limits
The Memory Galaxy relies on client-side CPU physics calculations.
* **Protection**: The MemoryOS `/api/graph/data` endpoint explicitly truncates the graph payload to **500 nodes**. This guarantees the browser will not crash on stage or in production, while still providing a representative sample of the semantic topology.

## Phase 4: Multi-Tenant Enterprise Security
* **Logical Isolation**: MemoryOS enforces tenant-level access via the `X-Tenant-Auth` header. Graph traversals are strictly bound to edges owned by that tenant's identifier, preventing data spillage.
