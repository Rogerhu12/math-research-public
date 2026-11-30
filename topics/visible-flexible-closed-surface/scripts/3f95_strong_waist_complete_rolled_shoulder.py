"""A whole six-chart R395 family with the computed nonaxisymmetric positive-K shoulder."""
import argparse
from functools import lru_cache
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import numpy as np

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

S=load('3f95_strong_waist_cooriented_full_seed')
R=load('3f95_r262_waist_rolled_field')
EXPECTED='8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42'
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def flat_table(parent,r,u):
    """The old upper flat sheet in its actual Cartesian frame, through orders (2,2)."""
    t=np.array([(parent.rf-r)/parent.flat])
    rr,z,a,b,c=[p[:,0] for p in S.coefs(parent,1,t)]
    co,si=np.cos(u),np.sin(u)
    cn,sn=np.cos(3*u),np.sin(3*u)
    def world(rad,tan,height):
        return np.stack([rad*co-tan*si,rad*si+tan*co,np.broadcast_to(height,co.shape)],axis=-1)
    result=np.empty((3,3,len(u),3))
    for i in range(3):
        scale=(-parent.flat)**(-i)
        result[i,0]=scale*world(rr[i]+a[i]*cn,b[i]*sn,z[i]+c[i]*cn)
        result[i,1]=scale*world((-3*a[i]-b[i])*sn,rr[i]+(a[i]+3*b[i])*cn,-3*c[i]*sn)
        result[i,2]=scale*world(-rr[i]-(10*a[i]+6*b[i])*cn,-(10*b[i]+6*a[i])*sn,-9*c[i]*cn)
    return result

def hermite(d,scale,derivative):
    # Live coefficients at t=0; the terminal jet at t=1 is clamped to zero.
    poly=np.polynomial.polynomial.polyder(R.HERMITE[:3].T,m=derivative,axis=0)
    return np.polynomial.polynomial.polyval(d,poly)*np.array([1,scale,scale**2])[:,None]/scale**derivative

