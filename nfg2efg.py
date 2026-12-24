#!/usr/bin/env python3

from itertools import product
from math import prod

from tqdm import tqdm


def main():
    header = input().split()

    if header[:2] != ['p', 'nfg']:
        raise ValueError('not UOFTCPRG NFG')

    n, *shape = map(int, header[2:])
    tokens = ['p', 'efg', n]

    for m in shape:
        tokens.extend([1, m])

    tokens.append(prod(shape))

    print(*tokens)

    for m in shape:
        print(0, *range(1, m + 1), 0)

    A = product(*(range(1, m + 1) for m in shape))

    for a in tqdm(A, total=prod(shape)):
        print(*a, input())


if __name__ == '__main__':
    main()
