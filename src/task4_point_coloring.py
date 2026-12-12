"""Task 4 — Point Coloring.

Technique:
    Iterative improvement.

Problem:
    Color distinct points black or white so that on every horizontal and
    vertical line the two color counts differ by at most one.

Algorithm:
    Use a bipartite graph with one vertex for each distinct x or y coordinate
    and one edge for each point. Orient black edges from x to y and white
    edges from y to x. The excess of a vertex is its out-degree minus its
    in-degree. A valid coloring has absolute excess at most one everywhere.

    Start with all edges black. A vertex with excess >= 2 uses a forward BFS
    to reach a vertex with excess <= -1. A vertex with excess <= -2 uses a
    reverse BFS to reach a vertex with excess >= 1. Such a path exists:
    the set reachable in the chosen direction has no boundary edges in
    that direction, so the total excess there cannot share the sign of the
    starting excess unless a vertex with the opposite sign is reachable.

    Reverse the path to flip its colors. Internal excesses stay the same,
    the start loses two and the end gains two. The sum of
    floor(abs(excess) / 2) decreases by at least one and starts at most n.
    When no vertex needs repair, the coloring is valid.

Complexity:
    O(n^2) time for at most n augmentations, each taking O(n) time.
    O(n) space for the graph, queues, and output.
"""

from collections import deque
from typing import Dict, List, Sequence, Tuple

Point = Tuple[int, int]


def colorPoints(n: int, points: Sequence[Point]) -> List[str]:
    """Color points so each horizontal and vertical line is balanced.

    Args:
        n: Number of points.
        points: Sequence of n distinct (x, y) integer coordinates.

    Returns:
        A list of n 'B' or 'W' labels in the same order as the input points.

    Raises:
        ValueError: n differs from the number of points.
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
