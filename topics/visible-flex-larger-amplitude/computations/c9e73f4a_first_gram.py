"""Joint first-fundamental-form fit with independent meridian and angle coordinates."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.fft import dct
from scipy.interpolate import BSpline
from scipy.sparse.linalg import splu

import c9e73f4a_mobile_waist as mobile
from c9e73f4a_conformal_exchange import emit, transfer, geometry

PI=np.pi


def cut(t,lo,hi):
    q=np.clip((t-lo)/(hi-lo),0.,1.)
    w=1.-q**3*(10.-15*q+6*q*q)
    d=-30*q*q*(1-q)**2/(hi-lo)
    dd=-60*q*(1-q)*(1-2*q)/(hi-lo)**2
    return w,d,dd


def field_basis(edge,breaks,left):
    inner=breaks[(breaks>edge+1e-11)&(breaks<1.-1e-11)]
    k=np.r_[np.full(4,edge),inner,np.ones(4)]
    return BSpline(k,np.eye(len(k)-4)[:,left:-3],3)


def meridian(B,t,i=0):
    edge=B.t[0]
    return B(np.clip(t,edge,1.),i)*(t>=edge)[:,None]


def rowtimes(w,A):
    return A.multiply(w[:,None]).tocsr() if sparse.issparse(A) else w[:,None]*A


def quad(A,q):
    q=2*np.asarray(q).ravel()[:,None]*np.arange(A.shape[0])
    co=np.cos(q)
    si=np.sin(q[:,1:])/(2*np.arange(1,A.shape[0]))
    return si@A[1:]+q[:,1:2]/2*A[0],co@A


def arc_data(g,q,with_shape):
    # The constant Fourier coefficient is the actual perimeter divided by 2pi.
    # theta(q) integrates speed/r, preserving the true physical moving waist.
    n=128
    w=np.linspace(0.,PI/2,n+1)
    if isinstance(g,mobile.Mobile):
        a,b=g.base.a,g.base.b
        si,co=np.sin(w),np.cos(w)
        R=(si*si/b**2+co*co/a**2)**-.5
        Rp=-R**3*si*co*(1/b**2-1/a**2)
        k=g.base.orders;B=np.cos(w[:,None]*k);D=-k*np.sin(w[:,None]*k)
        z=g.z[-g.nb:];Y=R[:,None]*B;DY=Rp[:,None]*B+R[:,None]*D
        r,dr=R+Y@z,Rp+DY@z
        speed=np.hypot(r,dr)
        dSpeed=(r[:,None]*Y+dr[:,None]*DY)/speed[:,None]
        ids=np.arange(g.dim-g.nb,g.dim)
    else:
        X=g.base.at([0.],w)[:,0];V=g.base.at([0.],w,0,1)[:,0]
        B=g.design(np.array([0.]),w,0,0)[0];D=g.design(np.array([0.]),w,0,1)[0]
        ids=np.flatnonzero(np.any((B!=0)|(D!=0),axis=0))
        tangent=V*(1+B@g.z)+X*(D@g.z)
        speed=np.linalg.norm(tangent,axis=0)
        dSpeed=np.einsum('cw,cwd->wd',tangent/speed,V[:,:,None]*B[:,ids]+X[:,:,None]*D[:,ids])
    fields=np.column_stack((speed,dSpeed)) if with_shape else speed[:,None]
    a=dct(fields,type=1,axis=0)/n;a[[0,-1]]*=.5
    small=dct(fields[::2],type=1,axis=0)/(n//2);small[[0,-1]]*=.5
    discrepancy=float(np.max(abs(a[:len(small)]-small)))
    rW=a[0,0]
    if rW<=0:raise ValueError('waist arclength collapsed')
    rate=a[:,0]/rW
    if with_shape:
        drW=np.zeros(g.dim);drW[ids]=a[0,1:]
        rate=np.column_stack((rate,(a[:,1:]-rate[:,None]*a[0,1:])/rW))
    else:
        rate=rate[:,None];drW=None
    value,der=quad(rate,q)
    return rW,drW,value,der,ids,discrepancy


class Chart:
    def __init__(self,g,modes,nrad,reciprocal=False,rich=False):
        self.reciprocal,self.rich,self.guide=reciprocal,rich,None
        self.mobile=isinstance(g,mobile.Mobile)
        self.L,self.rho=g.l,g.rho
        self.edge=.014 if self.mobile else 0.
        self.flat=.049/self.L if self.mobile else 0.
        breaks=np.unique(np.r_[np.linspace(0,1,nrad+1),.025,.05,.09,.15,.33,.66,.90,.96])
        self.V=field_basis(self.edge,breaks,3)
        self.Q=field_basis(self.edge,breaks,3 if self.mobile else 2)
        if rich and not self.mobile:
            # Across the mirrored waist latitude is odd and angle is even.
            # Their first radial speed and angular value are genuinely free.
            def add_waist(basis,derivative,indices):
                knots=basis.t;eye=np.eye(len(knots)-4);allB=BSpline(knots,eye,3)
                row=allB(0.,derivative)
                i,j=indices
                entry=eye[:,i]-(row[i]/row[j])*eye[:,j]
                return BSpline(knots,np.column_stack((entry,basis.c)),3)
            self.V=add_waist(self.V,2,(1,2))
            self.Q=add_waist(self.Q,1,(0,1))
        metric_cuts=np.unique(np.r_[breaks,np.linspace(0.,1.,3*g.j+1)]) if rich else breaks
        self.R=field_basis(self.flat,metric_cuts,3 if self.mobile else 2)
        self.k=2*np.arange(modes+1)
        self.nv=self.V.c.shape[1]*len(self.k)
        self.nq=self.Q.c.shape[1]*(len(self.k)-1)
        self.nr=self.R.c.shape[1];self.n=self.nv+self.nq+self.nr+(self.nr if rich else 1)
        self.area_integral=self.R.integrate(self.flat,1.)

    def length(self,c):
        return self.L+(self.area_integral@c[-self.nr:] if self.rich else c[-1])

    def basis(self,t,u):
        k=self.k
        def design(B,k,angle):
            vals=[]
            for i,j in ((0,0),(1,0),(0,1)):
                phi=u[:,None]*k+j*PI/2
                a=(np.sin(phi) if angle else np.cos(phi))*k**j
                vals.append(sparse.kron(sparse.csr_matrix(meridian(B,t,i)),sparse.csr_matrix(a),format='csr'))
            return vals
        return design(self.V,k,False),design(self.Q,k[1:],True)

    def reference(self,v,rW,c,jac):
        B=meridian(self.R,v);B1=meridian(self.R,v,1);baseB=B
        a,at,_=cut(v,self.flat,.91)
        lin=self.rho+self.L*(1-v)
        off=self.nv+self.nq
        if self.reciprocal:
            h=a/rW+(1-a)/lin+B@c[off:off+self.nr]
            hv=at*(1/rW-1/lin)+(1-a)*self.L/lin**2+B1@c[off:off+self.nr]
            r=1/h;rv=-r*r*hv;drW=r*r*a/rW**2
            if jac:B=-r[:,None]**2*B
        else:
            r=a*rW+(1-a)*lin+B@c[off:off+self.nr]
            rv=at*(rW-lin)-(1-a)*self.L+B1@c[off:off+self.nr];drW=a
        b,b1,b2=cut(v,.08,.92)
        # Axial physical arclength is L*v + sigma*(1-b), allowing its actual total.
        if self.rich:
            A=self.L+baseB@c[-self.nr:];Av=B1@c[-self.nr:];sig=sparse.csr_matrix(baseB) if jac else None
        else:
            A=self.L-c[-1]*b1;Av=-c[-1]*b2;sig=-b1
        return r,rv,A,Av,drW,sig,(sparse.csr_matrix(B) if jac else None)


class Bank:
    """Actual world and the chart's hard core/cap jets on the same native grid."""
    def __init__(self,g,chart,t,u,jac=False):
        self.g,self.ch,self.t,self.u=g,chart,np.asarray(t),np.asarray(u)
        self.vB,self.qB=chart.basis(self.t,self.u)
        ns,nu=len(t),len(u);N=ns*nu
        TT,UU=np.meshgrid(t,u,indexing='ij');T,U=TT.ravel(),UU.ravel()
        self.T,self.U=T,U
        self.W=[];self.dW=[]
        for i,j in ((0,0),(1,0),(0,1)):
            raw=g.base.at(t,u,i,j).reshape(3,N)
            self.W.append(raw)
            if jac:self.dW.append(g.design(t,u,i,j).reshape(N,g.dim))
        X0,S0,V0=self.W
        B,D,H=self.dW if jac else [g.design(t,u,i,j).reshape(N,g.dim) for i,j in ((0,0),(1,0),(0,1))]
        f=1+B@g.z;ft=D@g.z;fu=H@g.z
        X=X0*f;S=S0*f+X0*ft;V=V0*f+X0*fu
        self.I=np.stack([(S*S).sum(0),(S*V).sum(0),(V*V).sum(0)])
        if jac:
            def pair(a,b):return np.sum(a*b,axis=0)
            self.dI=np.stack([2*(rowtimes(pair(S,S0),B)+rowtimes(pair(S,X0),D)),
               rowtimes(pair(S,V0)+pair(V,S0),B)+rowtimes(pair(S,X0),H)+rowtimes(pair(V,X0),D),
               2*(rowtimes(pair(V,V0),B)+rowtimes(pair(V,X0),H))])
        c,ct,_=cut(T,chart.edge,.17)
        L=chart.L
        core=c*(X[0]/L-T)
        base=[T+core,1+ct*(X[0]/L-T)+c*(S[0]/L-1),c*V[0]/L]
        if chart.mobile:
            W=X0[2]-1j*X0[1]
            phi=U+np.angle(W*np.exp(-1j*U))
            phit=((S0[2]-1j*S0[1])/W).imag
            phiu=((V0[2]-1j*V0[1])/W).imag
        else:phi=U;phit=np.zeros(N);phiu=np.ones(N)
        rw,dr,phase,rate,ids,disc=getattr(chart,'arc_data',arc_data)(g,phi,jac)
        self.rW,self.drW,self.arc_discrepancy=rw,dr,disc
        base.extend([U+c*(phase[:,0]-U),ct*(phase[:,0]-U)+c*rate[:,0]*phit,
                     1+c*(rate[:,0]*phiu-1)])
        self.base=np.asarray(base)
        if chart.guide is not None:self.base+=chart.guide.fields(self.t,self.u)
        if jac:
            dx=rowtimes(X0[0]/L,B)
            ds=rowtimes(S0[0]/L,B)+rowtimes(X0[0]/L,D)
            du=rowtimes(V0[0]/L,B)+rowtimes(X0[0]/L,H)
            a=rowtimes(c,dx);b=rowtimes(ct,dx)+rowtimes(c,ds);d=rowtimes(c,du)
            self.dbase=[a,b,d]
            for small in (rowtimes(c,phase[:,1:]),rowtimes(ct,phase[:,1:])+rowtimes(c*phit,rate[:,1:]),
                          rowtimes(c*phiu,rate[:,1:])):
                f=np.zeros((N,g.dim));f[:,ids]=small;self.dbase.append(f)
        if hasattr(chart,'transport'):
            chart.transport.apply(self,g,self.t,self.u,jac,chart.transport_mix,(B,D,H))
        self.W=self.dW=None

    def fields(self,c):
        ch=self.ch;a,b=c[:ch.nv],c[ch.nv:ch.nv+ch.nq]
        return [self.base[i]+B@(a if i<3 else b) for i,B in enumerate(self.vB+self.qB)]

    def evaluate(self,c,der=False,shape=False):
        v,vt,vu,theta,qt,qu=self.fields(c)
        R,Rv,A,Av,lift,sig,B=self.ch.reference(v,self.rW,c,der)
        V=(vt,vu);Q=(qt,qu)
        E,F,G=getattr(self,'normalizer',self.I);sch=G-F*F/E
        if min(E.min(),sch.min())<=0:raise ArithmeticError('the world tangent frame collapsed')
        ell=F/E;scale=np.sqrt(E*sch)
        D=[];J=[];JS=[]
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            vv=V[i]*V[j];qq=Q[i]*Q[j]
            D.append(A*A*vv+R*R*qq-self.I[k])
            if der:
                a=2*(A*Av*vv+R*Rv*qq)
                vi=A*A*V[j];vj=A*A*V[i];qi=R*R*Q[j];qj=R*R*Q[i]
                vpart=rowtimes(a,self.vB[0])+rowtimes(vi,self.vB[1+i])+rowtimes(vj,self.vB[1+j])
                qpart=rowtimes(qi,self.qB[1+i])+rowtimes(qj,self.qB[1+j])
                rpart=rowtimes(2*R*qq,B)
                apart=rowtimes(2*A*vv,sig) if self.ch.rich else (2*A*sig*vv)[:,None]
                J.append(sparse.hstack([vpart,qpart,rpart,apart],format='csr'))
                if shape:
                    d=self.dbase
                    JS.append(rowtimes(a,d[0])+rowtimes(vi,d[1+i])+rowtimes(vj,d[1+j])
                        +rowtimes(qi,d[4+i])+rowtimes(qj,d[4+j])+(2*R*qq*lift)[:,None]*self.drW-self.dI[k])
        def white(M):
            x,y,z=M
            return [rowtimes(1/E,x),rowtimes(1/scale,y-rowtimes(ell,x)),
                    rowtimes(1/sch,z-rowtimes(2*ell,y)+rowtimes(ell*ell,x))]
        a,b,d=white([x[:,None] for x in D]);res=np.stack([a[:,0],b[:,0],d[:,0]])
        tr=(res[0]+res[2])/2;radius=np.hypot((res[0]-res[2])/2,res[1])
        eigen=np.stack([tr-radius,tr+radius])
        # Eigenvalues of T^{-1/2}(I-T)T^{-1/2} are -e/(1+e) for
        # e in spec(I^{-1/2}(T-I)I^{-1/2}). All phases have the same spatial supremum.
        actual=np.where(eigen>-.999999999,abs(eigen/(1+eigen)),np.inf)
        det=vt*qu-vu*qt
        info=dict(peak=float(actual.max()),rms=float(np.sqrt(np.mean(actual**2))),
                  inverse_peak=float(np.max(abs(eigen))),v_t_min=float(min(vt)),angle_u_min=float(min(qu)),
                  det_min=float(min(det)),R_min=float(min(R)),A_min=float(min(A)),
                  latitude_range=[float(min(v)),float(max(v))],waist_to_rim_length=float(self.ch.length(c)),waist_to_pole_length=float(self.ch.length(c)+self.ch.rho))
        return res,info,(white(J) if der else None),(white(JS) if shape else None)

    def initialize(self):
        ch=self.ch;c=np.zeros(ch.n)
        v,vt,vu,q,qt,qu=self.fields(c)
        R,Rv,A,Av,lift,sig,B=ch.reference(v,self.rW,c,True)
        det=vt*qu-vu*qt
        if min(qu.min(),det.min())<=0:raise ArithmeticError('the starting chart changed its orientation')
        E,F,G=self.I
        center=np.sqrt(E*qu**2-2*F*qt*qu+G*qt**2)/det
        target=np.sqrt(E*vu**2-2*F*vt*vu+G*vt**2)/det
        B=sparse.csr_matrix(meridian(ch.R,v));off=ch.nv+ch.nq
        def solve(y,y0):
            W=rowtimes(1/np.maximum(.01,y),B)
            normal=(W.T@W).toarray()
            # Penalize second differences only in unobserved or weakly observed reference rows.
            D=np.diff(np.eye(ch.nr),2,axis=0)
            normal+=1e-5*(D.T@D)+1e-9*np.eye(ch.nr)
            least=np.linalg.solve(normal,W.T@((y-y0)/np.maximum(.01,y)))
            if not ch.rich:return least
            from scipy.optimize import linprog
            f=(y0-y)/np.maximum(.01,y)
            N,n=W.shape
            block=sparse.vstack((W,-W),format='csr')
            J=sparse.hstack((block,-np.ones((2*N,1))),format='csr')
            rhs=np.r_[-f,f]
            first=linprog(np.r_[np.zeros(n),1.],A_ub=J,b_ub=rhs,
                          bounds=[(-15.,15.)]*n+[(0.,None)],method='highs')
            if not first.success:raise ArithmeticError('fixed-coordinate radial Chebyshev fit failed')
            eps=first.x[-1]*1.002+5e-7
            near=sparse.vstack((sparse.eye(n),-sparse.eye(n)),format='csr')
            JJ=sparse.vstack((sparse.hstack((block,sparse.csr_matrix((2*N,1)))),
                              sparse.hstack((near,-np.ones((2*n,1))))),format='csr')
            nextfit=linprog(np.r_[np.zeros(n),1.],A_ub=JJ,b_ub=np.r_[rhs+eps,least,-least],
                            bounds=[(-15.,15.)]*n+[(0.,None)],method='highs')
            return nextfit.x[:-1] if nextfit.success else first.x[:-1]
        if ch.reciprocal:c[off:off+ch.nr]=solve(1/target,1/R)
        else:c[off:off+ch.nr]=solve(target,R)
        if ch.rich:c[-ch.nr:]=solve(center,np.full_like(center,ch.L))
        return c


