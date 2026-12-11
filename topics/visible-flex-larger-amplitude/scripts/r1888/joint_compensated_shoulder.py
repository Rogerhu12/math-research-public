"""Continue actual spherical shoulder development with a compensated physical material meridian."""
import os,copy,json
from pathlib import Path
import numpy as np
from scipy.linalg import solve,null_space,qr
import jax
import jax.numpy as j
import spherical_cartan_shoulder as sph
import compensated_meridian as m
import broad_physical_potential as bp
class Block:
    def __init__(self,k,nq,t):
        self.F=sph.Field(k,nq,t,(6,4,2),False);h=sph.L/k;x=np.linspace(0,sph.L,k+1)
        self.x=np.r_[np.stack((x[:-1],x[:-1]+h*(.5-1/np.sqrt(12)),x[:-1]+h*(.5+1/np.sqrt(12))),axis=1).ravel(),sph.L]
        self.q=2*np.pi*np.arange(nq)/nq;self.t=t
        def residual(C,g,r):
            field=copy.copy(self.F);field.g=g;field.rad=r
            return field.res(C)
        def reach(C,g,r):
            field=copy.copy(self.F);field.g=g;field.rad=r
            gram,X,U,V,_,gap,ax,y,_,_,_,_=field.run(C)
            return j.stack((j.min(gap),j.min(ax),j.min(y),j.max(j.abs(gram[...,1])),j.max(j.abs(gram[...,2])),
                            j.max(j.linalg.norm(X,axis=-1)),j.max(j.linalg.norm(U,axis=-1))))
        self.res=jax.jit(residual);self.dc=jax.jit(jax.jacfwd(residual,0));self.stats=jax.jit(reach)
        self.dg=jax.jit(lambda C,g,r,dg,dr:jax.jvp(lambda v,w:residual(C,v,w),(g,r),(dg,dr))[1])
    def data(self,mom,target=False):
        P,M=m.physical(mom,self.x,self.q);rp=sph.norms(P);rm=sph.norms(M)
        rad=(1-self.t[None,:,None,None])*rp[:,None]+self.t[None,:,None,None]*rm[:,None]
        X,U,V,XX=P[:4];E=m.dot(U,U);G=m.dot(V,V);f=m.dot(U,V);D=E*G-f*f
        XU=m.dot(XX,U);XV=m.dot(XX,V)
        g=np.stack((E,f,G,D,(G*XU-f*XV)/D,(E*XV-f*XU)/D))
        if target:return g,rad,P,M
        return g,rad
    def diagnose(self,cm,C):
        f=copy.copy(self.F);g,r,p,mm=self.data(bp.Direct(cm,True),True)
        f.g=j.asarray(g);f.rad=j.asarray(r);f.refs=j.asarray(np.stack((p,mm)))
        return sph.diagnose(f,C)
class Constraint:
    def __init__(self,word):
        old=np.load('mother-data/broad-potential.npz')
        self.nrow=int(old['rows']);self.left=old['left'];self.trans=old['corr']
        base,self.stats=bp.observ(np.zeros(bp.COUNT))
        self.base=base[:self.nrow];self.K=self.left@old['firstJac'][:self.nrow]
        # Continue from the first actual transferred nonconstant material
        # mother if it meets the exit and physical curvature tests.
        self.seed=np.zeros(bp.COUNT)
        for idx in [1,0]:
            c=old['controls'][idx]
            v,st=bp.observ(c,14,151,True);v0,_=bp.observ(np.zeros(bp.COUNT),14,151,True)
            if np.max(abs(v[:4]))<2.e-7 and abs(v[-1]-v0[-1])<2e-8 and max(st['curvature'])<3.015:
                self.seed=c.copy();break
    def close(self,x,K,tol=2e-8):
        x=x.copy();best=100.
        for it in range(9):
            ob,stats=bp.observ(x)
            f=self.left@(ob[:self.nrow]-self.base);err=float(np.max(np.abs(f)))
            if err<tol:return x,err,stats
            if err>4*best or not np.isfinite(err):return None
            best=min(best,err)
            delta=np.linalg.lstsq(K@self.trans,-f,rcond=1e-10)[0]
            if not np.isfinite(delta).all() or np.max(abs(delta))>.2:return None
            x+=self.trans@delta
        return None
    def jac(self,x,eps):
        K=self.left@bp.jac(x,eps)[:self.nrow]
        return K,null_space(K,rcond=1e-8)
