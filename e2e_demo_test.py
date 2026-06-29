import requests
import sys
import time

BASE = "http://127.0.0.1:8000"

def run_loop(iteration):
    print(f"\n--- RUN {iteration} ---")
    
    print("1. Ingesting sample document & GitHub repo...")
    r1 = requests.post(f"{BASE}/api/ingest/text", json={"text": "MemoryOS architecture relies on Cognee for hybrid graph-vector memory."})
    time.sleep(4)
    r2 = requests.post(f"{BASE}/api/ingest/url", json={"url": "https://github.com/octocat/Hello-World"})
    time.sleep(4)
    if r1.status_code != 200 or r2.status_code != 200:
        print(f"FAIL: Ingestion returned {r1.status_code}, {r2.status_code}")
        print("R1:", r1.text)
        print("R2:", r2.text)
        return False
    
    print("2. Running 2 MAS steps...")
    for i in range(2):
        r = requests.post(f"{BASE}/api/agents/sim/step")
        time.sleep(4)
        if r.status_code != 200:
            print(f"FAIL: MAS Step {i} failed with {r.status_code}: {r.text}")
            return False
            
    print("3. Injecting conflicting facts...")
    # Inject conflicting facts (lives_in is a FUNCTIONAL_RELATION in doctor.py)
    requests.post(f"{BASE}/api/ingest/text", json={"text": "John Doe lives in New York."})
    time.sleep(4)
    requests.post(f"{BASE}/api/ingest/text", json={"text": "John Doe lives in California."})
    time.sleep(4)
    # Inject duplicate node (fuzzy match > 0.85)
    requests.post(f"{BASE}/api/ingest/text", json={"text": "Johnathon Doe works at Apple."})
    print("3.5 Seeding guaranteed demo data...")
    requests.post(f"{BASE}/api/demo/seed-conflict")
    
    # Step 4: Scan Memory
    print("4. Running Memory Doctor Scan...")
    r4 = requests.get(f"{BASE}/api/graph/diagnostics")
    time.sleep(4)
    if r4.status_code != 200:
        print(f"FAIL: Scan failed with {r4.status_code}: {r4.text}")
        return False
    
    data = r4.json()
    summary = data.get("summary", {})
    print(f"   Scan results: conflicts={summary.get('conflict_count')}, duplicates={summary.get('duplicate_pairs_count')}, isolated={summary.get('isolated_count')}")
    
    print("5. Running Auto-Repair...")
    r5 = requests.post(f"{BASE}/api/graph/diagnostics/fix", json={"fix_type": "all"})
    time.sleep(4)
    if r5.status_code != 200:
        print(f"FAIL: Fix failed with {r5.status_code}: {r5.text}")
        return False
        
    fix_data = r5.json()
    scan_results = fix_data.get("scan_results", {})
    
    dup_details = fix_data.get("resolved_pairs", [])
            
    print(f"   Repair targets provided: {len(dup_details)} pairs")
    if len(dup_details) > 0:
        node1 = dup_details[0].get("node1", {})
        node2 = dup_details[0].get("node2", {})
        print(f"   First duplicate pair logic has node IDs: {node1.get('id')} -> {node2.get('id')}")
        if not node1.get('id') or not node2.get('id'):
            print("   FAIL: Missing real node IDs in repair Targets")
            return False
    else:
        print("   WARNING: repairTargets array is empty (no duplicates found to fix).")
        
    print(f"PASS: Run {iteration} completed successfully.")
    return True

all_passed = True
for i in range(1, 2):
    if not run_loop(i):
        all_passed = False
        break

if all_passed:
    print("\nREADY FOR DEMO REHEARSAL")
else:
    print("\nDEMO FAILED")
