# task_scheduler.py

def generate_task_orders(tasks):
    """
    Generate all possible unique task execution orders (permutations).

    Args:
        tasks (list[int]): List of unique task IDs

    Returns:
        list[list[int]]: All possible execution orders
    """
    results = []
    used = [False] * len(tasks)

    def backtrack(path):
        # if path includes all tasks, it's a valid order
        if len(path) == len(tasks):
            results.append(path[:])  # append a copy
            return

        for i in range(len(tasks)):
            if not used[i]:
                used[i] = True
                path.append(tasks[i])
                backtrack(path)
                path.pop()   # undo choice
                used[i] = False

    backtrack([])
    return results

print(generate_task_orders([1]))       # [[1]]
print(generate_task_orders([1,2]))    # [[1,2],[2,1]]
print(generate_task_orders([1,2,3]))  # 6 permutations
