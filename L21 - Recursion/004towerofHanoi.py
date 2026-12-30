def f(n: int, src: str, dst: str, hlp: str) -> None:
    # base case
    if n == 0:
        # f(0) : move 0 disks
        return

    # recursive case

    # f(n) : move n disks from src to dst using hlp

    # 1. ask your friend to move n-1 disks from src to hlp using dst
    f(n - 1, src, hlp, dst)

    # 2. move the largest disk from src to dst
    print(f"move disk from {src} to {dst}")

    # 3. ask your friend to move n-1 disks from hlp to dst using src
    f(n - 1, hlp, dst, src)


n = int(input())
f(n, "A", "C", "B")  # move n disks from A(src) to C(dst) using B(hlp)
