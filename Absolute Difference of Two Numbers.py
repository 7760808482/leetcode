import sys

try:
    sys.stdin = open("in.txt", "r")
    sys.stdout = open("out.txt", "w")
except FileNotFoundError:
    pass

input = sys.stdin.readline

def solve():
    T = int(input())

    for i in range(1, T + 1):
        A, B = map(int, input().split())
        print(f"Case #{i}: {abs(A - B)}")

if __name__ == "__main__":
    solve()