"""Synthetic precision experiment for one binary outcome, not a sample-size rule.

Balanced intended nesting, independent schools, additive bounded probability
shifts. Repeated draws are fictitious; no participant records are retained.
"""
from math import sqrt
from random import Random
from statistics import mean, stdev

DESIGNS = ((6,4,30),(12,2,30),(24,2,15),(24,4,30))
EFFECTS = {'independent':(0.,0.), 'nested':(.15,.10)}
MISSING = {'complete':(0.,0.), 'random_20':(.20,.20), 'informative':(.05,.35)}
REPEATS = 240


def replicate(design, effects, missing, seed):
    """Return observed school-mean estimate and two illustrative SEs.

    Equal weighting of observed school means targets the balanced-school
    design. Naive SE ignores nesting; it is intentionally a comparator.
    """
    schools, classes, size = design
    a,b = effects
    if (any(type(v) is not int or v<1 for v in design) or schools<2
            or a<0 or b<0 or a+b>=.5
            or any(not 0<=v<1 for v in missing)):
        raise ValueError('unsupported synthetic design')
    rng = Random(seed)
    totals, valid, correct = [],0,0
    for _ in range(schools):
        school_effect = rng.choice((-a,a))
        ns, ys = 0,0
        for _ in range(classes):
            p = .5+school_effect+rng.choice((-b,b))
            for _ in range(size):
                y = int(rng.random()<p)
                if rng.random()<missing[y]:
                    continue
                ns += 1
                ys += y
        if ns==0:
            return None
        totals.append(ys/ns)
        valid += ns
        correct += ys
    estimate=mean(totals)
    pooled=correct/valid
    return dict(estimate=estimate, valid=valid,
                naive_se=sqrt(pooled*(1-pooled)/valid),
                school_se=stdev(totals)/sqrt(schools))


def summarize(rows, planned):
    """Empirical bias and spread across independent seeds, not confidence limits."""
    good=[r for r in rows if r is not None]
    result=dict(runs=len(rows), usable=len(good), planned_per_run=planned,
                activate=False, q_approved=False)
    if len(good)<2:
        return result
    values=[r['estimate'] for r in good]
    result.update(mean_estimate=mean(values), bias=mean(values)-.5,
                  empirical_sd=stdev(values), mean_valid=mean(r['valid'] for r in good),
                  mean_naive_se=mean(r['naive_se'] for r in good),
                  mean_school_se=mean(r['school_se'] for r in good))
    return result


def run(repeats=REPEATS):
    if type(repeats) is not int or repeats<2:
        raise ValueError('at least two repetitions')
    cells=[]
    for design in DESIGNS:
        for label,effects in EFFECTS.items():
            for omission,missing in MISSING.items():
                rows=[replicate(design,effects,missing,45000+i) for i in range(repeats)]
                planned=design[0]*design[1]*design[2]
                cells.append(dict(design=design,effects=label,missing=omission,
                                  summary=summarize(rows,planned),runs=rows))
    return dict(scope='synthetic one-outcome precision only',cells=cells,
                activate=False,q_approved=False)


if __name__ == '__main__':
    import json
    print(json.dumps(run(),indent=2,allow_nan=False))
