#!/usr/bin/env python3
"""AABB collision detection with spatial hashing."""
import sys

class AABB:
    def __init__(self, x, y, w, h, label=""):
        self.x = x; self.y = y; self.w = w; self.h = h; self.label = label
    def intersects(self, other):
        return (self.x < other.x + other.w and self.x + self.w > other.x and
                self.y < other.y + other.h and self.y + self.h > other.y)
    def __repr__(self): return f"{self.label}({self.x},{self.y},{self.w}x{self.h})"

class SpatialHash:
    def __init__(self, cell_size=50):
        self.cell_size = cell_size; self.cells = {}
    def _key(self, x, y): return (int(x // self.cell_size), int(y // self.cell_size))
    def insert(self, aabb):
        x0, y0 = self._key(aabb.x, aabb.y)
        x1, y1 = self._key(aabb.x + aabb.w, aabb.y + aabb.h)
        for cx in range(x0, x1 + 1):
            for cy in range(y0, y1 + 1):
                self.cells.setdefault((cx, cy), []).append(aabb)
    def query(self, aabb):
        result = set(); x0, y0 = self._key(aabb.x, aabb.y)
        x1, y1 = self._key(aabb.x + aabb.w, aabb.y + aabb.h)
        for cx in range(x0, x1 + 1):
            for cy in range(y0, y1 + 1):
                for other in self.cells.get((cx, cy), []):
                    if other is not aabb and aabb.intersects(other):
                        result.add(other.label)
        return result

if __name__ == "__main__":
    boxes = [AABB(0, 0, 30, 30, "A"), AABB(20, 20, 30, 30, "B"),
             AABB(100, 100, 20, 20, "C"), AABB(25, 25, 10, 10, "D"), AABB(200, 200, 15, 15, "E")]
    # Brute force
    print("Brute force collisions:")
    for i, a in enumerate(boxes):
        for b in boxes[i+1:]:
            if a.intersects(b): print(f"  {a.label} <-> {b.label}")
    # Spatial hash
    sh = SpatialHash(cell_size=50)
    for b in boxes: sh.insert(b)
    print("\nSpatial hash queries:")
    for b in boxes:
        hits = sh.query(b)
        if hits: print(f"  {b.label} collides with: {hits}")
