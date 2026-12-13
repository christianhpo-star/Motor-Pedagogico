"""Synthetic base-block omission; absence is not incorrectness.

Compare zero coding, observed-response marginalization and an oracle with the
known generating missingness mechanism. Oracle knowledge is simulation-only.
"""
from statistics import median
from tools.synthetic_sensitivity import (
    PATTERNS, PROFILES, Q, RATES, SEEDS, TRUTHS, emission_table, mixture, sample, fit,
)

# First 16 patterns are complete, next four have both base items absent.
PARTIAL = ((-1,-1,0,0),(-1,-1,0,1),(-1,-1,1,0),(-1,-1,1,1))
OBSERVED = PATTERNS + PARTIAL
MECHANISMS = {"random_30": (.30,)*4,
              "informative_base": tuple(.70 if p[0] else .10 for p in PROFILES)}


def observed_table(omission):
    """Probability of joint responses and missingness, given each profile."""
    if len(omission)!=4 or any(not 0 < p < 1 for p in omission):
        raise ValueError("invalid omission mechanism")
    rows = []
    for row,prob in zip(emission_table(),omission):
        partial = [sum(v for pattern,v in zip(PATTERNS,row) if pattern[2:]==p[2:])
                   for p in PARTIAL]
        rows.append(tuple((1-prob)*v for v in row)+tuple(prob*v for v in partial))
    return tuple(rows)


def zero_fill(counts):
    """Deliberately incorrect encoding retained only as a stress-test comparator."""
    if len(counts)!=20:
        raise ValueError("invalid partial patterns")
    result = list(counts[:16])
    for p,c in zip(PARTIAL,counts[16:]):
        result[PATTERNS.index((0,0)+p[2:])] += c
    return tuple(result)


def experiment(mechanism, truth, n, seed):
    generating = observed_table(mechanism)
    train = sample(mixture(generating,truth),n,seed*2)
    methods = {
        "zero_fill": (zero_fill(train),emission_table()),
        # A constant mask probability multiplies all profiles equally, so the
        # posterior weights use observed responses only, without treating absent
        # answers as incorrect. This ignores informative omission.
        "marginalize": (train,observed_table((.30,)*4)),
        "oracle": (train,generating),
    }
    result = {"n":n,"seed":seed,"truth_01":truth[1],
              "omitted_fraction":sum(train[16:])/n,"methods":{},
              "q_approved":False,"activate":False}
    for name,(counts,table) in methods.items():
        weights,converged,iterations = fit(counts,table,(0,1,2,3))
        result["methods"][name] = {"estimate_01":weights[1],"converged":converged,
                                   "iterations":iterations}
    return result


def run():
    cells = []
    for name,mechanism in MECHANISMS.items():
        for label,truth in TRUTHS.items():
            for n in (250,1000,4000):
                runs = [experiment(mechanism,truth,n,seed) for seed in SEEDS]
                summaries = {}
                for method in runs[0]["methods"]:
                    values = [r["methods"][method]["estimate_01"] for r in runs
                              if r["methods"][method]["converged"]]
                    summaries[method] = {"converged":len(values),"min":min(values),
                                         "median":median(values),"max":max(values)} if values else None
                cells.append({"scenario":name,"truth":label,"n":n,
                              "omitted_median":median(r["omitted_fraction"] for r in runs),
                              "summary":summaries,"runs":runs})
    return {"scope":"synthetic omission only; no operational scoring","cells":cells,
            "q_approved":False,"activate":False}


if __name__ == "__main__":
    import json
    print(json.dumps(run(),indent=2,allow_nan=False))
