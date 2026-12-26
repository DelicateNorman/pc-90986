"""Exact finite stress tests for the analytic argument. Python 3.9+, no packages."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def pursuit():
    # On a unit step the target moves linearly at speed at most 1, then jumps.
    # The pursuer hits and sticks or moves by one. A jump changes only the target.
    count = 0
    active = 0
    failures = {}
    for rates in product((-1, 0, 1), repeat=4):
        for jumps in product((-3, -1, 0, 3), repeat=3):
            h = 0
            ends = []
            for i, rate in enumerate(rates):
                h += rate
                ends.append(h)
                if i < 3:
                    h += jumps[i]
            cap = max(ends[i] + i + 1 for i in (2, 3))
            for y0 in range(-6, 7):
                count += 1
                y = [y0]
                for stop in ends:
                    y.append(max(y[-1]-1, min(stop, y[-1]+1)))
                gates = (max(jumps) <= 0, y[2]-y[0] < 2, y[4]+4 > y[2]+2)
                verdict = (y[4]+4 == cap)
                if all(gates):
                    assert verdict
                    active += 1
                elif sum(gates) == 2 and not verdict:
                    failures.setdefault(gates.index(False), (rates, jumps, y0))
    assert sorted(failures) == [0, 1, 2]
    print('pursuit profiles with starts:', count, 'passing all hypotheses:', active)
    for i, name in enumerate(('one-sided target bound', 'first strict gate', 'second strict gate')):
        print('failure without', name, '(rates, jumps, start):', failures[i])


def absolute_integral(a, b):
    if a*b >= 0:
        return (abs(a)+abs(b))/2
    return (a*a+b*b)/(2*abs(b-a))


def profiles():
    # Take L=k for k unit cells. Integrate the slope on each cell exactly.
    count = equality = odd = 0
    for k in range(1, 11):
        for signs in product((-1, 1), repeat=k):
            count += 1
            x = [0]
            for r in signs:
                x.append(x[-1]+r)
            offset = F(sum(x[:-1])+sum(x[1:]), 2*k)
            x = [r-offset for r in x]
            pairs = list(zip(x, x[1:]))
            assert sum(a+b for a, b in pairs) == 0
            e = sum(a*a+a*b+b*b for a, b in pairs)/6
            norm = 2*sum(absolute_integral(a, b) for a, b in pairs)
            # Generate the projected subgroup by finite closure.
            changes = [j for j in range(1, k) if signs[j-1] != signs[j]]
            orbit = {0}
            while True:
                nxt = orbit | {(i+j) % k for i in orbit for j in changes}
                if nxt == orbit:
                    break
                orbit = nxt
            n = len(orbit)
            assert n == k//gcd(k, *changes)
            odd += n % 2
            assert 24*n*n*e >= k**3
            assert 2*n*norm >= k*k
            assert (24*n*n*e == k**3) == (2*n*norm == k*k) == (n == len(changes)+1)
            equality += (24*n*n*e == k**3)
            if k == 1:
                # Exclude a parity restriction and either doubled lower bound.
                assert n == 1 and 12*n*n*e < k**3 and n*norm < k*k
    print('curvature profiles:',count,'odd subgroup order:',odd,'joint equality:',equality)


def folded_waves():
    h = 32
    trials = 0
    bad_single = bad_long = None
    for a in range(1, h//2):
        for y in range(1, h):
            for signs in product((-1, 1), repeat=3):
                def signed_sum(radius, both=True):
                    return sum(signs[j+1]*signs[1] for j in (-1,0,1)
                               for u in ((a,h-a) if both else (a,))
                               if abs(y-j*h-u) <= radius)
                own = min(abs(y-a), abs(y-h+a))
                outside = min(y+a, h+a-y)
                assert own < min(outside, h) and signed_sum(own)>0
                for radius in range(h):
                    assert signed_sum(radius) >= 0
                    trials += 1
                    if bad_single is None and signed_sum(radius,False)<0:
                        bad_single = (a, y, signs, radius)
                if bad_long is None and signed_sum(h)<0:
                    bad_long = (a, y, signs, h)
    assert bad_single and bad_long
    print('wave sign sums checked:', trials)
    print('negative sum omitting reflected points (a,y,signs,radius):',bad_single)
    print('negative sum allowing radius h at the exceptional lag:',bad_long)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    pursuit()
    profiles()
    folded_waves()
