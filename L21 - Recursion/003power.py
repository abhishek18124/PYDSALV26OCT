def f(x: int, y: int) -> int:
    # base case
    if y == 0:
        # f(x, 0) : find pow(x, 0)
        return 1

    # recursive case

    # f(x, y) : find pow(x, y)

    # 1. ask your friend to find pow(x, y-1)
    A = f(x, y - 1)

    # 2. use the answer from your friend to get the final answer
    return x * A


x, y = map(int, input().split())
print(f(x, y))
