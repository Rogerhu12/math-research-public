"""Give both Hu caps literal opposed endpoint marks and prove the marked lower bounds over O(3)."""
from fractions import Fraction as Q
from pathlib import Path
import json
import math
import sys

import numpy as np
import r940_correct_all_registered_hu_time_sections_with_independent_cartesian_cap_fields_after_the_true_pose_fit as fitted

disks=fitted.disks
shared=fitted.shared
DEN=2**36
LIMIT=Q(1343977,1000000)
EPS=Q(1,10**12)


def four_matrix(x,y,sign):
    x=list(x);x[2]*=sign
    d=[a-b for a,b in zip(x,y)];s=[a+b for a,b in zip(x,y)]
    cross=[s[(i+1)%3]*d[(i+2)%3]-s[(i+2)%3]*d[(i+1)%3] for i in range(3)]
    sn=sum(a*a for a in s)
    H=[[sum(a*a for a in d),*cross]]
    for i in range(3):
        H.append([cross[i],*[sn*(i==j)-s[i]*s[j]+d[i]*d[j] for j in range(3)]])
    return H


def hard_point(j):
    # Machin bounds 3.14159265358979323846 < pi < 3.14159265358979323847.
    # Verify pi independently with two alternating arctangent series below.
    i=j%32;q,h=divmod(i,8);t=Q(h,16)*Q(314159265358979323846,10**20)
    cs=sum((-1)**k*t**(2*k)/math.factorial(2*k) for k in range(17))
    sn=sum((-1)**k*t**(2*k+1)/math.factorial(2*k+1) for k in range(17))
    cs,sn=[(cs,sn),(-sn,cs),(-cs,-sn),(sn,-cs)][q]
    den=2**50;cs=Q(round(cs*den),den);sn=Q(round(sn*den),den)
    radius=Q(106,100) if j<32 else Q(135,100)
    return (radius*cs,radius*sn,Q(315,1000) if j<32 else Q(0))


def check_pi():
    def interval(a):
        s=sum((-1)**k*Q(1,(2*k+1)*a**(2*k+1)) for k in range(22))
        return s,s+Q(1,45*a**45)
    a,b=interval(5);c,d=interval(239)
    lo=Q(314159265358979323846,10**20)
    if not lo<16*a-4*d<16*b-4*c<lo+Q(1,10**20):
        raise ArithmeticError('Machin enclosure')
    # Argument error, Taylor remainder on [0,1.4], and dyadic rounding.
    err=Q(1,10**20)+Q(7,5)**34/math.factorial(34)+Q(1,2**51)
    if 2*Q(135,100)*err>EPS:raise ArithmeticError('hard point approximation')


def certify(A,B,w,sign):
    m=[[Q(0) for _ in range(4)] for _ in range(4)]
    w=np.rint(np.maximum(w,0.)*2**43).astype(np.int64)
    total=int(w.sum())
    if total<=0:raise ArithmeticError('empty normalized weight')
    for x,y,wi in zip(A,B,w):
        if not wi:continue
        h=four_matrix(x,y,sign);p=Q(int(wi),total)
        for i in range(4):
            for j in range(4):m[i][j]+=p*h[i][j]
    mf=np.asarray(m,float);v=math.sqrt(max(0.,np.linalg.eigvalsh(mf)[0]))
    floor=Q(math.floor(v*10**7)-1,10**7)
    mat=[r.copy() for r in m];pivs=[]
    for i in range(4):mat[i][i]-=floor**2
    for k in range(4):
        pivot=mat[k][k]
        if pivot<=0:raise ArithmeticError('rational four-dimensional lower bound failed')
        pivs.append(str(pivot))
        for i in range(k+1,4):
            for j in range(k+1,4):mat[i][j]-=mat[i][k]*mat[k][j]/pivot
    return dict(sign=sign,integer_weights=w.tolist(),weight_sum=total,ldl_pivots=pivs,
                squared_matrix_floor=str(floor),true_lower=str(floor-2*EPS))


def material_distance(x,y):
    dr=abs(x[0]-y[0]);a=abs(x[1]-y[1])
    return max(dr,min(a,1-a))


def select(r,nu,initial,final):
    cand=np.flatnonzero(np.repeat((r>.016)&(r<1.046),nu))
    x,y=shared.marks(initial[cand],final[cand])
    weights=[shared.make_weights(x,y,sg,138) for sg in (1,-1)]
    allids=[int(i) for i in np.flatnonzero(np.maximum.reduce(weights)[:len(cand)]>1.e-10)]
    def location(i):
        ir,iu=divmod(int(cand[i]),nu)
        return Q.from_float(float(r[ir])),Q(iu,nu)
    ordered=sorted(allids,key=lambda i:-max(w[i] for w in weights))
    best=None
    for spacing in (Q(1,125),Q(1,300),Q(1,800),Q(1,4000),Q(0)):
        ids=[]
        for i in ordered:
            if all(material_distance(location(i),location(j))>spacing for j in ids):ids.append(i)
        if not ids:continue
        ids=np.asarray(ids);part=np.r_[ids,np.arange(len(cand),len(x))]
        xs=x[part];ys=y[part]
        w=[shared.make_weights(xs,ys,sg,220) for sg in (1,-1)]
        val=[shared.signed_rms(xs,ys,sg,q) for sg,q in zip((1,-1),w)]
        if best is None or min(val)>min(best[4]):best=(ids,xs,ys,w,val)
        if min(val)>.812:break
    ids,xs,ys,w,val=best;cent=[location(i) for i in ids];soft=len(ids)
    A=[];B=[];patches=[]
    for i,(r0,u0) in enumerate(cent):
        x=tuple(Q(round(DEN*v),DEN) for v in xs[i]);y=tuple(Q(round(DEN*v),DEN) for v in ys[i])
        a=min([Q(1,125),r0/3,(Q(106,100)-r0)/3]+[material_distance((r0,u0),c)/3 for j,c in enumerate(cent) if j!=i])
        rad=Q(1,8)
        while sum(v*v for v in x)>(LIMIT-rad)**2 and rad>Q(1,8192):rad/=2
        if a<=0 or sum(v*v for v in x)>(LIMIT-rad)**2:raise ArithmeticError('initial soft diameter allocation')
        A.append(x);B.append(y)
        patches.append(dict(r=str(r0),u=str(u0),halfwidth=str(a),saturation=str(rad),
                        p=[int(v*DEN) for v in x],q=[int(v*DEN) for v in y],id=int(cand[ids[i]])))
    for i,p in enumerate(patches):
        for j in range(i):
            if Q(p['halfwidth'])+Q(patches[j]['halfwidth'])>=material_distance(cent[i],cent[j]):
                raise ArithmeticError('overlapping literal mark disks')
    for j in range(64):
        v=hard_point(j);A.append(v);B.append(v)
    proof=[certify(A,B,ww,sg) for ww,sg in zip(w,(1,-1))]
    return patches,proof,val


