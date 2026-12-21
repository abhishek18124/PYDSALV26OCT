class Solution:
    # time : O(n)
    # space: O(n) due to stk
    def isValid(self, s: str) -> bool:
        stk = []  # represents stack
        for ch in s:
            if ch == "(" or ch == "[" or ch == "{":
                stk.append(ch)
            else:
                # ch is a closing bracket
                if stk and ch == ")" and stk[-1] == "(":
                    stk.pop()
                elif stk and ch == "]" and stk[-1] == "[":
                    stk.pop()
                elif stk and ch == "}" and stk[-1] == "{":
                    stk.pop()
                else:
                    return False

        # if len(stk) == 0:
        #     return True
        # else:
        #     return False

        # return len(stk) == 0

        return not stk
