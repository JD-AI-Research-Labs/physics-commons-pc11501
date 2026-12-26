"""Finite diagnostics for the interval weights and the reservation procedure."""

from collections import defaultdict
from fractions import Fraction
from itertools import product


def harmonic_weights():
    cases = 0
    for length in range(1, 26):
        for root in range(1, length + 1):
            h = {0: 1, length + 1: 1}
            for i in range(1, length + 1):
                hit = min(Fraction(i, root), Fraction(length + 1 - i, length + 1 - root))
                h[i] = 1 - hit / 2
            assert h[root] == Fraction(1, 2)
            for i in range(1, length + 1):
                if i != root:
                    assert 2 * h[i] == h[i - 1] + h[i + 1]
            assert max(h[1], h[length]) <= 1 - Fraction(1, 2 * length)
            cases += 1
    print("Harmonic weights and endpoint loss", cases)


def weighted_count(state, length):
    """Test threshold 1/2. Sleepers are -1 and positive counts are active."""
    total = 0
    for y, count in state.items():
        if count <= 0:
            continue
        for direction in (-1, 1):
            sleepers = 0
            for j in range(1, length + 1):
                site = state.get(y + direction * j, 0)
                if site > 0:
                    break
                sleepers += site == -1
                if 2 * sleepers > j:
                    total += j
    return total


def topple(state, x, direction):
    assert state[x] > 0
    if direction:
        state[x] -= 1
        state[x + direction] = 1 + abs(state.get(x + direction, 0))
    elif state[x] == 1:
        state[x] = -1


def routing(values, reverse):
    initial = dict(enumerate(values))
    occupied = {i for i, count in initial.items() if count}
    origins = [i for i, count in initial.items() for _ in range(count - 1)]
    if reverse:
        origins.reverse()
    m = max(1, sum(max(0, v) for v in values))
    routes, reserved, union = [], set(), set()
    for x in origins:
        d = 1
        while {x - d, x + d} <= occupied | reserved:
            d += 1
        target = x + d if x + d not in occupied | reserved else x - d
        routes.append((x, target))
        reserved.add(target)
        union.update(range(x - d, x + d + 1))
    assert len(union - occupied) <= 2 * len(origins)
    small = weighted_count(initial, 8 * m) <= m
    if small:
        assert len(union) <= 6 * m

    # A successful path with an ineffective sleep before each direct jump.
    state = initial.copy()
    stacks = defaultdict(list)
    for x, target in routes:
        d = abs(target - x)
        assert not state.get(target)
        assert all(state.get(i) for i in range(x - d + 1, x + d))
        direction = 1 if x < target else -1
        for i in range(x, target, direction):
            assert state[i] > 1
            for step in (0, direction):
                stacks[i].append(step)
                topple(state, i, step)
    assert max(state.values()) <= 1
    assert sum(v == 1 for v in state.values()) <= len(union) + m
    for i, count in state.items():
        if count == 1:
            stacks[i].append(0)
            topple(state, i, 0)

    # Replay every prefix in a different legal order.
    used = defaultdict(int)
    replay = initial.copy()
    while any(v > 0 for v in replay.values()):
        y = max(i for i, v in replay.items() if v > 0)
        topple(replay, y, stacks[y][used[y]])
        used[y] += 1
    assert all(used[i] == len(seq) for i, seq in stacks.items())
    assert replay == state
    return small


if __name__ == "__main__":
    harmonic_weights()
    total = small = 0
    for values in product(range(-1, 4), repeat=6):
        for reverse in (False, True):
            small += routing(values, reverse)
            total += 1
    print("Reservation and legal replay checks", total)
    print("Of these, checks of the size bound at threshold 1/2", small)
    assert not routing((-1,) * 30 + (2,) + (-1,) * 30, False)
    print("Long dense sleeping stretch detected")
