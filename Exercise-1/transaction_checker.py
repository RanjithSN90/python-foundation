# transaction_checker.py
import unittest

def has_suspicious_transactions(transactions, target):
    """
    Check if there exists a continuous sequence of transactions 
    that adds up exactly to the suspicious target amount.
    """
    n = len(transactions)
    current_sum = 0
    left = 0

    for right in range(n):
        current_sum += transactions[right]

        # Shrink window if sum exceeds target
        while current_sum > target and left <= right:
            current_sum -= transactions[left]
            left += 1

        if current_sum == target:
            return True

    return False


def check_multiple_targets(transactions, targets):
    """
    Check multiple suspicious target amounts against the transactions list.

    Args:
        transactions (list[int]): List of transaction amounts
        targets (list[int]): List of suspicious targets to check

    Returns:
        dict: {target: True/False}
    """
    results = {}
    for target in targets:
        results[target] = has_suspicious_transactions(transactions, target)
    return results


# Example usage
if __name__ == "__main__":
    transactions = [5, 10, 15, 25, 45]
    targets = [30, 50, 75, 100, 120]

    results = check_multiple_targets(transactions, targets)

    print("Transactions:", transactions)
    for t, r in results.items():
        print(f"Target={t} → Suspicious? {r}")

# testing transactions
from transaction_checker import check_multiple_targets

class TestTransactionChecker(unittest.TestCase):

    def test_multiple_targets(self):
        transactions = [5, 10, 15, 25, 45]
        targets = [30, 50, 75, 100]
        expected = {30: True, 50: True, 75: True, 100: True}
        self.assertEqual(check_multiple_targets(transactions, targets), expected)

    def test_no_targets_match(self):
        transactions = [5, 10, 15]
        targets = [100, 200]
        expected = {100: False, 200: False}
        self.assertEqual(check_multiple_targets(transactions, targets), expected)

if __name__ == "__main__":
    unittest.main()