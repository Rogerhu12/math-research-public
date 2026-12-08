"""Bound the circumferential normal curvature on the complete positive entrance over the weak circular seat."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib,json,sys
import numpy as np
from flint import arb,ctx
ctx.prec=224


def check_file(root,name):
    files=list(root.rglob(name))
    if len(files)!=1:raise ValueError((name,files))
    return files[0]


def ar(v):
    if isinstance(v,F):return arb(v.numerator)/v.denominator
    return arb(v)


def spline(c,k,p,x,i):
    z=list(c[i-p:i+1])
    for j in range(1,p+1):
        for h in range(p,j-1,-1):
            lo=k[i+h-p];hi=k[i+1+h-j]
            lam=(x-lo)/(hi-lo)
            z[h]=z[h-1]+lam*(z[h]-z[h-1])
    return z[p]


def bernstein(c,k,i):
    deg=5;lo=k[i];hi=k[i+1]
    mat=[]
    for j in range(deg+1):
        t=F(j,deg);row=[comb(deg,h)*(1-t)**(deg-h)*t**h for h in range(deg+1)]
        mat.append(row+[spline(c,k,deg,lo+(hi-lo)*t,i)])
    for j in range(deg+1):
        choose=next(q for q in range(j,deg+1) if mat[q][j])
        mat[j],mat[choose]=mat[choose],mat[j]
        v=mat[j][j];mat[j]=[b/v for b in mat[j]]
        for q in range(deg+1):
            if q!=j:
                v=mat[q][j];mat[q]=[x-v*y for x,y in zip(mat[q],mat[j])]
    return [row[-1] for row in mat]


def split(c):
    lo=[];hi=[]
    while c:
        lo.append(c[0]);hi.append(c[-1]);c=[(a+b)/2 for a,b in zip(c,c[1:])]
    return lo,hi[::-1]


def subcells(a,b,c,k,d):
    if d==0:
        yield a,b,c,k
        return
    mid=(a+b)/2
    l,h=split(c);kl,kh=split(k)
    yield from subcells(mid,b,h,kh,d-1)
    yield from subcells(a,mid,l,kl,d-1)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    f=check_file(root,cfg['parent_member'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['member_sha256']
    with np.load(f) as z:
        c=[F(float(v)) for v in z['W_coefficients']];k=[F(float(v)) for v in z['W_knots']]
        af=ar(F(float(z['numerical_Af'])));R=[ar(F(float(v))) for v in np.array(z['R_bounds']).ravel()]
    assert len(set(c[-4:]))==1 and c[-1]>0
    rt=ar(c[-1]).sqrt();pi=arb.pi();a=ar(F(31,10))
    # Buffer both spellings of the radius at roundoff scale. The exact literal
    # normalization sqrt(W/W(1)) is included, as is the supplied radius enclosure.
    rhi=max([v.upper() for v in R]+[rt.upper()])+ar(F(1,10**12))
    rlo=min([v.lower() for v in R]+[rt.lower()])-ar(F(1,10**12))
    curve=[F(619,1000),F(95,100),F(1,2),F(1,4),F(1,8)]
    state={str(r):dict(q=ar(F(1,300)).upper(),length=arb(0),coarse=arb(0),worst=None,failed=False) for r in curve}
    count=0;positive=True;end=None
    for i in range(len(c)-1,4,-1):
        lo=k[i];hi=k[i+1];W=bernstein(c,k,i)
        K=[-20*(W[j+2]-2*W[j+1]+W[j])/(hi-lo)**2 for j in range(4)]
        for aa,bb,wb,kb in subcells(lo,hi,W,K,9):
            if min(kb)<0:positive=False;end=float(bb);break
            count+=1
            wl=ar(min(wb));wu=ar(max(wb))
            if not wl>0:raise ValueError('positive radius lost')
            jl=wl.sqrt()/rhi;ju=wu.sqrt()/rlo
            dl=af*ar(bb-aa)/(2*pi*wl.sqrt());dh=dl.upper()
            klo=(2*pi*pi/af**2*ar(min(kb))).lower()
            kend=(2*pi*pi/af**2*ar(kb[0])).lower()
            jend=(ar(wb[0]).sqrt()/rhi).lower()
            for r in curve:
                st=state[str(r)]
                if st['failed']:continue
                rr=ar(r);ce=1/rr
                st['length']=(st['length']+dh).upper()
                st['coarse']=(st['coarse']+dh/jl.sqrt()).upper()
                barrier=(jl*rr*klo).lower()
                u=(st['q']-barrier).upper()
                if u<0:u=arb(0)
                st['q']=(barrier+(u.sqrt()+pi/(2*a)*(ce/jl).sqrt()*dh)**2).upper()
                req=(jend*rr*kend).lower()
                coarse=((ar(F(1,300)).sqrt()+pi/(2*a*rr.sqrt())*st['coarse'])**2).upper()
                gap=(req-st['q']).lower()
                rec=dict(x=float(aa),meridian_upper=float(st['length']),J_lower=float(jend),K_lower=float(kend),
                         required_mean_lower=float(req),mean_upper=float(st['q']),margin_lower=float(gap),
                         explicit_mean_upper=float(coarse))
                if st['worst'] is None or rec['margin_lower']>st['worst']['margin_lower']:st['worst']=rec
                if gap>0:st['failed']=True
            if all(v['failed'] for v in state.values()):break
        if not positive or all(v['failed'] for v in state.values()):break
    record=dict(exact_binary_member_sha256=cfg['member_sha256'],positive_prefix_cells=count,
                first_unproved_cell_outer_coordinate=end,radius_bounds=[float(rlo),float(rhi)],
                results={r:dict(contradiction=z['failed'],witness=z['worst']) for r,z in state.items()})
    print('DIRECTED_WHOLE_WEAK_SEAT_POSITIVE_COMPONENT_CURVATURE_MASS',json.dumps(record),flush=True)
    (out/'positive-entrance-mean-curvature-mass-witnesses.json').write_text(json.dumps(record))


if __name__=='__main__':main()
