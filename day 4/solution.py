#!/usr/bin/env python3
"""
AoC template (drop ./input.txt in same folder).
Usage:
  python solution.py        -> runs both parts on input.txt
  python solution.py 1      -> run part 1
  python solution.py 2      -> run part 2
  python solution.py both   -> run both
  python solution.py --sample "your\nsample\ninput"  -> run both on sample string
"""

from __future__ import annotations
import sys
import time
import os
import math
from collections import deque, defaultdict, Counter
import heapq
from functools import lru_cache
from typing import List, Tuple, Iterable, Dict, Set

########## IO ##########
def read_input_file(path: str = "./input.txt") -> str:
    script_dir = os.path.dirname(os.path.realpath(__file__))
    full_path = os.path.join(script_dir, path)    
    with open(full_path, "r", encoding="utf-8") as f:
        return f.read().rstrip("\n")
    
def lines(text: str) -> List[str]:
    return text.splitlines()

def ints(s: str) -> List[int]:
    # extract all integers in a string (handles negative numbers)
    import re
    return [int(x) for x in re.findall(r"-?\d+", s)]

########## Useful helpers ##########
def neighbors4(r:int, c:int, R:int, C:int):
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < R and 0 <= nc < C:
            yield nr, nc

def neighbors8(r:int, c:int, R:int, C:int):
    for dr in (-1,0,1):
        for dc in (-1,0,1):
            if dr==0 and dc==0: continue
            nr, nc = r+dr, c+dc
            if 0 <= nr < R and 0 <= nc < C:
                yield nr, nc

def manhattan(a:Tuple[int,int], b:Tuple[int,int]) -> int:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def gcd(a:int,b:int) -> int:
    return math.gcd(a,b)

def lcm(a:int,b:int) -> int:
    return a//gcd(a,b)*b

def bfs(start, goal_test, expand):
    q = deque([start])
    seen = {start}
    parent = {start: None}
    while q:
        cur = q.popleft()
        if goal_test(cur):
            # reconstruct path
            path = []
            node = cur
            while node is not None:
                path.append(node)
                node = parent[node]
            return list(reversed(path))
        for nb in expand(cur):
            if nb not in seen:
                seen.add(nb)
                parent[nb] = cur
                q.append(nb)
    return None

def dijkstra(start, neighbors_fn):
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, node = heapq.heappop(pq)
        if d != dist[node]:
            continue
        for nb, w in neighbors_fn(node):
            nd = d + w
            if nb not in dist or nd < dist[nb]:
                dist[nb] = nd
                heapq.heappush(pq, (nd, nb))
    return dist

########## Solve functions (edit these) ##########
def part1(inp: str):
    g = inp.splitlines()
    R = len(g)
    C = len(g[0])
    cnt = 0

    for r in range(R):
        for c in range(C):
            if g[r][c] != '@':
                continue
            adj = 0
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    if dr == 0 and dc == 0: 
                        continue
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < R and 0 <= nc < C and g[nr][nc] == '@':
                        adj += 1
            if adj < 4:
                cnt += 1

    return cnt

def part2(inp: str, part1_result=None):
    g = [list(row) for row in inp.splitlines()]
    R = len(g)
    C = len(g[0])

    from collections import deque

    # Count adjacent @ around (r,c)
    def adj_count(r, c):
        cnt = 0
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr==0 and dc==0: 
                    continue
                nr, nc = r+dr, c+dc
                if 0 <= nr < R and 0 <= nc < C and g[nr][nc] == '@':
                    cnt += 1
        return cnt

    # Initially enqueue all accessible rolls
    q = deque()
    for r in range(R):
        for c in range(C):
            if g[r][c] == '@' and adj_count(r,c) < 4:
                q.append((r,c))

    removed = 0

    while q:
        r, c = q.popleft()
        if g[r][c] != '@':
            continue

        # remove it
        g[r][c] = '.'
        removed += 1

        # neighbors may become accessible
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr==0 and dc==0:
                    continue
                nr, nc = r+dr, c+dc
                if 0 <= nr < R and 0 <= nc < C and g[nr][nc] == '@':
                    if adj_count(nr, nc) < 4:
                        q.append((nr, nc))

    return removed
######## Runner ##########
def run_one(fn, inp, label=""):
    t0 = time.time()
    res = fn(inp)
    t1 = time.time()
    print(f"{label}{res!s} (time: {(t1-t0):.4f}s)")
    return res

def main(argv):
    arg = argv[1] if len(argv) > 1 else "both"
    sample = None
    # simple sample support: --sample "line1\nline2"
    if "--sample" in argv:
        try:
            idx = argv.index("--sample")
            sample = argv[idx+1]
        except Exception:
            print("Sample usage: --sample \"line1\\nline2\"")
            sys.exit(1)

    inp = sample if sample is not None else read_input_file("./input.txt")

    if arg in ("1","both"):
        try:
            p1 = run_one(part1, inp, "Part 1 -> ")
        except NotImplementedError as e:
            print("Part 1 not implemented.")
            p1 = None
    else:
        p1 = None

    if arg in ("2","both"):
        try:
            p2 = run_one(lambda x: part2(x, part1_result=p1), inp, "Part 2 -> ")
        except NotImplementedError as e:
            print("Part 2 not implemented.")
            p2 = None

if __name__ == "__main__":
    main(sys.argv)
