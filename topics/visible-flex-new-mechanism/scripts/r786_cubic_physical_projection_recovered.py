"""R786 independent reconstruction. Cubic K2/K3 from actual world-coordinate Fourier six-jets."""
from fractions import Fraction
import gzip
import json

from r734_true_dyadic_tail import I, ZERO, ONE, monotone_trans
from r745_true_valley_enclosure import iv
from r759_projective_two_valley_20261128 import digest
from r780_true_valley_modes import dec
from r689_continuous_native_field_balls_20261128 import unball


Z = (ZERO, ZERO)


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def product(a, b):
    return a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]


def conjugate(z):
    return z[0], -z[1]


def derivative(series):
    return {n:(-n*z[1], n*z[0]) for n,z in series.items() if n}


def first_jet(pairs, r, w):
    def vector(radial):
        H, V = {}, {}
        for j,(f,fp) in pairs.items():
            u = -w*fp if radial else w*(r*fp-j*j*f)/(j*j-1)
            z = fp if radial else f
            for sign in (-1,1):
                n = sign*j
                H[1+n] = plus(H.get(1+n,Z), (ZERO, u*(sign-ONE/j)/2))
                V[n] = (ZERO,sign*z/2)
        return H,V
    D,Dr = vector(False),vector(True)
    return Dr,tuple(map(derivative,D)),tuple(map(derivative,Dr))


def dot_at(n, left, right):
    """Re(H conj G) has the two conjugate-reversed terms, including at n<0."""
    h,z = left
    g,y = right
    def hh(k):
        val = Z
        for l,x in h.items():
            t = g.get(l-k)
            if t is not None:
                val = plus(val,product(x,conjugate(t)))
        return val
    u,v = plus(hh(n),conjugate(hh(-n)))
    result = (u/2,v/2)
    for l,x in z.items():
        t = y.get(n-l)
        if t is not None:
            result = plus(result,product(x,t))
    return result


def read_vec(row):
    return tuple({int(k):(I(*v[0]),I(*v[1])) for k,v in part.items()} for part in row)


def cubic(r,w,pairs,Pr,Pt,Prt):
    Dr,Dt,Drt = first_jet(pairs,r,w)
    out = {}
    for j,(f,fp) in pairs.items():
        A = -2*dot_at(j,Dr,Pr)[1]
        B = -2*(dot_at(j,Dr,Pt)[0] + dot_at(j,Dt,Pr)[0])
        prod = 2*dot_at(j,Dt,Pt)[1]
        C = -prod/r
        Cr = -2*(dot_at(j,Drt,Pt)[1]+dot_at(j,Dt,Prt)[1])/r + prod/(r*r)
        N = r*Cr-C-r*A-j*B
        out[j] = (j*j-1)*f*A/r + (fp/r-f/(r*r))*N
    return out


def center_cell(rec, member, path):
    key,length,sha = member
    raw = (path/(key+'.json.gz')).read_bytes()
    if len(raw)!=length or digest(raw)!=sha:
        raise ValueError('Changed original six member '+key)
    obj = json.loads(gzip.decompress(raw))
    if (obj['true_radial_interval']!=[rec['l'],rec['r']] or
        not obj['horizontal_as_x_plus_i_y'] or obj['coefficient']!='epsilon^2' or
        obj['material_angle']!='original phi' or
        not all(v['period_contains_zero'] and v['all_coefficients_contain_zero']
                for v in obj['radial_angular_derivative_crosscheck'])):
        raise ValueError('Invalid original material six at '+key)
    six = obj['actual_cartesian_six']
    if len(six)!=6:
        raise ValueError('Incomplete original physical six.')
    r,w = I(*rec['rad']),I(*rec['w'])
    pairs = {j:tuple(I(*v) for v in rec['low'][str(j)]) for j in (2,3)}
    terms = cubic(r,w,pairs,*(read_vec(six[i]) for i in (1,2,4)))
    dr = iv(Fraction(rec['r'])-Fraction(rec['l']))
    if dr.lo<=0:
        raise ValueError('Cubic integration requires increasing physical r.')
    return {str(j):(dr*k).bounds() for j,k in terms.items()}


def design(K, cert, ends):
    if (not cert['strict_interior'] or not cert['unique_for_each_fixed_true_cut_pair'] or
        cert['common_projective_axes']!=[1,1]):
        raise ValueError('Genuine R759 common double-root chart required.')
    J = [[dec(unball(v)) for v in row] for row in cert['full_derivative_wrt_physical_valleys']]
    rc = I('.145')
    sc = I('.56')/monotone_trans(1-I('.56')**2,'sqrt')
    rhs = [rc*sc*K[j]/dec(unball(ends[j][-1]['end'][1]))**2 for j in (2,3)]
    ((a,b),(c,d)) = J
    det = a*d-b*c
    if not det.distance_from_zero():
        # The archived contraction is an independent certified inverse for this same matrix.
        B = [[dec(unball(v)) for v in row] for row in cert['fixed_preconditioner']]
        br = [sum((p*q for p,q in zip(row,rhs)),ZERO) for row in B]
        q = max(dec(unball(v)).hi for v in cert['infinity_contraction_bounds'])
        if q>=1:
            raise ArithmeticError('The original R759 inverse norm bound is unresolved.')
        rad = (I(max(v.norm() for v in br))/(1-I(q))).hi
        from r734_true_dyadic_tail import sym
        answer = [sym(rad),sym(rad)]
        for _ in range(12):
            C = [[int(i==k)-sum((B[i][m]*J[m][k] for m in range(2)),ZERO)
                  for k in range(2)] for i in range(2)]
            from r772_paid_true_ray import inter
            answer = [inter(answer[i],br[i]+sum((C[i][k]*answer[k] for k in range(2)),ZERO)) for i in range(2)]
    else:
        answer = [(d*rhs[0]-b*rhs[1])/det,(a*rhs[1]-c*rhs[0])/det]
    return dict(K={str(j):K[j].bounds() for j in (2,3)},response=[v.bounds() for v in answer],
                true_J=[[v.bounds() for v in row] for row in J],J_determinant=det.bounds(),
                original_real_amplitudes=[1,1],fixed_original_g_compatibility_excluded=any(
                    K[j].distance_from_zero()>0 for j in (2,3)))
