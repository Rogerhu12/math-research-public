"""Analytic enclosure of both physical Steiner moments on every time of the degree-ten sphere."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_certify_both_actual_diameters_and_marked_positions_of_the_sphere_after_releasing_its_initial_tenth_degree_profile as end

dy=end.dy
end.kernel=lru_cache(maxsize=32)(end.kernel)
end.fejer_average=lru_cache(maxsize=16)(end.fejer_average)
def frac(x):return arb(x.numerator)/x.denominator

def weights(t,block):
    m=4*t*(1-t);x=8*t-block;e=x**3*(10-15*x+6*x*x)
    knots=[F(0)]*9;knots[block]=1-e;knots[block+1]=e
    return [1-t,t,m,m*(2*t-1),m*m]+knots+[(1-t)**3,t**3,m,t,m]

def mixing(block):
    rows=[]
    for j in range(6):
        z=F(j,5)
        bern=[comb(5,i)*z**i*(1-z)**(5-i) for i in range(6)]
        rows.append(bern+weights((block+z)/8,block))
    for i in range(6):
        rows[i]=[a/rows[i][i] for a in rows[i]]
        for j in range(6):
            if i!=j:rows[j]=[a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
    for i in range(6):assert rows[i][:6]==[int(i==j) for j in range(6)]
    return [r[6:] for r in rows]

def control_nets(world,seed,old):
    axes,ell,_,B=end.native_coefficients(world,seed)
    assert np.array_equal(B,old['mode_matrix']) and np.array_equal(axes,old['axes'])
    n=len(seed['axes']);Z=[arb(0)]*len(B);out=[]
    for a in world['physical']:out.append([dy(float(x)) for x in a]+Z)
    rows=[[dy(float(x)) for x in a] for a in np.vstack((world['corrections'],world['new_polynomial_directions']))]
    for q in world['fold_time_coefficients']:
        rows.append([sum(dy(float(x))*dy(float(y)) for x,y in zip(c,q)) for c in world['fold_guide']])
    for row in rows:
        out.append([arb(0)]*n+[sum(dy(float(x))*y for x,y in zip(b,row) if x) for b in B])
    assert len(out)==19
    raw=[]
    for block in range(8):
        for ws in mixing(block):
            raw.append([sum((frac(w)*v for w,v in zip(ws,column) if w),arb(0)) for column in zip(*out)])
    fields=end.samples(axes,ell,raw).reshape(8,6,32,32,6)
    return fields

def split(B):
    left=[B[0]];right=[B[-1]]
    while len(B)>1:
        B=.5*B[:-1]+.5*B[1:];left.append(B[0]);right.append(B[-1])
    return np.array(left),np.array(right[::-1])

def norms(F,n=64):
    _,_,l,w,h=end.geomlimits(F,n)
    return dy(l)-arb('2e-9'),dy(w)+arb('2e-9'),dy(h)+arb('2e-9')

def analytic_bounds(B,cfg):
    jets=[norms(v) for v in B];l=min(j[0] for j in jets);W=max(j[1] for j in jets);H=max(j[2] for j in jets)
    # Taylor-expand about the nearest real time. Bernstein differences
    # bound every derivative there. The ellipse semiminor bounds distance
    # to the whole real segment, including points past its endpoints.
    diffs=[];tmp=B.copy()
    for k in range(1,6):
        tmp=tmp[1:]-tmp[:-1]
        vals=[norms(v) for v in tmp]
        diffs.append((max(v[1] for v in vals),max(v[2] for v in vals)))
    opts=[]
    for ratio in cfg['ellipse_radii']:
        R=dy(float(ratio));d=(R-1/R)/4
        delta=sum(comb(5,k)*d**k*v[0] for k,v in enumerate(diffs,1))
        hdelta=sum(comb(5,k)*d**k*v[1] for k,v in enumerate(diffs,1))
        if not delta<l/3:continue
        u=l-delta;s=l*l-2*l*delta-delta*delta
        U=W+delta;A=4*arb.pi()*U/u**3
        M=4*arb.pi()*(H+hdelta)*(2+U**2/s)/(2*u**2)
        E=M*M+4*arb.pi()*A
        for degree in range(cfg['min_degree'],cfg['max_degree']+1,2):
            re=4*max(M,E)/(R**degree*(R-1))
            if re<dy(cfg['time_tail']):
                opts.append((degree,-float(R),re,M,E));break
    if not opts:return None
    return min(opts,key=lambda x:(x[0],float(x[2].upper())))

def interpolate_fields(B,x):
    sw=[comb(5,j)*x**j*(1-x)**(5-j) for j in range(6)];v=np.zeros_like(B[0])
    for w,Fj in zip(sw,B):v+=float(w.mid())*Fj
    return v

def time_sample(B,x):
    v=interpolate_fields(B,x)
    _,_,lo,W,H=end.geomlimits(v,96)
    # All original Fourier nodes have 4.6e-16 enclosure and |B_i|<4.
    # At most ten dyadic de Casteljau splits, followed by six nonnegative
    # Bernstein weights and two angular interpolation rows of norm <4.
    # The extra 1e-11 per evaluated spatial component bounds every rounding above.
    lo-=6e-11;W+=6e-11;H+=6e-11
    (a,m),ng,er=end.moments(v,lo,W,H)
    lip=max(np.sqrt(3)/lo**3+3*W/lo**4,(2+W*W/lo**2)/lo**2+
      (2+W*W/lo**2)*H/lo**3+2*np.sqrt(3)*H*(W/lo**4+W**3/lo**6))
    err=4*arb.pi()*dy(1e-11*(1+lip))
    a+=arb(0,1)*err;m+=arb(0,1)*err
    return m,m*m-4*arb.pi()*a

def cheb(v):
    n=len(v)-1;pi=arb.pi()
    return [(1 if k in (0,n) else 2)*sum(x*(pi*j*k/n).cos()/(2 if j in (0,n) else 1) for j,x in enumerate(v))/n for k in range(n+1)]

def bounds(x):return [float(np.nextafter(float(x.lower()),-np.inf)),float(np.nextafter(float(x.upper()),np.inf))]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda f:np.load(next(root.rglob(f)))
    world=get('actual-repaired-focal-and-material-spherical-contact-position.npz')
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('literal-physical-tenth-degree-mode-axes-and-support-basis.npz');raw=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz');frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    S=end.mass.build_samples(seed['axes'],raw['coeff'][[0]])[:,:,0];(a0,m0),_,_=end.price.true_moments(S)
    ref=m0*m0-4*arb.pi()*a0;base=dy(float(bal['offset']))+dy(float(frozen['offset']))+m0/(4*arb.pi())
    previous=root/'prior-certified-prefix'
    rec=dict(reference=bounds(ref),base=bounds(base),ranges=[])
    if previous.is_dir():
        rec=json.loads(next(previous.rglob('complete-time-Chebyshev-enclosures-of-the-two-physical-Steiner-invariants.json')).read_text())
        fields=np.load(next(previous.rglob('degree-five-Bernstein-time-controls-of-the-returned-physical-sphere.npz')))['fields']
        assert fields.shape==(8,6,32,32,6) and rec['ranges'][0]['left']==0
        assert all(a['right']==b['left'] for a,b in zip(rec['ranges'],rec['ranges'][1:]))
    else:fields=control_nets(world,seed,old)
    np.savez_compressed(out/'degree-five-Bernstein-time-controls-of-the-returned-physical-sphere.npz',fields=fields)
    completed=rec['ranges'][-1]['right'] if rec['ranges'] else 0.
    print('START AFTER ALL PREVIOUSLY CERTIFIED TIME',completed,len(rec['ranges']),flush=True)
    def save():(out/'complete-time-Chebyshev-enclosures-of-the-two-physical-Steiner-invariants.json').write_text(json.dumps(rec))
    def work(B,l,h,depth):
        if h<=completed:return
        if l<completed<h:
            u,v=split(B);m=(l+h)/2;work(u,l,m,depth+1);work(v,m,h,depth+1);return
        opts=analytic_bounds(B,cfg)
        if opts is None:
            assert depth<cfg.get('max_depth',9),('time polynomial did not have sufficient complex aperture',l,h)
            u,v=split(B);m=(l+h)/2;work(u,l,m,depth+1);work(v,m,h,depth+1);return
        n,minus,tail,M,E=opts;R=dy(-minus)
        xs=[(1+(arb.pi()*i/n).cos())/2 for i in range(n+1)]
        vals=[time_sample(B,x) for x in xs];cm,ce=[cheb(list(z)) for z in zip(*vals)]
        rec['ranges'].append(dict(left=l,right=h,degree=n,R=-minus,tailM=bounds(4*M/(R**n*(R-1)))[1],tailE=bounds(4*E/(R**n*(R-1)))[1],
            M=[bounds(x) for x in cm],E=[bounds(x) for x in ce]))
        save();print('ALL-ANGLE CONTINUED TIME MOMENTS',l,h,n,-minus,str(tail),flush=True)
    for j,B in enumerate(fields):work(B,j/8,(j+1)/8,0)
    s=rec['ranges']
    assert s[0]['left']==0 and s[-1]['right']==1 and all(i['right']==j['left'] for i,j in zip(s,s[1:]))
    print('CONTINUOUS TIME MOMENTS ON THE ACTUAL FOUR-REPAIR SPHERE',len(s),sum(q['degree']+1 for q in s),flush=True)
if __name__=='__main__':main()
