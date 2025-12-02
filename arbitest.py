"""
Get the first longest substring without repeating characters.
Input: abcabcbb
Ouput: abc
"""

def longest_substring(s: str) -> str:
    char_index = {}
    start = 0
    max_length = 0
    longest_substr = ""

    for i, char in enumerate(s):
        if char in char_index and char_index[char] >= start:
            start = char_index[char] + 1
        char_index[char] = i
        current_length = i - start + 1

        if current_length > max_length:
            max_length = current_length
            longest_substr = s[start:i + 1]

    return longest_substr