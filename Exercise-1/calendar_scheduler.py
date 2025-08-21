# calendar_scheduler.py

def merge_intervals(intervals):
    """
    Merge overlapping time slots (intervals).

    Args:
        intervals (list[list[int]]): List of [start, end] intervals

    Returns:
        list[list[int]]: Merged intervals without overlaps
    """
    if not intervals:
        return []

    # Step 1: Sort intervals by start time
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    # Step 2: Iterate and merge
    for current in intervals[1:]:
        last = merged[-1]
        if current[0] <= last[1]:  
            # Overlap → merge intervals
            merged[-1][1] = max(last[1], current[1])
        else:
            # No overlap → add new interval
            merged.append(current)

    return merged


# Example usage
if __name__ == "__main__":
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    merged = merge_intervals(intervals)
    print("Input:", intervals)
    print("Output:", merged)  # Expected: [[1, 6], [8, 10], [15, 18]]


print(merge_intervals([[1,4],[4,5]]))        # [[1,5]]
print(merge_intervals([[6,8],[1,9]]))        # [[1,9]]
print(merge_intervals([[1,3],[5,7]]))        # [[1,3],[5,7]]
print(merge_intervals([]))                   # []
print(merge_intervals([[1,2]]))              # [[1,2]]