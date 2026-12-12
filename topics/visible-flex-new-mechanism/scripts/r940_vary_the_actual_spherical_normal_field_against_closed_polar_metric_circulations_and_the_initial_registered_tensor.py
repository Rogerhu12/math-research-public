"""Use closed position circulations of the normal-coordinate metric square root to vary the physical sphere."""
from pathlib import Path
from types import SimpleNamespace
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import r940_move_the_actual_registered_strain_of_both_opposite_gauss_sheets_with_an_area_neutral_prescribed_second_jet as orig

base,core,free,joint=orig.base,orig.core,orig.free,orig.joint
fr,tr,clock=base.normal_frame,base.transpose,base.clock
def length(a):return np.linalg.norm(a,axis=-1)
def normalize(a):return a/length(a)[...,None]
def sym(A):return (A+tr(A))/2

class Sphere:
    def __init__(self,root,order):
        def get(name):return np.load(next(root.rglob(name)))
        seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
        old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
        saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
        self.axes=seed['axes'];self.P=seed['physical'];self.mat=seed['material'];self.rawfield=seed['field']
        self.L=int(np.sqrt(self.rawfield.shape[1]))-1;self.don=old['donor']
        self.model=joint.Model(6);self.model.centers=list(np.split(self.axes,np.cumsum([2*k+1 for k in range(6)])))
        ns,self.w=joint.quad(order);self.tab=self.model.tab(ns);raw=free.first.last.RawGeometry(self.axes,ns)
        ref=raw.B@old['coeff'][0];_,_,A,M,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@self.don,self.w,0.,0.,True)
        self.target=[M,M*M-4*np.pi*A];self.offset=float(bal['offset'])+float(saved['offset']);self.rawB=raw.B;self.cache={}
        original=free.prev.Section(self.model,self.P[0],self.offset,self.tab,self.w,self.don,self.target)
        fast=self.section(self.P[0]);assert abs(original.s-fast.s)+abs(original.d-fast.d)<1e-8
    def section(self,c):
        key=c.tobytes()
        if key in self.cache:return self.cache[key]
        u,p,q,a,b,d=self.rawB@c;sq=u*u+p*p+q*q
        area=self.w@(np.sqrt(sq)/u**3);mean=.5*(self.w@((a+d-(a*p*p+2*b*p*q+d*q*q)/sq)/u**2))
        exc=mean*mean-4*np.pi*area
        if min(u)<=0 or exc<=0:raise ValueError("invalid physical parallel moment root")
        scale=np.sqrt(self.target[1]/exc);par=self.offset+(self.target[0]-scale*mean)/(4*np.pi)
        self.cache[key]=SimpleNamespace(c=c.copy(),s=scale,d=par);return self.cache[key]
    def site(self,t,n):
        f=self.rawfield
        a=(1-t)*f[0]+t*f[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(f)-2)*np.arccos(2*t-1)),f[2:])
        a[:self.mat.shape[1]]+=np.einsum('j,jab->ab',clock(t)[1:],self.mat)
        H,A,B=core.smooth.basis(n,self.L);v=H@a;mag=length(v);ray=v/mag[:,None];dp=np.stack((A@a,B@a),axis=2)
        dp=(dp-ray[:,:,None]*np.einsum('ni,nij->nj',ray,dp)[:,None,:])/mag[:,None,None]
        return free.first.last.RawGeometry(self.axes,ray),ray,tr(fr(ray))@dp
    def full(self,sites,c):
        raw,ray,dr=sites;sec=self.section(c);X,N,D,dN,_=base.surface(raw,ray,sec)
        J=D@dr;cur=sym((tr(fr(N))@dN)@np.linalg.inv(tr(fr(N))@D))
        return X,N,tr(J)@J,cur
    def normal(self,sites,c):
        raw,ray,dr=sites;u,p,q,a,b,d=raw.B@c
        F=fr(ray);v=np.stack((p,q),axis=1);w=np.sqrt(u*u+p*p+q*q);N=(u[:,None]*ray+(F@v[...,None])[...,0])/w[:,None]
        B=np.stack((a,b,b,d),axis=1).reshape(-1,2,2);E=fr(N)
        J=(tr(E)@F@B)@dr/w[:,None,None]
        return N,E,J

def circles(centers,radii,count,phase=0):
    E=fr(centers);ang=2*np.pi*(np.arange(count)+phase)/count
    tangent=E[:,:,0,None]*np.cos(ang)+E[:,:,1,None]*np.sin(ang)
    return np.cos(radii)[:,None,None]*centers[:,None,:]+np.sin(radii)[:,None,None]*np.swapaxes(tangent,1,2)

