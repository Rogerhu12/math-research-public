"""Define an entire Cartesian polynomial cap with exact physical shared two-jets against the accepted prefix tensor."""
import argparse
from fractions import Fraction as Q
import json,math
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import eval_jacobi,roots_legendre
from regular_cap_darboux import METRIC,R,W,digest,write

F=lambda x:Q.from_float(float(x))
def accumulate(row,j,v):
    while len(row)<=j:row.append(Q(0))
    row[j]+=v
def jacobi(row,m,j,c,cutoff=False):
    # Unnormalized x^m P_j^(0,m)(2*x²-1), multiplied by 1-x² when requested.
    for k in range(j+1):
        pre=math.comb(j,k)*math.comb(j+m,j-k)*c
        for u in range(j-k+1):
            p=m+2*(k+u);term=pre*math.comb(j-k,u)*(-1)**(j-k-u)
            accumulate(row,p,term)
            if cutoff:accumulate(row,p+2,-term)
def endpoint(poly):
    return [sum(poly),sum(p*a for p,a in enumerate(poly)),sum(p*(p-1)*a for p,a in enumerate(poly))]
def target(tensor,*,radius=R):
    R=radius
    with np.load(tensor) as z:
        if 'alpha_jets' in z and not np.all(z['alpha_jets'][...,-1]==0):
            raise ValueError('The protected analytic term must have zero value and first two derivatives at the Cartesian seam')
        J=z['jets'][:,:,-1];odd=z['odd'].tolist();even=z['even'].tolist();rr=z['radius_jets']
        rate,acc=F(rr[1,0,-1]),F(rr[2,0,-1])
        assert acc==0 and rate<0
        tags=[[(0,m) for m in odd],[(1,m) for m in odd],[(2,0),*[(2,m) for m in even]]]
        ret={}
        for k,tag in enumerate(sum(tags,[])):
            v,vs,vss=map(F,J[:,k]);vr=vs/rate;vrr=(vss-acc*vr)/rate**2
            ret[tag]=(v,F(R)*vr,F(R)**2*vrr)
    return ret,rate,acc
def read_base(tensor,capstate,disk,nb,Mxy,*,radius=R,slope=W,metric_sha=METRIC):
    R=radius
    q,rate,acc=target(tensor,radius=R)
    with np.load(capstate) as z:
        assert z['metric'].item()==metric_sha
        b=z['b'].copy();H=z['H'].copy()
    modes=np.arange(1,max(Mxy,max(m for ax,m in q if ax<2))+1,2)
    with np.load(disk) as z:
        x=z['r']/R;assert x[0]==0 and x[-1]==1
        if 'xy_projected' in z:
            if z['cap'].item()!=digest(capstate) or z['metric'].item()!=metric_sha or not np.array_equal(z['xy_modes'][:len(modes)],modes):
                raise ValueError('Projected Cartesian development differs from the source cap or spectrum')
            initial=z['xy_projected'][:,:len(x),:len(modes)].copy()
        else:
            X=z['X'];ft=2*np.fft.rfft(X[:,:,:2],axis=1)/X.shape[1]
            initial=np.stack([ft[:,modes,0].real,-ft[:,modes,1].imag],axis=0)
    align=[1 if initial[k,-1,0]*float(q[k,1][0])>=0 else -1 for k in (0,1)]
    if align[0]*align[1]!=1:raise ValueError('Unexpected horizontal orientation')
    fit=np.zeros((2,len(modes),nb))
    nodes,weights=roots_legendre(max(150,nb+len(modes)+50));s=(1+nodes)/2;rw=weights/2
    for k in range(2):
        signal=initial[k]*align[k];signal[:,0]-=align[k]*R*x
        sample=CubicSpline(np.r_[-x[:0:-1],x],np.r_[-signal[:0:-1],signal],axis=0)(np.sqrt(s))
        for i,m in enumerate(modes):
            xp=s**(m/2)
            for j in range(nb):fit[k,i,j]=(m+2*j+1)*np.sum(rw*xp*eval_jacobi(j,0,m,nodes)*sample[:,i])
    # These coefficients define a new finite representative. The boundary correction below uses every tensor mode.
    fit[abs(fit)<2e-16]=0.
    return modes,fit,align,b,H
