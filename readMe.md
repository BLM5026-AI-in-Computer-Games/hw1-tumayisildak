# 🧭 Assignment 1 – Basic TSP on Random Points

## 🎯 Objective
This assignment implements a simple **Traveling Salesman Problem (TSP)** solution using randomly generated 2D points.  
The goal is to:
- Generate random points and represent them as a weighted graph.
- Apply a simple heuristic (Nearest Neighbor).
- Visualize the resulting TSP tour.
- Provide clear documentation for reproducibility.

---

## 🧩 Approach

### 1. Random Graph Generation
- A specified number of points (`n_points`) are generated randomly within a defined area (`area_size` × `area_size`).
- Each node represents a point; edges represent distances between points.
- A random seed (`seed`) ensures reproducibility — the same seed will always produce the same points.
- Graphs are created using **NetworkX** and stored as complete weighted graphs.

```python
points = generate_points(n=15, area_size=100, seed=42)
G = create_graph(points)
