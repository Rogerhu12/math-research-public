"""Whole exterior disks from the returned periodic Cauchy data; no GC reintegration."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import brentq
from scipy.sparse.linalg import splu
from matplotlib.tri import Triangulation
from r940_change_the_entire_polar_outline_and_the_physical_parabolic_latitude_in_the_equal_area_sphere_family import trim_support

R=.86
B=.125
D=.004
H=.20
EY=np.array([0.,1.,0.])


def dot(a,b):
    return np.sum(a*b,axis=-1)


class Cap:
    def __init__(self,data,record):
        self.P=record['period']
        self.t=record['phase']
        S=data['field'][-1]
        self.L=data['L']
        self.N=len(S)
        self.freq=1j*2*np.pi*np.fft.fftfreq(self.N,d=self.P/self.N)
        self.freq[self.N//2]=0.
        F,E,V,N=S[:,2:5],S[:,5:8],S[:,8:11],S[:,11:14]
        self.boundary=F
        self.n=N-N[:,1,None]*EY
        d=np.linalg.norm(self.n,axis=1)
        self.n/=d[:,None]
        self.tang=np.column_stack([-self.n[:,2],d*0,self.n[:,0]])
        G=F-R*N
        self.zc=G[:,1]
        self.zb=self.zc.max()+.002
        self.h=dot(G,self.n)
        self.ht=dot(G,self.tang)
        self.q=-N[:,1]/d
        a=.16
        v=.20
        J=1+self.L*(a*v**3/6-v**4/12)
        K=self.L*v*(v-a)/J
        k=S[:,0];m=S[:,1];n=(K+m*m)/k
        Ns=J[:,None]*(k[:,None]*E+m[:,None]*V)
        self.phis=dot(Ns,self.tang)/d
        A=-N[:,1,None]*self.n+d[:,None]*EY
        A1=dot(A,E);A2=dot(A,V)
        self.w=-K/(d**3*(n*A1*A1-2*m*A1*A2+k*A2*A2-R*K))
        if self.phis.min()<=0 or self.w.max()>=0:
            raise ArithmeticError('last true station is not a positive core section')
        self.zcp=self.dp(self.zc)
        self.qp=self.dp(self.q)
        self.wp=self.dp(self.w)
        self.diagnostics=dict(min_gauss_longitude_speed=self.phis.min(),w_min=self.w.min(),w_max=self.w.max())

    def dp(self,a):
        return np.fft.ifft(self.freq*np.fft.fft(a)).real/self.phis

    def spacer(self,z):
        d=z-self.zc
        h=self.h+self.q*d+.5*self.w*d*d
        q=self.q+self.w*d
        hp=self.ht+(self.qp-self.w*self.zcp)*d+.5*self.wp*d*d
        qp=self.qp-self.w*self.zcp+self.wp*d
        return h,q,hp,qp

    def mesh(self,length,j,nr):
        rings=[]
        def add(h,hp,z,na,nb):
            rings.append((h+R*na)[:,None]*self.n+hp[:,None]*self.tang+(z+R*nb)[:,None]*EY)
        for a in np.linspace(0,1,max(12,nr//3)+1):
            z=self.zc+(self.zb+length-self.zc)*a
            h,q,hp,_=self.spacer(z)
            na=1/np.hypot(1,q)
            add(h,hp,z,na,-na*q)
        h0,q,hp0,qp=self.spacer(self.zb+length-self.zc*0)
        A=h0-B-D+H*q
        Ap=hp0+H*qp
        for v in np.linspace(0,1,nr+1)[1:]:
            x,y,xv,yv,_,_=trim_support(v)
            z=self.zb+length+H*x
            w=np.clip((x-.25)/.25,0.,1.)
            chi=1-w**3*(10-15*w+6*w*w)
            chix=-120*w*w*(1-w)**2
            fix=.5*H**2*x*x*chi
            fixv=.5*H**2*xv*(2*x*chi+x*x*chix)
            h=B+D*y+A*y**j+H*q*(x-1)+fix*self.w
            hp=Ap*y**j+H*qp*(x-1)+fix*self.wp
            hv=D*yv+A*j*y**(j-1)*yv+H*q*xv+fixv*self.w
            length2=np.hypot(H*xv,hv)
            na=H*xv/length2;nb=-hv/length2
            add(h,hp,z+self.zc*0,na,nb)
        high=self.zb+length+H+R
        for radius in np.linspace(B,0,9)[1:-1]:
            rings.append(radius*self.n+high*EY)
        nl=len(rings)
        center=nl*self.N
        pts=np.vstack(rings+[high*EY])
        ind=np.arange((nl-1)*self.N).reshape(-1,self.N)
        nxt=np.roll(ind,-1,axis=1)
        t1=np.column_stack([ind.ravel(),nxt.ravel(),(ind+self.N).ravel()])
        t2=np.column_stack([nxt.ravel(),(nxt+self.N).ravel(),(ind+self.N).ravel()])
        bottom=np.arange(center-self.N,center)
        tt=np.vstack([t1,t2,np.column_stack([bottom,np.roll(bottom,-1),np.full(self.N,center)])])
        return pts,tt

    def area(self,l,j,nr):
        v,t=self.mesh(l,j,nr)
        return .5*np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1).sum()

    def physical(self,j,nr):
        P=self.P
        fix=-R*P+np.pi*R**2+R*np.pi/2*(P-2*np.pi*R)+2*np.pi*R**2
        goal=25.37+fix
        l=brentq(lambda x:self.area(x,j,nr)-goal,.008,1.20,xtol=3e-13)
        V,T=self.mesh(l,j,nr)
        return V,T,dict(spacer=l,goal=goal,area_residual=self.area(l,j,nr)-goal,
            seam_position_residual=np.linalg.norm(V[:self.N]-self.boundary,axis=1).max(),
            centered_radius=(np.linalg.norm(V+.1*EY,axis=1)).max(),**self.diagnostics)


def harmonic(V,T,N,nobs):
    tri=V[T]
    e1=tri[:,1]-tri[:,0];e2=tri[:,2]-tri[:,0]
    twice=np.linalg.norm(np.cross(e1,e2),axis=1)
    edge=(tri[:,2]-tri[:,1],-e2,e1)
    local=np.stack([np.stack([dot(i,j)/2/twice for j in edge],axis=-1) for i in edge],axis=1)
    K=sparse.coo_matrix((local.ravel(),(np.repeat(T,3,axis=1).ravel(),np.tile(T,(1,3)).ravel())),
                        shape=(len(V),len(V))).tocsc()
    phi=2*np.pi*np.arange(N)/N
    boundary=np.column_stack([np.cos(phi),np.sin(phi)])
    UV=np.vstack([boundary,splu(K[N:,N:]).solve(-K[N:,:N]@boundary)])
    qtri=UV[T]
    x1=qtri[:,1,0]-qtri[:,0,0];y1=qtri[:,1,1]-qtri[:,0,1]
    x2=qtri[:,2,0]-qtri[:,0,0];y2=qtri[:,2,1]-qtri[:,0,1]
    jac=x1*y2-x2*y1
    diag=dict(negative=int(np.sum(jac<=0)),minimum_planar_Jacobian=jac.min(),
              min_world_triangle_area=twice.min()/2,degree=jac.sum()/(2*np.pi),energy=float(np.sum(UV*(K@UV))))
    g=None
    if diag['negative']==0:
        dX=(y2[:,None]*e1-y1[:,None]*e2)/jac[:,None]
        dY=(-x2[:,None]*e1+x1[:,None]*e2)/jac[:,None]
        finder=Triangulation(UV[:,0],UV[:,1],T).get_trifinder()
        a=np.linspace(-1,1,nobs*2+1)[:-1]+.5/nobs
        qx,qy=np.meshgrid(a,a)
        inside=qx*qx+qy*qy<(.999)**2
        ii=finder(qx[inside],qy[inside])
        if ii.min()<0:
            raise ArithmeticError('missing canonical disk points')
        g=np.stack([dot(dX,dX),dot(dX,dY),dot(dY,dY)],axis=1)[ii]
    return diag,g


def compare(g,ref):
    a,b,c=g.T;d,e,f=ref.T
    D=a*c-b*b;R=d*f-e*e
    if min(D.min(),R.min())<=0:
        raise ArithmeticError('transferred tensor lost rank')
    tr=(a*f-2*b*e+c*d)/R
    ratio=D/R
    hi=(tr+np.sqrt(np.maximum(0,tr*tr-4*ratio)))/2
    lo=ratio/hi
    log=np.maximum(abs(np.log(hi)),abs(np.log(lo)))
    weight=np.sqrt(R)
    return dict(max_absolute_log_eigenvalue=log.max(),rms_log_eigenvalue=np.sqrt(np.average(log*log,weights=weight)),
                weighted_trace_excess=np.average(tr/(2*np.sqrt(ratio))-1,weights=weight),
                min_relative_eigenvalue=lo.min(),max_relative_eigenvalue=hi.max())


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('cfg');cli.add_argument('--input',required=True);cli.add_argument('--out',required=True)
    args=cli.parse_args()
    with open(args.cfg,encoding='utf8') as f:cfg=json.load(f)
    root=Path(args.input)
    records=json.loads((root/'summary.json').read_text())
    results=[];chosen={}
    for nr,nobs in cfg['refinements']:
        ref=None
        for i,t in enumerate(cfg['phases']):
            z=next(x for x in records if x['N']==cfg['N'] and x['lambda_value']==cfg['strength'] and x['phase']==t)
            cap=Cap(np.load(root/f"state-{cfg['N']}-{cfg['strength']}-{i}.npz"),z)
            trials=[]
            exponents=[3.] if i==0 else (cfg['exponents'] if not i in chosen else [chosen[i]])
            for j in exponents:
                try:
                    V,T,geom=cap.physical(j,nr)
                    chart,G=harmonic(V,T,cap.N,nobs)
                    price=None
                    if G is not None:
                        if i==0:ref=G
                        if ref is not None:price=compare(G,ref)
                    result=dict(phase=i,j=j,geometry=geom,canonical=chart,price=price)
                except (ValueError,ArithmeticError,RuntimeError) as e:
                    result=dict(phase=i,j=j,failed=str(e))
                trials.append(result)
                print('PHYSICAL_COMPLETE_DISK',nr,json.dumps(result),flush=True)
            possible=[x for x in trials if x.get('price') is not None]
            if possible and i:
                chosen[i]=min(possible,key=lambda q:q['price']['rms_log_eigenvalue'])['j']
            results.append(dict(depth=nr,phase=t,trials=trials))
            Path(args.out).write_text(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
