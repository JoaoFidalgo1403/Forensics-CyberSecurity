import hashlib

def sha_hex_of_str(s: str) -> str:
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def compute_last_n_passwords(candidate: str, counter_k: int, timestamps: list):
    """
    candidate: seed_0 (text)
    counter_k: integer k (e.g. 76) which is the stored counter in seed.txt
    timestamps: list of the last N timestamps (oldest -> newest).
    
    Returns a list of tuples:
      (run_index, timestamp, seed_before_run, printed_password)
    for runs run_index = counter_k - N + 1 ... counter_k
    """
    n = len(timestamps)
    if n == 0:
        return []
    if counter_k < n:
        raise ValueError("counter_k must be >= number of timestamps")

    # Build full chain of seeds: seeds[i] == seed_i (hex/text), seeds[0] == seed_0 (candidate text)
    seeds = [candidate]
    for i in range(1, counter_k + 1):
        seeds.append(sha_hex_of_str(seeds[-1]))

    # runs for the provided timestamps:
    start_run = counter_k - n + 1  # first run index corresponding to timestamps[0]
    results = []
    for j, ts in enumerate(timestamps):
        run_i = start_run + j               # run index for this timestamp
        seed_before = seeds[run_i - 1]      # seed_{i-1}
        printed = hashlib.sha256((seed_before + ts).encode('utf-8')).hexdigest()
        results.append((run_i, ts, seed_before, printed))

    return results

# ----------------------
# Input values
candidate = "TheByteOf78"
k = 76
timestamps = [
    "1758495226", "1758585623", "1758586202", "1758586801",
    "1758587401", "1758588001", "1758588601", "1758589201"
]

out = compute_last_n_passwords(candidate, k, timestamps)

print("Last 8 printed passwords (oldest -> newest):")
for run_i, ts, seed_before, printed in out:
    print(f"run {run_i}: timestamp={ts}")
    print(f"  seed_before (seed_{run_i-1}): {seed_before}")
    print(f"  printed password: {printed}")
    print()

