"""A free single Cartesian sphere with a developable marked pole and a free quadratic opposite pole."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from bbc97128_weak_cylindrical import Cap, CurvedRaw, SLOTS, step
from bbc97128_sparse_free import Model, optimize
from bbc97128_arclength_clock import clock

def correction(cap,t,u,L):
    z=cap.jets(1-np.atleast_1d(t),u,L)
    z[:,0]*=-1
    for i,(a,b) in enumerate(SLOTS):z[i]*=(-1)**a
    return z

def knots(j):return np.r_[np.zeros(4),np.arange(1,j)/j,np.ones(4)]

class Raw:
    def __init__(self,path):
        dat=json.loads(Path(path).read_text());self.d=dat
        self.j,self.k=int(dat['radial_intervals']),int(dat['angular_order'])
        self.l=float(Q(dat['meridian_scale']));self.tw=float(Q(dat['witness_t']))
        cd=dat['south_cap'];self.cap=Cap(**cd)
        co=np.zeros((self.j+3,3,self.k+1))
        for row in dat['rows']:
            co[:,row['component'],row['frequency']]=[float(Q(v)) for v in row['coefficients']]
        self.sp=BSpline(knots(self.j),co,3)
        self.south_x=co[0,0,0];self.north_x=co[-1,0,0]
    def at(self,t,u,a=0,b=0):
        t=np.atleast_1d(t);u=np.atleast_1d(u);k=np.arange(self.k+1,dtype=float)
        phase=k[:,None]*u+b*np.pi/2;fac=k**b
        cc=self.sp(t,a)/self.l**a
        out=np.stack([cc[:,c]@(fac[:,None]*(np.sin(phase) if c==1 else np.cos(phase))) for c in range(3)])
        near=(self.l*t)<self.cap.width
        if np.any(near):out[:,near]+=correction(self.cap,t[near],u,self.l)[SLOTS.index((a,b))]
        return out

class Sphere(Model):
    def __init__(self,K,J,L,tstar,cap,amp,nu,radial,settings,anchor_weight):
        self.k,self.j,self.l,self.tw,self.nu=K,J,L,tstar,nu
        self.rows=[];self.next=0;self.cap=cap;self.amp=amp;self.aw=anchor_weight
        if not (0<tstar<1 and L*tstar>cap.width and nu%4==0 and J>=5):raise ValueError('invalid grid or witness chart')
        n=J+3;self.B=BSpline(knots(J),np.eye(n),3)
        for c in range(3):
            for k in range(int(c==1),K+1):
                if k%2!=int(c>0):continue
                cols=[np.eye(n)[:,j] for j in range(3,n-3)]
                p=np.zeros(n)
                if c==0 and k==0:
                    v=np.zeros(n);v[:3]=1;cols.append(v)
                    v=np.zeros(n);v[-3:]=1;cols.append(v)
                if c==0 and k in (0,2):
                    v=np.zeros(n);v[-3]=1;cols.append(v)
                if c and k==1:
                    sign=1 if c==2 else -1
                    p[:3]=sign*np.array([cap.rho,cap.rho+L/(3*J),cap.rho+L/J])
                    p[-3:]=sign*np.array([L/J,L/(3*J),0.])
                A=np.column_stack(cols);ids=np.arange(self.next,self.next+len(cols));self.next+=len(cols)
                self.rows.append((c,k,A,p,ids))
        self.kept=np.arange(self.next);self.T=sparse.eye(self.next,format='csr');self.xp=np.zeros(self.next)
        self.anchor=np.zeros((4,self.next));self.offset=np.zeros(4);BW=self.B(tstar);BS=self.B(0.)
        for c,k,A,p,ids in self.rows:
            if c:
                i=2 if c==2 else 3;row=BW if c==2 else -np.sin(k*np.pi/2)*BW
                self.anchor[i,ids]=row@A;self.offset[i]+=row@p
                continue
            co=np.cos(k*np.pi/2)
            for i,row in enumerate(((1-co)*BW/2,(1+co)*BW/2-(BS if k==0 else 0.))):
                self.anchor[i,ids]=row@A;self.offset[i]+=row@p
        self.goal=amp/np.sqrt(.75)
        self.peak=settings.get('peak',0.);self.u=np.arange(nu)*2*np.pi/nu
        self.active=np.arange(nu//4+1);self.w=np.full(len(self.active),2.);self.w[[0,-1]]=np.sqrt(2)
        # The north pole is a regular Cartesian graph. Its invariants are evaluated by their limits.
        self.grid=np.unique(np.r_[np.arange(radial*J)/(radial*J),1-1/(4*radial*J),np.linspace(0,cap.width,settings.get('collar_points',17))/L])
        self.settings=settings;self.rings=None if settings.get('stream',True) else [self.ring(t,settings) for t in self.grid]
    def ring(self,t,settings):
        b,ids=super().ring(t,settings)
        if t*self.l<self.cap.width:b.base+=correction(self.cap,[t],self.u,self.l)[:,:,0,:]
        return b,ids
    def penalties(self,x):
        h,p,z,y=self.anchor@x+self.offset;d=abs(z)-abs(y);dz=np.sign(z)*self.anchor[2]-np.sign(y)*self.anchor[3]
        v=np.array([2*h,p]);length=np.hypot(d,v);dv=np.stack((2*self.anchor[0],self.anchor[1]))
        grad=-(d*dz+v[:,None]*dv)/np.maximum(length,1.e-14)[:,None]
        return self.goal-length,grad
    def residual(self,x):return np.r_[super().residual(x),self.aw*np.maximum(self.penalties(x)[0],0.)]
    def normal(self,x):
        h,g=super().normal(x);r,dr=self.penalties(x);a=self.aw*dr[r>0]
        return (h+sparse.csc_matrix(a.T@a)).tocsc(),g+a.T@(self.aw*r[r>0])
    def seed(self,H,R,wave,transition):
        t=np.linspace(0,1,12*self.j+1);B=self.B(t);q0=np.arcsin(self.cap.rho/R);q=q0+(np.pi-q0)*t
        s=self.l*t;chi=step(s/transition);r=(1-chi)*(self.cap.rho+s)+chi*(R*np.sin(q))
        rows={(0,0):-H+chi*H*(1-np.cos(q)),(0,2):chi*wave*np.sin(q)**2,(1,1):-r,(2,1):r}
        x=np.zeros(self.next)
        for c,k,A,p,ids in self.rows:
            f=rows.get((c,k),np.zeros_like(t))
            x[ids]=np.linalg.lstsq(B@A,f-B@p,rcond=1e-12)[0]
        return x
    def from_weak(self,old):
        t=np.linspace(0,1,12*self.j+1);u=np.arange(max(96,4*self.k))*2*np.pi/max(96,4*self.k)
        s=self.l*t;L=old.l;X=np.zeros((3,len(t),len(u)))
        lo=s<=L;hi=(s>L)&(s<=2*L);pole=s>2*L
        if lo.any():
            X[:,lo]=old.at(1-s[lo]/L,u);X[0,lo]*=-1
        if hi.any():X[:,hi]=old.at((s[hi]-L)/L,u)
        if pole.any():X[:,pole]=old.endcap.polar(old.p,np.maximum(0,self.l-s[pole]),u)[0]
        near=s<self.cap.width
        if np.any(near):X[:,near]-=correction(self.cap,t[near],u,self.l)[0]
        v=np.fft.rfft(X,axis=2)/len(u);cc=2*v.real;cc[1]=-2*v[1].imag;cc[:,:,0]*=.5
        B=self.B(t);x=np.zeros(self.next)
        for c,k,A,p,ids in self.rows:x[ids]=np.linalg.lstsq(B@A,cc[c,:,k]-B@p,rcond=1e-12)[0]
        return x
    def write(self,x,file):
        rows=[];scale=2**45;J=self.j;L=Q(str(self.l));R=Q(str(self.cap.rho))
        for c,k,A,p,ids in self.rows:
            cf=[Q(round(v*scale),scale) for v in A@x[ids]+p]
            if c==0 and k==0:
                cf[1]=cf[2]=cf[0];cf[-2]=cf[-1]
            elif c==0 and k==2:
                cf[:3]=[Q(0)]*3;cf[-2:]=[Q(0)]*2
            elif c and k==1:
                si=1 if c==2 else -1
                cf[:3]=[si*v for v in [R,R+L/(3*J),R+L/J]]
                cf[-3:]=[si*v for v in [L/J,L/(3*J),Q(0)]]
            else:cf[:3]=cf[-3:]=[Q(0)]*3
            rows.append(dict(component=c,frequency=k,coefficients=list(map(str,cf))))
        aa=self.cap
        d=dict(radial_intervals=J,angular_order=self.k,meridian_scale=str(self.l),witness_t=str(Q(str(self.tw))),
               south_cap=dict(rho=aa.rho,**aa.description()),rows=rows)
        Path(file).write_text(json.dumps(d,separators=(',',':'))+'\n')

def witness(raw):
    # At the four material angles the arclength clock fixes every point by the two reflections.
    # All data below are dyadic fractions except for rational B-spline basis values.
    dat=raw.d;j=raw.j;t=Q(dat['witness_t'])
    knot=[Q(0)]*4+[Q(i,j) for i in range(1,j)]+[Q(1)]*4
    B=[Q(int(knot[i]<=t<knot[i+1])) for i in range(len(knot)-1)]
    for k in range(1,4):
        B=[(Q(0) if knot[i+k]==knot[i] else (t-knot[i])*B[i]/(knot[i+k]-knot[i]))+
           (Q(0) if knot[i+k+1]==knot[i+1] else (knot[i+k+1]-t)*B[i+1]/(knot[i+k+1]-knot[i+1])) for i in range(len(B)-1)]
    X=[[Q(0),Q(0)] for _ in range(3)]
    for row in dat['rows']:
        c,k=row['component'],row['frequency'];coeff=list(map(Q,row['coefficients']))
        q=sum(v*z for v,z in zip(coeff,B));tr=(0,1,0,-1) if c==1 else (1,0,-1,0)
        for i in range(2):X[c][i]+=q*tr[(k*i)%4]
        if c==0 and k==0:south=coeff[0]
    a,b=abs(X[2][0]),abs(X[1][1]);h=(X[0][0]-X[0][1])/2;p=(X[0][0]+X[0][1])/2-south
    w=Q(1,4);d2=(1-w)*((a-b)**2+4*min(w*p*p,h*h))
    return dict(delta5=float(d2)**.5,weighted_RMS_squared_exact=str(d2),a=float(a),b=float(b),h=float(h),p=float(p))

def audit(raw,per,nu,pairs=False):
    if nu%4:raise ValueError('the independent angular grid must include the reflection axes')
    n=per*raw.j;tt=np.unique(np.r_[np.arange(n)/n,1-1/(4*n),1-1/(16*n),np.linspace(0,raw.cap.width,49)/raw.l]);u=np.arange(nu)*2*np.pi/nu
    X,S,V,SS,SV,VV=[raw.at(tt,u,a,b).reshape(3,-1) for a,b in SLOTS]
    dot=lambda a,b:np.einsum('ij,ij->j',a,b)
    n0=np.cross(V.T,S.T).T;area=np.linalg.norm(n0,axis=0);nr=n0/area
    E,F,G=dot(S,S),dot(S,V),dot(V,V);l,m,jj=dot(SS,nr),dot(SV,nr),dot(VV,nr)
    H=(l*G-2*m*F+jj*E)/(2*area**2);K=(l*jj-m*m)/(area*area)
    a,b,eb,wb=clock(S,V,SV,len(tt),nu)
    x0,nc,k=raw.cap.polar(-raw.south_x,np.linspace(0,raw.cap.rho,11),u);x0[0]*=-1;nc[0]*=-1
    P=np.column_stack((X,x0.reshape(3,-1),[raw.north_x,0,0]));N=np.column_stack((nr,nc.reshape(3,-1),[1,0,0]))
    # At the north pole y,z are unit tangent coordinates to first order; x is diagonal quadratic.
    north_k=raw.at([1.],[0.,np.pi/2],2)[0,0];maxk=max((abs(H)+np.sqrt(np.maximum(0,H*H-K))).max(),abs(k).max(),abs(north_k).max())
    Dbox=2*np.linalg.norm(P,axis=0).max();hull=ConvexHull(P.T).vertices;hp=P[:,hull].T;D=0.
    for i in range(0,len(hp),256):D=max(D,float(cdist(hp[i:i+256],hp).max()))
    ans=witness(raw)
    ans.update(sample_diameter=D,sample_centered_sphere_diameter=Dbox,material_over_sample_D=ans['delta5']/D,
               material_over_sample_box=ans['delta5']/Dbox,arc_Gram=[float(abs(a).max()),float(abs(b).max()),0.],
               arc_spectral=float((abs(a)/2+np.hypot(a/2,b)).max()),kappa_sample=float(maxk),
               kappa_sample_D=float(maxk*D),support_sample=float(dot(P,N).min()),north_principal=north_k.tolist(),
               sample_K=[float(min(K.min(),north_k.prod(),0.)),float(max(K.max(),north_k.prod(),0.))],
               common_clock_E_range=[float(eb.min()),float(eb.max())],
               smallest_meridional_area_ratio=float((area/np.sqrt(G)).min()))
    if pairs:
        src=np.flatnonzero((P[1]>=-1e-12)&(P[2]>=-1e-12));best=(np.inf,-1,-1)
        for left in range(0,len(src),16):
            ix=src[left:left+16];dx=P[:,None,:]-P[:,ix,None]
            dd=np.einsum('cij,cij->ij',dx,dx);dn=2*abs(np.einsum('cij,ci->ij',dx,N[:,ix]))
            z=np.divide(dd,dn,out=np.full_like(dd,np.inf),where=(dd>1e-10)&(dn>1e-12));v=np.unravel_index(z.argmin(),z.shape)
            if z[v]<best[0]:best=(float(z[v]),int(ix[v[0]]),int(v[1]))
        ans.update(two_point_sample=best[0],pair=list(best[1:]))
    return ans

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='mode',required=True)
    seed=sp.add_parser('seed');seed.add_argument('out')
    seed.add_argument('--height',type=float,default=.94);seed.add_argument('--radius',type=float,default=.94)
    seed.add_argument('--transition',type=float,default=.55);seed.add_argument('--wave',type=float,default=.35);seed.add_argument('--rho',type=float,default=.085)
    seed.add_argument('--tstar',type=float, default=.48)
    transfer=sp.add_parser('transfer');transfer.add_argument('weak');transfer.add_argument('out');transfer.add_argument('--tstar',type=float)
    solve=sp.add_parser('solve');solve.add_argument('source');solve.add_argument('out')
    solve.add_argument('--steps',type=int,default=60)
    for q in (seed,transfer,solve):
        q.add_argument('--k',type=int,default=14);q.add_argument('--j',type=int,default=23)
        q.add_argument('--amp',type=float,default=.55);q.add_argument('--weight',type=float,default=180.)
        q.add_argument('--rk',type=float,default=4.);q.add_argument('--radius-bound',type=float,default=1.18)
        q.add_argument('--support',type=float,default=.237);q.add_argument('--peak',type=float,default=.025)
        q.add_argument('--fair',type=float,default=.10);q.add_argument('--rt',type=int,default=3)
    a=sp.add_parser('audit');a.add_argument('path');a.add_argument('--per',type=int,default=7)
    a.add_argument('--nu',type=int,default=144);a.add_argument('--pairs',action='store_true')
    d=p.parse_args()
    if d.mode=='audit':print(json.dumps(audit(Raw(d.path),d.per,d.nu,d.pairs)));return
    if d.mode=='seed':
        cap=Cap(d.rho,.2*d.rho,.35*d.rho,.58)
        L=d.radius*(np.pi-np.arcsin(cap.rho/d.radius));tw=d.tstar
    elif d.mode=='transfer':
        weak=CurvedRaw(d.weak);cap=weak.endcap;L=2*weak.l+cap.rho
        tw=d.tstar if d.tstar is not None else weak.l/L
    else:
        old=Raw(d.source);cap,L,tw=old.cap,old.l,old.tw
    # Only the y and z reflections remain. Support and curvatures control geometry in all axes.
    settings=dict(peak=d.peak,stream=True,gauge=.005,arc_fair=d.fair,cw=.75,kr=d.rk,
                  ball_weight=0.,support_weight=7.,support=d.support,rb=d.radius_bound,rw=6.)
    mod=Sphere(d.k,d.j,L,tw,cap,d.amp,4*d.k,d.rt,settings,d.weight)
    if d.mode=='seed':mod.write(mod.seed(d.height,d.radius,d.wave,d.transition),d.out)
    elif d.mode=='transfer':mod.write(mod.from_weak(weak),d.out)
    else:optimize(mod,mod.initial(old),d.steps,d.out)
    print(json.dumps(audit(Raw(d.out),5,max(96,8*d.k))),flush=True)
if __name__=='__main__':main()
