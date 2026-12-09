"""Price true off-grid focal and ordered-ball witnesses on the new direct torus.

A reported violation uses a lower bound for the actual initial diameter,
not its control-hull upper bound. All final testing points, tangent vectors
and inter-section fractions are exact dyadics; the search is only a locator.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from scipy.spatial import ConvexHull,distance
from flint import arb,ctx
from direct_positive_harmonic_torus import SH,DEN
from registered_harmonic_balanced import points
from geometry import Basis
from certify_complete_areas_and_material_motion import at
from constant_area_parallel_repair import report
S=BSpline.basis_element(np.arange(7.),extrapolate=False)
DY=2**30
def dy(x):return round(float(x)*DY)/DY
def ar(x):
    v=F(float(x));return arb(v.numerator)/v.denominator
def approx(K,q):
    q=np.atleast_2d(q)%1.;xx=q*np.array(SH)
    ii=np.floor(xx).astype(int)
    rr=np.arange(-2,4);i=(ii[:,0,None]+rr)%SH[0];j=(ii[:,1,None]+rr)%SH[1]
    val=K[i[:,:,None],j[:,None,:]].astype(float)/DEN
    x=xx[:,0,None]-ii[:,0,None]-rr+3;y=xx[:,1,None]-ii[:,1,None]-rr+3
    ax=[S(x,nu=k)*SH[0]**k for k in range(3)];ay=[S(y,nu=k)*SH[1]**k for k in range(3)]
    return np.stack([np.einsum('ni,nj,nijc->nc',ax[i],ay[j],val) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
def W(K,j,x):
    a=np.clip(x[0],0.,1.);q=np.array(x[1:]).reshape(-1,2)
    return (1-a)*approx(K[j],q)+a*approx(K[j+1],q)
def foc(K,j,x,vector=False):
    a=W(K,j,x)[0];T=a[1:3];g=T@T.T;N=np.cross(*T);N/=np.linalg.norm(N)
    B=(a[3:]@N)[[0,1,1,2]].reshape(2,2);U=np.linalg.inv(np.linalg.cholesky(g));k,V=np.linalg.eigh(U@B@U.T)
    i=abs(k).argmax()
    return (abs(k[i]),U.T@V[:,i]) if vector else abs(k[i])
def pair(K,j,x):
    p,q=W(K,j,x)
    d=q[0]-p[0];m=np.cross(p[1],p[2]);n=np.linalg.norm(m);l=d@d
    if l<1e-13:return 0.
    return 2*abs(d@m)/(n*l)
def actual(K,j,frac,q,order):
    t=ar(frac);return np.array([(1-t)*x+t*y for x,y in zip(at(K[j],q,DEN,order),at(K[j+1],q,DEN,order))],object)
def cp(x,y):
    return np.array([x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)],object)
def directed(K,j,x,kind):
    a=dy(np.clip(x[0],0,1));q=[dy(z) for z in x[1:3]]
    T=[actual(K,j,a,q,order) for order in ((1,0),(0,1))];N=cp(*T);n=(N@N).sqrt()
    if kind==0:
        u=foc(K,j,[a,*q],True)[1];u/=max(abs(u))
        v=[ar(dy(z)) for z in u]
        H=[actual(K,j,a,q,o) for o in ((2,0),(1,1),(0,2))]
        vv=T[0]*v[0]+T[1]*v[1]
        h=H[0]*(v[0]**2)+H[1]*(2*v[0]*v[1])+H[2]*(v[1]**2)
        val=abs(h@N)/(n*(vv@vv));tail=[dy(z) for z in u]
    else:
        zz=[dy(z) for z in x[3:5]];d=actual(K,j,a,zz,(0,0))-actual(K,j,a,q,(0,0))
        val=2*abs(d@N)/(n*(d@d));tail=zz
    return val.lower(),[j,a,*q,*tail]
def dlower(K):
    q=points((65,71),.406);X=Basis(q,*SH,0).jets(K.astype(float)/DEN)[:,0];ids=ConvexHull(X).vertices
    dist=distance.cdist(X[ids],X[ids]);ii,jj=np.unravel_index(np.argsort(-dist.ravel())[:6],dist.shape)
    def length(a):
        z=approx(K,a.reshape(2,2))[:,0];return np.linalg.norm(z[0]-z[1])
    best=arb(0);coord=[]
    for i,j in zip(ii,jj):
        a=np.r_[q[ids[i]],q[ids[j]]];v=minimize(lambda z:-length(z),a,method='L-BFGS-B',
               bounds=list(zip(a-.06,a+.06)),options={'ftol':2e-13,'gtol':3e-8,'maxiter':55}).x
        aa=[dy(z) for z in v];x=at(K,aa[:2],DEN);y=at(K,aa[2:],DEN)
        d=sum((v-w)**2 for v,w in zip(x,y)).sqrt().lower()
        if d>best:best=d;coord=aa
    return best,coord
def search(K,ts,ht,v,feet):
    d,dc=dlower(K[0]);records=[];selected=[]
    for kind in (0,1):
        key=v[:,2+kind];rank=np.argsort(-key);chosen=[]
        for i in rank:
            if not chosen or min(abs(ht[i]-ht[j]) for j in chosen)>.008:
                chosen.append(i)
            if len(chosen)==18:break
        rec=[];seen=set()
        for i in chosen:
            k=np.clip(np.searchsorted(ts,ht[i],side='right')-1,0,len(ts)-2)
            init=feet[i,2] if kind==0 else feet[i,3:5].reshape(-1)
            for j in (k-1,k,k+1):
                if j<0 or j>=len(ts)-1:continue
                own=(ht[i]-ts[j])/(ts[j+1]-ts[j]);own=np.clip(own,0.,1.);own=own*own*(3-2*own)
                x=np.r_[own,init];hash0=(j,*np.round(init*500).astype(int))
                if hash0 in seen:continue
                seen.add(hash0)
                fun=foc if kind==0 else pair
                if kind==1 and np.linalg.norm((init[:2]-init[2:]+.5)%1-.5)<.0005:continue
                z=minimize(lambda z:-fun(K,j,z),x,method='L-BFGS-B',bounds=[(0.,1.)]+list(zip(init-.052,init+.052)),
                    options={'maxiter':48,'ftol':4e-13,'gtol':3e-7}).x
                if kind==1:
                    dz=W(K,j,z)
                    if np.linalg.norm(dz[0,0]-dz[1,0])<2e-5:continue
                rec.append((fun(K,j,z),j,z))
        cert=arb(0);lab=[]
        for _,j,z in sorted(rec,key=lambda r:-r[0])[:8]:
            value,location=directed(K,j,z,kind)
            if value>cert:cert=value;lab=location
        result=(d*cert/10).lower()
        records.append(str(result));selected.append(lab)
    return dict(actual_initial_chord=str(d),initial_material=dc,
                directed_Dlow_over_ten_times_contacts=records,material_fraction_and_ray=selected,
                excluded_by_actual_required_reach=any(arb(x)>1 for x in records))
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'direct_periodic_harmonic_material_cartesian_torus_with_two_integrable_world_corrections.npz')
    sec=np.load(p/'actual_full_harmonic_torus_eight_world_directions_and_one_globally_positive_common_tensor.npz')
    j=int(sec['selected']);scale,num=f['lambdas'][j];K=f['controls']+(num*f['raw_direction'][scale]+128)//256
    prices=sec['prices'];amps=sec['amplitude']
    err=np.maximum(1.-prices[:,:,0].min(1),prices[:,:,1].max(1)-1.)
    geom=np.max(prices[:,:,2:4],axis=(1,2));mac=sec['macro'][:,:2].min(1)
    score=err+14*np.maximum(0.,geom-1.)+20*np.maximum(0.,.302-mac)
    selected=int(1+np.argmin(score[1:]));out=[]
    for pos in (0,selected):
        KK=K+(int(amps[pos])*sec['world_increment']+128)//256
        info=search(KK,f['time'],sec['checks'],prices[pos],sec['feet'][pos])
        info['amplitude']=int(amps[pos]);out.append(info)
        print('dyadic actual-diameter off-grid contact witnesses',info,flush=True)
    report(o,'between_site_true_contact_prices_at_the_actual_new_initial_chord.json',dict(cases=out))
if __name__=='__main__':main()
