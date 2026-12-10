"""Task 4 — Point Coloring (Required Technique: Iterative Improvement).

Given n distinct 2D points, color each point 'B' (black) or 'W' (white) so that
on every horizontal line (constant y) and every vertical line (constant x),
the counts of 'B' and 'W' differ by at most 1.

Iterative Improvement Formulation:
    Model points as edges of a bipartite graph G = (X U Y, E), where each
    distinct x-coordinate is a vertex in X, each distinct y-coordinate is a
    vertex in Y, and point i = (x_i, y_i) is edge e_i connecting x_i and y_i.

    Orient every 'B' edge from X -> Y and every 'W' edge from Y -> X.
    For every vertex v in X U Y, define its signed imbalance (excess):
        ex(v) = out_degree(v) - in_degree(v)
    Note:
        - For x in X: ex(x) = count_B(x) - count_W(x)
        - For y in Y: ex(y) = count_W(y) - count_B(y)
    Thus a coloring is valid iff |ex(v)| <= 1 for all v in X U Y.

    Objective (Potential) Function to Minimize:
        Phi = sum_{v in X U Y} max(0, |ex(v)| - 1)

    Iterative Improvement Loop:
        1. Start with an initial feasible assignment (all points colored 'B').
        2. While there exists a vertex u with |ex(u)| >= 2:
           - If ex(u) >= 2: run BFS along directed edges from u to find a
             shortest simple directed path to any vertex t with ex(t) <= -1.
           - If ex(u) <= -2: run reverse BFS along incoming edges from u to
             find a shortest simple directed path from any vertex s with
             ex(s) >= 1 to u.
           - Reversing all edges along this augmenting path flips the color of
             every point on the path, leaves all intermediate vertices' excesses
             unchanged, changes the path start's excess by -2 and end's excess
             by +2, and strictly decreases Phi by at least 1 (between 1 and 4:
             an endpoint with |ex| == 2 drops max(0, |ex| - 1) from 1 to 0,
             |ex| >= 3 drops it by 2, and |ex| == 1 flips sign with 0 change).
        3. Terminate when Phi == 0. Each augmentation also decreases
           sum_{v in X U Y} floor(|ex(v)| / 2) by 1 or 2 from an initial value
           of sum_v floor(deg(v) / 2) <= n, guaranteeing at most n iterations.

Time Complexity:  O(n^2) worst-case (at most n iterations, each BFS takes O(n)).
Space Complexity: O(n) for graph adjacency lists and BFS queues.
"""

from collections import deque
from typing import Dict, List, Sequence, Tuple

Point = Tuple[int, int]


def colorPoints(n: int, points: Sequence[Point]) -> List[str]:
    """Color n distinct 2D points 'B' or 'W' with balanced rows and columns.

    Args:
        n: Number of distinct points.
        points: Sequence of (x, y) integer coordinates of length n.

    Returns:
        List of n characters ('B' or 'W'), where index i is the color of points[i].
    """
    if n != len(points):
        raise ValueError(f"Expected {n} points, got {len(points)}.")
    if n == 0:
        return []

    # Map distinct x-coordinates to [0 .. num_x - 1] and y-coordinates to [num_x .. num_v - 1]
    x_map: Dict[int, int] = {}
    y_map: Dict[int, int] = {}
    for x, y in points:
        if x not in x_map:
            x_map[x] = len(x_map)
        if y not in y_map:
            y_map[y] = len(y_map)

    num_x = len(x_map)
    num_v = num_x + len(y_map)

    # Edge endpoints: edge_u[i] -> edge_v[i] is the current directed orientation.
    # Initially all points are colored 'B', so all edges are oriented X -> Y.
    colors: List[str] = ["B"] * n
    edge_u: List[int] = [0] * n
    edge_v: List[int] = [0] * n
    excess: List[int] = [0] * num_v

    # Adjacency lists storing edge indices (maintained dynamically on flips)
    out_edges: List[set] = [set() for _ in range(num_v)]
    in_edges: List[set] = [set() for _ in range(num_v)]

    for i, (x, y) in enumerate(points):
        u = x_map[x]
        v = num_x + y_map[y]
        edge_u[i] = u
        edge_v[i] = v
        out_edges[u].add(i)
        in_edges[v].add(i)
        excess[u] += 1
        excess[v] -= 1

    def flip_edge(ei: int) -> None:
        """Reverse directed edge ei and toggle the corresponding point's color."""
        u, v = edge_u[ei], edge_v[ei]
        out_edges[u].remove(ei)
        in_edges[v].remove(ei)
        edge_u[ei], edge_v[ei] = v, u
        out_edges[v].add(ei)
        in_edges[u].add(ei)
        excess[u] -= 2
        excess[v] += 2
        colors[ei] = "W" if colors[ei] == "B" else "B"

    def find_and_flip_forward(start: int) -> None:
        """BFS forward from start (excess >= 2) to any vertex with excess <= -1."""
        parent_edge: Dict[int, int] = {start: -1}
        queue = deque([start])
        target = -1

        while queue and target == -1:
            curr = queue.popleft()
            for ei in out_edges[curr]:
                nxt = edge_v[ei]
                if nxt not in parent_edge:
                    parent_edge[nxt] = ei
                    if excess[nxt] <= -1:
                        target = nxt
                        break
                    queue.append(nxt)

        # Reconstruct and flip all edges on the improving path
        path_edges: List[int] = []
        curr = target
        while curr != start:
            ei = parent_edge[curr]
            path_edges.append(ei)
            curr = edge_u[ei]
        for ei in path_edges:
            flip_edge(ei)

    def find_and_flip_backward(target: int) -> None:
        """BFS backward from target (excess <= -2) to any vertex with excess >= 1."""
        next_edge: Dict[int, int] = {target: -1}
        queue = deque([target])
        start = -1

        while queue and start == -1:
            curr = queue.popleft()
            for ei in in_edges[curr]:
                prev = edge_u[ei]
                if prev not in next_edge:
                    next_edge[prev] = ei
                    if excess[prev] >= 1:
                        start = prev
                        break
                    queue.append(prev)

        # Reconstruct and flip all edges on the improving path
        path_edges: List[int] = []
        curr = start
        while curr != target:
            ei = next_edge[curr]
            path_edges.append(ei)
            curr = edge_v[ei]
        for ei in path_edges:
            flip_edge(ei)

    # Iterative improvement loop: eliminate all vertices with |excess| >= 2
    improved = True
    while improved:
        improved = False
        for v in range(num_v):
            if excess[v] >= 2:
                find_and_flip_forward(v)
                improved = True
            elif excess[v] <= -2:
                find_and_flip_backward(v)
                improved = True

    return colors
