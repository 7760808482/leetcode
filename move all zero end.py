import sys
from unittest import result

try:
    sys.stdin = open('in.txt', 'r')
    sys.stdout = open('out.txt', 'w')
except FileNotFoundError:
    pass

input = sys.stdin.readline


def solve():
    n = int(input())
    x = list(map(int, input().split()))
    result = []
    for i in x:
        if i != 0:
            result.append(i)
    
    for i in x:
        if i == 0:
            result.append(i)

    print(result)

if __name__ == "__main__":
    solve()