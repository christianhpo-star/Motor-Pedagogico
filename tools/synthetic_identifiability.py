"""Construct observationally equivalent synthetic mixtures.

This is a counterexample to identifying latent prevalence with two unknown
item emissions per independent attribute. It is not a general Q theorem.
"""
from itertools import product
from math import sqrt

from tools.synthetic_sensitivity import PROFILES, emission_table, mixture

MEAN = .5
COVARIANCE = .09
PREVALENCES = ((.4,.6),(.5,.5),(.6,.4))


def compatible_rates(prevalence, mean=MEAN, covariance=COVARIANCE):
    """Recover a feasible pair of conditional rates for fixed first two moments."""
    if not 0 < prevalence < 1 or not 0 < mean < 1 or covariance <= 0:
        raise ValueError("invalid moments or prevalence")
    difference = sqrt(covariance/(prevalence*(1-prevalence)))
    low = mean-prevalence*difference
    high = low+difference
    if not 0 < low < high < 1:
        raise ValueError("infeasible conditional rates")
    return low,high


def independent_weights(base,target):
    return tuple((base if a else 1-base)*(target if b else 1-target)
                 for a,b in PROFILES)


def block_distribution(prevalence,rates,k):
    """Identical conditional rates within each block; independent given attribute."""
    if type(k) is not int or k < 1 or k > 6:
        raise ValueError("unsupported synthetic block size")
    low,high = rates
    return tuple((1-prevalence)*low**sum(r)*(1-low)**(k-sum(r)) +
                 prevalence*high**sum(r)*(1-high)**(k-sum(r))
                 for r in product((0,1),repeat=k))


def distribution(base,target,k):
    b = block_distribution(base,compatible_rates(base),k)
    t = block_distribution(target,compatible_rates(target),k)
    return tuple(x*y for x in b for y in t)


def tv(a,b):
    """Total variation between two distributions over the same categories."""
    if len(a)!=len(b):
        raise ValueError("different pattern spaces")
    return .5*sum(abs(x-y) for x,y in zip(a,b))


def experiment():
    reference = {k:distribution(.5,.5,k) for k in (2,3)}
    rows = []
    for base,target in PREVALENCES:
        rates = compatible_rates(base),compatible_rates(target)
        weights = independent_weights(base,target)
        d4 = distribution(base,target,2)
        d6 = distribution(base,target,3)
        # Cross-check the four-item construction using the earlier module.
        v36 = mixture(emission_table(rates=(rates[0],)*2+(rates[1],)*2),weights)
        rows.append({"base_prevalence":base,"target_prevalence":target,
                     "profile_01":weights[1],"base_rates":rates[0],
                     "target_rates":rates[1],"four_item_tv":tv(d4,reference[2]),
                     "six_item_tv":tv(d6,reference[3]),
                     "v36_crosscheck_tv":tv(d4,v36),
                     "q_approved":False,"activate":False})
    return {"scope":"synthetic counterexample; unknown item parameters",
            "mean":MEAN,"conditional_independence":True,"pair_covariance":COVARIANCE,
            "rows":rows,"q_approved":False,"activate":False}


if __name__ == "__main__":
    import json
    print(json.dumps(experiment(),indent=2,allow_nan=False))
