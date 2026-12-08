"""All-time explicit bi-Lipschitz, Hessian, normalization and reach bounds for the actual B1 field."""
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import json
import math
import time
import numpy as np
import r940_certify_the_repaired_torus_initial_diameter_and_both_physical_curvature_contacts_using_its_complete_ambient_maps as domain
strict=domain.first;A=strict.A
Q=10**6


def exact_weights(z,n):
    return [F(math.comb(n,k))*z**k*(1-z)**(n-k) for k in range(n+1)]


def tangent_table(field):
    P=strict.phys.body.control(field);den=strict.phys.body.D
    indices=[];weights=[]
    for n,origin,base_grid in ((79,F(1,8),96),(43,F(0),32)):
        x=[base_grid*(F(i,n)+origin) for i in range(n)];ix=[int(y)%base_grid for y in x]
        indices.append(ix);w={}
        for d in (4,5):
            exact=[exact_weights(y-int(y),d) for y in x]
            if any(sum(row)!=1 or min(row)<0 for row in exact):raise ArithmeticError('nonconvex Bernstein weights')
            a=np.array(exact,dtype=float)
            if any(abs(F.from_float(v)-u)>F(1,2**51) for row,erow in zip(a,exact) for v,u in zip(row,erow)):
                raise ArithmeticError('Bernstein basis rounding')
            w[d]=a
        weights.append(w)
    sel=P[np.asarray(indices[0])[:,None],np.asarray(indices[1])[None,:]]
    data=[]
    for j,native in enumerate((96,32)):
        d=np.diff(sel,axis=2+j);mx=int(abs(d).max());w=float(mx)*5*native/den
        if mx>=2**52 or w>195:raise ArithmeticError('tangent coordinate extent')
        # Two exact nonnegative Bernstein factors converted to nearest binary64 (error <=2^-51),
        # at most 36 triple products/sums, exact integer controls below 2^52. This
        # uniform component bound dominates the whole dot and derivative scaling.
        err=1e-11*(1+w)
        a=np.einsum('ai,abijd,bj->abd',weights[0][4 if j==0 else 5],d.astype(float),weights[1][5 if j==0 else 4],optimize=True)*(5*native/den)
        if err>=.49/Q:raise ArithmeticError('grid enclosure too narrow')
        q=np.rint(a*Q).astype(np.int64).reshape(-1,3)
        if abs(q).max()>200*Q:raise ArithmeticError('cross product range')
        data.append(q)
    return data


def area_upper(tables):
    res=[]
    for (a,b),(c,d) in zip(tables,tables[1:]):
        m=max(abs(y).max() for y in (a,b,c,d));err=int(4*m+2)
        # All three quadratic time-Bernstein cross coefficients have denominator 2Q^2.
        x=2*np.cross(a,b);y=np.cross(a,d)+np.cross(c,b);z=2*np.cross(c,d)
        total=0
        for values in zip(x,y,z):
            largest=max(sum((abs(int(w))+2*err)**2 for w in v) for v in values)
            total+=math.isqrt(largest)+1
        res.append(F(total,2*len(a)*Q*Q))
    return res


def hi(x):return domain.upper(x,10**10)
def lo(x):return domain.lower(x,10**10)
def norm(x):return sum(a*a for a in x).sqrt()
def abssum(x):return sum(abs(a) for a in x)
def maxar(x):return A(max(hi(y) for y in x))
def localmax(z,a,b,fun):
    return maxar([fun(strict.blend(z,a)),fun(strict.blend(z,b))])


def main():
    tic=time.monotonic();ctx.prec=128;m=strict.driver.World();film=m.m.film
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    cert=json.loads(next(Path('full-dia').rglob('all-initial-pairs-and-two-exact-focal-contact-enclosures.json')).read_text())
    if F(cert['initial_diameter_upper'])!=F(18967,2000):raise ArithmeticError('wrong initial body')
    p=z['controls'];c=film.old;v=m.initial[:,:strict.film.NW];orig=film.body.parent
    if len(v[0])!=32 or len(p[0])!=66 or strict.film.NW!=32:raise ValueError('wrong differentiated world')
    # exp terms refer to true analytic Gaussians including their binary widths.
    w1=A(F(165,100))+arb(0,1e-14);w2=A(F(142,100))+arb(0,1e-14)
    widths=[A(F(31 if i%2==0 else 72,100))+arb(0,1e-14) for i in range(60)]
    e=(arb(1)).exp()
    if not arb(1)/e.sqrt()<A(F(607,1000)):raise ArithmeticError('radial gradient bound')
    root=((arb(33)).sqrt()-1)/2
    if not (1+5*root/2+root*root/2)*(-root/2).exp()<3:raise ArithmeticError('quadratic Hess supremum')
    if not 3/e.sqrt()+((3/e)**3).sqrt()<3:raise ArithmeticError('linear Hess supremum')
    area=area_upper([tangent_table(j) for j in film.body.J])
    tp=sorted(set(F(i,k-1) for k in (48,len(orig),len(c),len(v),len(p)) for i in range(k)))
    rwork=A(F(18967,20000));r0=A(F(948,1000));rows=[]
    for a,b in zip(tp,tp[1:]):
        affine=localmax(orig,a,b,lambda q:norm(q)*A(F(1,10**6)))
        affine_delta=affine.exp()-1;al=localmax(c,a,b,lambda q:abs(q[-1]))
        g1=affine_delta*al+localmax(c,a,b,lambda q:A(F(607,1000))/w1*abssum(q[:64:2])+abssum(q[1:64:2]))
        h1=localmax(c,a,b,lambda q:abssum(q[:64:2])/(w1*w1)+3*abssum(q[1:64:2])/w1)
        g2=localmax(v,a,b,lambda q:sum(norm(q[i:i+2]) for i in range(0,32,2)));h2=3*g2/w2
        g3=localmax(p,a,b,lambda q:abssum(q[-6:])+A(F(607,1000))*sum(abs(ww*z) for ww,z in zip(widths,q[:-6])))
        h3=localmax(p,a,b,lambda q:3*abssum(q[:-6]))
        if not all(x<1 for x in (g1,g2,g3)):raise ArithmeticError('ambient map not a global contraction perturbation')
        def trans(r,g,H):return (1-g)**2/(H+(1+g)/r)
        ar=area[min(int(47*a),46)]
        sc=(A(F(233334319,10**6))-A(F(1,10**12))).sqrt()/((1+g1)*(1+g2)*A(ar).sqrt())
        rr=trans(sc*trans(trans(r0,g1,h1),g2,h2),g3,h3)
        rows.append(dict(interval=[str(a),str(b)],deriv=[str(hi(y)) for y in (g1,g2,g3)],
                hessian=[str(hi(y)) for y in (h1,h2,h3)],raw_quadrature_upper=str(ar),scale_lower=str(lo(sc)),
                complete_reach_lower=str(lo(rr)),similarity_upper=str(hi(rwork/rr))))
    rmin=min(F(x['complete_reach_lower']) for x in rows);peak=max(F(x['similarity_upper']) for x in rows)
    out=dict(phase_intervals=len(rows),full_reach_lower=str(rmin),global_similarity_upper=str(max(F(1),peak)),
         max_raw_quadrature_upper=str(max(area)),complete_scale_lower=str(min(F(x['scale_lower']) for x in rows)),
         initial_work_radius='18967/20000',initial_diameter_upper='18967/2000',seconds=time.monotonic()-tic)
    Path('all-time-physical-torus-map-bounds-and-least-guaranteed-similarity.json').write_text(json.dumps(dict(summary=out,intervals=rows)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