def admissible(info):
    return (min(info[k] for k in ('v_t_min','angle_u_min','det_min','R_min','A_min'))>.001
            and info['latitude_range'][0]>-3e-8 and info['latitude_range'][1]<1+3e-8)


def stacked(J):
    return sparse.vstack([J[0],2**.5*J[1],J[2]],format='csr') if sparse.issparse(J[0]) else np.concatenate([J[0],2**.5*J[1],J[2]])


def factor(J,w,damp):
    B=rowtimes(w,J);normal=(B.T@B).tocsc()
    diag=np.maximum(normal.diagonal(),1e-8)
    return B,splu(normal+sparse.diags(damp*diag+1e-11,format='csc'))


def weights(r):
    local=np.abs(.5*(r[0]+r[2]))+np.hypot(.5*(r[0]-r[2]),r[1])
    return np.tile(1.+np.minimum(5.,local/max(np.quantile(local,.82),1e-7))**1.5,3)


def merit(m):
    return .35*m['peak']+m['rms']


def fit(bank,c,steps,log=False):
    c=bank.initialize() if c is None else c.copy()
    damp=2e-5
    for it in range(steps):
        r,m,J,_=bank.evaluate(c,True)
        if log:emit('direct_chart_fit',iteration=it,**m)
        w=weights(r);B,lu=factor(stacked(J),w,damp)
        dc=-lu.solve(B.T@(w*stacked(r)))
        best=None
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            nc=c+alpha*dc
            rr,mm,_,_=bank.evaluate(nc)
            if not admissible(mm):continue
            if merit(mm)<merit(m)*(1.-1e-5) and (best is None or merit(mm)<merit(best[0])):
                best=mm,nc
        if best is None:
            damp*=16
            if damp>.06:break
        else:
            c=best[1]
            damp=max(1e-8,damp*.4)
    return c,bank.evaluate(c)[1]


