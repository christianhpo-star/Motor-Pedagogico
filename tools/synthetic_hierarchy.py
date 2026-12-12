"""Synthetic two-attribute hierarchy experiment; never a production decision rule.

DINA-like emissions are fixed by construction. Only profile weights are fitted.
No student data, real Q matrix, authorization decision, or activation is accepted.
"""
from collections import Counter
from itertools import product
from math import log
from random import Random

PROFILES = tuple(product((0, 1), repeat=2))
PATTERNS = tuple(product((0, 1), repeat=4))
Q = (0, 0, 1, 1)  # Two hypothetical single-attribute items per attribute.
RESTRICTED = ((0, 0), (1, 0), (1, 1))


def emissions(profile, pattern):
    """Probability of a response pattern under fixed, independent emissions."""
    probability = 1.0
    for attribute, response in zip(Q, pattern):
        p = 0.85 if profile[attribute] else 0.15
        probability *= p if response else 1 - p
    return probability


def synthetic_counts(weights, n, seed, shared_support=False):
    """Generate aggregate pattern counts from fictitious profiles only."""
    rng = Random(seed)
    counts = Counter()
    for _ in range(n):
        profile = rng.choices(PROFILES, weights=weights, k=1)[0]
        if shared_support:
            # Repeated responses induce local dependence within each attribute.
            a, b = (int(rng.random() < (0.85 if v else 0.15)) for v in profile)
            pattern = (a, a, b, b)
        else:
            pattern = tuple(int(rng.random() < (0.85 if profile[q] else 0.15)) for q in Q)
        counts[pattern] += 1
    return counts


def fit_weights(counts, profiles, iterations=2000, tolerance=1e-10):
    """Fit mixture weights by EM, conditional on the fixed emissions."""
    profiles = tuple(profiles)
    weights = [1 / len(profiles)] * len(profiles)
    n = sum(counts.values())
    if n <= 0:
        raise ValueError("empty synthetic sample")
    table = {r: [emissions(p, r) for p in profiles] for r in counts}
    for step in range(1, iterations + 1):
        totals = [0.0] * len(profiles)
        for r, c in counts.items():
            terms = [w * e for w, e in zip(weights, table[r])]
            denominator = sum(terms)
            for j, term in enumerate(terms):
                totals[j] += c * term / denominator
        updated = [v / n for v in totals]
        if max(abs(a - b) for a, b in zip(weights, updated)) < tolerance:
            return dict(zip(profiles, updated)), step, True
        weights = updated
    return dict(zip(profiles, weights)), iterations, False


def predictive(weights, pattern):
    return sum(w * emissions(p, pattern) for p, w in weights.items())


def log_loss(counts, weights):
    """Per-pattern negative log likelihood in nats; smaller is better."""
    return -sum(c * log(predictive(weights, r)) for r, c in counts.items()) / sum(counts.values())


def agreement_gap(counts, weights, i, j):
    """Observed minus predicted response agreement; descriptive misfit only."""
    observed = sum(c for r, c in counts.items() if r[i] == r[j]) / sum(counts.values())
    predicted = sum(predictive(weights, r) for r in PATTERNS if r[i] == r[j])
    return observed - predicted


def experiment(weights, shared_support=False):
    train = synthetic_counts(weights, 8000, 351, shared_support)
    holdout = synthetic_counts(weights, 4000, 352, shared_support)
    unrestricted, _, converged_u = fit_weights(train, PROFILES)
    restricted, _, converged_r = fit_weights(train, RESTRICTED)
    return {
        "loss_unrestricted": log_loss(holdout, unrestricted),
        "loss_restricted": log_loss(holdout, restricted),
        "estimated_profile_01": unrestricted[(0, 1)],
        "agreement_gap_base": agreement_gap(holdout, unrestricted, 0, 1),
        "agreement_gap_target": agreement_gap(holdout, unrestricted, 2, 3),
        "converged": converged_u and converged_r,
        "q_approved": False,
        "activate": False,
    }


SCENARIOS = {
    "hierarchy_generated": ((0.30, 0, 0.30, 0.40), False),
    "alternative_profile": ((0.25, 0.25, 0.20, 0.30), False),
    "rare_alternative_profile": ((0.30, 0.02, 0.28, 0.40), False),
    "shared_support": ((0.30, 0, 0.30, 0.40), True),
}


if __name__ == "__main__":
    import json
    print(json.dumps({name: experiment(*args) for name, args in SCENARIOS.items()}, indent=2))
