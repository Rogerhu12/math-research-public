"""Two-sided low-mode meridian search with a finite paraboloid and a mirrored waist.

Each word is a single physical radius/height profile. Compact radial controls are
shared by all phases. The phase residuals, diameter, geometric signs, finite
material witness and Gram are evaluated on the newly constructed positions.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.optimize import least_squares

OUT=Path("broad23_native");OUT.mkdir(exist_ok=True)
END=np.pi/2
MODE=np.array([2.,3.])
K=MODE**2
J1=K-1


def smoother(x):
    u=np.clip(x,0,1)
    return u**3*(10+u*(-15+6*u)),30*u*u*(1-u)**2


class Shape:
    def __init__(self,gamma,variant):
        self.gamma=gamma
        self.t0=np.arcsin(.22 if variant==0 else .31)
        self.knots=np.r_[self.t0, [.49,.78,1.05,1.36] if variant==0 else [.57,.86,1.19,1.45],END]
        self.split=.89
    def data(self,t):
        t=np.atleast_1d(np.asarray(t,float))
        p=np.cos(t);s=np.sin(t);u,du=smoother((t-self.t0)/(self.knots[1]-self.t0))
        mask=t<self.knots[1]
        lc=np.zeros(t.size);dc=lc.copy()
        lc[mask]=np.log(p[mask]);dc[mask]=-np.tan(t[mask])
        v0=np.log(self.gamma)+(1-u)*lc
        d0=(1-u)*dc-du*lc/(self.knots[1]-self.t0)
        b=np.zeros((len(t),4));db=b.copy()
        eye=np.r_[np.zeros((1,4)),np.eye(4),np.eye(4)[-1:]]
        for i in range(5):
            keep=(t>=self.knots[i])&(t<=self.knots[i+1])
            d=self.knots[i+1]-self.knots[i];v,vp=smoother((t[keep]-self.knots[i])/d)
            b[keep]=eye[i]+v[:,None]*(eye[i+1]-eye[i])
            db[keep]=vp[:,None]*(eye[i+1]-eye[i])/d
        return v0,d0,b,db
    def W(self,t,co):
        v,d,b,db=self.data(t)
        w=np.exp(v+b@co)
        return w,w*(d+db@co)
    def matrix(self,t,co):
        s=np.sin(t);p=np.cos(t);(w,),(wp,)=self.W(t,co);cot=p/s
        D=np.stack([-J1*cot,-K*w],-1)
        M=np.stack([D,-cot/w*D],axis=1)
        dD=np.stack([J1/s**2,-K*wp],-1)
        dM=np.stack([dD,(1/s**2/w+cot*wp/w**2)*D-cot/w*dD],axis=1)
        return M,dM


class Shoot:
    def __init__(self,shape):
        self.sh=shape;self.cache={}
        self.packets=[]
        for a,b in [(shape.t0,shape.split),(END,shape.split)]:
            edges=np.linspace(a,b,65);pts=(edges[:-1,None]+np.array([0,.5,1])[None,:]*(edges[1]-a)).ravel()
            v,_,basis,_=shape.data(pts)
            self.packets.append((edges[1]-a,(np.cos(pts)/np.sin(pts)).reshape(-1,3),
                                 v.reshape(-1,3),basis.reshape(-1,3,4)))
    def calc(self,co):
        key=tuple(co)
        if key in self.cache:return self.cache[key]
        pairs=[]
        for side,(dt,cot,v,basis) in enumerate(self.packets):
            W=np.exp(v+basis@co)
            angles=(np.arctan2(np.ones(2),-self.sh.gamma*np.sin(self.sh.t0)*MODE/(MODE+1))
                    if side==0 else np.zeros(2))
            y=np.column_stack([angles,np.zeros((2,4))])
            for j in range(len(cot)):
                def ode(z,k):
                    a=z[:,0];c=np.cos(a);s=np.sin(a);w=W[j,k];t=cot[j,k]
                    d=-J1*t*c-K*w*s;e=-t/w*c-s
                    slope=(J1*t*s-K*w*c)*e+d*(t/w*s-c)
                    param=(-K*w*s*e+d*t/w*c)[:,None]*basis[j,k]
                    return np.column_stack([d*e,slope[:,None]*z[:,1:]+param])
                k1=ode(y,0);k2=ode(y+.5*dt*k1,1);k3=ode(y+.5*dt*k2,1);k4=ode(y+dt*k3,2)
                y=y+dt*(k1+2*k2+2*k3+k4)/6
            pairs.append(y)
        delta=pairs[0]-pairs[1];out=delta[:,0],delta[:,1:]
        self.cache[key]=out;return out


def independent(sh,co):
    ym=np.stack([-sh.gamma*np.sin(sh.t0)*MODE/(MODE+1),np.ones(2)],axis=1)
    yp=np.stack([np.ones(2),np.zeros(2)],axis=1)
    def integrate(a,b,v):
        def rhs(t,y):
            M,_=sh.matrix(t,co)
            return np.einsum('mij,mj->mi',M,y.reshape(2,2)).ravel()
        return solve_ivp(rhs,(a,b),v.ravel(),method="DOP853",rtol=3e-11,atol=2e-13,
                         dense_output=True,max_step=.022).sol
    left=integrate(sh.t0,sh.split+.055,ym);right=integrate(END,sh.split-.055,yp)
    l=left(sh.split).reshape(2,2);r=right(sh.split).reshape(2,2)
    normalized=(l[:,0]*r[:,1]-l[:,1]*r[:,0])/(np.linalg.norm(l,axis=1)*np.linalg.norm(r,axis=1))
    fac=(l*r).sum(axis=1)/(l*l).sum(axis=1)
    return normalized,fac,left,right


def audit(sh,co,trans):
    residual,fac,L,R=trans
    t=np.unique(np.r_[np.linspace(1.e-4,END,125),sh.knots,sh.split])
    r=np.sin(t);p=np.cos(t);w,wp=sh.W(t,co);zp=r*w;zpp=p*w+r*wp
    v=np.hypot(p,zp);z=cumulative_simpson(zp,x=t,initial=0.);z-=z[-1]
    cur1=(p*zpp+r*zp)/v**3;cur2=w/v
    Y=np.zeros((len(t),2,2));DY=Y.copy();DDY=Y.copy()
    for i,u in enumerate(t):
        if u<sh.t0:
            f=fac*(r[i]/np.sin(sh.t0))**MODE
            Y[i,:,0]=-sh.gamma*r[i]*MODE/(MODE+1)*f;Y[i,:,1]=f
        elif u<=sh.split-.055:Y[i]=L(u).reshape(2,2)*fac[:,None]
        elif u>=sh.split+.055:Y[i]=R(u).reshape(2,2)
        else:
            a=L(u).reshape(2,2)*fac[:,None];b=R(u).reshape(2,2)
            w0=(u-sh.split+.055)/.11;cut,dc=smoother(w0)
            Y[i]=(1-cut)*a+cut*b
        M,dM=sh.matrix(u,co)
        DY[i]=np.einsum('mij,mj->mi',M,Y[i])
        DDY[i]=np.einsum('mij,mj->mi',dM,Y[i])+np.einsum('mij,mj->mi',M,DY[i])
        if abs(u-sh.split)<.055:
            jump=b-a
            DDY[i]+=2*dc/.11*np.einsum('mij,mj->mi',M,jump)+60*w0*(1-w0)*(1-2*w0)/.11**2*jump
            DY[i]+=dc/.11*jump
    refD=2*np.hypot(r,z).max();refC=max(abs(cur1).max(),abs(cur2).max())
    refsup=(zp*r-p*z)/v
    q=2*np.pi*np.arange(60)/60;cq=np.cos(q);sq=np.sin(q)
    def positions(b2,b3,h):
        angle=MODE[:,None]*q+np.array([0,h])[:,None];c=np.cos(angle);s=np.sin(angle)
        def stack(a,b,f):return np.stack(np.broadcast_arrays(a,b,f),axis=-1)
        def frame(Y,rx,zx):
            a=Y[:,:,0]*[b2,b3];f=Y[:,:,1]*[b2,b3]
            return (stack(rx[:,None]+a@c,-(a/MODE)@s,zx[:,None]+f@c),
                    stack(-(a*(MODE-1/MODE))@s,np.broadcast_to(rx[:,None],(len(t),len(q))),-(f*MODE)@s),
                    stack(-rx[:,None]-(a*(K-1))@c,-(a*(MODE-1/MODE))@s,-(f*K)@c))
        X,Q,QQ=frame(Y,r,z);U,UQ,_=frame(DY,p,zp);UU,_,_=frame(DDY,-r,zpp)
        N=np.cross(U,Q);area=np.linalg.norm(N,axis=-1)
        N/=np.maximum(1.e-40,area)[:,:,None]
        dot=lambda x,y:(x*y).sum(axis=-1)
        E,F,G=dot(U,U),dot(U,Q),dot(Q,Q);a,b,d=dot(UU,N),dot(UQ,N),dot(QQ,N)
        tr=(a*G+d*E-2*b*F)/(2*np.maximum(area**2,1.e-70))
        cur=abs(tr)+np.sqrt(np.maximum(0.,tr**2-(a*d-b*b)/np.maximum(area**2,1.e-70)))
        world=stack(X[:,:,0]*cq-X[:,:,1]*sq,X[:,:,0]*sq+X[:,:,1]*cq,X[:,:,2])
        poleC=sh.gamma+abs(2*b2*fac[0]/np.sin(sh.t0)**2)
        return world,np.array([E,F,G]),float(max(cur.max(),poleC)),float((-dot(X,N)).min())
    films=[]
    for beta2,beta3 in [(.02,.01),(.08,.04),(.18,.06),(.24,.03),(.26,.07)]:
        Gmax=0.;cur=0.;support=1e7;mark=0.;spec=None
        for phase in np.linspace(0,np.pi,9):
            x,I,C,sup=positions(beta2,beta3,phase)
            if spec is None:x0=x;spec=I;d0=2*np.linalg.norm(x,axis=-1).max()
            e,f,g=spec;a,b,d=I-spec
            det=e*g-f*f
            tr=(a*g+d*e-2*b*f)/det
            op=abs(tr)*.5+np.sqrt(np.maximum(0.,tr*tr*.25-(a*d-b*b)/det))
            Gmax=max(Gmax,float(op.max()));cur=max(cur,C);support=min(support,sup)
            def center(v):
                both=np.concatenate([v,v*[1,1,-1]],axis=1)
                return both-both.mean(axis=1,keepdims=True)
            xx,yy=center(x0),center(x)
            cov=np.einsum('rqi,rqj->rij',xx,yy)/xx.shape[1]
            dist=np.mean((xx*xx+yy*yy).sum(-1),axis=1)-2*np.linalg.svd(cov,compute_uv=False).sum(1)
            mark=max(mark,float(np.sqrt(np.maximum(0.,dist.max()))/d0))
        xm,_,cm,_=positions(-beta2,-beta3,0.)
        films.append(dict(beta=[beta2,beta3],d2R=float(d0),truePhaseG=Gmax,sampleCD=float(cur*d0),
                          supportRatio=float(support/d0),phaseMark=mark,
                          allPhasesAndMinusCD=float(max(cur,cm)*d0),pairedWaistMark=float(2*abs(beta2)/d0)))
    return dict(refD=float(refD),refCD=float(refC*refD),refSupport=float(refsup.min()/refD),films=films)


def main():
    allrows=[]
    for gamma in (.50,.90,1.40):
        for variant in (0,1):
            sh=Shape(gamma,variant);calc=Shoot(sh)
            for seed in [np.zeros(4),np.array([1.,-1.,.8,-.7]),np.array([-.8,1.1,-.9,.9])]:
                d0,_=calc.calc(seed);near=np.rint(d0/np.pi)
                for dk in [(0,0),(0,-1),(-1,-1)]:
                    target=np.pi*(near+dk)
                    opt=least_squares(lambda u:calc.calc(u)[0]-target,seed,
                        jac=lambda u:calc.calc(u)[1],bounds=(-2.15,2.15),
                        xtol=1e-11,ftol=1e-11,gtol=1e-11,max_nfev=50)
                    delta,J=calc.calc(opt.x);ind=independent(sh,opt.x)
                    trueco=opt.x.copy();refines=0
                    if max(abs(delta-target))<.003 and max(abs(ind[0]))<.02:
                        for _ in range(5):
                            if max(abs(ind[0]))<2e-9:break
                            _,jj=calc.calc(trueco)
                            jac=-np.cos(target)[:,None]*jj
                            step=np.linalg.lstsq(jac,-ind[0],rcond=1e-7)[0]
                            nxt=np.clip(trueco+step,-2.15,2.15)
                            trial=independent(sh,nxt)
                            if max(abs(trial[0]))>=max(abs(ind[0])):break
                            ind=trial;trueco=nxt;refines+=1
                    ok=max(abs(ind[0]))<.003 and max(abs(delta-target))<.003
                    rec=dict(gamma=gamma,variant=variant,seed=seed.tolist(),dk=dk,calls=opt.nfev,
                        coarse=(delta-target).tolist(),ind=ind[0].tolist(),controls=trueco.tolist(),refines=refines,
                        jac=np.linalg.svd(J,compute_uv=False).tolist(),
                        priced=audit(sh,trueco,ind) if ok else None)
                    allrows.append(rec)
                    (OUT/'words.json').write_text(json.dumps(allrows,allow_nan=False))
                    ret=dict(rec);ret.pop('controls');ret.pop('jac')
                    print('BROAD23 '+json.dumps(ret,allow_nan=False),flush=True)
    print('ALL_BROAD23',len(allrows),flush=True)


if __name__=='__main__':main()
