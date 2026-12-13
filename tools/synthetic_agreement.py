"""Paired ordinal ratings on entirely fictitious count tables.

Index 3 means missing rating, never score zero. No individual responses,
production thresholds, or approval decisions are accepted or emitted.
"""

FIXTURES = {
    'balanced': ((25,5,0,0),(5,30,5,0),(0,5,25,0),(0,0,0,0)),
    'skewed': ((0,2,0,0),(2,3,8,0),(0,8,77,0),(0,0,0,0)),
    'severe': ((25,0,10,0),(0,30,0,0),(10,0,25,0),(0,0,0,0)),
    'missing': ((25,5,0,8),(5,30,5,2),(0,5,25,0),(4,3,3,5)),
    'constant': ((0,0,0,0),(0,0,0,0),(0,0,100,0),(0,0,0,0)),
    'none_paired': ((0,0,0,3),(0,0,0,2),(0,0,0,1),(2,1,0,4)),
}


def agreement(table):
    """Report complete-pair agreement, margins, missingness and kappa.

    Quadratic weights assume three equally spaced ordered rubric categories;
    that assumption belongs to this fixture, not to every future rubric.
    """
    if len(table) != 4 or any(len(row) != 4 for row in table):
        raise ValueError('expected 4x4 table')
    if any(type(n) is not int or n < 0 for row in table for n in row):
        raise ValueError('counts must be nonnegative integers')
    cells = tuple(tuple(row[:3]) for row in table[:3])
    n = sum(map(sum,cells))
    left = tuple(sum(row) for row in cells)
    right = tuple(sum(cells[i][j] for i in range(3)) for j in range(3))
    out = dict(total=sum(map(sum,table)), paired=n, missing_a=sum(table[3][:3]),
               missing_b=sum(row[3] for row in table[:3]), missing_both=table[3][3],
               margin_a=left, margin_b=right, exact=None, severe=None,
               b_higher=None, b_lower=None, kappa=None, quadratic_kappa=None,
               activate=False, q_approved=False)
    if not n:
        return out
    out.update(exact=sum(cells[i][i] for i in range(3))/n,
               severe=(cells[0][2]+cells[2][0])/n,
               b_higher=sum(cells[i][j] for i in range(3) for j in range(i+1,3))/n,
               b_lower=sum(cells[i][j] for i in range(3) for j in range(i))/n)
    for key,weight in [('kappa',lambda i,j: int(i!=j)),
                       ('quadratic_kappa',lambda i,j: (i-j)**2)]:
        observed=sum(weight(i,j)*cells[i][j] for i in range(3) for j in range(3))
        expected=sum(weight(i,j)*left[i]*right[j] for i in range(3) for j in range(3))
        out[key]=1-n*observed/expected if expected else None
    return out


def run():
    return {name:agreement(table) for name,table in FIXTURES.items()}


if __name__ == '__main__':
    import json
    print(json.dumps(run(),indent=2,allow_nan=False))
