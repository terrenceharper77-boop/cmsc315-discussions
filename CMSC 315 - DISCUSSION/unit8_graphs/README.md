# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

I learned how to build a graph in Python using a dictionary. Each place on my "city map" has a list of the places it 
connects to. I also learned that BFS uses a queue to visit the closest places first and keeps track of visited places 
so it does not repeat.
My biggest challenge was getting KeyError messages. My program crashed when it looked for places that weren't in my 
graph. I read the error messages to find the problem. Then I added a check to make sure the starting place
exists.
DFS follows one path to the end, then goes back and tries another. BFS is good for finding the route with the fewest stops.
DFS can be used for  solving mazes and bfs can be good for mapping/seaching the rout with the fewest routes.