def grid(g,ch,nang,refine=0):
    cuts=np.unique(np.r_[g.conformal_breaks,np.arange(g.j+1)/g.j,ch.V.t,ch.flat,
                         1.-g.endcap.width/g.l,1.-g.endcap.width/(4*g.l)])
    cuts=cuts[np.r_[True,np.diff(cuts)>1e-9]]
    parts=[cuts]
    for j in range(refine+1):parts.append(cuts[:-1]+(j+.5)/(refine+1)*np.diff(cuts))
    return np.unique(np.concatenate(parts)),np.linspace(0,PI/2,nang)


def ray_model(bank,c):
    r,info,J,S=bank.evaluate(c,True,True)
    w=weights(r);B,lu=factor(stacked(J),w,1e-7)
    I=stacked(S);T=-lu.solve(np.asarray(B.T@(w[:,None]*I)))
    # The chart/profile Schur response is initialized at every true nonlinear trial.
    J=[s+j@T for s,j in zip(S,J)]
    phase=.5*np.arctan2(2*r[1],r[0]-r[2])
    angles=np.column_stack([phase,phase+PI/2]+[np.full_like(phase,j*PI/6) for j in range(6)])
    x,y=np.cos(angles),np.sin(angles)
    def project(a):
        return np.stack([x[:,j]**2*a[0]+2*x[:,j]*y[:,j]*a[1]+y[:,j]**2*a[2] for j in range(x.shape[1])],axis=1)
    rr=project(r)
    directions=np.stack([rowtimes(x[:,j]**2,J[0])+rowtimes(2*x[:,j]*y[:,j],J[1])+rowtimes(y[:,j]**2,J[2])
                          for j in range(x.shape[1])],axis=1)
    return np.concatenate([rr,-rr],axis=1)/2,np.concatenate([directions,-directions],axis=1)/2,T



