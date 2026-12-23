"""Check the finite optical witness and small physical examples. Python 3.10+."""

from fractions import Fraction
from itertools import product
import json
from math import floor, log2, prod
from pathlib import Path


SCALE = 10**30


def require(condition, explanation):
    if not condition:
        raise ArithmeticError(explanation)


def log_series(u, v):
    """Scaled lower bound on 2 atanh(u/v) for 0 <= u/v <= 1/3."""
    power = SCALE * u // v
    total = 0
    for k in range(1, 64, 2):
        total += (2 * power) // k
        power = power * (u * u) // (v * v)
    return total


LOG2 = log_series(1, 3)  # natural log of 2, scaled


def ln(x):
    """Integer lower approximation. Error is < 129 * bit_length(x) / SCALE."""
    require(0 < x and x.bit_length() <= 5000, "log argument outside proof range")
    e = x.bit_length() - 1
    return e * LOG2 + log_series(x - 2**e, x + 2**e)


def information_score(weights, t, d):
    """Input weights are unnormalized integers. Retain each photon with prob. t/d.

    Return a scaled numerator for I(X; thinned X), dropping terms common to
    both retentions. Each row holds d**n times the binomial probabilities.
    """
    m = len(weights) - 1
    require(0 <= m <= 400 and 0 < t <= d, "unsupported thinning")
    row = [1]
    totals = [0] * (m + 1)
    log_fact = [0]
    for j in range(1, m + 1):
        log_fact.append(log_fact[-1] + ln(j))
    lt, lu = ln(t), ln(d - t) if d > t else 0
    score = 0
    for n, weight in enumerate(weights):
        factor = weight * d**(m - n)
        for k, count in enumerate(row):
            if not count:
                continue
            mass = factor * count
            totals[k] += mass
            log_count = (log_fact[n] - log_fact[k] - log_fact[n - k]
                         + k * lt + (n - k) * lu)
            score += mass * log_count
        row = [(d - t) * j + t * i for i, j in zip([0] + row, row + [0])]
    require(sum(totals) == sum(weights) * d**m, "total mass changed")
    return score - sum(u * ln(u) for u in totals if u)


def bit_bounds(nats):
    """Enclose a nonnegative value with absolute error < 10**-20 in nats."""
    error = Fraction(1, 10**20)
    return (max(0, nats - error) * SCALE / (LOG2 + 129),
            (nats + error) * SCALE / LOG2)


def rate(weights, a, b, d):
    """Bounds on F in bits for splitter fractions a/d, b/d and (d-a-b)/d."""
    require(0 <= b <= a < d and a + b <= d, "invalid splitter")
    diff = information_score(weights, d - b, d) - information_score(weights, d - a, d)
    mass = sum(weights) * d**(len(weights) - 1)
    return bit_bounds(Fraction(diff, SCALE * mass))


def enclosure(bounds):
    """Check both endpoints fall strictly within one 12-place decimal bin."""
    low, high = bounds
    step = 10**12
    i = floor(low * step)
    require(i < low * step <= high * step < i + 1, "decimal bin too fine")
    return [f"{j // step}.{j % step:012d}" for j in (i, i + 1)]


def direct(weights, a, b, d):
    """Enumerate physical destinations, without thinnings or entropy identities."""
    left, right = {}, {}
    for n, weight in enumerate(weights):
        for path in product(range(3), repeat=n):
            mass = weight * d**(len(weights) - 1 - n)
            mass *= prod((a, b, d - a - b)[j] for j in path)
            for bank, counts in enumerate((left, right)):
                key = (path.count(bank), path.count(2))
                counts[key] = counts.get(key, 0) + mass

    def entropy(counts):
        z = sum(counts.values())
        require(z == sum(weights) * d**(len(weights) - 1), "bad path mass")
        return -sum((u/z) * log2(u/z) for u in counts.values() if u)

    return entropy(left) - entropy(right)


def small_checks():
    cases = 0
    for a, b, d in [(2, 1, 4), (4, 1, 20), (2, 2, 7), (3, 1, 4), (1, 0, 3)]:
        for p in [[1], [0, 1], [0, 0, 1], [1, 1], [2, 0, 3, 1], [3, 5, 0, 2, 7, 4]]:
            low, high = rate(p, a, b, d)
            observed = direct(p, a, b, d)
            require(float(low) - 1e-12 <= observed <= float(high) + 1e-12,
                    f"count mismatch at {(a, b, d, p)}")
            if a == b or sum(u > 0 for u in p) == 1:
                require(low <= 0 <= high, "expected zero rate")
            cases += 1

    def h(x):
        return -x * log2(x) - (1-x) * log2(1-x)

    # Equal vacuum and one-photon probabilities, a=1/2, b=c=1/4.
    single = 7/8 * (h(2/7) - h(1/7))
    require(abs(direct([1, 1], 2, 1, 4) - single) < 1e-12 and single > 0,
            "one-photon check failed")
    return cases


def results():
    cases = small_checks()
    weights = [50**n * 51**(400-n) for n in range(401)]
    mean = Fraction(sum(n * u for n, u in enumerate(weights)), sum(weights))
    witness = rate(weights, 4, 1, 20)
    limit = bit_bounds(Fraction(ln(19) - ln(4), 2 * SCALE))
    require(mean < 50 and witness[0] - limit[1] > Fraction(3, 100),
            "witness fails to beat the escape bound by 0.03 bits")
    return {
        "direct_comparisons": cases,
        "mean_photons": enclosure((mean, mean)),
        "achievable_bits": enclosure(witness),
        "escape_bound_bits": enclosure(limit),
        "excess_bits": enclosure((witness[0] - limit[1], witness[1] - limit[0])),
    }


if __name__ == "__main__":
    report = results()
    expected = Path(__file__).with_name("expected") / "results.json"
    require(report == json.loads(expected.read_text(encoding="utf-8")),
            "different result from the stored intervals")
    print(json.dumps(report, indent=2))
