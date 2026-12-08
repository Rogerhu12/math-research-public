"""Vary entire physical normal fields while correcting both periods, the total area and the unsmoothed harmonic density."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import geometry as E
import exact_periods as hp
import true_density as ds
from affine_prior import D
from class_reserve import interp
from density_mob import Family,grid,norm,tr
from harmonic_world import pull,wrapcoef
from mobius import coordinates,image
from sections import signed_witness
NK=(8,10);PARS=NK[0]*NK[1]
def transform(W,b):
    X=W[:,0];T=W[:,1:3];a,d=coordinates(b,X);Y=image(X,b);wd=2*((b@b)*X-b)
    dt=np.einsum('ij,ikj->ik',wd,T)
    v=T-2*np.einsum('ij,ikj,d->ikd',X,T,b)
    U=(v-Y[:,None,:]*dt[:,:,None])/a[:,None,None]
    out=[Y,U[:,0],U[:,1]]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        h=W[:,3+k];t=(T[:,i]*T[:,j]).sum(1);v=h-2*b*(t+(X*h).sum(1))[:,None]
        dk=2*(b@b)*t+(wd*h).sum(1)
        out.append((v-U[:,i]*dt[:,j,None]-U[:,j]*dt[:,i,None]-Y*dk[:,None])/a[:,None])
    return np.stack(out,axis=1)
def Wnormal(W):
    n=np.cross(W[:,1],W[:,2]);return n/norm(n)[:,None]
class Samples:
    def __init__(self,field,z,dirs,b):
        self.z=z.reshape(-1,2);self.raw=transform(E.Basis(self.z,81,89,2).jets(field),b);self.basis=E.Basis(self.z,*NK,2);self.dirs=dirs
    def field(self,h):return self.raw+self.basis.jets(h[:,None]*self.dirs)
    def pull_load(self,F,L,T):
        # F is a quadrature-weighted load on the true post-affine tangents.
        load=F.reshape(-1,2,3);f=load@L
        hh=sum((self.basis.b[1+i].T@f[:,i])*self.dirs for i in range(2)).sum(1)
        m=np.einsum('pki,pkj->ij',load,T)
        return hh,m
class Phase:
    def __init__(self,fam,t,pars,reference,shape,geometry,zcheck,cap):
        self.t=t;self.c=fam.at(t);self.b=pars[:3];self.shift=-pars[3:];self.cap=cap;self.r=cap/10;self.sh=shape
        W=transform(E.Basis(grid(*NK).reshape(-1,2),81,89,2).jets(self.c),self.b);self.n=Wnormal(W)
        self.ig=Samples(self.c,grid(*shape),self.n,self.b);self.g=Samples(self.c,grid(*geometry,.319),self.n,self.b)
        self.z=zcheck;self.ref=reference
        T=self.ig.raw[:,1:3];o=hp.Periods(T.reshape(*shape,2,3));loads=ds.hloads(o)
        J=np.array([np.einsum('ij,kij->k',self.ig.pull_load(f,np.eye(3),T)[1],D) for f in loads])
        R=J.T@np.linalg.inv(J@J.T);self.Adir=np.einsum('ka,kij->aij',R,D)
    def linear(self,h):
        T=self.ig.field(h)[:,1:3];p=np.zeros(2)
        for u in range(7):
            L=np.eye(3)+np.einsum('i,ijk->jk',p,self.Adir)
            o=hp.Periods((T@L.T).reshape(*self.sh,2,3));hl=ds.hloads(o)
            grads=[self.ig.pull_load(f,L,T) for f in hl]
            J=np.array([np.einsum('ij,kij->k',m,self.Adir) for _,m in grads])
            err=o.H[0,:]-self.ref.H[0,:]
            if max(abs(err))<3e-12:break
            dp=np.linalg.solve(J,-err);p+=dp
        if max(abs(err))>2e-8 or np.linalg.svd(L,compute_uv=False)[-1]<.7:raise ArithmeticError('physical period return failed')
        P=-np.linalg.solve(J,np.array([z[0] for z in grads]));dL=np.einsum('ah,aij->hij',P,self.Adir)
        return o,T,L,dL,float(norm(err))
    def deriv(self,F,L,dL,T):
        h,m=self.ig.pull_load(F,L,T);return h+np.einsum('hij,ij->h',dL,m)
    def actual_marks(self,o,h,L,scale,shift):
        raw=grid(*self.sh).reshape(-1,2);U=wrapcoef(o.U.reshape(-1,2)-raw,*self.sh)
        x,_=pull(U,self.z-shift)
        s=Samples(self.c,x,self.n,self.b)
        return s.field(h)[:,0]@L.T*scale
    def state(self,h,shift,rows,marks=False):
        o,T,L,dL,err=self.linear(h);stat,F,gs=ds.physical(o,self.ref,shift,True)
        gr=np.r_[self.deriv(F,L,dL,T),gs]
        # Differentiate log area with the same implicit two-period multiplier.
        fa=o.density[...,None,None]*(o.inverse@o.T)/(o.density.mean()*o.density.size)
        dlogs=-.5*self.deriv(fa,L,dL,T);scale=np.sqrt(self.ref.A/o.density.mean())
        raw=self.g.field(h);W=raw@L.T;X=W[:,0];TT=W[:,1:3];N=Wnormal(W)
        G=TT@tr(TT);B=np.einsum('pd,pijd->pij',N,W[:,[3,4,4,5]].reshape(-1,2,2,3))
        Q=np.linalg.inv(np.linalg.cholesky(G));k,u=np.linalg.eigh(Q@B@tr(Q));i=np.arange(len(W));j=np.argmax(abs(k),axis=1)
        kap=k[i,j];foc=self.r*abs(kap)/scale
        tree=cKDTree(X);aa=[];bb=[]
        for sg in (1,-1):
            _,ii=tree.query(X+sg*self.r/scale*N,k=8);a=i.repeat(8);b=ii.ravel();valid=(a!=b)
            aa.extend(a[valid]);bb.extend(b[valid])
        ia=np.asarray(aa);ib=np.asarray(bb);ch=X[ib]-X[ia];dd=(ch*ch).sum(1);nc=(N[ia]*ch).sum(1)
        balls=2*self.r*abs(nc)/(scale*dd)
        report=dict(**stat,Hres=err,affine_norm=float(np.linalg.norm(L-np.eye(3))),focal=float(foc.max()),ball=float(balls.max()),scale=float(scale))
        if marks:report['marks']=self.actual_marks(o,h,L,scale,shift)
        if not rows:return report,gr
        af=np.argpartition(foc,-55)[-55:];ab=np.argpartition(balls,-65)[-65:]
        ids=np.unique(np.r_[af,ia[ab],ib[ab]]);W0=raw[ids];Y=W[ids];ns=N[ids];ww=[]
        for q in range(6):
            wv=(self.g.basis.b[q][ids].toarray()[:,:,None]*self.n[None])@L.T
            wv+=np.einsum('aj,hij->ahi',W0[:,q],dL)
            ww.append(wv)
        dw=np.stack(ww,axis=1)
        npart=np.einsum('aihd,ad->aih',dw[:,1:3],ns)
        dn=-np.einsum('aih,aij,ajd->ahd',npart,np.linalg.inv(G[ids]),Y[:,1:3])
        fi=np.searchsorted(ids,af);vec=np.einsum('pji,pj->pi',Q[af],u[af,:,j[af]])
        fs=np.einsum('pi,pj->pij',vec,vec);abp=Y[fi][:,[3,4,4,5]].reshape(-1,2,2,3)
        d2=dw[fi][:,[3,4,4,5]].reshape(-1,2,2,PARS,3)
        a=np.einsum('pij,pijhd,pd->ph',fs,d2,ns[fi])+np.einsum('pij,pijd,phd->ph',fs,abp,dn[fi])
        a-=2*kap[af,None]*np.einsum('pij,pihd,pjd->ph',fs,dw[fi,1:3],Y[fi,1:3])
        df=self.r*np.sign(kap[af,None])*a/scale-foc[af,None]*dlogs
        i,jj=np.searchsorted(ids,ia[ab]),np.searchsorted(ids,ib[ab]);dch=dw[jj,0]-dw[i,0];ddiste=2*np.einsum('pi,phi->ph',ch[ab],dch)
        nc1=np.einsum('pd,phd->ph',ch[ab],dn[i])+np.einsum('pd,phd->ph',ns[i],dch)
        db=2*self.r*np.sign(nc[ab,None])*nc1/(scale*dd[ab,None])-balls[ab,None]*(ddiste/dd[ab,None]+dlogs)
        hh=np.vstack([df,db]);return report,gr,np.r_[foc[af],balls[ab]],np.c_[hh,np.zeros((len(hh),2))]
def fix(phase,h,shift,x0,check):
    base,g,c,A=phase.state(h,shift,True,True)
    initial={k:v for k,v in base.items() if k!='marks'};steps=[];trust=.0025
    if check:
        rng=np.random.default_rng(9531);d=rng.normal(size=PARS+2);d/=norm(d);ep=2e-6
        p=phase.state(h+ep*d[:-2],shift+ep*d[-2:],False)[0];m=phase.state(h-ep*d[:-2],shift-ep*d[-2:],False)[0]
        fd=(p['energy']-m['energy'])/(2*ep);print('unsmoothed complete density derivative',g@d,fd,abs(g@d-fd),flush=True)
        if abs(g@d-fd)>3e-6:raise ValueError('density adjoint mismatch')
    for k in range(8):
        goal=max(.99895,c.max()-.00035)
        lp=linprog(np.r_[g, np.full(PARS,.00015)],A_ub=np.vstack((np.c_[A,np.zeros((len(A),PARS))],
                 np.c_[np.eye(PARS),np.zeros((PARS,2)),-np.eye(PARS)],np.c_[-np.eye(PARS),np.zeros((PARS,2)),-np.eye(PARS)])),
            b_ub=np.r_[goal-c,np.zeros(2*PARS)],bounds=[(-trust,trust)]*PARS+[(-.0055,.0055)]*2+[(0,trust)]*PARS,method='highs')
        moved=False
        if lp.success:
            dx=lp.x[:PARS+2]
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                hh=h+alpha*dx[:-2];ss=shift+alpha*dx[-2:];q,_=phase.state(hh,ss,False,phase.t==1.)
                if (q['energy']<base['energy']-1e-9 and max(q['focal'],q['ball'])<=max(.99945,c.max()-5e-7)):
                    if phase.t==1.:
                        mo=[signed_witness(x0,q['marks'],k)['lower']/phase.cap for k in (1,-1)]
                        if min(mo)<.303:continue
                    else:mo=[]
                    h,shift=hh,ss;base,g,c,A=phase.state(h,shift,True)
                    steps.append([k,alpha,base['energy'],base['max_abs_log_density'],base['focal'],base['ball'],mo])
                    print('actual projected normal move',phase.t,steps[-1],flush=True);moved=True;break
        if not moved:trust*=.54
    return h,shift,initial,steps
def inputs(fam,pars,t,sh,gshape,z,cap,ref=None):
    if ref is None:
        w=E.Basis(grid(*sh).reshape(-1,2),81,89,1).jets(fam.at(0.))
        ref=ds.Reference(hp.Periods(w[:,1:3].reshape(*sh,2,3)))
    return Phase(fam,t,pars,ref,sh,gshape,z,cap),ref
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);fam=Family(p)
    control=np.load(p/'geometry-reserved-canonical-conformal-controls.npz');cap=float(control['diameter_cap'])
    ct=control['times'];cc=control['coeff'];ts=np.array([0.,.2,.4,.6,.8,1.]);z=grid(35,39,.28).reshape(-1,2)
    sh=(51,59);gs=(101,111);h=np.zeros(PARS);hs=[];ss=[];old=[];paths=[];ref=None
    for j,t in enumerate(ts):
        pars=interp(t,ct,cc);st,ref=inputs(fam,pars,t,sh,gs,z,cap,ref)
        kmesh=grid(*sh).reshape(-1,2);K=ref.curvature(kmesh);sg=-pars[3:];h=.32*h
        if j==0:
            zz=st.state(h,sg,False,True)[0];x0=zz['marks'];ini={k:v for k,v in zz.items() if k!='marks'};hist=[]
        else:h,sg,ini,hist=fix(st,h,sg,x0,j==1)
        hs.append(h.copy());ss.append(sg.copy());old.append(ini);paths.append(hist)
        np.savez_compressed(o/'true-period-projected-normal-world-density-controls.npz',times=ts[:j+1],normal=np.array(hs),shifts=np.array(ss))
    sh=(79,89);gs=(139,151);ref=None;rows=[];ts2=np.unique(np.r_[np.arange(21)/20,ct[::5],ts]);z=grid(45,49,.27).reshape(-1,2)
    for t in ts2:
        pars=interp(t,ct,cc);h=interp(t,ts,np.array(hs));shift=interp(t,ts,np.array(ss))
        st,ref=inputs(fam,pars,t,sh,gs,z,cap,ref)
        q,_=st.state(h,shift,False,t in (0.,1.));before,_=st.state(np.zeros(PARS),-pars[3:],False)
        if t==0:first=q.pop('marks')
        if t==1:last=q.pop('marks');macro=[signed_witness(first,last,sg)['lower']/cap for sg in (1,-1)]
        rows.append([t,q,before])
    K=ref.curvature(grid(97,107,.47));out=dict(time_steps=len(ts2),total_accepted=sum(map(len,paths)),
       initial_energy=max(q['energy'] for _,_,q in rows),new_energy=max(q['energy'] for _,q,_ in rows),
       initial_log=max(q['max_abs_log_density'] for _,_,q in rows),final_log=max(q['max_abs_log_density'] for _,q,_ in rows),
       new_focal=max(q['focal'] for _,q,_ in rows),new_ball=max(q['ball'] for _,q,_ in rows),
       maximum_Hres=max(q['Hres'] for _,q,_ in rows),motion=macro,target_K=[float(K.min()),float(K.max())],requested_r=cap/10)
    print('complete surface density pressure with exact nonlinear two-period returns',out,flush=True)
    (o/'true-period-projected-normal-density-and-independent-physical-audit.json').write_text(json.dumps([out,rows,old,paths],default=lambda x:x.item()))
if __name__=='__main__':main()