class Outer(S.Outer):
    def __init__(self,path=None,inside=.48,outside=1.44,flip=-1,relative=0.,lift=0.):
        super().__init__()
        path=Path(path or os.environ['R395_ROLLED_FIELD'])
        if hashlib.sha256(path.read_bytes()).hexdigest()!=EXPECTED:
            raise ValueError('unexpected nonaxisymmetric shoulder archive')
        self.shoulder=R.Shoulder(path)
        self.ra,self.rb=self.shoulder.radii[[0,-1]]
        self.inside,self.outside=inside,outside
        self.flip,self.relative,self.lift=flip,relative,lift
        if not .45<self.inside<1<self.ra<self.rb<self.rf<self.outside<1.47:
            raise ValueError('transition intervals do not fit the complete torus')
    def rigid(self,xyz):
        co,si=np.cos(self.relative),np.sin(self.relative)
        return np.stack((co*xyz[...,0]-si*xyz[...,1],si*xyz[...,0]+co*xyz[...,1],self.flip*xyz[...,2]),axis=-1)
    @lru_cache(maxsize=48)
    def tables(self,key):
        u=np.frombuffer(key,dtype='<f8')
        angles=self.shoulder.angles(u-self.relative)
        (gamma,e,a),base=angles
        edges=[]
        for index in (0,-1):
            r=self.shoulder.radii[index];dr=r-self.ra
            derivative=self.shoulder.co[index]
            table=np.empty((3,3,len(u),3))
            for j in range(3):
                raw=(gamma[j]+dr*e[j]+.5*dr**2*a[j],e[j]+dr*a[j],a[j])
                for i in range(3):table[i,j]=raw[i]+(base[j]@derivative[i]).real
            table=self.rigid(table)
            table[0,0,:,2]+=self.h+self.lift
            edges.append(table-flat_table(self,r,u))
        return angles,edges
    def delta(self,r,u):
        z=np.zeros((6,len(r),len(u),3))
        if np.all((r<=self.inside)|(r>=self.outside)):return z
        ang,edges=self.tables(np.asarray(u,dtype='<f8').tobytes())
        for mask,edge,scale,table in (( (r>self.inside)&(r<self.ra),self.ra,self.inside-self.ra,edges[0]),
                                     ( (r>self.rb)&(r<self.outside),self.rb,self.outside-self.rb,edges[1])):
            if not mask.any():continue
            d=(r[mask]-edge)/scale
            weights=[hermite(d,scale,i) for i in range(3)]
            for k,(i,j) in enumerate(ORDERS):
                z[k,mask]=np.einsum('mt,muc->tuc',weights[i],table[:,j],optimize=False)
        for row in np.flatnonzero((r>=self.ra)&(r<=self.rb)):
            v=self.rigid(self.shoulder.jets(r[row],ang))
            v[0,:,2]+=self.h+self.lift
            old=flat_table(self,r[row],u)
            z[:,row]=v-np.stack([old[i,j] for i,j in ORDERS])
        return z
    def six(self,j,t,u,theta=0.,mark=True):
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        out=super().six(j,t,u,theta,mark)
        # This is the native radius before the independent 13b cap term.
        if j in (1,4):
            r=self.rf-self.flat*t if j==1 else 1+self.flat*t
            dr=np.full_like(t,(-1 if j==1 else 1)*self.flat);dd=np.zeros_like(t)
        else:
            outer=j in (0,5);sign=1 if j in (2,5) else -1
            v=t if sign==1 else 1-t
            r,dr,dd,*_=S.H.terms(v,self.bs[int(not outer)],1 if outer else -1,self.rf if outer else 1,self.width)
            dr=dr*sign
        raw=self.delta(r,u-theta);dr=dr[:,None,None];dd=dd[:,None,None]
        p,pr,pu,prr,pru,puu=raw
        correction=[p,pr*dr,pu,prr*dr**2+pr*dd,pru*dr,puu]
        co,si=np.cos(theta),np.sin(theta)
        for row,z in zip(out,correction,strict=True):
            x,y=z[...,0],z[...,1]
            row[...,0]+=co*x-si*y;row[...,1]+=si*x+co*y
            row[...,2]+=(1 if j<3 else -1)*z[...,2]
        return out

def checks(parent):
    u=np.array([.129,.847,2.138])
    err=0.;glue=0.;arc=0.
    for j in range(6):
        t=np.array([.011,.14,.43,.80,.968])
        v=parent.six(j,t,u,.271)
        h=2e-6
        xp=parent.six(j,t+h,u,.271);xm=parent.six(j,t-h,u,.271)
        up=parent.six(j,t,u+h,.271);um=parent.six(j,t,u-h,.271)
        for f,lo,k in ((xp[0],xm[0],1),(up[0],um[0],2),(xp[1],xm[1],3),
                       (up[1],um[1],4),(up[2],um[2],5)):
            err=max(err,float(np.max(abs((f-lo)/(2*h)-v[k]))))
        a=parent.six(j,[1.],u,.271);b=parent.six((j+1)%6,[0.],u,.271)
        glue=max(glue,float(np.max(abs(a[0]-b[0]))))
        # The same material arclength is the natural chart transition.
        def physical(index,pos,jets):
            if index in (1,4):v=parent.flat;vd=0.
            else:
                sg=1 if index in (2,5) else -1
                outer=index in (0,5);param=np.array([pos if sg==1 else 1-pos])
                _,d,dd,_,fv,fvv=S.H.terms(param,parent.bs[int(not outer)],1 if outer else -1,
                                             parent.rf if outer else 1,parent.width)
                v=float(np.hypot(d,S.H.C*fv)[0]);vd=sg*float((d*dd+S.H.C**2*fv*fvv)[0])/v
            return jets[1]/v,jets[2],jets[3]/v**2-jets[1]*vd/v**3,jets[4]/v,jets[5]
        for v,w in zip(physical(j,1.,a),physical((j+1)%6,0.,b),strict=True):
            arc=max(arc,float(np.max(abs(v-w))))
    return dict(analytic_six_fd=err,adjacent_position=glue,arclength_first_and_all_seconds=arc)

