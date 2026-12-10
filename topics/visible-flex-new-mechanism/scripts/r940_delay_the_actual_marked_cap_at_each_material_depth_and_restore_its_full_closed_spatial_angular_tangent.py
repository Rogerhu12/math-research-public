"""Retiming the complete attained Cartesian fields across material depths with exact closed angular lengths."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,make_interp_spline
from scipy.optimize import linprog
from r940_fit_every_shared_spatial_ring_velocity_and_enforce_both_spectral_windows_on_the_integrated_marked_cap import (
    Centers,Initial,Ellipses,NewRim,shape,TAU,ETA,R,raw,normalized,rates)
from r940_close_and_integrate_two_free_spatial_tangent_components_on_every_latitude_of_the_actual_marked_macro_cap import (
    dot,magnitude,projected,outer,matvec,centers,primitive,EYE)

NR=9
KT=np.array([0.,.28,.55,.78,1.])
D=NR*(len(KT)-1)
FRAMES=np.linspace(0.,1.,13)
timebasis=make_interp_spline(FRAMES,np.eye(len(FRAMES)),k=5)

def weights(t):
    j=np.clip(np.searchsorted(KT,t,side='right')-1,0,len(KT)-2)
    a=(t-KT[j])/(KT[j+1]-KT[j]);w=np.zeros(len(KT));w[j:j+2]=[1-a,a]
    return w[1:]

class Prescribed:
    def __init__(self,Q,P,b):
        self.L=magnitude(Q);self.A=magnitude(P)
        if min(self.L.min(),self.A.min())<1e-14:raise ValueError('vanished angular tangent')
        self.e=Q/self.L;self.t=P/self.A;z=self.t-b;self.s=magnitude(z)
        if self.s.min()<.035:raise ValueError('singular closure center')
        self.n=z/self.s;self.F=self.L*self.n
        self.J=(self.L/self.s)[...,None]*(EYE-outer(self.n,self.n))
    def first(self,q,p,b):
        l=dot(self.e,q);ap=dot(self.t,p);dt=projected(self.t,p)/self.A
        dz=dt+b;dn=projected(self.n,dz)/self.s
        return l,ap,dt,dz,dn,l*self.n+self.L*dn
    def D(self,q,p,b):
        return self.first(q,p,b)[-1]
    def H(self,q,p,b,v,w,c):
        l,a,e,z,m,_=self.first(q,p,b);ll,aa,ee,zz,mm,_=self.first(v,w,c)
        l2=dot(q,projected(self.e,v)/self.L)
        e2=-(a*ee+aa*e+self.t*dot(p,ee))/self.A
        n2=(projected(self.n,e2)-dot(self.n,z)*mm-dot(self.n,zz)*m-self.n*dot(z,mm))/self.s
        return l2*self.n+l*mm+ll*m+self.L*n2

class Delay(Centers):
    def __init__(self,W,rim,y,n,turn,p,spatial,common):
        super().__init__(W,rim,y,n,turn,p,spatial);self.extra=common.copy();self.delay=np.zeros(D);self.phase_slide=0.
        self.parents={};self.frames=None;nr=NR+5
        k=np.r_[np.zeros(6),np.linspace(0.,1.,nr-4)[1:-1],np.ones(6)]
        A=np.zeros((nr,NR));A[3:3+NR]=np.eye(NR);A[-2:,-1]=1.
        B=BSpline(k,A,5);t=np.minimum(y/ETA,1.);on=(y<ETA)[:,None]
        self.rb=[B(t),B.derivative()(t)*on/ETA,B.derivative(2)(t)*on/ETA**2]
    def parent(self,t):
        key=float(t)
        if key not in self.parents:self.parents[key]=super().physical(key,self.pp)
        return self.parents[key]
    def six(self,t):
        # The time interpolant is part of the specific new candidate at all resolutions.
        if self.frames is None:
            self.frames=np.stack([raw(self.w,self.parent(v)[0]).reshape(self.base.shape) for v in FRAMES])
        base,st=self.parent(t);X=raw(self.w,base).reshape(self.base.shape)
        coeff=weights(t)@self.delay.reshape(-1,NR);lag,ly,lyy=[m@coeff for m in self.rb]
        q=t*(1.-lag)+self.phase_slide;qy=(-t*ly)[:,None,None];qyy=(-t*lyy)[:,None,None]
        if np.min(q)<-.001 or np.max(q)>1.001:raise ValueError('outside the frozen temporal interpolant')
        def apply(v):return np.einsum('ym,myukj->yukj',v,self.frames)
        Z=X+apply(timebasis(q)-timebasis(t));zq=apply(timebasis(q,nu=1));zqq=apply(timebasis(q,nu=2))
        Z[:,:,1]+=qy*zq[:,:,0];Z[:,:,3]+=2*qy*zq[:,:,1]+qyy*zq[:,:,0]+qy*qy*zqq[:,:,0]
        Z[:,:,4]+=qy*zq[:,:,2]
        return X,Z,base,st,q
    def physical(self,t,p):
        if t==0 or (not np.any(self.delay) and self.phase_slide==0.):return self.parent(t)
        X,Z,parent,st,q=self.six(t);Q=X[:,:,2];P=Z[:,:,2];zero=np.zeros_like(Q)
        b=np.zeros((len(self.y),1,3))
        for k in range(11):
            z=Prescribed(Q,P,b);res=(z.F-P).mean(axis=1);L=z.L.mean(axis=1)
            if np.max(magnitude(res)/L)<2e-13:break
            J=z.J.mean(axis=1);delta=centers(J,res)
            crit=magnitude(res)[:,0];ok=np.zeros(len(q),bool);bb=b.copy()
            for a in (1.,.5,.25,.125,.0625):
                bt=b+a*delta;zz=Prescribed(Q,P,bt);new=magnitude((zz.F-P).mean(axis=1))[:,0]
                yes=(~ok)&(new<crit);bb[yes]=bt[yes];ok|=yes
                if np.all(ok|(crit<1e-14)):break
            if not np.any(ok):break
            b=bb
        z=Prescribed(Q,P,b);J=z.J.mean(axis=1)
        err=float(np.max(magnitude((z.F-P).mean(axis=1))/z.L.mean(axis=1)))
        sv=float(np.min(np.linalg.eigvalsh(J)[:,0]/z.L.mean(axis=1)[:,0]))
        if err>2e-10 or sv<.001:raise ValueError(('retimed ring did not close',err,sv))
        qy,py=X[:,:,4],Z[:,:,4];qu,pu=X[:,:,5],Z[:,:,5];Xyy=X[:,:,3];Pyy=Z[:,:,3]
        by=centers(J,(z.D(qy,py,zero)-py).mean(axis=1))
        y1=z.D(qy,py,-by);u1=z.D(qu,pu,zero)
        end=z.D(Xyy,Pyy,zero)-Pyy
        rem=z.H(qy,py,-by,qy,py,-by)-z.H(qu,pu,zero,Xyy,Pyy,zero)
        byy=centers(J,rem.mean(axis=1))
        H=Z.copy();H[:,:,0]+=primitive(z.F-P);H[:,:,1]+=primitive(y1-py)
        H[:,:,2]=z.F;H[:,:,3]+=end-end.mean(axis=1,keepdims=True)+primitive(rem-matvec(z.J,np.broadcast_to(byy,P.shape)))
        H[:,:,4]=y1;H[:,:,5]=u1
        out=normalized(self.w,H.reshape(-1,6,3));at_waist=np.repeat(self.y==0.,len(self.u))
        out[at_waist]=parent[at_waist]
        # All thirteen physical polar patches differ only by a translation.
        polar=(self.y>=ETA)
        if polar.any():
            sel=np.repeat(polar,len(self.u));out[sel]=parent[sel]
            out[sel,0]+=(Z[polar,:,0]-X[polar,:,0]).reshape(-1,3)
        stats=dict(st);stats.update(phase_window=[float(q.min()),float(q.max())],retime_closure=err,retime_jac=sv)
        return out,stats

def price(B,d,ts,feet):
    B.delay=d;rows=[B.prices(float(t),B.pp,feet)[0] for t in ts]
    value=rates(rows)
    if feet:value+=2*max(0.,max(w['ordinary'] for w in rows)-1.,1-min(w['opposite'] for w in rows))
    return value,rows

def preferred(B,d,t):
    B.delay=d
    old=B.physical(t,B.pp)[0];Z=raw(B.w,old).reshape(B.base.shape)
    h=2e-5;B.phase_slide=h
    try:
        plus=B.physical(t,B.pp)[0][:,0];B.phase_slide=-h;minus=B.physical(t,B.pp)[0][:,0]
    finally:B.phase_slide=0.
    velocity=((plus-minus)/(2*h)).reshape(len(B.y),len(B.u),3)
    J=B.base[:,:,1:3]@B.base[:,:,1:3].swapaxes(-1,-2)
    ell=np.sqrt(J[:,:,1,1]);mu=J[:,:,0,1]/ell**2;s=np.sqrt(J[:,:,0,0]-mu**2*ell**2)
    T=Z[:,:,2]/ell[...,None];Y=(Z[:,:,1]-mu[...,None]*Z[:,:,2])/s[...,None];V=velocity/s[...,None]
    qs=[];errors=[]
    for i,y in enumerate(B.y):
        if not .005<y<ETA:qs.append(0.);errors.append(0.);continue
        def ev(x):
            w=Y[i]+x*V[i];a=dot(T[i],w)[:,0];q=dot(w,w)[:,0]-1
            return float(np.max(np.hypot(a,q/2)+abs(q)/2))
        rates0=np.linspace(-4.,4.,41);scores=[ev(q) for q in rates0];j=int(np.argmin(scores));lo=rates0[max(j-1,0)];hi=rates0[min(j+1,len(scores)-1)]
        for k in range(9):
            a=(2*lo+hi)/3;b=(lo+2*hi)/3
            if ev(a)<ev(b):hi=b
            else:lo=a
        a=(lo+hi)/2;qs.append(float(a));errors.append(ev(0))
    weight=np.sqrt(.08+np.asarray(errors)/max(1e-7,max(errors)));yy=B.rb[1];y=B.rb[0]
    prop=np.linalg.lstsq(np.vstack((-t*weight[:,None]*yy,.18*t*y,.035*np.eye(NR))),
                         np.r_[np.asarray(qs)*weight,np.zeros(len(y)+NR)],rcond=1e-9)[0]
    return prop,dict(rate=list(zip(B.y.tolist(),qs,errors)))

def jacstep(B,d,ts):
    rows=[];rhs=[]
    for ii,t in enumerate(ts):
        B.delay=d
        _,g,k=B.prices(float(t),B.pp,False)
        ig=np.argsort(g)[-44:];ik=np.argsort(k)[-42:];m=len(ig)+len(ik);A=np.zeros((m,D+2));h=1e-4
        for j in range(NR):
            # Each knot is a material time at which exactly one block is nonzero.
            dx=np.zeros(D);dx[ii*NR+j]=h;B.delay=d+dx;_,gp,kp=B.prices(float(t),B.pp,False)
            B.delay=d-dx;_,gm,km=B.prices(float(t),B.pp,False)
            A[:,ii*NR+j]=np.r_[gp[ig]-gm[ig],kp[ik]-km[ik]]/(2*h)
        A[:len(ig),-2]=-1;A[len(ig):,-1]=-1;rows.append(A);rhs.append(-np.r_[g[ig],k[ik]])
    B.delay=d
    lo=np.maximum(-.22,-d);hi=np.minimum(.22,1.-d)
    lp=linprog(np.r_[np.zeros(D),1.,2.2],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
               bounds=list(zip(lo,hi))+[(0,None),(.985,None)],method='highs')
    return lp.x[:-2] if lp.success else None

def main(root,aux,out):
    def read(n):
        f,=aux.rglob(n);return json.loads(f.read_text())
    sp=read('integrated-spatial-unit-tangents-and-centers-on-the-current-macro-cap.json')
    ce=read('fitted-common-spatial-ring-velocity-windows-on-the-current-closed-cap.json')
    wa=read('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')['selected']
    if sp['controls']!=ce['parent_spatial_controls']:raise ValueError('inconsistent complete parent')
    W=Initial(root);term=Ellipses(W.p,wa['params']);a=term.weights>0;term.weights=term.weights[a];term.angles=term.angles[a]
    if sp.get('waist') is not None:term=shape(W.p,term,sp['waist'])
    rim=NewRim(W,term);p=np.array(sp['actual_parameters']);o=np.array(sp['turn']);x=np.array(sp['controls']);v=np.array(ce['controls'])
    def bank(n,m,f,hot=()):
        ys=np.unique(np.r_[0.,.013,.041,.89,.956,.982,.9999996,(np.arange(n)+f)/n,hot]);return Delay(W,rim,ys,m,o,p,x,v)
    B=bank(19,87,.457);H=bank(39,201,.553);held=np.unique(np.r_[np.linspace(0.,1.,17),KT]);knot=KT[1:]
    d=np.zeros(D);cost,rr=price(H,d,held,True);gmax=max(w['gram'] for w in rr)
    out.mkdir(exist_ok=True);f=out/'whole-marked-macro-cap-with-radial-phase-delay-and-exact-angular-lengths.json'
    rec=dict(parent_center=v.tolist(),controls=d.tolist(),steps=[],trials=[],parent=rr)
    def save():f.write_text(json.dumps(rec))
    save()
    # Nodal interpolation and controlled nonzero phase: derivatives of actual positions on a separate radial stencil.
    hy=5.e-5;yp=.427+hy*np.array([-1.,-.5,0.,.5,1.])
    E=Delay(W,rim,yp,257,o,p,x,v);E.delay=np.tile(np.linspace(.08,.28,NR),len(KT)-1)
    U=raw(E.w,E.physical(.75,p)[0]).reshape(E.base.shape)
    report=[]
    for i,j,h in ((0,4,hy),(1,3,hy/2)):
        report.append([float(np.max(abs((U[j,:,0]-U[i,:,0])/(2*h)-U[2,:,1])/(1+abs(U[2,:,1])))),
                       float(np.max(abs((U[j,:,0]+U[i,:,0]-2*U[2,:,0])/h**2-U[2,:,3])/(1+abs(U[2,:,3]))))])
    rec['actual_position_FD']=report;save()
    print('ACTUAL CAP WITH UNCHANGED WAIST AND RADIALLY RETIMED SPATIAL TANGENTS',report,cost,rr[-1],flush=True)
    for it in range(8):
        preferred_steps=[];logs=[]
        for t in knot:
            dx,row=preferred(B,d,float(t));preferred_steps.append(dx);logs.append(row)
        dd=np.stack(preferred_steps).ravel()
        rec.setdefault('velocity_windows',[]).append(logs);save()
        candidate=[np.clip(d+dd/max(1.,np.max(abs(dd))/.28),0.,1.)-d]
        lp=jacstep(B,d,knot)
        if lp is not None:candidate.append(lp)
        if it==0:
            for start in (0.,.2,.45):
                a=np.clip((np.linspace(0.,1.,NR)-start)/(.7-start/2),0.,1.)
                candidate.append(np.tile(.65*a*a*(3-2*a),len(knot)))
        trial=[]
        for j,dx in enumerate(candidate):
            for lam in (1.,.5,.25,.10):
                new=d+lam*dx
                try:c,_=price(B,new,knot,False)
                except (ValueError,np.linalg.LinAlgError):continue
                trial.append((c,j,lam,new))
        accepted=False;hot=[]
        for _,j,lam,new in sorted(trial,key=lambda z:z[0])[:5]:
            try:c,rr=price(H,new,held,True)
            except (ValueError,np.linalg.LinAlgError) as err:
                rec['trials'].append(dict(it=it,j=j,step=lam,error=str(err)));save();continue
            mx=max(w['gram'] for w in rr);rec['trials'].append(dict(it=it,j=j,step=lam,score=c,metric=mx,terminal=rr[-1]));save()
            for row in sorted(rr,key=lambda w:max(w['gram'],w['focal']),reverse=True)[:3]:
                hot.extend([row['gram_hot'][0],row['focal_hot'][0]])
            if c>=cost-1e-7 or mx>=gmax-1e-7:continue
            d=new;cost=c;gmax=mx;rec['controls']=d.tolist();rec['steps'].append(dict(it=it,j=j,step=lam,rows=rr));save()
            print('ATTAINED FULL CAP PHASE DELAY WITH BOTH NONANGULAR METRIC ENTRIES',it,cost,gmax,rr[-1],flush=True);accepted=True;break
        if not accepted:break
        B=bank(19,87,.457,np.unique(hot))
    F=bank(48,269,.337);score,rows=price(F,d,np.unique(np.r_[np.linspace(0.,1.,23),KT]),True)
    rec.update(independent=rows,independent_score=score);save()
    print('INDEPENDENT MACRO CAP UNDER THE INTEGRATED DEPTH CLOCK',score,rows[-1],flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
