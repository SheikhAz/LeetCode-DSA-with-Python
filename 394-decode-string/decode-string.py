class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        current_sum = 0
        current_str = ""

        for char in s:
            if char.isdigit():
                current_sum = current_sum  * 10 + int(char)
            
            elif char == '[':
                stack.append((current_str , current_sum))
                current_str = ""
                current_sum = 0
            
            elif char == "]":
                prev_str, repeat = stack.pop()
                current_str = prev_str + repeat * current_str
            else:
                current_str += char
        return current_str
