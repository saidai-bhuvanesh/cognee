# Known Limitations and Technical Debt

As a hackathon submission, MemoryOS prioritizes architectural demonstration and UI reliability over robust edge-case handling. The following limitations are explicitly acknowledged:

## 1. LLM Extraction Latency
Graph extraction via large language models is fundamentally slow. Every text chunk processed through Cognee requires multiple round-trip calls to Groq or Gemini to generate JSON structured output. 
* **Impact**: Ingestion of large documents can take upwards of 1-3 minutes. We mitigate this through background task queues, but the user experience will reflect delayed graph population.

## 2. Ephemeral Vector Database
The current local implementation utilizes **LanceDB** locally. While LanceDB is highly performant for local testing, it lacks robust concurrency controls in this specific ephemeral file-system setup. For production scaling, we have provided a `docker-compose.yml` to shift to Qdrant.

## 3. Rate Limiting Vulnerability
The system is bound entirely by the token throughput limits of the chosen LLM provider. Using models like `llama-3.3-70b-versatile` frequently hits the Tokens-Per-Day (TPD) limits on free tiers during heavy testing.
* **Mitigation**: The codebase catches these API errors and gracefully returns a `503 Service Unavailable` rather than crashing the background worker.

## 4. UI Graph Node Limits
The spatial layout computation for the Memory Galaxy (3D visualization) happens in real-time in the browser. 
* **Limitation**: Render performance degrades exponentially beyond 1,000 nodes due to the physics calculations.
* **Mitigation**: The FastAPI backend explicitly truncates the `/api/graph/data` response to 500 nodes to guarantee UI stability.
