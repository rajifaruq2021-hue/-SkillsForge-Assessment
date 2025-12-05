# section_one.py

# --- QUESTION 1: PAIR FINDER ---
def find_pairs(array, target):
    """
    Finds unique pairs of integers that sum to the target.
    Time Complexity: O(n log n) due to sorting.
    """
    array.sort()
    left = 0
    right = len(array) - 1
    pairs = []
    
    while left < right:
        current_sum = array[left] + array[right]
        if current_sum == target:
            pairs.append((array[left], array[right]))
            left += 1
            right -= 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1
            
    return pairs

# --- QUESTION 2: BRACKET VALIDATOR ---
def is_valid_parentheses(s):
    """
    Validates if brackets in a string are closed in correct order.
    Uses a Stack data structure.
    """
    matching = {')': '(', '}': '{', ']': '['}
    stack = []
    
    for char in s:
        if char in matching.values(): # It's an opener ({[
            stack.append(char)
        elif char in matching.keys(): # It's a closer )}]
            if not stack or stack.pop() != matching[char]:
                return False
    
    return len(stack) == 0

# --- TEST CASES (To prove it works!) ---
if __name__ == "__main__":
    print("--- Testing Pairs ---")
    print(find_pairs([2, 7, 11, 15, 3, 6], 9))    # [(2, 7), (3, 6)]
    
    print("\n--- Testing Brackets ---")
    print(is_valid_parentheses("({[]})")) # True
    print(is_valid_parentheses("([)]"))   # False