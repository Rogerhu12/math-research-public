"""Consume actual R734 accepted projective lines, reduced cells and original leaves.

The only new interval transfer here is the strict *fraction* of an archived
leaf needed at a requested physical radius. Both enclosing directions are
retained. Exact prescribed finite R764 radii are interpreted as rationals.
Run scientific evaluations only through the parent public Actions entry.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

from r726_closed_spinor_fourier import public
from r734_true_dyadic_tail import (
    I, D, B, L0, ONE, ZERO, HALF, MID, profile,
    interval_step, monotone_trans, positive_power
)


FINGERPRINT = '49974e9a223b472eae325e552d99c16880a2fb2d4dd98147e04af31141d24eb6'
REFERENCE = Q(11, 50)
RATIOS = {-1: Q(15, 44), 1: Q(1)}
BASE_LENGTH = Q(1, 512)
UNIT = (ONE, ZERO, ZERO, ONE)


def original_positive_rows(directory):
    """Verify just the two bound R734 members of the completed R745 receiver archive."""
    folder = Path(directory)
    names = (
        ('r734-original-final.json',144011,'a220b21fab92536d5a50bedc6d69b43c301b2eeda9827bdacadf663b2313134c'),
        ('r734-original-tail.jsonl',7643515,'4db22d7323c1ba41df6ad28bfb5c8fd5bc1f81f738050b97b6d472c5afccd2cc'),
    )
    buffers = []
    for name, size, expected in names:
        data = (folder/name).read_bytes()
        if len(data) != size or hashlib.sha256(data).hexdigest() != expected:
            raise ValueError('Incorrect original paid R734 member '+name)
        buffers.append(data)
    final = json.loads(buffers[0])
    rows = {}
    for line in buffers[1].splitlines():
        entry = json.loads(line)
        key = entry['key']
        if entry['scientific_fingerprint'] != FINGERPRINT or key in rows:
            raise ValueError('Original R734 paid row identity or uniqueness failed.')
        rows[key] = entry['value']['data']
    if final['source_fingerprint'] != FINGERPRINT or len(rows) != final['paid_units']:
        raise ValueError('The original natural terminal and paid count disagree.')
    return final, rows.__getitem__


def into_interval(x):
    return I(x.numerator)/x.denominator


def values(seq):
    return tuple(I(*entry) for entry in seq)


def matvec(matrix, vector):
    a, b, c, d = matrix
    x, y = vector
    return a*x+b*y, c*x+d*y


def reverse(matrix):
    # A continuous trace-zero segment has det one. The final reduced cell
    # has det 16, owing solely to the dyadic Z rescaling.
    a, b, c, d = matrix
    return d, -b, -c, a


def inter(a, b):
    return I(max(a.lo, b.lo), min(a.hi, b.hi))


def radial_seams(length):
    delta = length/REFERENCE
    return (Q(1,2), (1+delta)/2, Q(1,2)+delta, Q(3,4)-delta,
            Q(3,4)+delta, 1-delta, 1-delta/2, Q(1))


def slope_and_speed(t, length, side):
    l, u = into_interval(length), into_interval(t)
    delta = l/B
    h = profile(u, delta)
    def derivative(z):
        if z.hi <= 0 or z.lo >= 1:
            return ZERO
        s = I(max(D(0), z.lo), min(D(1), z.hi))
        return 30*s**2*(1-s)**2
    ht = (-derivative((u-HALF-delta/2)/(delta/2))/delta
          +derivative((u-MID+delta)/(2*delta))/(2*delta)
          -derivative((u-1+delta)/(delta/2))/delta)
    x = l*u
    w = x**5/(32*positive_power(x**2/256,h))
    wp = -side*w*((5-2*h)/x+ht*monotone_trans(256/x**2,'ln')/l)
    return w, wp


class StableRay:
    """One stable line, normalized by f=1 at the positive cell-zero outer edge.

    completed is the verified original scientific FINAL; paid(key) returns
    its original JSONL unit data after the parent verified the member digest.
    once(key,compute) durably stores a new JSON unit and its wall cost.
    Counters are logical accesses. Upstream files can be loaded once and reused.
    """
    def __init__(self, completed, paid, once, side, mode):
        public()
        if side not in RATIOS or mode not in (2,3):
            raise ValueError('Expected one genuine side and spherical material mode 2 or 3.')
        if completed['source_fingerprint'] != FINGERPRINT:
            raise ValueError('Wrong original R734 scientific source.')
        self.first = 0
        self.paid, self.once, self.side, self.mode = paid, once, side, mode
        name = ('inner' if side == -1 else 'outer')+str(mode)
        result = completed['completed_modes'][name]
        if result['kind'] != 'certified_tail_port':
            raise ValueError('The requested original true line did not close.')
        self.lines = {r['cell']: r for r in result['paid_outer_lines']}
        self.cone = result['asymptotic_cone']
        self.nstar = self.cone['cone_index']
        if set(self.lines) != set(range(self.nstar)):
            raise ValueError('Incomplete original sequence of whole-cell rays.')
        self.prefix = 'side'+str(side)+'_m'+str(mode)+'_n'
        self.count = dict(accepted_source_units=0, original_reduced_cells=0,
                          original_complete_leaves=0, original_prefixes=0)
        self.data, self.gauge = {}, {}
        line = self.line(0)
        start_radius = B-side*L0
        self.gauge[0] = (B/start_radius)**(mode**2)/line[0]

    def key(self, n):
        return self.prefix+str(n)

    def line(self, n):
        if n == self.nstar:
            raw = values(self.cone['asymptotic_line'])
            ref = 0 if raw[0].distance_from_zero() > raw[1].distance_from_zero() else 1
            return tuple(ONE if i == ref else x/raw[ref] for i,x in enumerate(raw))
        if n not in self.data:
            key = self.key(n)+'_accepted_line'
            actual = self.paid(key)
            if actual != self.lines[n]:
                raise ValueError('A paid projective line differs from its scientific FINAL.')
            self.data[n] = values(actual['line'])
            self.count['accepted_source_units'] += 1
        return self.data[n]

    def normalized_state(self, n):
        for i in range(max(self.gauge),n):
            p = self.line(i)
            axis = next(j for j in (0,1) if p[j].lo == p[j].hi == 1)
            deeper = self.line(i+1)
            depth = self.lines[i]['depth']
            m = values(self.paid(self.key(i)+'_depth'+str(depth)+'_complete'))
            self.count['original_reduced_cells'] += 1
            outer = matvec(reverse(m), deeper)
            self.gauge[i+1] = 16*self.gauge[i]/outer[axis]
        return tuple(self.gauge[n]*x for x in self.line(n))

    def full_leaf(self, n, part, depth, index):
        base = self.key(n)+f'_p{part}_h{depth}_i{index}'
        original = self.paid(base)
        if original is None:
            original = self.paid(base+'_adaptive_children')
        self.count['original_complete_leaves'] += 1
        return values(original)

    def fraction(self, n, left, right, kind):
        # left and right are exact normalized mother coordinates strictly
        # inside one archived leaf (one endpoint may be its original edge).
        def unit(a,b):
            ident = self.key(n)+f'_new_fraction_{a.numerator}_{a.denominator}_{b.numerator}_{b.denominator}'
            length = L0/(2**n)
            def compute():
                m = interval_step(self.mode,length,into_interval(a),into_interval(b),kind,self.side)
                return None if m is None else [z.bounds() for z in m]
            v = self.once(ident,compute)
            if v is not None:
                return values(v)
            middle = (a+b)/2
            return multiply(unit(a,middle),unit(middle,b))
        return unit(left,right)

    def at(self, radius):
        """Two independent enclosures, their intersection and all true physical 0/1/2 jets.

        Stored rows are intervals for the exact infinite line, not a different
        central ray independently launched at each cell. The caller can use
        their centers as observations and retain the widths for refinement.
        """
        public()
        r = radius if isinstance(radius,Q) else Q(radius)
        rho = RATIOS[self.side]
        x = self.side*(REFERENCE-r/rho)
        n, length = self.first, BASE_LENGTH*(2**(-self.first))
        if not 0 < x <= length:
            raise ValueError('The true archived dyadic interior is required.')
        while x <= length/2:
            length /= 2
            n += 1
        if n >= self.nstar:
            raise ValueError('Beyond archived finite lines. Use a separately recorded infinite cone bound.')
        t = x/length
        depth = self.lines[n]['depth']
        pieces, count = radial_seams(length), 2**depth
        kinds = ('seam','change','low','change','high','change','seam')
        coarse = self.normalized_state(n)
        inner = self.normalized_state(n+1)
        inner = (inner[0],inner[1]/16)
        if t == 1:
            right, left = coarse, coarse
        else:
            part = next(i for i in range(7) if pieces[i] <= t < pieces[i+1])
            a, b = pieces[part:part+2]
            unit = (b-a)/count
            ix = int((t-a)//unit)
            low, high = a+ix*unit, a+(ix+1)*unit
            # The paid prefix goes from the outer edge of this cell to 'high'.
            if ix+1 < count:
                prefix = self.key(n)+f'_depth{depth}_p{part}_i{ix+1}_outward_prefix'
            elif part < 6:
                prefix = self.key(n)+f'_depth{depth}_p{part+1}_i0_outward_prefix'
            else:
                prefix = None
            if prefix:
                self.count['original_prefixes'] += 1
            right = matvec(values(self.paid(prefix)),coarse) if prefix else coarse
            if t == low:
                right = matvec(self.full_leaf(n,part,depth,ix),right)
            else:
                right = matvec(self.fraction(n,t,high,kinds[part]),right)
            left = inner
            for s in range(part+1):
                for j in range(count if s < part else ix):
                    left = matvec(reverse(self.full_leaf(n,s,depth,j)),left)
            if t != low:
                left = matvec(reverse(self.fraction(n,low,t,kinds[part])),left)
        F,Z = (inter(y,z) for y,z in zip(left,right))
        wm, wpm = slope_and_speed(t,length,self.side)
        rb, l, k = into_interval(r/rho), into_interval(length), self.mode**2
        f = (rb/B)**k*F
        y = self.side*(B/rb)**k*l**4*Z/32
        fp = k*f/rb+y/wm
        fpp = -(wpm/wm)*(y/wm)
        real_rho = into_interval(rho)
        return dict(radius=[str(r.numerator),str(r.denominator)],n=n,mode=self.mode,
                    side=self.side,normalization='physical f(cell 0 outer edge)=1',
                    from_inner_FZ=[z.bounds() for z in left],from_outer_FZ=[z.bounds() for z in right],
                    FZ=[F.bounds(),Z.bounds()],slope=[wm.bounds(),(wpm/real_rho).bounds()],
                    f_0_1_2=[f.bounds(),(fp/real_rho).bounds(),(fpp/(real_rho**2)).bounds()])


def multiply(a,b):
    x,y=matvec(a,(b[0],b[2]))
    z,w=matvec(a,(b[1],b[3]))
    return x,z,y,w
