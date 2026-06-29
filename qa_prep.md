# Q&A Prep - MemoryOS

**Q1: How do you ensure schema consistency in LLM graph extraction?**
**Answer:** We enforce strict JSON schemas via **Instructor/Pydantic** at the LiteLLM layer, force a **retry on validation failure**, and maintain a **static foundational ontology** so agents cannot invent random edge labels.

**Q2: What is the exact duplicate-detection threshold in Memory Doctor?**
**Answer:** We calculate **cosine similarity > 0.92** on node embeddings **AND** require a **shared edge relationship** to flag a pair as a duplicate.

**Q3: What happens with concurrent writes from multiple agents?**
**Answer:** Graph writes are **queued sequentially**, or we use **optimistic concurrency control** to reject stale writes and force the agent to re-read the updated state.

**Q4: What is the time complexity of improve() at scale?**
**Answer:** A full graph `improve()` is **O(V+E)** and unscalable. We only run **targeted consolidation on 'dirtied' subgraphs** that were modified since the last cycle.

**Q5: What is the query traversal order between the vector DB and graph DB?**
**Answer:** We embed the query, hit **LanceDB** for top-K nearest nodes **(O(log N))**, then traverse the graph **2-3 degrees outward (O(E))** for relational context, which is serialized for the LLM.

**The Pitch-Ending Question:**
**Q:** Every write requires an LLM call costing ~$0.01 and 4 seconds — how does this scale to 10,000 daily active users?
**Answer:** We **don't block users on writes** — chat history saves instantly to **Postgres**, while a background worker **asynchronously queues Cognee graph extraction offline**. Memory builds in the background, not in the critical path.

**Q8: Where exactly in your code do you use all 4 Cognee lifecycle functions?**
**Answer:** All 4 are implemented in [cognee_service.py](file:///d:/hangover/services/memory/cognee_service.py):
* **remember():** `remember_data()` function, lines 68-107, calls `cognee.add()` + `cognee.cognify()`
* **recall():** `recall_data()` function, lines 109-162, calls `cognee.search()`
* **improve():** `improve_memory()` function, lines 163-180, calls `cognee.improve()`
* **forget():** `forget_memory()` function, lines 181-206, calls `cognee.forget()` — supports both full wipe (`everything=True`) and surgical dataset-level deletion (`dataset_name` parameter)
