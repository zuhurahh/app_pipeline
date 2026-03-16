from collections import deque

# ── 1. INITIALIZE ─────────────────────────────────────────────────────────────
application_inbox = deque()
processed_history = []

# ── 2. INGEST DATA ────────────────────────────────────────────────────────────
raw_startups = ["  TechCorp ", "bio-gen", "  NOVA Labs  ", " FinEdge"]

print("=" * 45)
print("   Application Processing Pipeline")
print("=" * 45)

print("\n📥 Ingesting applications...")
for name in raw_startups:
    cleaned = name.strip().lower()
    application_inbox.append(cleaned)
    print(f"   Added to inbox: '{cleaned}'")

print(f"\n📋 Inbox queue: {list(application_inbox)}")

# ── 3. PROCESS (FIFO) ─────────────────────────────────────────────────────────
print("\n⚙️  Processing applications (FIFO)...")
while application_inbox:
    current = application_inbox.popleft()
    print(f"   Approving: {current}")
    processed_history.append(current)

print(f"\n✅ All approved! History stack: {processed_history}")

# ── 4. UNDO (LIFO) ────────────────────────────────────────────────────────────
print("\n⚠️  Simulating a mistake — reverting last approval...")
last = processed_history.pop()
print(f"   Reverting approval for: {last}")

print(f"\n📂 Final history stack: {processed_history}")
print("=" * 45)
