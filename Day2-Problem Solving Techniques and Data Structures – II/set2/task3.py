# Task 3: Insurance Claim Approval Workflow

from collections import deque


class ApprovalGraph:

    def __init__(self):
        self.graph = {}

    def add_stage(self, stage):
        if stage not in self.graph:
            self.graph[stage] = []

    def add_dependency(self, source, destination):
        self.add_stage(source)
        self.add_stage(destination)
        self.graph[source].append(destination)

    # BFS to find shortest path
    def shortest_path(self, start, end):

        if start not in self.graph or end not in self.graph:
            return None

        queue = deque([[start]])
        visited = {start}

        while queue:

            path = queue.popleft()
            current = path[-1]

            if current == end:
                return path

            for neighbour in self.graph[current]:

                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(path + [neighbour])

        return None

    # DFS to detect cycles
    def has_cycle(self):

        visited = set()
        recursion_stack = set()

        def dfs(stage):

            visited.add(stage)
            recursion_stack.add(stage)

            for neighbour in self.graph[stage]:

                if neighbour not in visited:
                    if dfs(neighbour):
                        return True

                elif neighbour in recursion_stack:
                    return True

            recursion_stack.remove(stage)
            return False

        for stage in self.graph:

            if stage not in visited:
                if dfs(stage):
                    return True

        return False

    def display(self):
        print("\nAPPROVAL WORKFLOW GRAPH")

        for stage, next_stages in self.graph.items():
            print(stage, "->", next_stages)


# Normal approval workflow
graph = ApprovalGraph()

graph.add_dependency("Registration", "Assessment")
graph.add_dependency("Assessment", "Surveyor")
graph.add_dependency("Surveyor", "Settlement")
graph.add_dependency("Assessment", "Settlement")

graph.display()

print("\nSHORTEST APPROVAL PATH:")

path = graph.shortest_path("Registration", "Settlement")

if path:
    print(" -> ".join(path))
    print("Number of transitions:", len(path) - 1)
else:
    print("No approval path found.")

print("\nCYCLE DETECTION:")

if graph.has_cycle():
    print("Circular workflow detected.")
else:
    print("No circular workflow detected.")


# Circular workflow test
print("\nCIRCULAR WORKFLOW TEST")

circular_graph = ApprovalGraph()

circular_graph.add_dependency("Registration", "Assessment")
circular_graph.add_dependency("Assessment", "Surveyor")
circular_graph.add_dependency("Surveyor", "Registration")

print("Cycle detected:", circular_graph.has_cycle())