def main():
    word=int(os.environ['SECTION']);group=Constraint(word);t=(1-np.cos(np.linspace(0,np.pi,9+2*word)))/2
    A=Block(36+9*word,51+8*word,t)
    D=Block(72+9*word,85+8*word,np.sort(np.r_[np.linspace(0,1,15),.04637,.17812,.31918,.53411,.73617,.91277]))
    c=np.load('old-shoulder/spherical-shoulder.npz')['control'].copy()
    assert len(c)==A.F.nvar
    corrected=group.close(group.seed,group.K);assert corrected is not None
    mother,err,geom=corrected;mom=bp.Direct(mother)
    g,r=A.data(mom);g2,r2=D.data(mom)
    maxSlope=lambda x:np.max(abs(bp.control(np.linspace(0,3.2,1001))[0]@x))
    p0=float(max(geom['curvature']));check0=np.asarray(D.stats(c,g2,r2))
    if min(check0[:2])<=0:raise ValueError(('frozen positive seed branch',check0.tolist()))
    print('JOINT_MOTHER_SHOULDER_INITIAL',word,group.nrow,check0.tolist(),geom['curvature'],flush=True)
    hist=[];damp=.0015;steps=12+6*word;K=group.K
    for it in range(steps):
        # Current equality tangent uses both true propagated exits and, when the
        # independently measured third row is resolved, the total curvature.
        if it%4==0:K,N=group.jac(mother,4e-5)
        cv=np.asarray(A.res(c,g,r));Jc=np.asarray(A.dc(c,g,r));Jm=[]
        for d in N.T:
            ep=3e-5
            gp,rp=A.data(bp.Direct(mother+ep*d));gm,rm=A.data(bp.Direct(mother-ep*d))
            Jm.append(np.asarray(A.dg(c,g,r,(gp-gm)/(2*ep),(rp-rm)/(2*ep))))
        MM=np.column_stack((Jc,np.stack(Jm,axis=1)));w=np.sqrt(1+3*np.minimum(5.,abs(cv)/max(.004,float(np.quantile(abs(cv),.84))))**2)
        aa=w[:,None]*MM;vv=w*cv;metric=np.sum(aa*aa,axis=0);metric=np.maximum(metric,max(metric)*1e-9+1e-12)
        ds=solve(aa.T@aa+damp*np.diag(metric),-aa.T@vv,assume_a='pos');n=len(c)
        dr=N@ds[n:];dc=ds[:n];scale=min(1.,.007/max(1e-10,maxSlope(dr)),.15/max(1e-10,np.quantile(abs(MM@ds),.997)))
        dc*=scale;dr*=scale;obj=np.mean(vv*vv);alpha=0.;bad=None
        for beta in (1.,.5,.25,.125,.0625,.03125,.015625):
            attempt=group.close(mother+beta*dr,K)
            if attempt is None:continue
            xx,ee,ss=attempt;cm=max(ss['curvature'])
            if maxSlope(xx)>.045 or cm>max(p0+.02,3.025):bad=('physical endpoint',cm);continue
            mm=bp.Direct(xx);gg,rr=A.data(mm);cc=c+beta*dc
            test=np.asarray(A.res(cc,gg,rr));true=float(np.mean((w*test)**2))
            if not true<obj*(1-1e-10):continue
            gt,rt=D.data(mm);branch=np.asarray(D.stats(cc,gt,rt))
            if min(branch[:2])<=.008:bad=('positive projection',branch[:2].tolist());continue
            alpha=beta;c=cc;mother=xx;g,r=gg,rr;g2,r2=gt,rt;err=ee;geom=ss;break
        damp=max(3e-5,damp*.72) if alpha else min(1.,damp*3)
        h=dict(step=it,accepted=alpha,objective=float(obj),slope=float(maxSlope(mother)),endCurv=geom['curvature'],
               exit=err,probe=np.asarray(D.stats(c,g2,r2)).tolist(),lastRejected=bad)
        hist.append(h);print('JOINT_MOTHER_SHOULDER_STEP',word,h,flush=True)
    F=Block(93+8*word,109+4*word,np.sort(np.r_[np.linspace(0.,1.,17),.09173,.37166,.63881,.84729]))
    val=F.diagnose(mother,c);ob,stats=bp.observ(mother,16,163,True);zb=bp.observ(np.zeros(len(mother)),16,163,True)[0]
    np.savez_compressed('joint-meridian-shoulder.npz',mother=mother,control=c,normalSubspace=group.trans,rows=group.nrow)
    out=dict(word=word,steps=steps,actualRows=group.nrow,seed=check0.tolist(),physical=stats,preserved=(ob-zb).tolist(),validation=val,history=hist)
    Path('joint-meridian-shoulder.json').write_text(json.dumps(out,allow_nan=False))
    print('JOINT_MOTHER_SHOULDER_RESULT',word,group.nrow,val['maxGrams'],max(val['targetPosition']),val['minGap'],(ob-zb).tolist(),flush=True)
if __name__=='__main__':main()
