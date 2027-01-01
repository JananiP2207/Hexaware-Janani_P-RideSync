#Microservice Dependency Graph
from collections import deque


class DependencyGraph:

    def __init__(self):
        self.graph = {}

    # Add a service
    def add_service(self, service):
        if service not in self.graph:
            self.graph[service] = []

    # Add dependency: service must be deployed before dependent
    def add_dependency(self, service, dependent):
        self.add_service(service)
        self.add_service(dependent)
        self.graph[service].append(dependent)

    # BFS-based topological sorting (Kahn's Algorithm)
    def deployment_order(self):

        indegree = {service: 0 for service in self.graph}

        # Calculate incoming edges
        for service in self.graph:
            for dependent in self.graph[service]:
                indegree[dependent] += 1

        # Add services with zero incoming edges
        queue = deque()

        for service in indegree:
            if indegree[service] == 0:
                queue.append(service)

        order = []

        while queue:
            current = queue.popleft()
            order.append(current)

            for dependent in self.graph[current]:
                indegree[dependent] -= 1

                if indegree[dependent] == 0:
                    queue.append(dependent)

        # If not all services are processed, a cycle exists
        if len(order) != len(self.graph):
            return None

        return order

    # DFS-based cycle detection
    def has_cycle(self):

        visited = set()
        recursion_stack = set()

        def dfs(service):

            visited.add(service)
            recursion_stack.add(service)

            for neighbour in self.graph[service]:

                if neighbour not in visited:
                    if dfs(neighbour):
                        return True

                elif neighbour in recursion_stack:
                    return True

            recursion_stack.remove(service)
            return False

        for service in self.graph:
            if service not in visited:
                if dfs(service):
                    return True

        return False

    # Display graph
    def display(self):
        print("\nMICROSERVICE DEPENDENCY GRAPH")

        for service, dependencies in self.graph.items():
            print(service, "->", dependencies)


# ----------------------------------
# PART 1: Normal dependency graph
# ----------------------------------

graph = DependencyGraph()

services = [
    "Cart",
    "Pricing",
    "Inventory",
    "Payment",
    "Order",
    "Notification"
]

for service in services:
    graph.add_service(service)

# Define deployment dependencies
graph.add_dependency("Cart", "Pricing")
graph.add_dependency("Pricing", "Inventory")
graph.add_dependency("Inventory", "Payment")
graph.add_dependency("Payment", "Order")
graph.add_dependency("Order", "Notification")

graph.display()

print("\nBFS DEPLOYMENT ORDER:")

order = graph.deployment_order()

if order:
    print(" -> ".join(order))
else:
    print("Circular dependency detected. Deployment is not possible.")

print("\nDFS CYCLE DETECTION:")

if graph.has_cycle():
    print("Circular dependency found.")
else:
    print("No circular dependency found.")


# ----------------------------------
# PART 2: Circular dependency test
# ----------------------------------

print("\nCIRCULAR DEPENDENCY TEST")

circular_graph = DependencyGraph()

circular_graph.add_dependency("Cart", "Pricing")
circular_graph.add_dependency("Pricing", "Inventory")
circular_graph.add_dependency("Inventory", "Cart")

circular_graph.display()

print("Cycle detected:", circular_graph.has_cycle())

print("Deployment order:", circular_graph.deployment_order())