def loop_rows(model,pack,c):
    sites,g0,nloop,n,bb=pack;N,E,J=model.normal(sites,c)
    # A singular normal chart never produces an eligible closed-loop test.
    det=np.linalg.det(J);reg=abs(det)>1e-8
    ji=np.linalg.inv(np.where(reg[:,None,None],J,np.eye(2)))
    B=sym(tr(ji)@g0@ji);ev,V=np.linalg.eigh(B)
    T=(V*np.sqrt(np.maximum(ev,1e-25))[:,None,:])@tr(V)
    norm=N.reshape(nloop,n,3);kn=np.fft.fftfreq(n)*n
    dn=np.fft.ifft(1j*kn[None,:,None]*np.fft.fft(norm,axis=1),axis=1).real.reshape(-1,3)
    v=(tr(E)@dn[...,None])[...,0];w=(T@v[...,None])[...,0]
    I=(E@w[...,None])[...,0].reshape(nloop,n,3).mean(axis=1)*2*np.pi
    e=I/np.maximum(1e-20,length(I))[:,None];ef=(tr(E)@np.repeat(e,n,axis=0)[...,None])[...,0]
    line=np.sqrt(np.maximum(0,np.einsum('ni,nij,nj->n',ef,T,ef)*np.sum(v*w,axis=1)))
    den=2*np.pi*line.reshape(nloop,n).mean(axis=1)
    ratio=length(I)/np.maximum(1e-18,den)
    ok=np.all((reg & (det*bb>0)).reshape(nloop,n),axis=1)
    return np.where(ok,ratio,-1),I,den

def make(model,t,centers,radii,n,phase=0):
    q=circles(centers,radii,n,phase);flat=q.reshape(-1,3)
    site=model.site(t,flat);X,N,g0,_=model.full(model.site(0.,flat),model.P[0])
    old=model.full(site,clock(t)@model.P);N,E,J=model.normal(site,clock(t)@model.P)
    # Positive orientation in the material frame is checked from the actual spatial first jet.
    raw,ray,dr=site;_,_,dX,_,_=base.surface(raw,ray,model.section(clock(t)@model.P))
    base_sign=np.sign(np.linalg.det(tr(E)@dX@dr))
    return (site,g0,len(q),n,base_sign)