def optimize_angle(bank,c):
    from c9e73f4a_theta_cone import AngularCone
    v,vt,vu,q,qt,qu=bank.fields(c)
    R,_,A,*_=bank.ch.reference(v,bank.rW,c,False)
    E,F,G=bank.I;d=E*G-F*F
    h=G*vt-F*vu;k=E*vu-F*vt
    w=np.sqrt((h*vt+k*vu)/d)
    p=R/(d*w);s=R/(np.sqrt(d)*w)
    b=p*(h*qt+k*qu);z=s*(vt*qu-vu*qt)
    Db=rowtimes(p*h,bank.qB[1])+rowtimes(p*k,bank.qB[2])
    Dz=rowtimes(s*vt,bank.qB[2])-rowtimes(s*vu,bank.qB[1])
    basis=bank.ch
    weight=np.tile(1.+(basis.k[1:]/basis.k[-1])**2,basis.Q.c.shape[1])
    inputs={}
    if basis.reciprocal:
        # For current R the relative inverse radius after a coefficient
        # variation is 1 + R * (new_h-old_h).  The hard reciprocal
        # lift at the two ends is fixed in this subproblem.
        zeros=sparse.csr_matrix((len(v),basis.nr))
        Db=sparse.hstack((Db,zeros),format='csr');Dz=sparse.hstack((Dz,zeros),format='csr')
        H=sparse.hstack((sparse.csr_matrix((len(v),basis.nq)),
                         sparse.csr_matrix(R[:,None]*meridian(basis.R,v))),format='csr')
        weight=np.r_[weight,np.full(basis.nr,.5)];inputs['H']=H.toarray()
    cone=AngularCone(A*w,b,z,Db.toarray(),Dz.toarray(),(len(bank.t),len(bank.u)),weight,**inputs)
    before=bank.evaluate(c)[1];start=cone.maximum(np.zeros(len(weight)))
    if abs(before['peak']-start)>2e-8*max(1.,start):
        raise ArithmeticError('fixed-phase and world Gram eigenvalues disagree')
    if not np.isfinite(start) or start>=.99:
        emit('fixed_latitude_angular_cone',radial_floor=cone.fixed_floor,initial=start,
             reason='the current clock is outside the epsilon<1 branch')
        return c,before
    dx,history=cone.solve(6)
    cc=c.copy();cc[basis.nv:basis.nv+len(dx)]+=dx
    result=bank.evaluate(cc)[1]
    keep=admissible(result) and result['peak']<=before['peak']+1e-10
    emit('fixed_latitude_angular_cone',radial_floor=cone.fixed_floor,initial=start,actual=result['peak'],
         accepted=keep,history=history)
    return (cc,result) if keep else (c,before)

