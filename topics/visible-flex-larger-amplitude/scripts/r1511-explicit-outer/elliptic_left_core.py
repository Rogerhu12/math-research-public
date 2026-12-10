"""Actual regular polar words from two finite elliptic logarithmic-slope layers.
The selection uses the original core states and full true radial normalization.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.optimize import least_squares
from scipy.linalg import expm
import regular_left_core as root
J=np.array([2,3]);M=J*J;R=root.rl;ref=root.target;tr=ref/np.linalg.norm(ref,axis=1)[:,None]
width=.055
def step(t):
    t=np.clip(t,0,1);a=np.zeros(np.shape(t));ok=(t>0)&(t<1)
    x=t[ok];z=-1/x+1/(1-x);a[ok]=np.where(z>=0,1/(1+np.exp(-abs(z))),np.exp(-abs(z))/(1+np.exp(-abs(z))));a[t>=1]=1
    return a
def A(j,k):return np.array([[0.,1.],[j*j*k,1-k]])
def const(j,k,t):
    a=A(j,k);d=(1-k)/2;B=a-d*np.eye(2);z=d*d+j*j*k
    if z>0:
        s=np.sqrt(z);return np.exp(d*t)*(np.cosh(s*t)*np.eye(2)+np.sinh(s*t)*B/s)
    s=np.sqrt(-z);return np.exp(d*t)*(np.cos(s*t)*np.eye(2)+np.sin(s*t)*B/s)
def transition(j,kf,duration,dense=False):
    res=solve_ivp(lambda x,y:(A(j,float(kf(x)))@y.reshape(2,2)).ravel(),(0,duration),np.eye(2).ravel(),method='DOP853',
        rtol=(1.8e-13 if dense else 3e-12),atol=1e-14,max_step=duration/21,dense_output=dense)
    assert res.success
    return res.sol if dense else res.y[:,-1].reshape(2,2)
def blend(a,b):
    return lambda x:a+(b-a)*step(np.asarray(x/width))
def finalk(p,x):
    y=np.asarray(x)-.009;xx,v=root.ex.sol(y);r0=R/.6*np.exp(y);original=(xx*xx-root.A)*(r0/v)**2
    t=step(np.asarray(x/.0065));return (1-t)*p+t*original
class Pair:
    def __init__(self,ka,kb,p,shield):
        self.ka=ka;self.kb=kb;self.p=p;self.sh=shield
        self.pre=[];self.mid=[];self.target=[]
        for j,t in zip(J,tr):
            a=transition(j,blend(1,ka),width)@np.array([1.,j])
            self.pre.append(a);self.mid.append(transition(j,blend(ka,kb),width))
            f=transition(j,lambda x:finalk(p,x),.009);h=transition(j,blend(kb,p),width)
            v=np.linalg.solve(h,const(j,p,-shield)@np.linalg.solve(f,t))
            self.target.append(v/np.linalg.norm(v))
    def f(self,t,jac=False):
        out=[];der=[]
        for j,a,b,target in zip(J,self.pre,self.mid,self.target):
            P=const(j,self.ka,t[0]);Q=const(j,self.kb,t[1]);y=Q@b@P@a;norm=np.linalg.norm(y);u=y/norm
            perp=np.array([-target[1],target[0]]);v=u@perp;out.append(v)
            if jac:
                dy=np.column_stack([Q@b@A(j,self.ka)@P@a,A(j,self.kb)@y]);der.append((perp-v*u)@dy/norm)
        return np.array(der if jac else out)
    def fields(self,t,rho=1):
        profile=[(width,blend(1,self.ka),'t'),(t[0],self.ka,'c'),(width,blend(self.ka,self.kb),'t'),
                 (t[1],self.kb,'c'),(width,blend(self.kb,self.p),'t'),(self.sh,self.p,'c'),(.009,lambda x:finalk(self.p,x),'t')]
        length=sum(s[0] for s in profile);rstart=R*np.exp(-length)
        xx=[];kk=[];yy=[];vx=np.array([[1.,2.],[1.,3.]])
        pos=-length
        for dur,k,typ in profile:
            ng=max(15*int(rho),int(np.ceil(dur*48*rho)));a=np.linspace(0,dur,ng+1)
            if typ=='t':
                ks=k(a);prop=[transition(j,k,dur,True)(a).T.reshape(-1,2,2)@v for j,v in zip(J,vx)]
            else:
                ks=np.zeros_like(a)+k;prop=[np.array([const(j,k,u)@v for u in a]) for j,v in zip(J,vx)]
            z=np.stack(prop,axis=1);vx=z[-1].copy();xx.extend(pos+a[:-1]);kk.extend(ks[:-1]);yy.extend(z[:-1]);pos+=dur
        xx=np.r_[xx,0.];kk=np.r_[kk,float(finalk(self.p,.009))];yy=np.concatenate((np.array(yy),vx[None]),axis=0)
        s=R*np.exp(xx);lw=cumulative_simpson(kk,x=xx,initial=0);w=root.wleft*np.exp(lw-lw[-1]);kphys=kk/s
        scale=(ref*vx).sum(1)/(vx*vx).sum(1)
        f=yy[:,:,0]*scale;fr=yy[:,:,1]*scale/s[:,None]
        frr=kphys[:,None]*(f*M/s[:,None]-fr)
        Cmer=abs(kphys*w)/(1+w*w)**1.5;Cpar=w/(np.sqrt(1+w*w)*s)
        coreline=np.linalg.det(np.stack([vx,ref],axis=1))/(np.linalg.norm(ref,axis=1)*np.linalg.norm(vx,axis=1))
        return dict(r=s,w=w,k=kphys,f=f,fr=fr,frr=frr,scale=scale,physicalPoleCoeffs=scale/rstart**J,
                    poleC=np.array(w[0]/rstart),refC=np.array(max(Cmer.max(),Cpar.max(),w[0]/rstart)),coreline=coreline)
def compact(f):
    return dict(rmin=float(f['r'][0]),refC=float(f['refC']),poleC=float(f['poleC']),matchedSines=f['coreline'].tolist(),
                matchedF=(f['f'][-1]-root.f0).tolist(),matchedFr=(f['fr'][-1]-root.fr0).tolist(),
                matchedFrr=(f['frr'][-1]-root.far0).tolist(),absFrr=np.max(abs(f['frr']),axis=0).tolist(),poleCf=f['physicalPoleCoeffs'].tolist())
def main():
    data=[];candidates=[];tot=0
    for ka,kb in [(-.18,-1.7),(-.4,-4.),(-1.,-7.),(-3.,-.12)]:
        for p,sh in [(2.,.3),(2.,1.0),(2.,2.4),(3.,1.15),(3.,2.5),(4.,2.1)]:
            A0=Pair(ka,kb,p,sh);l1=np.linspace(.045,4.2,42);l2=np.linspace(.045,3.4,35)
            points=sorted((np.linalg.norm(A0.f([a,b])),a,b) for a in l1 for b in l2)
            seeds=[]
            for _,a,b in points:
                if all(np.hypot(a-u,b-v)>.40 for u,v in seeds):seeds.append([a,b])
                if len(seeds)==9:break
            roots=[]
            for t in seeds:
                z=least_squares(A0.f,t,jac=lambda x:A0.f(x,True),bounds=([.01,.01],[4.6,3.8]),max_nfev=45,ftol=2e-13,gtol=2e-13,xtol=2e-13)
                err=float(np.max(abs(z.fun)))
                if err<1e-8 and all(np.linalg.norm(z.x-r['lengths'])>1e-5 for r in roots):
                    f=A0.fields(z.x);row=dict(lengths=z.x.tolist(),res=err,**compact(f));roots.append(row)
                    if max(abs(f['coreline']))<2e-6:candidates.append((float(f['refC']),float(np.max(abs(f['frr']))),ka,kb,p,sh,list(z.x)))
            data.append(dict(ka=ka,kb=kb,p=p,shield=sh,grid=42*35,local=9,roots=roots));tot+=len(roots)
            print('ELLIPTIC_LEFT_GROUP '+json.dumps(dict(ka=ka,kb=kb,p=p,sh=sh,nroots=len(roots),minRef=min((r['refC'] for r in roots),default=None))),flush=True)
    best=[];fieldout={}
    for price in [0,.005,.025,.10,1.0]:
        if not candidates:break
        c=sorted(candidates,key=lambda t:t[0]+price*np.log1p(t[1]))[0]
        if any(r['params']==c[2:] for r in best):continue
        refc,d2,ka,kb,p,sh,ts=c;ob=Pair(ka,kb,p,sh);ff=ob.fields(ts,rho=4)
        fin=[]
        for ep in [.003,.01,.03,.06]:
            v=root.C['finite_first_field'](ff['r'],ff['w'],ff['k'],ff['f'].T,ff['fr'].T,ep,nq=96)
            pk=float(ff['poleC'])+2*abs(ep*ff['physicalPoleCoeffs'][0]);v['CplusPole']=max(v['sampled_max_abs_curvature'],pk);fin.append(v)
        idx=len(best);best.append(dict(params=c[2:],**compact(ff),finite=fin))
        for k,v in ff.items():fieldout['word'+str(idx)+'_'+k]=v
    print('ELLIPTIC_LEFT_FINAL '+json.dumps(dict(cases=24,grid=35280,local=216,roots=tot,returns=best)),flush=True)
    out=Path('elliptic_left_native');out.mkdir(exist_ok=True);np.savez_compressed(out/'finite_physical_words.npz',**fieldout)
    (out/'full_original_left_receipt.json').write_text(json.dumps(dict(groups=data,returns=best,roots=tot)))
if __name__=='__main__':main()