def observe(parent,n,na,nt):
    peak={q:[0.,None] for q in ('gram','K','offset','diameter')};low={q:[100.,None] for q in ('support','rho')}
    pts=np.unique(np.r_[np.linspace(0,1,n+1),(np.arange(n)+.41)/n,.045,.21,.806,.906,1/6])
    u=2*np.pi*(np.arange(na)+.113)/na
    for h in np.linspace(0,np.pi/3,nt):
        for j in range(6):
            # Include the smooth marker centers and their actual halo before using these as geometry samples.
            az=np.unique(np.r_[u,0,2*np.pi/3,4*np.pi/3]);x=np.unique(np.r_[pts,[(1.12-r)/.12 if j==1 else (r-1)/.12 for r in [1.007,1.009,1.01,1.011,1.013,1.02,1.052,1.068]]]) if j in (1,4) else pts
            P,V,U,A,B,C=parent.six(j,x,az,h);N=-np.cross(V,U)
            nrm=np.linalg.norm(N,axis=-1);normal=N/nrm[...,None]
            rho=np.linalg.norm(P[...,:2],axis=-1)
            W=P.copy();W[...,:2]*=(1-.8625/rho)[...,None]
            dot=lambda p,q:np.sum(p*q,axis=-1)
            e,f,g=dot(V,V),dot(V,U),dot(U,U)
            E,G=parent.target(j,x)
            # Marked metric on the original static flat chart.
            F=np.zeros_like(f);E=np.broadcast_to(E[:,None],f.shape).copy();G=np.broadcast_to(G[:,None],f.shape).copy()
            if j in (1,4):
                zero=S.Outer.six(parent,j,x,az,0.,True);zu=S.Outer.six(parent,j,x,az,0.,False)
                for i,left,right in ((E,1,1),(F,1,2),(G,2,2)):
                    i+=dot(zero[left],zero[right])-dot(zu[left],zu[right])
            w=F/E;left=e/E-1;den=G-F*w
            off=(f-w*e)/np.sqrt(E*den);right=(g-2*w*f+w*w*e)/den-1
            gram=.5*(np.abs(left+right)+np.hypot(left-right,2*off))
            l,m,k=dot(normal,A),dot(normal,B),dot(normal,C)
            tr=(g*l-2*f*m+e*k)/nrm**2
            curvature=.5*(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*(l*k-m*m)/nrm**2)))
            quantities=dict(gram=gram,K=curvature,offset=.8625*(P[...,0]*normal[...,1]-P[...,1]*normal[...,0])**2/(rho-.37)**3,
                            diameter=2*np.linalg.norm(P,axis=-1),support=dot(W,normal),rho=rho)
            for key,y in quantities.items():
                ismax=key in peak;wanted=peak if ismax else low
                ij=np.unravel_index((np.argmax if ismax else np.argmin)(y),y.shape)
                val=float(y[ij])
                if (val>wanted[key][0]) if ismax else (val<wanted[key][0]):
                    wanted[key]=[val,[j,float(x[ij[0]]),float(az[ij[1]]),float(h)]]
    return dict(charts=6,radial=n,angular=na,phases=nt,upper=peak,lower=low)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('archive');ap.add_argument('--radial',type=int,default=48)
    ap.add_argument('--angles',type=int,default=96);ap.add_argument('--phases',type=int,default=5)
    ap.add_argument('--inside',type=float,default=.48);ap.add_argument('--outside',type=float,default=1.44)
    ap.add_argument('--flip',type=int,choices=[-1,1],default=-1);ap.add_argument('--relative',type=float,default=0.)
    ap.add_argument('--lift',type=float,default=0.)
    o=ap.parse_args();p=Outer(o.archive,o.inside,o.outside,o.flip,o.relative,o.lift)
    print(json.dumps(checks(p)),flush=True);print(json.dumps(observe(p,o.radial,o.angles,o.phases)),flush=True)
