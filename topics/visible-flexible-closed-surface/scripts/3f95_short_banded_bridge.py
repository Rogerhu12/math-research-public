"""Radius-by-radius full physical Jacobian on a frozen rotational shell metric."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[var]='1'
import numpy as np
from scipy.linalg import solveh_banded, LinAlgError


def module(stem):
    p=Path(__file__).with_name(stem+'.py')
    s=importlib.util.spec_from_file_location(stem,p);m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def hashes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def arrays(model,x,target):
    keys=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    P,V,U,A,B,D=[q.reshape(model.shape+(3,)) for q in model.jets(x,keys)]
    E,F,G=[(v*w).sum(axis=2) for v,w in ((V,V),(V,U),(U,U))]
    e,g=target.T[:,:,None]
    metric=np.stack([E/e-1,np.sqrt(2/e/g)*F,G/g-1],axis=2)
    peak=abs(metric[:,:,0]+metric[:,:,2])/2+np.hypot((metric[:,:,0]-metric[:,:,2])/2,metric[:,:,1]/np.sqrt(2))
    normal=np.cross(V,U);area=np.linalg.norm(normal,axis=2);normal/=area[:,:,None]
    support=-(normal*P).sum(axis=2)
    ell,m,n=[(v*normal).sum(axis=2) for v in (A,B,D)]
    ee=np.sqrt(E);gg=np.sqrt(G-F*F/E)
    ll=ell/E;hh=(n-2*F*m/E+(F/E)**2*ell)/gg**2
    angle=.5*np.arctan2(2*(m-F*ell/E)/(ee*gg),ll-hh)
    directions=[]
    for off in (0.,np.pi/2):
        z=np.sin(angle+off)/gg
        y=np.cos(angle+off)/ee-F*z/E
        speed=y[:,:,None]*V+z[:,:,None]*U
        acc=y[:,:,None]**2*A+2*(y*z)[:,:,None]*B+z[:,:,None]**2*D
        speed2=(speed*speed).sum(axis=2)
        k=(acc*normal).sum(axis=2)/speed2
        directions.append((y,z,speed,acc,speed2,k))
    return (P,V,U,A,B,D,normal,area),metric,peak,support,directions


def objective(model,x,target,weights,opts):
    xyz,met,op,supp,dirs=arrays(model,x,target)
    shape=np.minimum(supp-opts.support,0)*opts.sw
    kmax=max(abs(z[-1]).max() for z in dirs)
    excess=[(z[-1]-np.clip(z[-1],-opts.kappa,opts.kappa))*opts.kw for z in dirs]
    loss=((met*weights[:,:,None])**2).sum()+(shape*shape).sum()+sum((z*z).sum() for z in excess)
    return loss,dict(gram=float(op.max()),kappa=float(kmax),minimumSupport=float(supp.min()),minArea=float(xyz[-1].min()))


def normal_system(model,x,target,opts):
    (P,V,U,A,B,D,n,area),met,op,supp,dirs=arrays(model,x,target)
    w=1+opts.peak_weight*(op/max(op.max(),1e-18))**2
    e,g=target.T
    rc,channels=model.factors[0,0][0].shape[1],model.factors[0,0][1].shape[2]
    width=min(6,rc)*channels
    H=np.zeros((width,rc*channels));grad=np.zeros(rc*channels)
    for i in range(model.shape[0]):
        rad=model.factors[0,0][0][i]
        ids=np.flatnonzero(rad)
        if not ids.size:continue
        # At interior knots, include supports of the first and second derivatives.
        ids=np.flatnonzero(sum(abs(model.factors[a,0][0][i]) for a in range(3)))
        flat=(ids[:,None]*channels+np.arange(channels)).ravel()
        def dot(row,key):
            vr,ang=model.factors[key]
            value=np.einsum('uc,uck->uk',row,ang)
            return (value[:,None,:]*vr[i,ids][None,:,None]).reshape(len(value),-1)
        blocks=[2*dot(V[i],(1,0))/e[i],
                np.sqrt(2/(e[i]*g[i]))*(dot(U[i],(1,0))+dot(V[i],(0,1))),
                2*dot(U[i],(0,1))/g[i]]
        J=[j*w[i,:,None] for j in blocks]
        residuals=[met[i,:,b]*w[i] for b in range(3)]
        active=supp[i]<opts.support
        if opts.sw and active.any():
            tang=-(P[i]-n[i]*(P[i]*n[i]).sum(axis=1)[:,None])/area[i,:,None]
            j=dot(-n[i],(0,0))+dot(np.cross(U[i],tang),(1,0))+dot(np.cross(tang,V[i]),(0,1))
            J.append(opts.sw*j[active]);residuals.append(opts.sw*(supp[i,active]-opts.support))
        for y,z,speed,acc,speed2,k in dirs:
            active=abs(k[i])>opts.kappa
            if not opts.kw or not active.any():continue
            tang=(acc[i]-n[i]*(acc[i]*n[i]).sum(axis=1)[:,None])/area[i,:,None]
            j=dot(np.cross(U[i],tang)-2*(k[i]*y[i])[:,None]*speed[i],(1,0))
            j+=dot(np.cross(tang,V[i])-2*(k[i]*z[i])[:,None]*speed[i],(0,1))
            for scalar,key in ((y[i]**2,(2,0)),(2*y[i]*z[i],(1,1)),(z[i]**2,(0,2))):
                j+=dot(n[i]*scalar[:,None],key)
            J.append(opts.kw*j[active]/speed2[i,active,None])
            residuals.append(opts.kw*(k[i,active]-np.clip(k[i,active],-opts.kappa,opts.kappa)))
        M=np.concatenate(J);r=np.concatenate(residuals)
        sub=M.T@M
        grad[flat]+=M.T@r
        for j in range(len(flat)):
            H[j,flat[:len(flat)-j]]+=sub.diagonal(j)
    return H,grad,w


def main():
    ap=argparse.ArgumentParser()
    for key in ['collar','port','seed','frozen','out']:ap.add_argument(key,type=Path)
    ap.add_argument('--spans',type=int,default=48);ap.add_argument('--modes',type=int,default=15)
    ap.add_argument('--angles',type=int,default=65);ap.add_argument('--radial',type=int,default=3);ap.add_argument('--steps',type=int,default=55)
    ap.add_argument('--kw',type=float,default=.008);ap.add_argument('--sw',type=float,default=.045)
    ap.add_argument('--kappa',type=float,default=8.28);ap.add_argument('--support',type=float,default=.17)
    ap.add_argument('--peak-weight',type=float,default=4.);ap.add_argument('--seam',type=float,default=.0001)
    o=ap.parse_args()
    b=module('3f95_short_curvature_bridge');gm=module('3f95_short_anchored_metric')
    ends=b.Endpoints(o.collar,o.port)
    def get(p):
        with np.load(p) as z:
            if str(z['collarSHA'])!=ends.state_sha or str(z['portSHA'])!=ends.port_sha:raise ValueError('Physical source mismatch')
            return z['x'],int(z['spans']),int(z['modes']),float(z['length'])
    x0,s0,m0,L=get(o.seed);y,sm,mm,Lm=get(o.frozen)
    if Lm!=L:raise ValueError('Metric length mismatch')
    def create(check):
        n=o.radial*o.spans+int(check)*(o.spans//2)+3
        t=np.r_[0,(np.arange(n)+(.417 if check else .5))/n,1]
        na=o.angles+int(check)*19
        u=(np.arange(na)+(.634 if check else .5))*np.pi/(3*na)
        model=b.Field(ends,t,u,o.spans,o.modes,L,operator=False)
        gu=(np.arange(181)+.5)*np.pi/(3*181)
        old=b.Field(ends,t,gu,sm,mm,L,operator=False)
        e,_,g=old.metric(y)
        raw=np.stack([a.reshape(old.shape).mean(axis=1) for a in (e,g)],axis=1)
        return model,gm.join_germs(t,raw,L,o.seam)
    train,trg=create(False);test,tst=create(True)
    time=np.linspace(0,1,8*max(s0,o.spans)+1)
    old=b.radial(time,s0,0)@x0.reshape(s0-1,-1)
    coeff=np.zeros((o.spans-1,3*o.modes+2))
    counts=min(old.shape[1],coeff.shape[1])
    coeff[:,:counts]=np.linalg.lstsq(b.radial(time,o.spans,0),old[:,:counts],rcond=None)[0]
    x=coeff.ravel();mu=1e-4
    for i in range(o.steps+1):
        if i%5==0 or i==o.steps:
            _,obs=objective(test,x,tst,np.ones(test.shape),o)
            np.savez_compressed(o.out,x=x,spans=o.spans,modes=o.modes,length=L,collarSHA=ends.state_sha,portSHA=ends.port_sha,
                                frozenStateSHA=hashes(o.frozen),seamWidth=o.seam)
            print(json.dumps(dict(step=i,observation=obs)),flush=True)
        if i==o.steps:break
        H,g,w=normal_system(train,x,trg,o)
        loss,_=objective(train,x,trg,w,o)
        sc=1/np.sqrt(np.maximum(H[0],1e-12))
        for j in range(len(H)):H[j,:len(x)-j]*=sc[j:]*sc[:len(x)-j]
        diag=H[0].copy()
        for trial in range(9):
            H[0]=diag+mu
            try:dx=sc*solveh_banded(H,-sc*g,lower=True,check_finite=False)
            except LinAlgError:mu*=5;continue
            options=[]
            for scale in [1.,.5,.25,.125,.0625]:
                nr,_=objective(train,x+scale*dx,trg,w,o)
                if nr<loss:options.append((nr,scale))
            if options:
                frac=min(options)[1];x+=frac*dx;mu=max(mu*.6,1e-10)
                break
            mu*=5
        else:
            print('No accepted step',flush=True);break

if __name__=='__main__':main()
