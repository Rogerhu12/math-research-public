"""Compute both physical principal stretches on the full free-bearing area-preserving rolling sphere."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq

import entire
import move


def riemann(t,alpha,beta):
    t=np.clip(t,0.,1.);e=.024;L=(beta-alpha)/(1-e)
    u=np.minimum(t,1-t);v=np.minimum(u/e,1.)
    g=np.where(u<e,e*v**3*(1-v/2),u-e/2)
    theta=np.where(t<.5,alpha+L*g,beta-L*g)
    return np.cos(theta),np.sin(theta),L*v**2*(3-2*v)


def primitive_cut(x,w):
    y=np.clip(x,0.,1.);left=y<=.5;z=np.minimum(y,1-y);v=np.minimum(1.,z/w)
    raw=np.where(z<w,w*v**4*(2.5+v*(-3+v)),z-w/2)/(1-w)
    q,q1,q2=entire.quintic(v)
    return np.where(left,raw,1-raw),q/(1-w),np.where(left,1.,-1.)*q1/(w*(1-w)),q2/(w*w*(1-w))


def cutoff(x,w):
    # Constant open end collars as in the exact global chart.
    scale=1-w/4
    v,h,k,m=primitive_cut((x-w/8)/scale,w/2)
    return v,h/scale,k/scale**2,m/scale**3


class Atlas:
    def __init__(self,o,cfg):
        self.o=o;self.cfg=cfg;self.kt=o.kt
        self.sh=o.cfg['shape'];self.b=self.sh['shell_radius'];self.off=self.sh['shell_offset'];self.ro=self.sh['outer_roll']
        self.slot=self.b-o.body.r0;self.width=min(.12,(1-self.off/self.slot)/3)
        self.ext=np.cumsum([0,self.kt*self.b,self.kt*self.ro*o.body.full.length,self.kt*self.slot])
        self.edge=np.r_[self.ext,self.ext[-1]+o.edges[1:]]
        self.end=self.edge[-1]
        self.e0=self.ext[-1]+o.edges[2];self.L=o.cfg['vertical'];self.loss=.96*o.a
        # Smooth polar density moments use the true turns, and antiderivatives
        # are built from Gauss integrals plus physical endpoint density.
        knots=list(self.edge)
        for i,(a,b) in enumerate(zip(self.edge[:-1],self.edge[1:])):
            knots.extend(np.linspace(a,b,cfg['panels']+1))
            if i in (1,4,6,8):knots.extend(a+(b-a)*np.array([.024,.976]))
            if i==2:
                f=self.width/8+(1-self.width/4)*self.width/2
                rel=np.r_[np.linspace(0.,self.width/8,4),np.linspace(self.width/8,f,41)]
                knots.extend(a+(b-a)*np.r_[rel,1-rel])
        for j in range(14):
            ell=.125/2**j
            knots.extend(self.ext[-1]+o.kt*o.body.r0*(-np.expm1(-ell*(1+np.array([0.,.375,.5,.875,1.])))))
        self.s=np.unique(np.asarray(knots));self.s=self.s[(self.s>=0)&(self.s<=self.end)]
        ix=np.r_[True,np.diff(self.s)>5e-13];self.s=self.s[ix];self.s[0]=0.;self.s[-1]=self.end
        ga,w=np.polynomial.legendre.leggauss(cfg['order'])
        a=self.s[:-1];h=np.diff(self.s);nodes=(a[:,None]+.5*h[:,None]*(ga+1)).ravel()
        p,j=self.density(nodes);z=np.stack([p,j],axis=-1).reshape(len(h),len(w),2)
        levels=np.vstack([np.zeros((1,2)),np.cumsum(.5*h[:,None]*np.einsum('nki,k->ni',z,w),axis=0)])
        pe,je=self.density(self.s)
        self.pc=CubicHermiteSpline(self.s,levels,np.stack([pe,je],axis=-1))
        self.M,self.c=levels[-1];self.loss_ratio=self.loss/self.M
        # Both angular charts are constant near the two genuine poles.
        self.cut_width=.12
        self.vmin=1-abs(self.c)/((self.M-self.loss)*(1-self.cut_width/4)*(1-self.cut_width/2))
        if self.vmin<=0:raise ValueError('area shear not monotone')
        self.zcache={}
        self.first=o.body.r0*(-np.expm1(-.25))

    def density(self,s):
        s=np.asarray(s);o=self.o;p=np.empty_like(s);j=np.zeros_like(s)
        for i in range(9):
            ids=(s>=self.edge[i])&((s<=self.edge[i+1]) if i==8 else (s<self.edge[i+1]))
            if not ids.any():continue
            d=s[ids]-self.edge[i];L=self.edge[i+1]-self.edge[i];u=d/L
            if i==0:p[ids]=d/self.kt**2
            if i==1:p[ids]=(self.b+self.ro*o.body.full.curve(1-u)[0])/self.kt
            if i==2:
                rho=self.b-d/self.kt;rate=self.off/self.slot*cutoff((rho-o.body.r0)/self.slot,self.width)[1]
                p[ids]=rho/self.kt;j[ids]=p[ids]*rate
            if i==3:
                rho=o.body.r0-d/o.kt;q=np.asarray([self.tail_slope(z) for z in d])
                p[ids]=rho*np.sqrt(1+q*q)/o.kt
            if i==4:p[ids]=o.body.r1-o.rf*o.body.flare.curve(u)[0]
            if i in (5,7):p[ids]=o.a
            if i==6:
                p[ids]=o.a
                rate=riemann(u,0.,np.pi/2)[2]
                j[ids]=-o.a**2*rate/o.lengths[3]
            if i==8:p[ids]=o.a-o.rn*o.body.nose.curve(u)[1]
        return p,j

    def tail_slope(self,d):
        if d<=2.e-15:return 0.
        o=self.o;sig=-math.log1p(-d/(o.kt*o.body.r0));j=max(0,math.ceil(math.log2(.125/sig)))
        ell=.125/2**j;v=max(0.,min(1.,sig/ell-1.))
        return .125*ell**2*entire.closed.slope_value(ell,v,True,128.)[0]

    def gamma(self,s):
        return move.clock((s-self.e0)/self.L,self.cfg['clock'])[0]

    def area_data(self,s,u,t):
        P,C=self.pc(s).T;p,j=self.density(s)
        g,g1,_=move.clock((s-self.e0)/self.L,self.cfg['clock']);eta=self.loss_ratio
        scale=1/(1-t*eta)
        w=scale*(P+C*np.cos(u)-t*self.loss*g)/self.M;w_u=-scale*C*np.sin(u)/self.M
        w_s=scale*(p+j*np.cos(u)-t*self.loss*g1/self.L)/self.M
        w_t=scale*(eta*w-self.loss*g/self.M)
        return w,w_s,w_u,w_t,scale*self.c/self.M

    def to(self,s,u,t,velocity=False):
        w,ws,wu,wt,c=self.area_data(s,u,t)
        # Safeguarded monotone Newton, with the true equation near either pole.
        v=np.clip(w,0.,1.)
        for _ in range(8):
            h,h1,_,_=cutoff(v,self.cut_width);v-= (v+c*h*np.cos(u)-w)/(1+c*h1*np.cos(u))
        h,h1,h2,_=cutoff(v,self.cut_width);D=1+c*h1*np.cos(u)
        U=u+c*h1*np.sin(u);vs=ws/D;vu=(wu+c*h*np.sin(u))/D;g=c*h2*np.sin(u)
        j=np.stack([vs,vu,g*vs,D+g*vu],axis=-1).reshape(-1,2,2)
        if velocity:
            ct=c*self.loss_ratio/(1-t*self.loss_ratio);vt=(wt-ct*h*np.cos(u))/D
            return np.stack([v,U/(2*np.pi)],axis=-1),np.stack([vt,(ct*h1*np.sin(u)+g*vt)/(2*np.pi)],axis=-1)
        j[:,1]/=2*np.pi
        return np.stack([v,U/(2*np.pi)],axis=-1),j

    def inverse(self,Y,t):
        v,ang=Y.T;U=2*np.pi*ang;h,h1,_,_=cutoff(v,self.cut_width)
        c=self.c/(self.M-self.loss*t);u=U.copy()
        for _ in range(8):u-=(u+c*h1*np.sin(u)-U)/(1+c*h1*np.cos(u))
        target=(self.M-self.loss*t)*(v+c*h*np.cos(u));co=np.cos(u)
        a=np.zeros_like(v);b=np.full_like(v,self.end)
        for _ in range(43):
            s=(a+b)/2;P,C=self.pc(s).T
            use=P+C*co-t*self.loss*self.gamma(s)<target
            a=np.where(use,s,a);b=np.where(use,b,s)
        return (a+b)/2,u

    def position(self,s,u,t):
        o=self.o;X=np.empty((len(s),3));P=np.empty_like(X);Q=np.empty_like(X)
        Z=entire.EZ;ex=entire.EX;ey=entire.EY
        for i in range(9):
            use=(s>=self.edge[i])&((s<=self.edge[i+1]) if i==8 else (s<self.edge[i+1]))
            if not use.any():continue
            d=(s[use]-self.edge[i]);f=d/(self.edge[i+1]-self.edge[i]);th=u[use];c=np.cos(th)[:,None];h=np.sin(th)[:,None]
            er=c*ex+h*ey;et=-h*ex+c*ey
            if i==0:
                v=self.off*ex+(d/self.kt)[:,None]*er-self.ro*o.body.full.curve(1.)[1]*Z
                p=er/self.kt;q=(d/self.kt)[:,None]*et
            if i==1:
                aa,bb=o.body.full.curve(1-f);ct,st,_=riemann(1-f,0.,np.pi)
                rad=self.b+self.ro*aa;v=self.off*ex+rad[:,None]*er-self.ro*bb[:,None]*Z
                p=(-ct[:,None]*er+st[:,None]*Z)/self.kt;q=rad[:,None]*et
            if i==2:
                rad=self.b-d/self.kt;g,g1,_,_=cutoff((rad-o.body.r0)/self.slot,self.width)
                v=(self.off*g)[:,None]*ex+rad[:,None]*er
                p=-(er+(self.off/self.slot*g1)[:,None]*ex)/self.kt;q=rad[:,None]*et
            if i==3:
                for dd in np.unique(d):
                    if dd not in self.zcache:self.zcache[dd]=o.tail(float(dd))[:3]
                rz=np.array([self.zcache[dd] for dd in d]);v=rz[:,0,None]*er+rz[:,1,None]*Z
                p=(-er+rz[:,2,None]*Z)/self.kt;q=rz[:,0,None]*et
            if i==4:
                aa,bb=o.body.flare.curve(f);ct,st,_=riemann(f,math.atan(o.qend),np.pi/2)
                rad=o.body.r1-o.rf*aa;v=rad[:,None]*er+(o.ht+o.rf*bb)[:,None]*Z
                p=-ct[:,None]*er+st[:,None]*Z;q=rad[:,None]*et
            if i==5:
                v=o.a*er+(o.body.zv+d)[:,None]*Z;p=np.broadcast_to(Z,v.shape).copy();q=o.a*et
            if i==6:
                ct,st,rate=riemann(f,0.,np.pi/2);aa,bb=o.body.nose.curve(f)
                T=st[:,None]*ex+ct[:,None]*Z;n=ct[:,None]*ex-st[:,None]*Z
                er=c*n+h*ey;et=-h*n+c*ey
                v=o.R*bb[:,None]*ex+(o.body.zv+o.cfg['vertical']+o.R*aa)[:,None]*Z+o.a*er
                p=(1-o.a*rate*np.cos(th)/o.lengths[3])[:,None]*T;q=o.a*et
            if i in (7,8):
                er=-c*Z+h*ey;et=h*Z+c*ey
                if i==7:
                    v=(o.xe+d)[:,None]*ex+o.ze*Z+o.a*er;p=np.broadcast_to(ex,v.shape).copy();q=o.a*et
                else:
                    aa,bb=o.body.nose.curve(f);ct,st,_=riemann(f,0.,np.pi/2)
                    rad=o.a-o.rn*bb
                    v=(o.xe+o.cfg['horizontal']+o.rn*aa)[:,None]*ex+o.ze*Z+rad[:,None]*er
                    p=ct[:,None]*ex-st[:,None]*er;q=rad[:,None]*et
            g,g1,_=move.clock((s[use]-self.e0)/self.L,self.cfg['clock']);ang=-2.38*t*g
            vv=move.rotate(v,ang)
            p=move.rotate(p,ang)+(-2.38*t*g1/self.L)[:,None]*move.spin(vv)-(.96*t*g1/self.L)[:,None]*Z
            X[use]=vv-(.96*t*g)[:,None]*Z;P[use]=p;Q[use]=move.rotate(q,ang)
        scale=1/np.sqrt(1-self.loss_ratio*t)
        return X*scale,np.stack([P,Q],axis=-1)*scale


def labels(A,budget):
    u=[];s=[]
    for lab in budget['labels']+budget['diameter_pair']:
        i,j=divmod(lab,144);u.append(2*np.pi*j/144)
        if i<53:s.append(A.edge[1]+(1-i/52)*(A.edge[2]-A.edge[1]))
        elif i==53:s.append(A.edge[7])
        else:s.append(A.edge[8]+(i-54)/52*(A.end-A.edge[8]))
    return np.array(s),np.array(u)


def sites(A,marked,t):
    X,V=A.to(*marked,t,True)
    # The two true polar lengths per material angle are very different close
    # to a pole. Distinct angular stripes safely admit much longer azimuthal
    # supports than circular balls in the artificial (area,turns) rectangle.
    w=X[:,None,1]-X[None,:,1];angular=(np.sin(np.pi*w)/np.pi)**2
    np.fill_diagonal(angular,np.inf)
    dv=.42*(X[:,0]**-6+(1-X[:,0])**-6+.24**-6)**(-1/6)
    du=.42*(np.sum(angular**-3,axis=1)+.23**-6)**(-1/6)
    if np.min(du)<1e-8:raise ValueError('separate angular sites required')
    return X,V,np.stack([dv,du],axis=-1)


def velocities(Y,K,ss):
    # Area-preserving field and its two-dimensional Cartesian variational matrix.
    sites_,vel,rad=ss
    T=np.zeros_like(Y);dK=np.zeros_like(K)
    for p,v,r in zip(sites_,vel,rad):
        d=Y-p;d[:,1]=(d[:,1]+.5)%1.-.5
        u=np.sum((d/r)**2,axis=1);ix=np.flatnonzero(u<1)
        if not len(ix):continue
        d=d[ix];w=1-u[ix];l=np.array([-v[1],v[0]]);linear=d@l
        dr=d/r**2;gd=-10*w[:,None]**4*dr
        hd=80*w[:,None,None]**3*(dr[:,:,None]*dr[:,None,:])-10*w[:,None,None]**4*np.diag(1/r**2)
        grad=w[:,None]**5*l+linear[:,None]*gd
        Hess=linear[:,None,None]*hd+gd[:,:,None]*l[None,None,:]+l[None,:,None]*gd[:,None,:]
        T[ix,0]+=grad[:,1];T[ix,1]-=grad[:,0]
        prod=Hess@K[ix];dK[ix,0]+=prod[:,1];dK[ix,1]-=prod[:,0]
    return T,dK


def transport(A,marked,Y,t,n):
    K=np.broadcast_to(np.eye(2),(len(Y),2,2)).copy();width=t/n
    for j in range(n):
        a=sites(A,marked,j*width);m=sites(A,marked,(j+.5)*width);b=sites(A,marked,(j+1)*width)
        v1,d1=velocities(Y,K,a)
        v2,d2=velocities(Y+.5*width*v1,K+.5*width*d1,m)
        v3,d3=velocities(Y+.5*width*v2,K+.5*width*d2,m)
        v4,d4=velocities(Y+width*v3,K+width*d3,b)
        Y=Y+width*(v1+2*v2+2*v3+v4)/6;K=K+width*(d1+2*d2+2*d3+d4)/6
    return Y,K


def read(A,budget,t,cfg,dense):
    marked=labels(A,budget);angles,degree,steps=cfg['fine'] if dense else cfg['work']
    u=(np.arange(angles)+(.313 if dense else .173))*2*np.pi/angles
    u=np.unique(np.r_[u,0.,np.pi])
    g=np.polynomial.legendre.leggauss(degree)[0]
    divs=list(A.edge)
    for i in range(9):
        a,b=A.edge[i:i+2];divs.extend(np.linspace(a,b,9 if dense else 6))
        if i in (1,4,6,8):divs.extend(a+(b-a)*np.array([.024,.976]))
        if i==2:divs.extend(a+(b-a)*np.array([A.width,1-A.width]))
    edges=np.unique(divs);rad=(edges[:-1,None]+(1+g)*np.diff(edges)[:,None]/2).ravel()
    ss,U=np.meshgrid(rad,u,indexing='ij');Y,V=sites(A,marked,0.)[:2];hr=sites(A,marked,0.)[2]
    local=[]
    for v,r in zip(Y,hr):
        for fraction in [.16,.37,.61,.83,1.03]:
            aa=np.linspace(0.,2*np.pi,21,endpoint=False)+(.03 if dense else .11)
            local.append(v+r*fraction*np.array([np.cos(aa),np.sin(aa)]).T)
    qs,qu=A.inverse(np.vstack(local),0.);s=np.r_[ss.ravel(),qs,marked[0]];uu=np.r_[U.ravel(),qu,marked[1]]
    source,j0=A.to(s,uu,0);P0,T0=A.position(s,uu,0.)
    mapped,dK=transport(A,marked,source,t,steps)
    z,phi=A.inverse(mapped,t);chk,J=A.to(z,phi,t)
    Jreg=np.linalg.solve(J,dK@j0)
    X,T=A.position(z,phi,t);Tt=T@Jreg
    G0=T0.swapaxes(1,2)@T0;G=Tt.swapaxes(1,2)@Tt
    L=np.linalg.inv(np.linalg.cholesky(G0));rel=L@G@L.swapaxes(1,2);e=np.linalg.eigvalsh(rel)
    det=np.linalg.det(rel);inv_err=np.max(abs(chk-mapped))
    mark=sites(A,marked,t)[0];marker_err=np.max(abs(mapped[-len(mark):]-mark))
    peak_index=int(np.unravel_index(np.argmax(abs(e-1)),e.shape)[0])
    ids=np.unique(np.r_[np.linspace(0,len(s)-6,18,dtype=int),np.arange(len(s)-5,len(s))])
    def replay(s1,u1):
        y,_=A.to(s1,u1,0.)
        y,_=transport(A,marked,y,t,steps)
        z1,p1=A.inverse(y,t)
        return A.position(z1,p1,t)[0]
    errors=[]
    for j in range(2):
        wh=np.minimum(2e-6,.02*np.minimum(s[ids],A.end-s[ids])) if j==0 else np.full(len(ids),2e-6)
        ds=wh if j==0 else 0.;du=wh if j==1 else 0.
        fd=(replay(s[ids]+ds,uu[ids]+du)-replay(s[ids]-ds,uu[ids]-du))/(2*wh[:,None])
        errors.append(float(np.max(np.linalg.norm(fd-Tt[ids,:,j],axis=1)/(1+np.linalg.norm(Tt[ids,:,j],axis=1)))))
    result=dict(t=t,points=len(s),true_tangent_fd=errors,density_det_relative=float(np.max(abs(det-1))),peak=float(np.max(abs(e-1))),
                full_spectrum=[float(e.min()),float(e.max())],inverse_error=float(inv_err),marker_error=float(marker_err),
                variational_area_error=float(np.max(abs(np.linalg.det(dK)-1))),sector=int(np.searchsorted(A.edge,s[peak_index])-1),
                peak_material=[s[peak_index],uu[peak_index]],cutoff_room=A.vmin,curve_mass=A.M,
                phase_C=A.c,geometry_at_original_witnesses=float(np.max(abs(X[-5:]-A.position(*marked,t)[0]))))
    return result,dict(source_s=s,source_u=uu,registered_s=z,registered_u=phi,flow_jac=dK,
                       material_jac=Jreg,reference=P0,world=X,reference_tangent=T0,world_tangent=Tt,relative_eigen=e)


def run(cfg,prior,out):
    out.mkdir(exist_ok=True,parents=True)
    r=json.loads(next(prior.rglob('three-rigid-invariant-spatial-motion-budgets.json')).read_text())
    budget=next(x for x in r if x['case']==cfg['case']);o=entire.Body(cfg['body'])
    A=Atlas(o,cfg);q=budget['relative_area_loss_interval']
    if not q[0]<A.loss_ratio<q[1]:raise ValueError(('area enclosure',A.loss_ratio,q))
    rows=[]
    for t in cfg['times']:
        for d in (False,True):
            row,data=read(A,budget,t,cfg,d);row['held']=bool(d);rows.append(row)
            print('ACTUAL_FULL_AREA_FORM_WITH_FIVE_FIXED_LABELS',json.dumps(row),flush=True)
            np.savez_compressed(out/f'actual-whole-area-material-map-{t:.7f}-{int(d)}.npz',**data)
            (out/'whole-area-and-the-two-remaining-reciprocal-eigenvalues.json').write_text(json.dumps(rows,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
