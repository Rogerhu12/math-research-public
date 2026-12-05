"""Finite (not Taylor-order) corrections of the full reflected ellipsoid-capped sphere. The reference metric, material longitudes and two marked waist chords remain fixed throughout each solve."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.linalg import lstsq
from scipy.spatial import cKDTree

import r939_solve_the_third_and_fourth_metric_variations_then_test_the_fifth_on_one_frozen_thick_ellipsoid_capped_sphere as high
base=high.base
TAU=2*np.pi
MODES=(0,2,4,6,8,10,12)


def radial(o,q):
    t=np.sin(q);w=np.cos(q);Z=o.top*t;Zq=o.top*w;Zqq=-Z
    R,Rz,Rzz=o.profile(np.minimum(Z,np.nextafter(o.top,0.)))
    Rq=Rz*Zq;Rqq=Rzz*Zq**2+Rz*Zqq
    cap=Z>=o.right
    b=(np.pi/2-q[cap])/2;s=np.sin(b);d=-.5*np.cos(b);dd=-.25*s
    k=2*o.S*np.sqrt(o.top/o.H);alpha=o.top/o.H;n=np.sqrt(1-alpha*s*s)
    R[cap]=k*s*n
    f=(1-2*alpha*s*s)/n;ff=alpha*s*(-3+2*alpha*s*s)/n**3
    Rq[cap]=k*f*d;Rqq[cap]=k*(ff*d*d+f*dd)
    return Z,Zq,Zqq,R,Rq,Rqq,np.hypot(Rq,Zq)


def radial2(B,q,n):
    P=B.basis(q,n);t=np.sin(q);w=np.cos(q);y=t*t
    U=B.s(y);Dy=B.ds(y);D=Dy*(2*t*w)[:,None]
    DD=B.s(y,2)*(2*t*w)[:,None]**2+Dy*(2*np.cos(2*q))[:,None]
    def pw(k,height):
        f=w**k;v=-k*t*w**(k-1) if k else np.zeros(len(q))
        a=(k*(k-1)*t*t*w**(k-2) if k>=2 else 0.)-k*f
        if height:f,v,a=t*f,w*f+t*v,-t*f+2*w*v+t*a
        return f[:,None]*DD+2*v[:,None]*D+np.asarray(a)[...,None]*U
    z=np.zeros_like(U)
    if n:
        a=pw(n-1,False);b=pw(n+1,False);h=pw(n,True)
        V=np.stack((np.c_[a,b,z],np.c_[-a,b,z],np.c_[z,z,h]),axis=1)
    else:
        a=pw(1,False);h=pw(0,True);V=np.stack((np.c_[a,z],np.c_[z,z],np.c_[z,h]),axis=1)
    return np.concatenate((P,V),axis=1)


def products(B,q,az,n,second):
    p=radial2(B,q,n) if second else B.basis(q,n)
    def mat(b,ph):return sparse.kron(sparse.csr_matrix(b),sparse.csr_matrix(ph[:,None]),format='csr')
    A=lambda b:mat(b,np.cos(n*az))
    S=lambda b:mat(b,np.sin(n*az))
    u,v,h,uq,vq,hq=np.moveaxis(p[:,:6],1,0)
    V=[[A(u),S(v),A(h)],[A(uq),S(vq),A(hq)],[S(-n*u-v),A(u+n*v),S(-n*h)]]
    if second:
        uu,vv,hh=np.moveaxis(p[:,6:9],1,0)
        V.extend(([A(uu),S(vv),A(hh)],[S(-n*uq-vq),A(uq+n*vq),S(-n*hq)],
             [A(-(n*n+1)*u-2*n*v),S(-(n*n+1)*v-2*n*u),A(-n*n*h)]))
    return V


class Surface:
    def __init__(self,o,B,q,az,second):
        self.o=o;self.B=B;self.q=q;self.az=az;self.second=second
        self.shape=(len(q),len(az));self.raw=[];self.M=[]
        Z,Zq,Zqq,R,Rq,Rqq,E=radial(o,q)
        h=lambda f:np.broadcast_to(np.asarray(f)[:,None],self.shape).ravel()
        z=h(0*q);Z,Zq,Zqq,R,Rq,Rqq,E=map(h,(Z,Zq,Zqq,R,Rq,Rqq,E))
        self.E=E;self.R=R
        columns=[products(B,q,az,n,second) for n in MODES]
        self.offsets=np.cumsum([0]+[F[0][0].shape[1] for F in columns])
        for j in range(6 if second else 3):
            self.M.append([sparse.hstack([F[j][i] for F in columns],format='csr') for i in range(3)])
        self.ref=[np.stack(obj,axis=1) for obj in ((R,z,Z),(Rq,z,Zq),(z,R,z),(Rqq,z,Zqq),(z,Rq,z),(-R,z,z))]
        self.ang=np.concatenate([.5*(1-np.cos(n*np.pi/2))*B.basis(np.array([0.]),n)[0,0] for n in MODES])
    def jets(self,c):
        return [r+np.stack([B@c for B in m],axis=1) for r,m in zip(self.ref,self.M)]
    def relative(self,c,jac=False):
        _,T,U=self.jets(c)[:3];u=T/self.E[:,None];v=U/self.R[:,None]
        e=np.sum(u*u,axis=1)-1;g=np.sum(v*v,axis=1)-1;f=np.sum(u*v,axis=1)
        s=(e+g)/2;h=np.hypot((e-g)/2,f)
        strain=np.stack((e,np.sqrt(2)*f,g));low=1+s-h;high=1+s+h
        if not jac:return strain,low,high
        def mix(T,m):
            return sum(sparse.diags(T[:,k])@m[k] for k in range(3))
        A=[mix(2*u/self.E[:,None],self.M[1]),
           np.sqrt(2)*(mix(v/self.E[:,None],self.M[1])+mix(u/self.R[:,None],self.M[2])),
           mix(2*v/self.R[:,None],self.M[2])]
        return strain,low,high,sparse.vstack(A,format='csr')
    def report(self,c):
        X,T,U,TT,TU,UU=self.jets(c);res,low,high=self.relative(c)
        N=np.cross(U,T);a=np.linalg.norm(N,axis=1);N=N/np.maximum(1e-15,a[:,None])
        E=np.stack((T/self.E[:,None],U/self.R[:,None]),axis=1)
        I=E@E.transpose(0,2,1)
        ok=low>1e-12
        C=np.linalg.inv(np.linalg.cholesky(I[ok]))
        h=np.stack((np.sum(N*TT,axis=1)/self.E**2,np.sum(N*TU,axis=1)/(self.E*self.R),np.sum(N*UU,axis=1)/self.R**2),axis=1)
        P=np.linalg.eigvalsh(C@h[ok][:,[0,1,1,2]].reshape(-1,2,2)@C.transpose(0,2,1))
        peak=np.maximum(1-low,high-1);i=int(np.argmax(peak))
        j=int(np.flatnonzero(ok)[np.unravel_index(np.argmax(abs(P)),P.shape)[0]]) if np.any(ok) else 0
        return dict(spectrum=[float(low.min()),float(high.max())],peak=float(peak[i]),where=[float(self.q[i//len(self.az)]),float(self.az[i%len(self.az)])],
                    singular_points=int((~ok).sum()),principal=[float(P.min()),float(P.max())] if P.size else None,principal_location=[float(self.q[j//len(self.az)]),float(self.az[j%len(self.az)])],
                    min_normalized_area=float((a/(self.E*self.R)).min()),rms=float(np.sqrt(np.mean(res**2))))
    def world(self,c):
        V=self.jets(c);aa=np.tile(self.az,len(self.q));cs=np.cos(aa);ss=np.sin(aa)
        return [np.stack((f[:,0]*cs-f[:,1]*ss,f[:,0]*ss+f[:,1]*cs,f[:,2]),axis=1).reshape(*self.shape,3) for f in V]


def initialise(B,F):
    q=F['q'];out={1:[],2:[],3:[],4:[]}
    for n in MODES:
        P=B.basis(q,n);M=P.reshape(-1,P.shape[-1])
        scale=np.linalg.norm(M,axis=0);scale[scale<1e-35]=1.
        for j in out:
            key=f'field{j}_mode{n}'
            if key in F:
                v,_,_,_=lstsq(M/scale,F[key].ravel(),lapack_driver='gelsd',cond=3e-13)
                out[j].append(v/scale)
            else:out[j].append(np.zeros(P.shape[-1]))
    return {j:np.concatenate(v) for j,v in out.items()}


def constraint(c,row,a):
    return c+row*((a-row@c)/(row@row))


def solve(D,c,target,mx):
    anchor=D.ang
    c=constraint(c,anchor,target);rows=[]
    for j in range(mx):
        V,l,h,A=D.relative(c,True);gap=np.maximum(1-l,h-1);peak=float(gap.max());rms=float(np.sqrt(np.mean(V**2)))
        rows.append([peak,rms,float(anchor@c)])
        if peak<4e-9:break
        # The same weights on the three components preserve the Frobenius
        # metric residual in every orthonormal tangent frame.
        w=np.sqrt(.17+.83*np.minimum(1.,gap/max(peak*.40,1e-14))**2)
        wr=np.tile(w,3);L=sparse.diags(wr)@A;b=-V.ravel()*wr
        J=(L.T@L).tocsc();column=np.maximum(np.sqrt(J.diagonal()),1e-6)
        H=sparse.diags(1/column);K=H@J@H;ri=anchor/column
        success=False;old=float(peak+1.2*rms)
        for damp in (2.e-11,8.e-8,2.e-5):
            gram=K+sparse.eye(K.shape[0],format='csc')*damp
            pair=sparse.bmat([[gram,sparse.csc_matrix(ri[:,None])],[sparse.csc_matrix(ri[None,:]),None]],format='csc')
            step=splu(pair).solve(np.r_[np.asarray(L.T@b).ravel()/column,0.])[:-1]/column
            opts=[]
            for factor in (1.,.63,.36,.19,.09,.035):
                v=constraint(c+factor*step,anchor,target);rr,ll,hh=D.relative(v);pk=float(max(1-ll.min(),hh.max()-1));rm=float(np.sqrt(np.mean(rr*rr)))
                if ll.min()>.10 and pk+1.2*rm<old*(1-1e-7):opts.append((pk+1.2*rm,v))
            if opts:
                c=min(opts,key=lambda p:p[0])[1];success=True;break
        if not success:break
    return c,rows


def audit_body(S,c,r):
    W=S.world(c);X=W[0].reshape(-1,3);V=np.cross(W[2],W[1]).reshape(-1,3);N=V/np.linalg.norm(V,axis=1)[:,None]
    X=np.r_[X,X*[1.,1.,-1.]];N=np.r_[N,N*[1.,1.,-1.]];tree=cKDTree(X)
    balls=[]
    for sign in (-1.,1.):
        v,ids=tree.query(X+sign*r*N,k=6)
        i=np.arange(len(X))[:,None];dd=np.where(ids!=i,v,np.inf);idx=np.unravel_index(np.argmin(dd),dd.shape)
        balls.append([sign,max(0.,r-float(dd[idx])),int(idx[0]),int(ids[idx])])
    return dict(minimum_outward_support=float(np.min(np.sum(N*X,axis=1))),finite_ball_penetrations=balls,origin_radius=float(np.linalg.norm(X,axis=1).max()),
                axis_halfwidths=np.max(abs(X),axis=0).tolist())


def pole(o,B,c,indices):
    e=B.s(1.);d=B.ds(1.);base_radius=o.S*np.sqrt(o.top/o.H)
    a,z=np.split(c[indices[0]:indices[1]],2)
    b,_,zz=np.split(c[indices[1]:indices[2]],3)
    radii=base_radius+e@a+np.array([1,-1])*(e@b)
    heights=-o.top-e@z-2*d@z+2*np.array([1,-1])*(e@zz)
    return dict(horizontal_derivatives=radii.tolist(),metric_spectrum=((radii/base_radius)**2).tolist(),
                principal=(heights/radii**2).tolist(),height=float(o.top+e@z))


def main(cfg,out):
    out.mkdir(exist_ok=True);o=high.shooting.Closed(cfg['seam'],cfg['width'],cfg['tau'],cfg['aspect'])
    o.tb=o.cap(o.right)[0]/(o.S*(1+(o.right-o.center)/o.H))
    br,borders=high.material_partition(o,cfg['solver_cells']);B=base.Basis(br,borders,5)
    with np.load(cfg['layer']) as F:init=initialise(B,F)
    qw,_=base.samples(br,3);qt,_=base.samples(br,5)
    aw=np.linspace(0,np.pi/2,15);at=(np.arange(22)+.352)/22*np.pi/2
    work=Surface(o,B,qw,aw,False);held=Surface(o,B,qt,at,True)
    # The two-dimensional work and validation layouts use the same polynomial
    # fields at distinct radial and angular sites, including both hard seams.
    qb=np.unique(np.r_[np.linspace(0,np.pi/2-.002,129),np.arcsin(np.sqrt(borders[1:3]))])
    ab=TAU*(np.arange(104)+.127)/104;body3=Surface(o,B,qb,ab,True)
    trace=dict(fixed_geometry=[cfg[k] for k in ('aspect','tau','seam','width')],times=[],modes=list(MODES))
    def save():trace['seconds']=time.perf_counter()-start;(out/'summary.json').write_text(json.dumps(trace,allow_nan=False)+'\n')
    start=time.perf_counter();previous=None;last=0.;r=cfg['radius']
    rng=np.random.default_rng(84574633)
    v=rng.normal(size=len(work.ang));v/=np.linalg.norm(v)
    z=np.zeros_like(v);eps=2e-6
    values,_,_,J=work.relative(z,True)
    df=(work.relative(eps*v)[0]-work.relative(-eps*v)[0]).ravel()/(2*eps)
    trace['finite_difference']=float(np.max(abs(df-J@v))/(1+np.max(abs(J@v))))
    if trace['finite_difference']>1e-7:raise ValueError(trace['finite_difference'])
    for a in cfg['amplitudes']:
        seed=sum(a**j*init[j] for j in init)
        if previous is not None:
            prior=sum(last**j*init[j] for j in init)
            seed+=previous-prior
        first=held.report(constraint(seed,work.ang,a))
        c,rows=solve(work,seed,a,cfg['steps'])
        s=held.report(c);full=body3.report(c);cloud=audit_body(body3,c,r)
        at0=Surface(o,B,np.array([0.]),np.array([0.,np.pi/2,np.pi,3*np.pi/2]),False).world(c)[0][0]
        diam=np.linalg.norm(at0[:2]-at0[2:],axis=1);actual=float((diam[0]-diam[1])/4)
        rec=dict(amplitude=a,actual_chords=diam.tolist(),signed_two_chord_amplitude=actual,rigid_invariant_marked_bound=max(abs(diam-2*o.tau))/2,
                  before=first,iterations=rows,independent=s,complete=full,sampled_body=cloud)
        rec['pole']=pole(o,B,c,work.offsets)
        oldv=np.zeros_like(c) if previous is None else previous
        mid=[]
        for frac in (.25,.5,.75):
            amp=(1-frac)*last+frac*a
            olda=sum(last**j*init[j] for j in init)
            newa=sum(a**j*init[j] for j in init)
            ci=constraint(sum(amp**j*init[j] for j in init)+(1-frac)*(oldv-olda)+frac*(c-newa),work.ang,amp)
            _,lo,hi=held.relative(ci)
            mid.append([amp,float(lo.min()),float(hi.max())])
        rec['intermediate_independent_spectra']=mid
        f=out/f'finite-nonlinear-closed-spindle-{a}.npz';np.savez_compressed(f,coef=c,knots=B.knots,modes=MODES,q=qb,phi=ab,W=np.stack(body3.world(c)))
        rec['field']=[f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest()]
        trace['times'].append(rec);save();print('REAL_MOVING_WHOLE_SPHERE',a,s['peak'],full['peak'],full['principal'],cloud,flush=True);last=a;previous=c.copy()
    trace['status']='complete';save();print('FINITE_NONLINEAR_COMPLETE',json.dumps(trace),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('cfg',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(json.loads(a.cfg.read_bytes()),a.out)
