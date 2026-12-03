from argparse import ArgumentParser
from math import isqrt
import json

def count(n, k):
    result = 0
    for z in range(isqrt(n // k) + 1):
        rem = n - k*z*z
        for y in range(isqrt(rem // 2) + 1):
            square = rem - 2*y*y
            if isqrt(square)**2 == square:
                result += (1 + (z != 0)) * (1 + (y != 0)) * (1 + (square != 0))
    return result

if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--n', nargs='+', type=int, required=True)
    args = parser.parse_args()
    for n in args.n:
        if n < 1:
            parser.error('n must be positive')
        print(json.dumps({'n': n, 'r8': count(n, 8), 'r32': count(n, 32)}))