def polynomials(tensor,capstate,base,*,radius=R,slope=W,metric_sha=METRIC):
    R,W=radius,slope
    q,rate,acc=target(tensor,radius=R)
    with np.load(capstate) as z:
        assert z['metric'].item()==metric_sha
        b=z['b'];H=z['H']
    with np.load(base) as z:
        fit=z['fit'];modes=z['odd'];align=z['align'];L=int(z['localization_order'])
        assert z['tensor'].item()==digest(tensor) and z['cap_state'].item()==digest(capstate) and z['metric'].item()==metric_sha
    polys={};R0,W0=F(R),F(W)
    for k in range(2):
        for i,m0 in enumerate(modes):
            m=int(m0);row=[];polys[k,m]=row
            if m==1:accumulate(row,1,int(align[k])*R0)
            for j,v in enumerate(fit[k,i]):
                if v:jacobi(row,m,j,F(v))
    for i,Hm in enumerate(H):
        m=2*i;row=[];polys[2,m]=row
        if i==0:
            # Reflect the native up-height to put it in the upper shoulder coordinate frame.
            accumulate(row,0,q[2,0][0]+R0*W0*Q(11,16))
            for p,v in [(2,Q(15,16)),(4,Q(-5,16)),(6,Q(1,16))]:accumulate(row,p,-R0*W0*v)
        if Hm:accumulate(row,m,-F(Hm))
        for j,v in enumerate(b[i]):
            if v:jacobi(row,m,j,-F(float(v)*math.sqrt(m+2*j+1)),True)
    zero=(Q(0),Q(0),Q(0))
    for tag in q:
        if tag not in polys:polys[tag]=[]
    corrections=[]
    for tag,row in polys.items():
        desired=q.get(tag,zero);old=endpoint(row);e=[v-u for v,u in zip(desired,old)]
        corrections.append([float(v) for v in e]);power=tag[1]+2*L
        d0=e[0];d1=(power*d0-e[1])/2
        d2=(e[2]-power*(power-1)*d0+2*(2*power+1)*d1)/8
        for j,v in enumerate([d0+d1+d2,-d1-2*d2,d2]):accumulate(row,power+2*j,v)
        if tuple(endpoint(row))!=tuple(desired):raise ValueError('Inexact common physical two-jet')
        while row and not row[-1]:row.pop()
        if any(row[p] for p in range(len(row)) if p<tag[1] or (p-tag[1])%2):raise ValueError('Polar Cartesian smoothness violated')
    return polys,dict(exact_common_cartesian_twojet=True,rate=str(rate),accel=str(acc),modes=len(polys),highest_power=max(map(len,polys.values()))-1,
        baseline_rim_errors=np.max(abs(np.asarray(corrections)),axis=0).tolist(),basis_sha256=digest(base))
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['tensor','capstate','disk','out']:p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--order',type=int,default=8);p.add_argument('--radial',type=int,default=22);p.add_argument('--angular',type=int,default=97)
    p.add_argument('--config',type=Path,help='Source physical metric used by the actual nonlinear cap field')
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    physical=dict(radius=R,slope=W,metric_sha=METRIC)
    if a.config:
        from regular_cap_factory import RegularDiskMetric
        spec=RegularDiskMetric.read(a.config,digest(a.config))
        physical=dict(radius=spec.radius,slope=spec.slope,metric_sha=spec.sha256)
    m,fit,align,b,H=read_base(a.tensor,a.capstate,a.disk,a.radial,a.angular,**physical)
    base=a.out/'cartesian-cap-basis.npz'
    np.savez_compressed(base,fit=fit,odd=m,align=np.asarray(align),localization_order=a.order,
        tensor=digest(a.tensor),cap_state=digest(a.capstate),source_disk=digest(a.disk),metric=physical['metric_sha'])
    polys,ret=polynomials(a.tensor,a.capstate,base,**physical)
    ret.update(tensor_sha256=digest(a.tensor),cap_state_sha256=digest(a.capstate),source_disk_sha256=digest(a.disk),
              degree=a.radial,localization=a.order,upper_bump=bool(np.max(abs(fit))>0))
    write(a.out/'definition.json',ret);print(json.dumps(ret))
if __name__=='__main__':main()
