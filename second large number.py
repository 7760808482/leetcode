import sys

try:
    sys.stdin = open('in.txt', 'r')
    sys.stdout = open('out.txt', 'w')
except FileNotFoundError:
    pass

input = sys.stdin.readline

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()
    print(a[-2])

if __name__ == "__main__":
    solve()