def cap_and_waist(g,chart,c):
    u=np.linspace(0.,PI/2,53)
    t=np.array([0.,1.]) if not chart.mobile else np.array([0.,chart.edge/2,chart.edge,1.])
    b=Bank(g,chart,t,u)
    v,vt,vu,q,qt,qu=b.fields(c)
    r,_,_,_,_,_,_=chart.reference(v,b.rW,c,False)
    residual,info,_,_=b.evaluate(c)
    waist=(0,1) if not chart.mobile else (0,3)
    return dict(waist_or_core_inverse_Gram=float(abs(residual.reshape(3,len(t),len(u))[:,slice(*waist)]).max()),
                body_rim_inverse_Gram=float(abs(residual.reshape(3,len(t),len(u))[:,-1]).max()),
                arc_Fourier_discrepancy=b.arc_discrepancy,core_reference_Rmax=float(np.max(abs(r.reshape(len(t),len(u))[slice(*waist)]-b.rW))),
                target_disk_R_rim=float(r[-1]),disk_clock='exact native angle on the true rolled isometric polar disk')

def check(bank,make,c):
    g,ch=bank.g,bank.ch
    t=np.array([0.,.013,.078,.231,.557,.821,1.]);u=np.array([.056,.44,.96,1.41])
    b=Bank(g,ch,t,u,True);r,m,J,S=b.evaluate(c,True,True)
    rng=np.random.default_rng(1309)
    dz=rng.normal(size=g.dim);dz/=np.linalg.norm(dz)
    dc=rng.normal(size=len(c));dc/=np.linalg.norm(dc)
    pred=np.stack([j@dc+s@dz for j,s in zip(J,S)])
    errors=[]
    for h in (3e-7,1e-7):
        plus=Bank(make(g.z+h*dz),ch,t,u);minus=Bank(make(g.z-h*dz),ch,t,u)
        plus.normalizer=minus.normalizer=b.I
        fd=(plus.evaluate(c+h*dc)[0]-minus.evaluate(c-h*dc)[0])/(2*h)
        errors.append(float(np.max(abs(pred-fd))/max(1.,np.max(abs(pred)))))
    emit('joint_two_coordinate_world_derivative',relative_errors=errors)
    if min(errors)>1e-5:raise ArithmeticError('direct full Gram derivative failed')


