# book_search.py

def book_exists(nums, target):
    """
    Search for a target book ID in a sorted list of book IDs.

    Args:
        nums (list[int]): Sorted list of book IDs
        target (int): The book ID to search for

    Returns:
        bool: True if target is found, False otherwise
    """
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return True
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return False


# Example usage
if __name__ == "__main__":
    nums = [1, 2, 3]
    target = 2
    print("Input:", nums, "Target:", target)
    print("Output:", book_exists(nums, target))  # Expected: True


    print(book_exists([1,2,3], 5))       # Expected: False
    print(book_exists([], 1))            # Expected: False
    print(book_exists([10,20,30], 30))   # Expected: True
    print(book_exists([10,20,30], 15))   # Expected: False