def metrics(model,t,site,g0,c):
    X,N,G,C=model.full(site,c)
    W=np.linalg.inv(np.linalg.cholesky(g0));ev=np.log(np.linalg.eigvalsh(sym(W@G@tr(W))))
    return ev,X,float(np.max(abs(np.linalg.eigvalsh(C)))),float(np.min(np.sum(X*N,axis=1)))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    model=Sphere(root,cfg['quad']);P=model.P;times=cfg['times'];co={t:clock(t)@P for t in times}
    grid=joint.sphere(cfg['grid'])[0]@Rotation.from_rotvec([.071,-.043,.059]).as_matrix()
    _,_,g0,_=model.full(model.site(0.,grid),P[0]);gs={t:model.site(t,grid) for t in times}
    geo={t:metrics(model,t,gs[t],g0,co[t]) for t in times}
    init_s=joint.sphere(cfg['centers_level'])[0]@Rotation.from_rotvec([-.067,.033,-.059]).as_matrix()
    centers=np.repeat(init_s,len(cfg['radii']),axis=0);radii=np.tile(cfg['radii'],len(init_s))
    chosen={};audit={}
    coarse={}
    for t in times:
        rr=[]
        for idx in np.array_split(np.arange(len(centers)),max(1,(len(centers)+24)//25)):
            pack=make(model,t,centers[idx],radii[idx],cfg['coarse_angles'])
            rr.extend(loop_rows(model,pack,co[t])[0])
        rr=np.asarray(rr);sel=[]
        for j in np.argsort(-rr):
            if rr[j]<=1e-8:break
            if any(centers[i]@centers[j]>.998 for i in sel):continue
            sel.append(j)
            if len(sel)>=cfg['kept']:break
        if len(sel)<2:raise RuntimeError('fewer than two regular loops')
        coarse[str(t)]=[(centers[i].tolist(),float(radii[i]),float(rr[i])) for i in sel]
        chosen[t]=make(model,t,centers[sel],radii[sel],cfg['fit_angles'])
        audit[t]=make(model,t,centers[sel],radii[sel],cfg['audit_angles'],.37)
        v,I,den=loop_rows(model,audit[t],co[t])
        beta=max(v);eps=((1+beta)**2-1)/((1+beta)**2+1)
        print('ACTUAL MATERIAL NORMAL LOOP CIRCULATION',t,rr[sel].max(),beta,eps,max(abs(v-rr[sel])),flush=True)
    timebases=np.array([[t,4*t*(1-t)] for t in times]);seeds=cfg['degrees'];inds=[i for k in seeds for i in range(k*k,(k+1)**2)]
    def data(t,pack,c,ids,small,gt):
        price=loop_rows(model,pack,c)[0]
        val=metrics(model,t,small,gt,c)[0].ravel()[ids]
        return np.r_[price,val]
    weights=np.zeros((2,len(inds)));trials=[];selected=[]
    for iteration in range(cfg['steps']):
        allx=[];allj=[];types=[];origin=[];gpeak=max(np.max(abs(geo[t][0])) for t in times)
        for ti,t in enumerate(times):
            c=co[t]+np.eye(len(co[t]))[:,inds]@(timebases[ti]@weights);g=metrics(model,t,gs[t],g0,c)[0].ravel()
            ids=np.argsort(-abs(g))[:cfg['gram_active']];idx=np.unique(ids//2);small=model.site(t,grid[idx]);gt=g0[idx]
            ids=2*np.searchsorted(idx,ids//2)+(ids%2);p=chosen[t];row=data(t,p,c,ids,small,gt)
            step=cfg['diff'];D=[]
            for k in inds:
                dc=np.eye(len(c))[k]*step;D.append((data(t,p,c+dc,ids,small,gt)-data(t,p,c-dc,ids,small,gt))/(2*step))
            DD=np.stack(D,axis=1);J=(DD[:,None,:]*timebases[ti][None,:,None]).reshape(len(row),-1)
            allx.extend(row);allj.extend(J);types.extend([0]*p[2]+[1]*len(ids))
        x=np.asarray(allx);J=np.asarray(allj);types=np.asarray(types);lp=max(x[types==0]);gp=max(abs(x[types==1]))
        if np.min(x[types==0])<0:raise RuntimeError('regularity changed at a fit loop')
        # Distinct absolute slacks for the loop and fixed-initial-tensor costs.
        slack=np.c_[-(types==0).astype(float),-(types==1).astype(float)]
        mat=np.r_[np.c_[J,slack],np.c_[-J[types==1],slack[types==1]]];rhs=np.r_[-x,x[types==1]]
        sol=linprog([0.]*(J.shape[1])+[.55/lp,.45/gp],A_ub=mat,b_ub=rhs,bounds=[(-cfg['trust'],cfg['trust'])]*J.shape[1]+[(0,None)]*2,method='highs')
        if not sol.success:break
        def assess(ww):
            worst=0.;gram=0.;move=0.;kmax=0.;su=np.inf;each=[]
            for i,t in enumerate(times):
                c=co[t].copy();c[inds]+=timebases[i]@ww
                v=loop_rows(model,audit[t],c)[0];ev,X,k,h=metrics(model,t,gs[t],g0,c)
                if min(v)<0:return 1e6,1e6,1e6,1e6,-1,[]
                worst=max(worst,max(v));gram=max(gram,np.max(abs(ev)));move=max(move,float(max(length(X-geo[t][1]))) if t==1 else 0)
                kmax=max(k,kmax);su=min(su,h);each.append([t,float(max(v)),float(np.max(abs(ev)))])
            return float(worst),float(gram),float(move),float(kmax),float(su),each
        before=assess(weights)
        for scale in [1.,.5,.25,.125,.0625,.03125]:
            nxt=weights+scale*sol.x[:-2].reshape(weights.shape);after=assess(nxt)
            trials.append(dict(step=iteration,scale=scale,loop=after[0],gram=after[1],movement=after[2],curvature=after[3],support=after[4]))
            if after[0]<before[0]-3e-8 and after[1]<before[1]-2e-8 and after[2]<cfg['terminal_movement'] and cfg['radius']*after[3]<1 and after[4]>cfg['radius']:
                weights=nxt;selected.append([before,after]);print('ACCEPTED TWO-CLOCK PHYSICAL NORMAL CHANGE',iteration,scale,before,after,flush=True);break
        else:break
    changed=P.copy();changed[1,inds]+=weights[0];changed[2,inds]+=weights[1]
    np.savez_compressed(out/'actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz',physical=changed,original=P,indices=inds,directions=weights)
    (out/'closed-normal-loop-prices-and-candidate-geometry.json').write_text(json.dumps(dict(coarse=coarse,accepted=selected,trials=trials)))
if __name__=='__main__':main()
