"""Exact finite checks for the extinction-time bounds. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product


def response(bits, arrows, start, erased):
    # Two sites. At each arrow either send across or exit.
    out = (0, 0)
    while True:
        received = tuple(sum(arrows[1-i][:out[1-i]]) for i in range(2))
        inputs = tuple(abs(start[i]) + received[i] for i in range(2))
        nxt = []
        for i, count in enumerate(inputs):
            if count == 0 or (start[i] < 0 and not received[i]):
                nxt.append(0)
            else:
                bit = 0 if i in erased else bits[i][count-1]
                nxt.append(count-bit)
        if tuple(nxt) == out:
            return inputs, out
        assert all(x <= y for x, y in zip(out, nxt))
        out = tuple(nxt)


def sleep_trials():
    # Allow one internal arrow per site, at the head. All subsequent arrows exit.
    # Initial -1 means one sleeper. At most three particles supplied per site.
    trials = examples = 0
    for start in product((-1, 0, 1, 2), repeat=2):
        for head in product((0, 1), repeat=2):
            arrows = [(h, 0, 0) for h in head]
            counts = {d: 0 for d in ((0,), (1,), (0, 1))}
            for flat in product((0, 1), repeat=6):
                trials += 1
                bits = (flat[:3], flat[3:])
                inp, out = response(bits, arrows, start, ())
                for d in counts:
                    if all(inp[i] == out[i] > 0 for i in d):
                        examples += 1
                        counts[d] += 1
                        assert response(bits, arrows, start, d) == (inp, out)
            for d, count in counts.items():
                assert count <= 2**(6-len(d))
    print("Two-site erasure:", trials, "inputs and stacks,", examples, "applicable subsets")


def kernel_checks(n):
    mid = n // 2
    h = [1 + min(i, n-1-i) for i in range(n)]
    g = [x - int(i == mid) for i, x in enumerate(h)]
    q = [[F(h[j], 2*g[i]) if abs(i-j) == 1 else F(0)
          for j in range(n)] for i in range(n)]
    z = sum(x*y for x, y in zip(h, g))
    pi = [F(x*y, z) for x, y in zip(h, g)]
    flow = [pi[i]*q[i][i+1] for i in range(n-1)]
    for i, row in enumerate(q):
        assert sum(row) == 1
        for j, p in enumerate(row):
            assert pi[i]*p == pi[j]*q[j][i]
            if p:
                loss = F(h[i]-1, h[i]) if i == mid else 1
                assert F(1, 2)/p == F(h[i], h[j])*loss

    # Compare the tridiagonal determinant recurrence with the acyclic arrow sum.
    for left in range(n):
        prev = det = 1
        for right in range(left, n):
            if right > left:
                prev, det = det, det - prev*q[right-1][right]*q[right][right-1]
            acyclic = 0
            for cut in range(left, right+2):
                prob = 1
                for i in range(left, right+1):
                    j = i-1 if i < cut else i+1
                    prob *= q[i][j] if 0 <= j < n else 0
                acyclic += prob
            assert det == acyclic
    return q, pi, flow


def energy_checks(n):
    q, pi, flow = kernel_checks(n)

    def energy(eta):
        total = sum(eta)
        acc = ans = F(0)
        for i, c in enumerate(flow):
            acc += eta[i]-total*pi[i]
            ans += acc*acc/(2*c)
        return ans

    checked = 0
    for state in product((-1, 0, 1, 2), repeat=n):
        eta = list(map(abs, state))
        active = [max(0, v) for v in state]
        initial = energy(eta)
        raw = F(0)
        for i, count in enumerate(active):
            if count:
                for j, prob in enumerate(q[i]):
                    if prob:
                        moved = eta[:]
                        moved[i] -= 1
                        moved[j] += 1
                        raw += count*prob*(energy(moved)-initial)
        theory = sum(eta)*sum(active)-sum(x*x/p for x, p in zip(active, pi))
        theory += sum((active[i]/pi[i]+active[i+1]/pi[i+1])/2 for i in range(n-1))
        assert raw == theory
        checked += 1
    print("Generator identity on", n, "sites:", checked, "states")


if __name__ == "__main__":
    sleep_trials()
    for size in (3, 5):
        energy_checks(size)
    for size in range(7, 22, 2):
        kernel_checks(size)
    print("Likelihood ratio, reversibility and interval determinants: odd lengths 3 to 21")
