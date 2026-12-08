"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """
    if start not in graph:
        return []

    visited = {start}
    order = []

    queue = deque([start])
    while queue:
        node =queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Each node is a place in the city, each edge is a street between places(both ways so undirected)
    city_map = {
        "Home": ["Park", "School"],
        "Park": ["Home", "Library", "Mall"],
        "School": ["Home", "Library"],
        "Library": ["Park", "School", "Hospital"],
        "Mall": ["Park", "Train Station"],
        "Hospital": ["Library", "Train Station"],
        "Train Station": ["Mall", "Hospital"],
    }

    print("\n=== GRAPH STRUCTURE ===")
    # print each place and the streets they lead to
    for place, neighbors in city_map.items():
        print(f"{place} -> {','.join(neighbors)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    start = "Home"
    #level0- Home
    #level1- Park, School
    #level2- library, Mall
    #level3-Hospital, Train station
    order = bfs(city_map,start)
    print(f"starting at: {start}")
    print("order:", "->".join(order))

    #add new node and edge
    city_map["Museum"]= ["School"]
    city_map["School"].append("Museum")

    print(''' Museum is two streets from Home, so BFS'''+
    ''' visits it on level 2, after Library and Mall but before level 3.''')
    updated_order = bfs(city_map, start)
    print("\nAdded: Museum, connected to School")
    print("Updated order: ", " -> ".join(updated_order))


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    #Handle a missing start node safely
    print("\n1. Missing start node (Airport)")
    print("Result:", bfs(city_map, "Airport"))
    print("Airport is not on the map, so BFS returns an empty list.")

    # Home has no neighbors, so nothing else is added to the queue and
    # the loop ends after visiting Home.
    single_node_map = {"Home": []}
    print("\n3. Single-node graph (start at Home)")
    print("Result:", bfs(single_node_map, "Home"))
    print(" Home has no neighbors, so BFS visits it and stops.")


if __name__ == "__main__":
    main()