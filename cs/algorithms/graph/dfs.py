from __future__ import annotations

from typing import TYPE_CHECKING

from cs.util import Comparable

if TYPE_CHECKING:
    from cs.structures import Graph


def depth_first_search[V: Comparable](graph: Graph[V], start: V, end: V) -> list[V]:
    """
    Iterative version of DFS.

    Runtime: O(V + E)
    """
    stack: list[tuple[V, list[V]]] = [(start, [start])]
    visited: set[V] = set()
    while stack:
        vertex, path = stack.pop()
        if vertex == end:
            return path
        if vertex not in visited:
            visited.add(vertex)
            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    stack.append((neighbor, [*path, neighbor]))  # noqa: PERF401
    return []


def depth_first_search_recursive[V: Comparable](
    graph: Graph[V], start: V, end: V
) -> list[V]:
    """
    Recursive version of DFS.

    Runtime: O(V + E)
    """

    def _dfs(curr: V, visited: set[V], path: list[V]) -> list[V]:
        if curr == end:
            return path
        if curr not in visited:
            visited.add(curr)
            for neighbor in graph[curr]:
                if result := _dfs(neighbor, visited, [*path, neighbor]):
                    return result
        return []

    return _dfs(start, set(), [start])


def dfs_traversal[V: Comparable](
    graph: Graph[V], start: V, visited: set[V] | None
) -> set[V]:
    """
    Explores graph starting with start using a depth-first-search traversal.
    Modifies a visited set in place, and returns a set of connected vertices.

    Runtime: O(V + E)
    """
    visited_nodes: set[V] = set() if visited is None else visited
    visited_nodes.add(start)
    connected_nodes: set[V] = {start}
    for neighbor in graph[start]:
        if neighbor not in visited_nodes:
            connected_nodes |= dfs_traversal(graph, neighbor, visited_nodes)
    return connected_nodes
