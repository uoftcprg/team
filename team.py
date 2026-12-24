#!/usr/bin/env python3

from argparse import ArgumentParser

from tqdm import tqdm, trange


def parse_args():
    parser = ArgumentParser()

    parser.add_argument('teams', nargs='+', type=int, choices=[1, 2])

    return parser.parse_args()


def load_decision_points(J, offset):
    decision_points = []

    for _ in trange(J, leave=False):
        p_j, *A_j, eol = map(int, input().split())

        if eol != 0:
            raise ValueError('no EOL')

        if p_j != 0:
            p_j += offset

        A_j = [a + offset for a in A_j]

        decision_points.append([p_j, *A_j])

    return decision_points


def load_payoffs(U, teams, offsets):
    n = len(teams)
    realizations = {}, {}
    payoffs = []

    for _ in trange(U):
        tokens = input().split()
        sigmas = [], []
        us = [0.0, 0.0]

        for i in range(n):
            sigma = int(tokens[i])
            u = float(tokens[n + i])

            if sigma != 0:
                sigmas[teams[i]].append(sigma + offsets[i])

            us[teams[i]] += u

        rs = []

        for t in range(2):
            r = tuple(sigmas[t])

            if r not in realizations[t]:
                realizations[t][r] = len(realizations[t]) + 1

            rs.append(realizations[t][r])

        payoffs.append([*rs, *us])

    return realizations, payoffs


def save_rfg(decision_points, Sigmas, realizations, payoffs):
    tokens = ['p', 'rfg', 2]

    for t in range(2):
        tokens.append(len(decision_points[t]))
        tokens.append(Sigmas[t])
        tokens.append(len(realizations[t]))

    tokens.append(len(payoffs))

    print(*tokens)

    for t in range(2):
        for decision_point in tqdm(decision_points[t], leave=False):
            print(*decision_point, 0)

        for realization in tqdm(realizations[t], leave=False):
            print(*realization, 0)

    for payoff in tqdm(payoffs):
        print(*payoff)


def main():
    args = parse_args()
    header = input().split()

    if header[:2] != ['p', 'efg']:
        raise ValueError('not UOFTCPRG EFG')

    n = int(header[2])

    if len(args.teams) != n:
        raise ValueError('not 1 team per player')

    teams = [t - 1 for t in args.teams]
    offsets = []
    decision_points = [], []
    Sigmas = [0, 0]

    for i in range(n):
        t = teams[i]
        J = int(header[2 * i + 3])
        Sigma = int(header[2 * i + 4])

        offsets.append(Sigmas[t])
        decision_points[t].extend(load_decision_points(J, Sigmas[t]))
        Sigmas[t] += Sigma

    U = int(header[-1])
    realizations, payoffs = load_payoffs(U, teams, offsets)

    save_rfg(decision_points, Sigmas, realizations, payoffs)


if __name__ == '__main__':
    main()
