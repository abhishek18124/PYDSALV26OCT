class Solution:
    # time : O(n)
    # space: O(n) due to stk
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stk = []

        for ast in asteroids:
            if ast < 0 and stk and stk[-1] > 0:
                # collisions will happen
                flag = True  # assume ast will survive collisions
                while stk and stk[-1] > 0:
                    if abs(ast) > stk[-1]:
                        # stk[-1] will be destroyed
                        stk.pop()
                    elif abs(ast) < stk[-1]:
                        # ast will be destroyed
                        flag = False
                        break
                    else:
                        # abs(ast) equal to stk[-1]
                        # both ast and stk[-1] will be destroyed
                        stk.pop()
                        flag = False
                        break
                if flag:
                    stk.append(ast)
            else:
                stk.append(ast)

        return stk
