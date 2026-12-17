class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        # Edge case: if digits is empty, return empty list
        if not digits:
            return []

        phone_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        result = []

        def backtrack(index: int, current_path: str):
            # Base case: we've used one letter from every digit
            if index == len(digits):
                result.append(current_path)
                return

            # Get the letters for the current digit
            letters = phone_map[digits[index]]

            # Try each letter, then move to the next digit
            for letter in letters:
                backtrack(index + 1, current_path + letter)

        backtrack(0, "")
        return result