def clock_probes(g,ch,c):
    def point(t,u):
        b=Bank(g,ch,np.array([t]),np.array([u]))
        v,vt,vu,q,qt,qu=[a.item() for a in b.fields(c)]
        E,F,G=b.I[:,0];R,_,A,*_=ch.reference(np.array([v]),b.rW,c,False)
        P=np.array([[vt,vu],[qt,qu]])
        target=P.T@np.diag([A.item()**2,R.item()**2])@P
        return np.array([v,q]),P,np.array([[E,F],[F,G]]),target
    def err(I,T):
        L=np.linalg.inv(np.linalg.cholesky(T))
        return float(max(abs(np.linalg.eigvalsh(L@(I-T)@L.T))))
    peak=movement=jac_error=0.;count=0
    for t,u in ((0.,.19),(.012,.69),(.17,.33),(.391,1.23),(.714,.88),(1.,.715)):
        H,J,I,T=point(t,u)
        for angle in (0.,PI/6,PI/3,PI/2):
            z=H+np.array([0.,angle])
            ti,ui=t,u+angle
            for it in range(12):
                hh,jj,ii,tt=point(ti,ui);d=hh-z
                if np.max(abs(d))<1e-11:break
                step=np.linalg.solve(jj,d)
                ti=np.clip(ti-step[0],0.,1.);ui-=step[1]
            else:raise ArithmeticError('the actual finite material phase did not invert')
            # The full phase derivative, including the actual world location.
            D=np.linalg.solve(jj,J);pulled=D.T@ii@D
            peak=max(peak,err(pulled,T));movement=max(movement,err(pulled,I))
            jac_error=max(jac_error,err(D.T@tt@D,T));count+=1
    return dict(sites=6,phases=4,cases=count,fixed_g_peak=peak,against_initial_world=movement,
                invariant_target_covariance_error=jac_error)


