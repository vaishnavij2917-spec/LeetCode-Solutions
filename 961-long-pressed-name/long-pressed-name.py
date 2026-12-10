class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        i = 0  # pointer for name
        j = 0  # pointer for typed

        while j < len(typed):
            if i < len(name) and name[i] == typed[j]:
                i += 1
                j += 1
            elif j > 0 and typed[j] == typed[j - 1]:
                # Long press of the previous typed character
                j += 1
            else:
                return False

        return i == len(name)