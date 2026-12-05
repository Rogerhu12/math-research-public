"""Propagate individual support ranges through compact spatially supported affine partitions."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r939_enclose_the_unregistered_diameter_and_the_same_endpoint_spindle_displacements_without_a_prior_normal_tube as initial

Q=1<<20
def f(x):return F.from_float(float(x))
def av(p):
    p=F(p);return arb(p.numerator)/p.denominator
def ceiling(p):
    return -((-p.numerator)//p.denominator)
def box(v):
    v=np.array(v,dtype=object)
    return tuple(np.array([int(fn(p*Q)) for p in v.ravel()],dtype=np.int64).reshape(v.shape)
                 for fn in (lambda p:p.numerator//p.denominator,ceiling))

def dotbox(d,b):
    lo,hi=b
    assert max(abs(d).max(),abs(lo).max()/Q,abs(hi).max()/Q)<512
    return np.maximum(d,0)@hi+np.minimum(d,0)@lo,np.maximum(d,0)@lo+np.minimum(d,0)@hi

def norm_upper(hi,lo):
    m=np.maximum(abs(hi),abs(lo))
    if m.max()>1<<28:raise OverflowError('fixed point norm')
    a=np.square(m).sum(axis=-1)
    q=np.sqrt(a.astype(float)).astype(np.int64)
    q+=q*q<a
    if np.any(q*q<a):raise ArithmeticError('integer upper norm')
    return q

def cmul(n,r):
    # Multiply each nonnegative fixed-point numerator by a positive rational, round upward.
    if r<0 or np.min(n)<0:raise ValueError('positive multiplier required')
    # A single rational upper endpoint with denominator Q keeps all products below 2^62.
    a=ceiling(r*Q)
    if int(np.max(n))*a>2**62:raise OverflowError('support product')
    return (n*a+Q-1)//Q

def physical(row,co):
    vec=np.vectorize(f,otypes=[object])
    D=vec(row[13:]).reshape(3,3);co=vec(co);a,b,n=D
    A=co[3]*np.outer(a,a)+co[4]*np.outer(b,b)+co[5]*(np.outer(a,b)+np.outer(b,a))/2+co[6]*np.outer(n,a)+co[7]*np.outer(n,b)
    return co[:3]@D,A

def bounds_at_time(h,d,sites,coeff,t):
    H=h.copy();dn=norm_upper(d*Q,d*Q);maxshift=F(0)
    for site,co in zip(sites,coeff):
        if int(site[0])!=t:continue
        b,A=physical(site,co);r=f(site[1])
        c=list(map(f,site[4:7] if t==0 else site[10:13]))
        b_hi,_=dotbox(d,box(b));cb,_=dotbox(d,box(np.array(c)+b))
        upper,lower=dotbox(d,box(A))
        a1=norm_upper(upper,lower);a2=norm_upper(upper+d*Q,lower+d*Q)
        # The first bound restricts the source to the whole old body as well.
        # For the second the source is in its site's compact ball.
        bound=np.minimum(h+b_hi+cmul(a1,r),cb+cmul(a2,r))
        H=np.maximum(H,bound)
        bn=av(sum(v*v for v in b)).sqrt()
        an=av(sum(v*v for v in A.ravel())).sqrt()
        v=bn+av(r)*an;p=F(ceiling(f(float(v.upper()))*Q)+1,Q)
        assert v<av(p);maxshift=max(maxshift,p)
    return H,maxshift

def run(cfg,out):
    ctx.prec=140;z=np.load('input/movie-0.npz')
    # Recover directional information omitted by the original scalar certificate.
    B,_,l,m=initial.raw_controls(z,0)
    vertices=[initial.ffcloud(B,144)]
    for side in (-1,1):
        full,_,err,_=initial.cap_points(z,0,side,24,96,26);vertices.append(np.array(full,np.int64))
        assert err<av(F('.002742334'))
    D=initial.dirnet(16);dirs=np.vstack((D,-D));V=np.vstack(vertices)
    H=np.full(len(dirs),-2**60,dtype=np.int64)
    assert abs(V).max()<16*initial.POS
    for j in range(0,len(V),1200):
        H=np.maximum(H,(V[j:j+1200]@dirs.T).max(axis=0))
    assert initial.POS%Q==0 or Q%initial.POS==0
    if initial.POS>=Q:
        den=initial.POS//Q;H=-((-H)//den)
    else:H*=Q//initial.POS
    # All true first-frame images through 475003 are in the same support envelope.
    delta=F('.002742334')+F('.00030')+F('.000840001')+F('.004958469')
    H+=cmul(norm_upper(dirs*Q,dirs*Q),delta)
    support0=H.copy();shift=[];out1=F('8.359179845')
    for st in range(cfg['stages']):
        with np.load(f'part/used-{st}.npz') as w:sites=w['sites'];coeff=w['coefficients']
        H,s0=bounds_at_time(H,dirs,sites,coeff,0)
        _,s1=bounds_at_time(support0,dirs,sites,coeff,1)
        shift.append([str(av(s0)),str(av(s1))]);out1-=2*s1
    width=H[:len(D)]+H[len(D):]
    norm2=(D*D).sum(axis=1)
    upper=max(F(int(x)**2,int(y)*Q*Q) for x,y in zip(width,norm2))
    D0=av(upper/F(511,512)).sqrt()
    E=(av(out1)-D0)/2;mat=F('2.288903163')
    np.savez_compressed(out/'signed-initial-support.npz',directions=dirs,upper=H,original=support0,Q=Q)
    rec=dict(parent=cfg['source_run'],first_frame_xyz_motion_ceiling=shift,initial_upper=str(D0),final_lower=str(av(out1)),
        hausdorff_lower=str(E),material_lower=str(av(mat)),material_margin=str(av(mat)-3*D0/10),
        largest_integer_support_increase=int((H-support0).max()),fixed_point_scale=Q,directions=len(dirs))
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('LOCAL_SUPPORT_TRANSFER',json.dumps(rec),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