def world_merit(m,h):
    return (merit(m)+.024*max(0.,h['kD']-9.995)
            +.30*max(0.,-h.get('phi_normalized_min',0.))+3*max(0.,.200001-h['delta_over_D']))


def family(args):
    oldmake,old=transfer(args.source,args.warm)
    if args.kind=='archived':
        def make(z):
            g=oldmake(z);g.nb=0;return g
        return make,make(old.z)
    cfg=dict(core=.025,close=.18,outer=.55,mobile_modes=4,shape_modes=8)
    if args.mobile_state:
        buf=args.mobile_state.read_bytes()
        if not args.mobile_sha or hashlib.sha256(buf).hexdigest()!=args.mobile_sha:
            raise ValueError('wrong archived mobile world state')
        saved=json.loads(buf);cfg.update({k:saved[k] for k in cfg});z=saved['shape']
    else:z=None
    graft=mobile.CarriedCore(old,cfg['core'],cfg['close'],cfg['outer'],cfg['mobile_modes'])
    make=lambda x:mobile.Mobile(graft,cfg['shape_modes'],x)
    return make,make(z)


def audit(g,ch,c,nang):
    out=[]
    # Freeze all world, chart and reference coefficients across both independent rules.
    for refinement in (1,3):
        t,u=grid(g,ch,nang+7*refinement,refinement)
        parts=[Bank(g,ch,t[i:i+5],u).evaluate(c)[1] for i in range(0,len(t),5)]
        out.append(dict(radial=len(t),angular=len(u),peak=max(x['peak'] for x in parts),
                  det_min=min(x['det_min'] for x in parts),v_t_min=min(x['v_t_min'] for x in parts),
                  angle_u_min=min(x['angle_u_min'] for x in parts),R_min=min(x['R_min'] for x in parts),
                  A_min=min(x['A_min'] for x in parts)))
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('warm',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--kind',choices=('archived','mobile'),required=True)
    p.add_argument('--mobile-state',type=Path);p.add_argument('--mobile-sha')
    p.add_argument('--modes',type=int,default=10);p.add_argument('--radial',type=int,default=28)
    p.add_argument('--angles',type=int,default=33);p.add_argument('--steps',type=int,default=5)
    p.add_argument('--chart-steps',type=int,default=16);p.add_argument('--trust',type=float,default=.0016)
    p.add_argument('--prototype',action='store_true')
    p.add_argument('--reciprocal-profile',action='store_true')
    p.add_argument('--guide',type=int,default=0);p.add_argument('--guide-factor',type=int,default=2)
    p.add_argument('--guide-oversample',type=int,default=3)
    p.add_argument('--guide-in',type=Path);p.add_argument('--guide-sha')
    p.add_argument('--chart-in',type=Path);p.add_argument('--chart-sha')
    a=p.parse_args();make,g=family(a)
    ch=Chart(g,a.modes,a.radial,a.reciprocal_profile,bool(a.guide));t,u=grid(g,ch,a.angles)
    if a.prototype and not a.guide:
        t=np.unique(np.r_[np.linspace(0,1,23),ch.edge,.025,.06,.11,.16,.27,.7,.89]);u=np.linspace(0,PI/2,a.angles)
    a.out.mkdir(parents=True,exist_ok=True)
    guide_hash=None
    if a.guide:
        from c9e73f4a_harmonic_guide import Guide
        if a.guide_in:
            ch.guide=Guide.read(a.guide_in,a.guide_sha);report=dict(restored=a.guide_sha)
        else:
            ch.guide,report=Guide.build(g,ch,a.guide,a.guide_factor,a.guide_oversample)
        guide_hash=ch.guide.save(a.out/'guide.json')
        emit('genuine_harmonic_material_guide',sha256=guide_hash,**report)
    if bool(a.chart_in)!=bool(a.guide_in):raise ValueError('resume the actual saved guide and coordinate state together')
    if a.chart_in:
        buf=a.chart_in.read_bytes()
        if not a.chart_sha or hashlib.sha256(buf).hexdigest()!=a.chart_sha:raise ValueError('wrong coordinate state')
        d=json.loads(buf)
        if (d['world']!=a.kind or d['fixed_guide_sha256']!=guide_hash or d['angular_modes']!=a.modes or
            d['radial_intervals']!=a.radial or d['reciprocal_profile']!=a.reciprocal_profile or
            d['base_sha256']!=hashlib.sha256(a.source.read_bytes()).hexdigest() or
            d['warm_sha256']!=hashlib.sha256(a.warm.read_bytes()).hexdigest() or
            d.get('source_shape_sha256')!=a.mobile_sha):
            raise ValueError('saved physical world, basis and guide do not match')
        g=make(np.array(d['world_shape']))
        c=np.array(d['coordinates_and_fixed_metric'])
        if c.shape!=(ch.n,):raise ValueError('saved material chart has the wrong size')
        m=Bank(g,ch,t,u).evaluate(c)[1];emit('resumed_actual_first_Gram',sha256=a.chart_sha,fit=m)
    else:
        initial_bank=Bank(g,ch,t,u)
        c,m=fit(initial_bank,None,a.chart_steps,True)
        c,m=optimize_angle(initial_bank,c)
        del initial_bank
    check(Bank(g,ch,np.array([0.,1.]),np.array([0.,PI/2])),make,c)
    def write(it):
        d=dict(world=a.kind,world_shape=g.z.tolist(),coordinates_and_fixed_metric=c.tolist(),
               angular_modes=a.modes,radial_intervals=a.radial,reciprocal_profile=a.reciprocal_profile,cap_native=True,
               base_sha256=hashlib.sha256(a.source.read_bytes()).hexdigest(),fixed_guide_sha256=guide_hash,full_meridian_profile=bool(a.guide),
               warm_sha256=hashlib.sha256(a.warm.read_bytes()).hexdigest(),source_shape_sha256=a.mobile_sha)
        f=a.out/f'first{it}.json';f.write_text(json.dumps(d,sort_keys=True)+'\n')
        return hashlib.sha256(f.read_bytes()).hexdigest()
    emit('initial_explicit_clock',fit=m,core=cap_and_waist(g,ch,c),state_sha256=write(0))
    if a.prototype:
        if a.guide:emit('frozen_genuine_guide_grid',rules=audit(g,ch,c,a.angles))
        emit('prototype_actual_material_phases',probes=clock_probes(g,ch,c),geometry=mobile.ham.state_geometry(g));return
    geo=mobile.ham.state_geometry(g)
    for it in range(a.steps):
        b=Bank(g,ch,t,u,True);rr,jj,proj=ray_model(b,c)
        emit('source',iteration=it,direct_clock=m,world=geo)
        target=max(9.986,geo['kD']-min(.65,max(.025,.18*max(0.,geo['kD']-10.))))
        budget=mobile.Budget(g,rr,jj,geo,a.trust,target)
        before=world_merit(m,geo);best=None
        for retry in range(4):
            budget.trust=a.trust*.63**retry
            xx,pred=budget.solve()
            emit('physical_first_Gram_model',iteration=it,retry=retry,target=target,**pred)
            if xx is None:
                if target<geo['kD']:
                    target=geo['kD']+.008;budget=mobile.Budget(g,rr,jj,geo,budget.trust,target);continue
                break
            for alpha in (1.,.5,.25,.125,.0625):
                dz=alpha*xx[:g.dim];h=make(g.z+dz)
                if h.nb and abs(h.z[-h.nb:]).sum()>.2:continue
                gg=geometry(h)
                if gg['kD']>target+.002:budget.exchange(h,gg,dz)
                if gg['delta_over_D']<.19999 or gg['kD']>max(10.065,geo['kD']+.045):continue
                cc,mm=fit(Bank(h,ch,t,u),c+proj@dz,5)
                if not admissible(mm) or world_merit(mm,gg)>=before-2e-8:continue
                gg.update(mobile.screen(h,gg['D_sample'],True))
                score=world_merit(mm,gg)
                if score<before-2e-8 and (best is None or score<best[0]):best=score,h,cc,mm,gg,alpha
            if best is not None:break
        del b,rr,jj,budget
        if best is None:
            emit('direct_physical_stall',iteration=it);break
        _,g,c,m,geo,alpha=best
        emit('accepted_first_Gram_world',iteration=it+1,alpha=alpha,fit=m,geometry=geo,state_sha256=write(it+1))
    emit('frozen_direct_metric_refinement',rules=audit(g,ch,c,a.angles),core=cap_and_waist(g,ch,c),
         actual_phases=clock_probes(g,ch,c),geometry=mobile.ham.state_geometry(g))


if __name__=='__main__':
    main()
