"""Cover the complete continuous moving sphere with outward two-jet and normal-tube inequalities."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_bound_the_pole_regular_cartesian_two_jets_of_a_spindle_movie_in_its_rotating_horizontal_frame as h

I=h.I
ctx.prec=190
MODES=(0,2,4,6,8,10,12)
FIELDS=[(n,j) for n in MODES for j in range(3 if n else 2)]


def radial_harmonics(profile,net,a,b,time_level):
    # First bound the value and both actual y derivatives of every spline.
    K=[h.split_time(d.hull(0),time_level) for d in net] # each has shape (number of time boxes,20)
    t=h.arb_interval(h.A(a).sqrt().union(h.A(b).sqrt()))
    w0=h.A(1-b).sqrt();w1=h.A(1-a).sqrt()
    W=[h.arb_interval((w0**j).union(w1**j)) for j in range(16)]
    base=profile.radial(a,b);height=h.arb_interval(profile.top)
    rows=[];offset=0
    def jet(i):
        return K[0][:,i],2*t*K[1][:,i],2*K[1][:,i]+4*t.sq()*K[2][:,i]
    def vertical(c):
        v,d,e=c
        return t*v,v+t*d,2*d+t*e
    for n in MODES:
        if n==0:
            radial=tuple(u+v for u,v in zip(base,jet(offset)))
            vertical0=vertical(jet(offset+1))
            z=(height*t+vertical0[0],height+vertical0[1],vertical0[2])
            rows.append((n,[(1,h.coefficients(1,radial,t,W))],h.coefficients(0,z,t,W)))
            offset+=2
        else:
            planes=[(-1,h.coefficients(n-1,jet(offset),t,W)),(1,h.coefficients(n+1,jet(offset+1),t,W))]
            rows.append((n,planes,h.coefficients(n,vertical(jet(offset+2)),t,W)))
            offset+=3
    return rows


def select(a,indices):
    return a if a.l.ndim==0 else a[indices]


def evaluate(rows,ti,ai,angle_ranges):
    jets=[[I(np.zeros(len(ti))) for coord in range(3)] for slot in range(6)]
    for k,(n,planes,vertical) in enumerate(rows):
        co,si=[q[ai] for q in angle_ranges[k]]
        for slot,parts in enumerate(jets):
            angular=slot in (2,4)
            radial=-si if angular else co
            tang=co if angular else si
            parts[2]=parts[2]+radial*select(vertical[slot],ti)
            for sign,plane in planes:
                value=select(plane[slot],ti)
                parts[0]=parts[0]+radial*value
                parts[1]=parts[1]+sign*tang*value
    return jets


def dot(a,b):return sum((x*y for x,y in zip(a,b)),I(0))
def norm2(a):return sum((x.sq() for x in a),I(0))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def gates(jets,r):
    X,P,U,V,M,W=jets
    C=cross(U,P);area=norm2(C).sqrt()
    rr=h.arb_interval(h.A(r));B=h.arb_interval(h.A(1/r))
    radial=dot(C,X)-rr*area
    s=B*area;g=(norm2(P),dot(P,U),norm2(U));k=[dot(C,hess) for hess in (V,M,W)]
    margins=[radial.l,area.l]
    for sign in (-1,1):
        a,b,c=[s*e+sign*f for e,f in zip(g,k)]
        margins.extend([a.l,c.l,(a*c-b.sq()).l])
    m=np.minimum.reduce(margins)
    return np.isfinite(m)&(m>0),m


def branch_net(net):
    h0=[h.halves(d) for d in net]
    return tuple(v[0] for v in h0),tuple(v[1] for v in h0)


def expand(pairs):
    return [(2*t+i,2*j+k) for t,j in pairs for i in range(2) for k in range(2)]


def read(cfg):
    with np.load(cfg['layer']) as data:
        if tuple(data['modes'])!=MODES:raise ValueError('unrecognized angular basis')
        knots=[Q(float(x)) for x in data['knots']]
        Cs=np.stack([h.cert.complete_controls(knots,c) for c in data['coef']],axis=1)
        mats=h.time_matrices(data['t'])
        world=data['positions'];slices=data['q'];angles=data['phi']
    powers=[0 if (n//2)%2 else 1 for n,k in FIELDS]
    if max(knots.count(v) for v in set(knots) if 0<v<1)>3:
        raise ValueError('interior spline multiplicity loses two spatial derivatives')
    return knots,Cs,mats,powers,world,slices,angles


def witness(cfg,profile,K,C,world,q,az):
    from bisect import bisect_right
    rawnorm=np.linalg.norm(world,axis=-1)
    if len(rawnorm.shape)!=2 or rawnorm.shape!=(len(q),len(az)):
        raise ValueError(('unexpected saved moving world layout',world.shape,q.shape,az.shape))
    i,j=np.unravel_index(np.argmax(rawnorm),rawnorm.shape)
    t=Q(float(np.sin(q[i])));y=t*t;phi=Q(float(az[j]))
    v=min(len(K)-7,bisect_right(K,y)-1)
    cv=h.cert.blossom(K,C[:,2,:],v,[y]*5)
    A=h.A;w=A(1-y).sqrt();rows=h.cert.unpack(cv,A(t),w)
    U,V,Z=h.cert.combine(rows,[((A(phi)*n).cos(),(A(phi)*n).sin()) for n in MODES])
    rad=profile.radial(y,y)[0]
    baseR=h.arb_interval(w)*rad
    xx=baseR+h.arb_interval(U);yy=h.arb_interval(V);zz=h.arb_interval(profile.top*A(t)+Z)
    norm=(xx.sq()+yy.sq()+zz.sq()).sqrt()
    gap=norm-h.arb_interval(h.A(Q(str(cfg['diameter_upper'])))/2)
    return dict(radius_lower=float(norm.l),Hausdorff_lower=float(gap.l),point=[str(t),str(phi)],
                saved_site_error=float(abs(rawnorm[i,j]-norm.l)))


def run(cfg,out):
    out.mkdir(exist_ok=True)
    K,C,mats,powers,world,q,az=read(cfg)
    profile=h.Profile(cfg);r=Q(str(cfg['radius']))
    marked=witness(cfg,profile,K,C,world,q,az)
    (out/'antipodal-witness.json').write_text(json.dumps(marked)+'\n')
    print('DIRECTED_TRUE_ANTIPODAL_WITNESS',marked,flush=True)
    Nt=cfg['start_time_power'];Na=cfg['start_angle_power'];levels=cfg['levels']
    ledger=[dict(checked=0,passed=0,previously_paid=0,min_positive=None) for _ in range(levels)]
    undecided=[];paid=Q(0);cells=[]
    for spanj in range(5,len(K)-6):
        l,rgt=K[spanj:spanj+2]
        if rgt==l:continue
        net=h.span_controls(K,C,spanj,mats,powers)
        pairs=[(s,j) for s in range(2**Nt) for j in range(2**Na)]
        stack=[(0,0,net,pairs)]
        spanpaid=Q(0)
        while stack:
            level,ri,sub,existing=stack.pop()
            a=l+(rgt-l)*ri/2**level;b=l+(rgt-l)*(ri+1)/2**level
            nt=2**(Nt+level);na=2**(Na+level)
            rows=radial_harmonics(profile,sub,a,b,Nt+level)
            tval,aval=np.array(existing,dtype=int).T
            data=evaluate(rows,tval,aval,h.angles(na))
            mask,m=gates(data,r)
            number=int(mask.sum());rec=ledger[level];rec['checked']+=len(mask);rec['passed']+=number
            if number:
                current=float(m[mask].min());old=rec['min_positive']
                rec['min_positive']=current if old is None else min(old,current)
                spanpaid+=(b-a)*number/(nt*na)
            miss=[x for x,ok in zip(existing,mask) if not ok]
            if not miss:continue
            if level+1==levels:
                undecided.extend((spanj,level,ri,s,j) for s,j in miss)
            else:
                left,right=branch_net(sub)
                active=expand(miss)
                stack.append((level+1,2*ri+1,right,active))
                stack.append((level+1,2*ri,left,active))
        paid+=spanpaid;cells.append([spanj,str(spanpaid),str(rgt-l)])
        if len(cells)%8==0:print('APPLIED_NEW_TUBE_BOXES',len(cells),float(paid),len(undecided),flush=True)
    unvol=sum(((K[j+1]-K[j])/2**(3*d+Nt+Na) for j,d,k,t,a in undecided),Q(0))
    if paid+unvol!=1:raise ArithmeticError('box ledger does not cover the whole parameter domain exactly')
    np.savez_compressed(out/'unresolved-boxes.npz',boxes=np.array(undecided,dtype=np.int32).reshape(-1,5))
    data=dict(certified_all=bool(paid==1),radius=str(r),accepted_fraction=str(paid),accepted_fraction_float=float(paid),
              unresolved=len(undecided),residual_volume=str(unvol),ledger=ledger,spans=cells,actual_unmarked_witness=marked)
    (out/'certificate.json').write_text(json.dumps(data,indent=2)+'\n')
    print('ACTUAL_WHOLE_DOMAIN',json.dumps({k:v for k,v in data.items() if k!='spans'}),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
