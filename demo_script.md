# Demo Guide: MemoryOS (6-Step Rehearsal Script)

This guide contains the exact steps and a condensed, punchy script designed to deliver a flawless live presentation in under 3 minutes.

---

## ⏱️ The Pitch (6-Step Rehearsal Script)

### Step 1: The Hook & Workspace Setup (0:00 - 0:30)
* **Action:** Open browser to `http://localhost:3000` (Galaxy tab). Click **Ingestion Console**. Paste: `"John Doe lives in New York and works as a Software Engineer."` Click **Submit**. Immediately click back to the **Memory Galaxy** tab.
* **Spoken Script:**
  > "Today's AI agents don't need databases—they need memories. The problem? Over time, agents learn conflicting facts, breaking their reasoning. This is MemoryOS: the missing Control Plane for AI memory. We've just sent a raw text block to our backend to initialize the memory layer."

---

### Step 2: The Populated Galaxy (0:30 - 0:50)
* **Action:** Point to the newly rendered graph nodes. Zoom and drag a node to show the 3D physics.
* **Spoken Script:**
  > "And there it is. The unstructured text is parsed into a live semantic graph inside the local Kuzu Graph engine. We can zoom, pan, and inspect the importance, trust, and freshness of its Memory DNA in real-time."

---

### Step 3: Agent Collaboration (0:50 - 1:15)
* **Action:** Click the **Agent Collaboration** tab. Click **Play Next Step** twice.
* **Spoken Script:**
  > "In production, memory is a shared workspace. Watch our multi-agent team coordinate. The Architect reads a memory; the Developer writes a dependency log. They share state seamlessly without human intervention."

---

### Step 4: Memory Doctor & Auto-Repair (1:15 - 1:45)
* **Action:** Click the **AI Memory Doctor** tab. Click **Scan**. Wait for warnings to render. Click **Auto Repair**.
* **Spoken Script:**
  > "But agents make mistakes. The Memory Doctor scans the topology for conflicts. It found two duplicate 'John Doe' nodes and a cardinality conflict: John cannot live in NY and CA simultaneously. We click Optimize, and MemoryOS automatically merges the concepts and heals the graph topology."

---

### Step 5: Recall & Search (1:45 - 2:15)
* **Action:** Click the **Search & Recall** tab. Type: `"Where does John Doe work?"` and hit Enter.
* **Spoken Script:**
  > "Now search is clean. When we query 'Where does John work?', MemoryOS doesn't guess. It traverses the graph, returning the exact semantic answer with full lineage and explainability."

---

### Step 6: The Time Machine & Conclusion (2:15 - 3:00)
* **Action:** Click the **Memory Galaxy** tab. Drag the **Memory Time Machine** slider back to Genesis, then return it to the present. Look at the judges.
* **Spoken Script:**
  > "Finally, the Time Machine. Every graph mutation is logged. We can scrub the timeline to audit exactly what the agent knew at any point in time. Cognee is our MySQL; MemoryOS is our Datadog. We are the control plane for agentic memory. Thank you."

---

## 🛠️ Demo Rehearsal Checklist
1. **API Latency Check:** Ingestions take ~3-5s normally but can hit 30s+ on Groq rate limits. If it lags, immediately switch the **Space Selector** dropdown to the pre-seeded "Agent Space" to keep the demo moving.
2. **Debounced Timeline:** The timeline slider is debounced by 400ms. Move it deliberately, then pause to let the graph update.
3. **No Clearing:** Do not wipe the memory database right before going on stage. Keep it pre-loaded.
