
from collections import deque
def schedule(tasks):
    indegree = {task_id: len(prereqs) for task_id, prereqs in tasks.items()}
    dependents = {task_id: [] for task_id in tasks}

    for task_id, prereqs in tasks.items():
        for prerequisite in prereqs:
            dependents[prerequisite].append(task_id)

    ready = deque(task_id for task_id, degree in indegree.items() if degree == 0)
    order = []

    while ready:
        curr = ready.popleft()
        order.append(curr)
        for dependent in dependents[curr]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                ready.append(dependent)

    return order if len(order) == len(tasks) else None
assert schedule({"A": ["B"], "B": ["A"]}) is None
assert schedule({}) == []
assert schedule({"A": ["A"]}) is None
print("all test cases passed2")