def patched(z,starts,ends,r,nu,patches,t):
    out=z.copy();r0=np.repeat(r,nu);u=np.tile(np.arange(nu)/nu,len(r))
    max_patch_change=0.;saturated=0
    for p in patches:
        src=p['id'];a=float(Q(p['halfwidth']));dr=r0-float(Q(p['r']))
        du=(u-float(Q(p['u']))+.5)%1.-.5
        i=np.flatnonzero((abs(dr)<a)&(abs(du)<a))
        def cut(v,axis):
            j=np.zeros((6,len(i)));val=v[i]/a
            j[0]=val**2;j[axis]=2*val/a;j[3 if axis==1 else 5]=2/a**2
            if axis==2:j[2]/=2*np.pi;j[5]/=(2*np.pi)**2
            return disks.cutoff(j)
        w=disks.actual.mul(cut(dr,1),cut(du,2))
        center=z[0,src];clock=t*t*(3-2*t)
        delta=(1-clock)*(np.array(p['p'])/DEN-starts[src])+clock*(np.array(p['q'])/DEN-ends[src])
        dist=z[:,i,:].copy();dist[0]-=center;R=float(Q(p['saturation']))
        j=sum(disks.actual.mul(dist[:,:,k],dist[:,:,k]) for k in range(3))/R**2
        sat=disks.cutoff(j);saturated+=int(np.count_nonzero(j[0]>.25))
        sat[0]-=1.
        for k in range(3):
            v=disks.actual.mul(sat,dist[:,:,k]);v[0]+=delta[k];add=disks.actual.mul(w,v)
            out[:,i,k]+=add;max_patch_change=max(max_patch_change,float(np.max(abs(add[0]))))
        if (t==0. or t==1.) and np.max(abs(out[0,src]-np.array(p['p' if t==0. else 'q'])/DEN))>2.e-14:
            raise ArithmeticError('endpoint interpolation')
    return out,max_patch_change,saturated


def run(c,parent,make,geom,saved):
    check_pi()
    world,tags,knots,prior=fitted.restore(parent,make,c['tube'])
    hist=json.loads(next(parent.rglob('independent-time-cartesian-hu-field-coefficients-and-their-shared-initial-metric.json')).read_text())
    row=min(hist['independent'],key=lambda v:v['merit']);co=np.array(row['coefficients'])
    if not np.any(co):raise ValueError('need the changed initial and terminal sections')
    rr=np.unique(np.r_[[v[0] for v in tags],np.asarray(c['Plate'].SPANS).ravel(),saved,np.linspace(.0014,1.058,68),np.linspace(.00111,1.059,101)])
    hot=[max(prior['sections'],key=lambda a:a[k])['t'] for k in ('gram','focal','ordinary','opposite','rim')]
    tt=np.unique(np.r_[fitted.TIME,hot,knots,.47*knots[:-1]+.53*knots[1:]])
    nu=192;Z,r=world(211,nu,rr,tt);P=fitted.basis(r,nu)
    for t in Z:Z[t]=fitted.registered_world(Z[t],P,t,co)
    xs=Z[0.][0];ys=Z[1.][0];ps,cert,val=select(r,nu,xs,ys)
    out=c['out']/'exact-endpoint-hu-pairs-and-the-two-rational-rigid-motion-matrices.json'
    payload=dict(denominator=DEN,patches=ps,proper_and_improper=cert,floating_check=val,sections=[])
    def save():
        q=out.with_suffix('.partial');q.write_text(json.dumps(payload,separators=(',',':')));q.replace(out)
    save();print('RATIONAL SIGNED HU MARKS AND DISJOINT MATERIAL DISKS',len(ps),[a['true_lower'] for a in cert],flush=True)
    ref,_,_=patched(Z[0.],xs,ys,r,nu,ps,0.)
    for t,z in Z.items():
        zz,err,count=patched(z,xs,ys,r,nu,ps,t)
        v=disks.measures(zz,ref,r,nu,c['tube'],c['flag'],t==1.)
        v.update(t=float(t),max_actual_patch_displacement=err,saturated=count);payload['sections'].append(v);save()
    print('ACTUAL LITERAL DYADIC HU WORLD',fitted.angular.peaks(payload['sections']),
          max(s['max_actual_patch_displacement'] for s in payload['sections']),flush=True)
    if any(Q(a['true_lower'])<=Q(810777,10**6) for a in cert):raise ArithmeticError('literal marks fall short of the required diameter fraction')
    return payload


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,p,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)
