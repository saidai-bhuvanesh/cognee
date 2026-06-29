# API Reference

MemoryOS exposes a REST API powered by FastAPI. This API acts as the primary interface between the React frontend and the backend control plane services.

---

## 1. Core Platform

### `GET /api/health`
Checks the overall system status, confirming connectivity with the underlying database layers.
* **Response**: `{"status": "ok", "version": "0.1.0"}`

### `GET /api/settings`
Returns the active configuration keys (redacted) and active LLM models.
* **Response**: `{"llm_provider": "gemini", "embedding_provider": "gemini", ...}`

### `POST /api/settings`
Dynamically updates the `.env` settings and reloads the backend configurations without requiring a system reboot.
* **Body**: `{"llm_provider": "groq", "llm_model": "groq/llama-3.1-8b-instant"}`

---

## 2. Memory Ingestion & Recall

### `POST /api/ingest/text`
Ingests unstructured text into the memory graph. It automatically executes semantic parsing, validation, and database storage.
* **Body**: `{"text": "John Doe is a Software Engineer living in New York."}`
* **Response**: `{"status": "success", "event_id": "uuid"}`

### `POST /api/ingest/url`
Fetches a URL, extracts its textual content, and passes it through the standard ingestion pipeline.
* **Body**: `{"url": "https://github.com/example/repo"}`

### `POST /api/recall`
Executes a hybrid retrieval sequence (Vector Search + Graph Traversal) based on a semantic query.
* **Body**: `{"query": "Where does John live?"}`
* **Response**: `{"response": "John lives in New York.", "sources": [{...}]}`

---

## 3. Graph Operations (Memory Galaxy)

### `GET /api/graph/data`
Retrieves the real-time topology of the active memory pool for visualization.
* **Response**: 
```json
{
  "nodes": [{"id": "john", "label": "John Doe", "group": "Person"}],
  "links": [{"source": "john", "target": "new_york", "label": "lives_in"}]
}
```

### `GET /api/graph/diagnostics`
Invokes the **Memory Doctor** to analyze the graph structure for corruption, duplicates, and conflicts.
* **Response**:
```json
{
  "health_index": 85,
  "summary": {"isolated_count": 0, "duplicate_pairs_count": 1, "conflict_count": 1},
  "warnings": [...]
}
```

### `POST /api/graph/diagnostics/fix`
Triggers the automated self-healing pipeline (Cognee `improve()` cycle) to merge identified duplicates and prune isolated nodes.
* **Body**: `{"fix_type": "all"}`
* **Response**: `{"status": "success", "resolved_pairs": [...]}`

---

## 4. Multi-Agent System

### `POST /api/agents/sim/step`
Advances the multi-agent simulation by one logical cycle, where agents analyze current events and inject new insights into the shared graph.
* **Response**: `{"status": "success", "actions_taken": [...]}`

### `GET /api/events`
Retrieves the historical timeline logs tracking agent interactions and ingestion history.
* **Response**: `{"events": [{"id": 1, "type": "ingest", "timestamp": "...", "details": "..."}]}`
