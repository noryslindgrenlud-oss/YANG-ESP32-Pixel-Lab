"""Virtual continuity experiment. Exactly one of N links is open.
Query k tests connectivity from node 0 to node k. No hardware or AI model.
"""
from collections import Counter
from math import log2
from statistics import mean

def entropy(candidates, k):
    counts = Counter(fault > k for fault in candidates)
    return -sum((p := count / len(candidates)) * log2(p) for count in counts.values())

def diagnose(n, truth, adaptive):
    candidates = list(range(1, n+1))
    trace = []
    while len(candidates) > 1:
        k = max(range(1,n), key=lambda i: entropy(candidates,i)) if adaptive else len(trace)+1
        connected = truth > k
        candidates = [f for f in candidates if (f > k) == connected]
        trace.append((k, connected, candidates))
    assert candidates == [truth]
    return trace

if __name__ == "__main__":
    for n in (4, 8, 16):
        for adaptive in (False, True):
            costs = [len(diagnose(n,f,adaptive)) for f in range(1,n+1)]
            print(n, "adaptive" if adaptive else "sequential", mean(costs), max(costs), costs)
    print("Link 6 open:",diagnose(8,6,True))
