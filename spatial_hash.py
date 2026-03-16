#!/usr/bin/env python3
"""Spatial hash grid for fast 2D proximity queries."""
import sys, random

class SpatialHash:
    def __init__(self, cell_size=10):
        self.cs = cell_size; self.grid = {}
    def _key(self, x, y): return (int(x // self.cs), int(y // self.cs))
    def insert(self, x, y, data):
        k = self._key(x, y)
        self.grid.setdefault(k, []).append((x, y, data))
    def query_radius(self, cx, cy, r):
        results = []; r2 = r * r
        min_k = self._key(cx - r, cy - r); max_k = self._key(cx + r, cy + r)
        for gx in range(min_k[0], max_k[0] + 1):
            for gy in range(min_k[1], max_k[1] + 1):
                for x, y, data in self.grid.get((gx, gy), []):
                    if (x-cx)**2 + (y-cy)**2 <= r2: results.append((x, y, data))
        return results
    def query_rect(self, x1, y1, x2, y2):
        results = []
        for gx in range(int(x1//self.cs), int(x2//self.cs)+1):
            for gy in range(int(y1//self.cs), int(y2//self.cs)+1):
                for x, y, data in self.grid.get((gx, gy), []):
                    if x1<=x<=x2 and y1<=y<=y2: results.append((x, y, data))
        return results

if __name__ == "__main__":
    sh = SpatialHash(cell_size=20)
    random.seed(42)
    for i in range(100): sh.insert(random.uniform(0,200), random.uniform(0,200), f"obj{i}")
    near = sh.query_radius(100, 100, 25)
    print(f"Within r=25 of (100,100): {len(near)} objects")
    rect = sh.query_rect(50, 50, 80, 80)
    print(f"In rect (50,50)-(80,80): {len(rect)} objects")
