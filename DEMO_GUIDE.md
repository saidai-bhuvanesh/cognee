# Demo Guide: MemoryOS

This guide contains the exact steps to deliver a technically honest and flawless live presentation.

## ⏱️ The Pitch (3 Minutes)

**[0:00 - Intro & The Problem]**
"Hello everyone. When we build AI agents today, we give them vector databases. But agents don't need databases—they need memories. Over long time horizons, agents learn conflicting facts. Monday they learn 'John lives in NY'. Wednesday they learn 'John lives in CA'. Without a way to manage this, the agent's logic breaks."

**[0:45 - The Solution]**
*(Switch to MemoryOS UI - Galaxy View)*
"This is MemoryOS. It is the missing Control Plane for AI memory. While the underlying graph database is powered by the open-source engine Cognee, MemoryOS provides the observability, diagnostic tools, and multi-tenant security required to manage it in production."

**[1:15 - The Doctor & Self-Healing]**
*(Click over to the Memory Doctor tab)*
"Let's simulate a memory corruption. Our backend has pre-seeded the database with two conflicting semantic facts to demonstrate the diagnostic workflow. Notice the **Simulation Mode** badge in the corner. We run the Memory Doctor scan." 
*(Click 'Scan' - Wait for UI to show 1 duplicate, 1 conflict)*
"MemoryOS has detected a semantic duplicate—two variations of the name John Doe—and a functional conflict regarding where he lives."
*(Click 'Optimize Graph')*
"We click optimize, and MemoryOS automatically coordinates a repair cycle via Cognee's improve APIs."

**[2:15 - The Timeline]**
*(Click over to the Timeline tab)*
"Because memory is destructive, we built a Time Machine. Every extraction, read, and merge is logged. If the agent hallucinates, we can scrub the timeline back to exactly what it knew at 2:00 PM yesterday to audit the data."

**[2:45 - Conclusion]**
"Cognee is our MySQL. MemoryOS is our Datadog. We are the control plane for agentic memory. Thank you."

## 🛠️ Demo Hardening Protocols
* **Simulation Mode**: If LLM extraction takes too long during the live demo due to Groq rate limits, rely entirely on the pre-seeded `Simulation Mode` data. We do NOT fake the UI React state; the backend actually injects these nodes into the DB.
* **Graph Size**: The API automatically limits the visualization to 500 nodes. You will not crash the browser on stage.
* **Backup Strategy**: Pre-record the 3-minute pitch locally in case conference Wi-Fi blocks the LLM API calls entirely.
