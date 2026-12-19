# Task 3: Logistics Network using Graph, BFS and DFS

from collections import deque


class LogisticsGraph:

    def __init__(self):
        self.graph = {}

    def add_hub(self, hub):
        if hub not in self.graph:
            self.graph[hub] = []

    def add_route(self, hub1, hub2):
        self.add_hub(hub1)
        self.add_hub(hub2)

        # Undirected connection between hubs
        self.graph[hub1].append(hub2)
        self.graph[hub2].append(hub1)

    # BFS: Find route with minimum number of hops
    def shortest_route(self, start, destination):

        if start not in self.graph or destination not in self.graph:
            return None

        queue = deque([[start]])
        visited = {start}

        while queue:

            path = queue.popleft()
            current = path[-1]

            if current == destination:
                return path

            for neighbour in self.graph[current]:

                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(path + [neighbour])

        return None

    # DFS: Find all reachable hubs
    def reachable_hubs(self, start):

        if start not in self.graph:
            return []

        visited = set()
        stack = [start]

        while stack:

            current = stack.pop()

            if current not in visited:
                visited.add(current)

                for neighbour in self.graph[current]:
                    if neighbour not in visited:
                        stack.append(neighbour)

        return sorted(visited)

    def display(self):

        print("LOGISTICS NETWORK ADJACENCY LIST")

        for hub, neighbours in self.graph.items():
            print(hub, "->", neighbours)


# Create 10 logistics hubs
logistics = LogisticsGraph()

hubs = [
    "Chennai", "Bangalore", "Hyderabad", "Mumbai",
    "Delhi", "Pune", "Kolkata", "Coimbatore",
    "Kochi", "Jaipur"
]

for hub in hubs:
    logistics.add_hub(hub)

# Add routes
routes = [
    ("Chennai", "Bangalore"),
    ("Chennai", "Hyderabad"),
    ("Bangalore", "Coimbatore"),
    ("Bangalore", "Mumbai"),
    ("Hyderabad", "Mumbai"),
    ("Hyderabad", "Kolkata"),
    ("Mumbai", "Pune"),
    ("Mumbai", "Delhi"),
    ("Delhi", "Jaipur"),
    ("Delhi", "Kolkata"),
    ("Coimbatore", "Kochi")
]

for hub1, hub2 in routes:
    logistics.add_route(hub1, hub2)

# Display graph
logistics.display()

# BFS shortest route
print("\nSHORTEST DELIVERY ROUTE")

start = "Chennai"
destination = "Delhi"

path = logistics.shortest_route(start, destination)

if path:
    print("Route:", " -> ".join(path))
    print("Total Hops:", len(path) - 1)
else:
    print("No route available.")

# DFS reachable hubs
print("\nHUBS REACHABLE FROM CHENNAI")

reachable = logistics.reachable_hubs("Chennai")

for hub in reachable:
    print(hub)

print("Total Reachable Hubs:", len(reachable))
