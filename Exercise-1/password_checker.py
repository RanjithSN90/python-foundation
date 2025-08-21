def longest_unique_substring(s: str) -> int:
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        while s[right] in char_set:
            # remove leftmost char until current char is unique
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)

    return max_length

# test_password_checker.py

from password_checker import longest_unique_substring

# Test cases
print(longest_unique_substring("abcabcbb"))  # Expected: 3
print(longest_unique_substring("bbbbb"))     # Expected: 1
print(longest_unique_substring("pwwkew"))    # Expected: 3


''' # Example usage
s = "abcabcbb"
print("Input:", s)
print("Output:", longest_unique_substring(s))  # Expected Output: 3 '''