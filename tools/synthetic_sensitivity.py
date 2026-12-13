"""Fixed-emission synthetic hierarchy stress tests; no real-data interface.

Known generating parameters are deliberately varied independently of assumed
parameters. Only mixture weights are estimated; no activation or Q approval.
"""
from collections import Counter
from itertools import product
from math import log, sqrt
from random import Random
from statistics import median

PROFILES = tuple(product((0, 1), repeat=2))
PATTERNS = tuple(product((0, 1), repeat=4))
RESTRICTED = (0, 2, 3)
Q = ((0,), (0,), (1,), (1,))
RATES = ((.15, .85),) * 4
TRUTHS = {"zero": (.30, 0., .30, .40), "rare": (.30, .02, .28, .40),
          "alternative": (.25, .25, .20, .30)}
SIZES = (250, 1000, 4000)
SEEDS = tuple(range(361, 373))


def joint(a, b, p, q, rho):
    """Mix independent Bernoulli draws with a common uniform draw.

    Marginals stay p and q; rho is a mixture weight, not a Pearson correlation.
    """
    common11 = min(p, q)
    common = {(1, 1): common11, (1, 0): p-common11,
              (0, 1): q-common11, (0, 0): 1-max(p, q)}
    independent = (p if a else 1-p) * (q if b else 1-q)
    return (1-rho)*independent + rho*common[(a, b)]


def emission_table(q=Q, rates=RATES, dependence=(0., 0.)):
    """Pattern probabilities for four fictitious items under a known model."""
    if len(q) != 4 or len(rates) != 4 or len(dependence) != 2:
        raise ValueError("invalid synthetic design dimensions")
    if any(not a or not set(a) <= {0, 1} for a in q):
        raise ValueError("invalid synthetic attributes")
    if any(not 0 < low < high < 1 for low, high in rates):
        raise ValueError("invalid fixed emission rates")
    if any(not 0 <= rho <= 1 for rho in dependence):
        raise ValueError("invalid dependence mixture")
    rows = []
    for profile in PROFILES:
        p = [high if all(profile[k] for k in attrs) else low
             for attrs, (low, high) in zip(q, rates)]
        rows.append(tuple(joint(a,b,p[0],p[1],dependence[0]) *
                          joint(c,d,p[2],p[3],dependence[1])
                          for a,b,c,d in PATTERNS))
    return tuple(rows)


def mixture(table, weights):
    return tuple(sum(w*row[j] for w,row in zip(weights, table))
                 for j in range(len(table[0])))


def sample(probabilities, n, seed):
    """Generate counts, not individual records; both samples have own seeds."""
    counts = Counter(Random(seed).choices(range(len(probabilities)), weights=probabilities, k=n))
    return tuple(counts[j] for j in range(len(probabilities)))


def fit(counts, table, indices, cap=1200, tolerance=1e-7):
    """EM with explicit convergence; retain nonconvergent estimates for audit."""
    if (not table or any(len(row) != len(counts) for row in table)
            or any(type(c) is not int or c < 0 for c in counts)
            or sum(counts) == 0):
        raise ValueError("invalid synthetic counts")
    if not indices or len(set(indices)) != len(indices) or not set(indices) <= set(range(4)):
        raise ValueError("invalid profile subset")
    n = sum(counts)
    rows = [table[k] for k in indices]
    active = [(j,c/n) for j,c in enumerate(counts) if c]
    w = [1/len(indices)] * len(indices)
    converged = False
    for step in range(1,cap+1):
        totals = [0.] * len(w)
        for j,fraction in active:
            terms = [v*row[j] for v,row in zip(w,rows)]
            denominator = sum(terms)
            if denominator <= 0:
                raise ValueError("observed pattern impossible in assumed model")
            for k,t in enumerate(terms):
                totals[k] += fraction*t/denominator
        difference = max(abs(a-b) for a,b in zip(w,totals))
        w = totals
        if difference < tolerance:
            converged = True
            break
    full = tuple(w[indices.index(k)] if k in indices else 0. for k in range(4))
    return full, converged, step


def paired_loss(counts, free, restricted):
    """Held-out paired loss and conditional Monte Carlo SE, in nats/pattern."""
    n = sum(counts)
    active = [(c, -log(f), -log(r)) for c,f,r in zip(counts,free,restricted) if c]
    lf = sum(c*f for c,f,r in active)/n
    lr = sum(c*r for c,f,r in active)/n
    delta = lr-lf
    se = sqrt(sum(c*((r-f)-delta)**2 for c,f,r in active)/(n*(n-1))) if n>1 else None
    return lf, lr, delta, se


def residual(counts, probs):
    """Largest absolute discrepancy in observed vs predicted pair agreement."""
    n = sum(counts)
    return max(abs(sum(c/n-p for c,p,pattern in zip(counts,probs,PATTERNS)
                       if pattern[i]==pattern[j])) for i,j in ((0,1),(2,3)))


def designs():
    clean = emission_table()
    return {
        "matched": (clean, clean),
        "q_wrong_target_item": (clean, emission_table(q=((0,),(0,),(0,),(1,)))),
        "q_hidden_conjunction": (emission_table(q=((0,),(0,),(0,1),(1,))), clean),
        "harder_base": (emission_table(rates=((.08,.65),)*2+RATES[2:]), clean),
        "weaker_target": (emission_table(rates=RATES[:2]+((.30,.65),)*2), clean),
        "dependence_30": (emission_table(dependence=(.30,.30)), clean),
        "dependence_60": (emission_table(dependence=(.60,.60)), clean),
        "dependence_30_known": (emission_table(dependence=(.30,.30)),
                                emission_table(dependence=(.30,.30))),
    }


def experiment(design, truth, n, seed):
    generating, assumed = design
    p = mixture(generating, truth)
    train, hold = sample(p,n,seed*2), sample(p,n,seed*2+1)
    free, cf, itf = fit(train,assumed,(0,1,2,3))
    restricted, cr, itr = fit(train,assumed,RESTRICTED)
    pf, pr = mixture(assumed,free), mixture(assumed,restricted)
    lf, lr, delta, se = paired_loss(hold,pf,pr)
    return {"n_train":n,"n_holdout":n,"seed":seed,"truth_01":truth[1],
            "estimate_01":free[1],"loss_free":lf,"loss_restricted":lr,
            "delta":delta,"conditional_se":se,"agreement_gap":residual(hold,pf),
            "free_converged":cf,"restricted_converged":cr,"iterations":[itf,itr],
            "q_approved":False,"activate":False}


def summarize(rows):
    """Empirical spread across seeds; not a confidence interval or test."""
    valid = [r for r in rows if r["free_converged"] and r["restricted_converged"]]
    result = {"runs":len(rows),"converged":len(valid),"q_approved":False,"activate":False}
    for key in ("estimate_01","delta","conditional_se","agreement_gap"):
        values = [r[key] for r in valid]
        result[key] = {"min":min(values),"median":median(values),"max":max(values)} if values else None
    result["free_lower_loss"] = sum(r["delta"]>0 for r in valid)
    return result


def run():
    cells = []
    for name,design in designs().items():
        for label,truth in TRUTHS.items():
            for n in SIZES:
                rows = [experiment(design,truth,n,seed) for seed in SEEDS]
                cells.append({"scenario":name,"truth":label,"n":n,
                              "summary":summarize(rows),"runs":rows})
    return {"scope":"synthetic fixed-emission experiment only","cells":cells,
            "q_approved":False,"activate":False}


if __name__ == "__main__":
    import json
    print(json.dumps(run(),indent=2,allow_nan=False))
