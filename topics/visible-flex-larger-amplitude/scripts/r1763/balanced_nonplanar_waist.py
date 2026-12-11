"""Develop genuine projected-waist data on a noncongruent balanced metric."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,simpson,cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from deformed_two_eight_geometry import quantities

W=[.12,.6773437499999999,.69234375,-.62734375,2.5965625]
L=.78
E=.323
B8=.000035


def dot(a,b):return np.sum(a*b,axis=-1)


def norm(a):return np.linalg.norm(a,axis=-1)


class Model:
    def __init__(self,eps):
        self.T=np.array([[1+eps,0,eps],[0,1,eps],[0,0,1.]])
        self.D=np.linalg.inv(self.T).T
        self.p=self.T@np.array([0.,0,L])
        self.n=self.p/norm(self.p)
        def eq(y,x):
            H,H1,G,G1,I=x
            D,B,_=quantities(y,W)
            return H1,D*H,G1,(D-B)*G,1/G**2
        self.sol=solve_ivp(eq,(0,16),[1.,0,1.,0,0],method='DOP853',
                           rtol=2e-13,atol=2e-15,dense_output=True)
        assert self.sol.success
    def raw(self,y):
        y=np.atleast_1d(y)
        H,H1,G,G1,J=self.sol.sol(y)
        D,B,fields=quantities(y,W)
        u,v=G1/G,H1/H
        up,vp=D-B-u*u,D-v*v
        r=H/G
        rows=[(r,r*(v-u),r*((v-u)**2+vp-up),L*J,L/G**2,-2*u*L/G**2)]
        for m,f,fp in fields:
            fpp=(D-m*m*B)*f
            A=f/G;Ap=(fp-u*f)/G
            App=(fpp-2*u*fp+(u*u-up)*f)/G
            Z=H*((u-(1-1/m**2)*v)*f-fp/m**2)/L
            Zp=H*(u-v)*(fp-u*f)/L
            Zpp=H*((v*(u-v)+up-vp)*(fp-u*f)+(u-v)*(fpp-u*fp-up*f))/L
            rows.append((A,Ap,App,Z,Zp,Zpp))
        return rows
    def jets(self,y,q,phase):
        raw=self.raw(y)
        r,ry,ryy,z,zy,zyy=[a[:,None] for a in raw[0]]
        ct,st=np.cos(q),np.sin(q)
        zero=np.zeros((len(r),len(q)))
        def vec(a,b,c):
            return np.stack([a*ct-b*st,a*st+b*ct,c+zero],axis=-1)
        X=np.stack([vec(r,0,z),vec(ry,0,zy),vec(0,r,0),vec(ryy,0,zyy),
                    vec(0,ry,0),vec(-r,0,0)])@self.T.T
        Y=np.zeros_like(X)
        for k,f,phi,h in [(2,E,2*phase,raw[1]),(8,B8,10*phase,raw[2])]:
            A,Ay,Ayy,Z,Zy,Zyy=[a[:,None] for a in h]
            C,S=np.cos(k*q+phi),np.sin(k*q+phi)
            d=k-1/k
            Y+=f*np.stack([vec(A*C,-A*S/k,Z*C),vec(Ay*C,-Ay*S/k,Zy*C),
                vec(-d*A*S,0,-k*Z*S),vec(Ayy*C,-Ayy*S/k,Zyy*C),
                vec(-d*Ay*S,0,-k*Zy*S),vec(-(k*k-1)*A*C,-d*A*S,-k*k*Z*C)])
        return X,Y@self.D.T
    def mean_difference(self,phase,ny,nq):
        y=2*np.sinh(np.linspace(0,np.arcsinh(7.75),ny))
        q=np.arange(nq)*2*np.pi/nq
        dens=[]
        for chunk in np.array_split(y,(ny+47)//48):
            X,Y=self.jets(chunk,q,phase)
            a,b=X[1:3];u,v=Y[1:3]
            g11=dot(a,a)+dot(u,u);g12=dot(a,b)+dot(u,v);g22=dot(b,b)+dot(v,v)
            c0=np.cross(b,a)+np.cross(v,u)
            c1=np.cross(b,u)+np.cross(v,a)
            h=[dot(x,c1)+dot(z,c0) for x,z in zip(X[3:],Y[3:])]
            val=(g22*h[0]-2*g12*h[1]+g11*h[2])/(g11*g22-g12*g12)
            dens.extend(val.mean(axis=1))
        return 4*np.pi*simpson(dens,x=y)
    def waist(self,beta,q,phase):
        fine=np.linspace(0,2*np.pi,8193)
        def approx(angle,b):
            X,Y=self.jets([0],angle,phase)
            a=X[:,0]+b*Y[:,0]
            return a-dot(a,self.n)[...,None]*self.n
        def arc(b):
            speed=norm(approx(fine,b)[2])
            return cumulative_simpson(speed,x=fine,initial=0)
        s=arc(1)
        z=arc(beta)
        scale=s[-1]/z[-1]
        Q=PchipInterpolator(z,z*0+fine)(PchipInterpolator(fine,s)(q)/scale)
        g=approx(Q,beta)
        initial=approx(q,1)
        Qp=norm(initial[2])/(scale*norm(g[2]))
        X,_=self.jets([0],q,phase);X=X[:,0]
        h=dot(X[0],self.n)
        hp=dot(X[2],self.n)
        F=scale*g[0]+h[:,None]*self.n
        V=scale*g[2]*Qp[:,None]+hp[:,None]*self.n
        U=np.broadcast_to(self.p,V.shape).copy()
        N=np.cross(V,U);N/=norm(N)[:,None]
        b=scale*dot(g[5],N)*Qp**2
        return np.column_stack([np.zeros_like(b),b,F,U,V,N])
    def data(self,y,q,phase):
        X,Y=self.jets(y,q,phase)
        F=X+Y
        a,b=F[1:3]
        e,f,g=dot(a,a),dot(a,b),dot(b,b)
        det=e*g-f*f
        N=np.cross(b,a)/np.sqrt(det)[...,None]
        form=[dot(N,F[j]) for j in (3,4,5)]
        gam=[]
        for vv in F[3:]:
            u,v=dot(a,vv),dot(b,vv)
            gam.extend([(g*u-f*v)/det,(e*v-f*u)/det])
        return np.stack([*gam,e,f,g,det,form[0]*form[2]-form[1]**2],axis=-1)


def ds(a,k):
    return np.fft.ifft(np.fft.fft(a,axis=0)*(1j*k).reshape((-1,)+(1,)*(a.ndim-1)),
                       axis=0).real


def right(state,data,k):
    m,b=state[:,:2].T
    f11,f12,f21,f22,f31,f32,e,f,g,det,Kd=data.T
    if np.max(b/g)>=-.00006 or np.max(abs(m)/np.sqrt(e*g))>30:
        raise ValueError('Cauchy angular coefficient or mixed curvature guard')
    l=(Kd+m*m)/b
    U,V,N=(state[:,i:i+3] for i in (5,8,11))
    m1=ds(l,k)+f11*m+f12*b-f21*l-f22*m
    b1=ds(m,k)+f21*m+f22*b-f31*l-f32*m
    Uy=f11[:,None]*U+f12[:,None]*V+l[:,None]*N
    Vy=f21[:,None]*U+f22[:,None]*V+m[:,None]*N
    Ny=-((g*l-f*m)/det)[:,None]*U-((e*m-f*l)/det)[:,None]*V
    return np.column_stack([m1,b1,U,Uy,Vy,Ny])


def develop(model,phase,ntheta,step,filterexp):
    q=np.arange(ntheta)*2*np.pi/ntheta
    freq=np.fft.fftfreq(ntheta,1/ntheta);freq[ntheta//2]=0
    filt=freq*np.exp(-filterexp*(abs(freq)/(ntheta/2))**16)
    count=round(4/step)
    t=np.linspace(0,4,2*count+1)
    metrics=np.empty((len(t),ntheta,11))
    for start in range(0,len(t),80):
        metrics[start:start+80]=model.data(t[start:start+80],q,phase)
    records=[]
    for beta in (1.,.75,.5,.25,0.,-.25,-.5,-.75,-1.):
        st=model.waist(beta,q,phase)
        snaps=[];reason='full interval';accepted=0
        firstEll=None
        for ii in range(count+1):
            zz=metrics[2*ii]
            if np.max(zz[:,-1])>0 and firstEll is None:firstEll=ii*step
            mm,b=st[:,:2].T
            F,U,V,N=(st[:,i:i+3] for i in (2,5,8,11))
            Vpos=ds(F,freq)
            e,f,g=zz[:,6:9].T
            err=np.array([(dot(U,U)-e)/e,(dot(U,Vpos)-f)/np.sqrt(e*g),
                          (dot(Vpos,Vpos)-g)/g])
            if not np.all(np.isfinite(st)) or np.max(abs(err))>.15:
                reason='full-position Gram guard';break
            accepted=ii
            if ii==count or ii%max(1,round(.05/step))==0:
                cr=np.cross(Vpos,U)
                check=dict(y=ii*step,rows=abs(err).max(axis=1).tolist(),
                           frame_gap=float((norm(V-Vpos)/np.sqrt(g)).max()),
                           min_area=float((norm(cr)/np.sqrt(zz[:,9])).min()),
                           min_minus_angular=float((-b/g).min()),
                           minK=float((zz[:,-1]/zz[:,9]).min()),maxK=float((zz[:,-1]/zz[:,9]).max()))
                if abs(beta)==1:
                    a,d=model.jets([ii*step],q,phase)
                    check['endpoint_check']=float(norm(F-(a[0,0]+beta*d[0,0])).max())
                snaps.append(check)
            if ii==count:break
            h=step
            try:
                k1=right(st,zz,filt)
                k2=right(st+h*k1/2,metrics[2*ii+1],filt)
                k3=right(st+h*k2/2,metrics[2*ii+1],filt)
                k4=right(st+h*k3,metrics[2*ii+2],filt)
                st=st+h*(k1+2*k2+2*k3+k4)/6
            except ValueError as exc:
                reason=str(exc);break
        R=dict(beta=beta,last=accepted*step,reason=reason,first_elliptic=firstEll,checkpoints=snaps)
        records.append(R)
        print('WAIST_STAGE',ntheta,beta,R['last'],reason,
              json.dumps(snaps[-1],allow_nan=False) if snaps else 'none',flush=True)
    return records


def main():
    k=os.environ['BALANCED_WAIST']
    eps=.001 if k=='large' else .00025
    model=Model(eps)
    roots=[]
    for ny,nq in [(101,96),(193,144),(385,240)]:
        fun=lambda phase:model.mean_difference(phase,ny,nq)
        a=fun(0);b=fun(np.pi/2)
        root=brentq(fun,0,np.pi/2,xtol=1e-12,rtol=1e-14)
        roots.append(dict(ny=ny,nq=nq,lo=a,hi=b,root=root,res=fun(root)))
    print('WAIST_ROOTS',json.dumps(roots),flush=True)
    phase=roots[-1]['root']
    runs=[]
    for n,h,f in [(48,.0025,5.),(80,.00125,3.),(112,.0008,1.)]:
        runs.append(develop(model,phase,n,h,f))
        Path('balanced_waist.json').write_text(json.dumps(dict(eps=eps,roots=roots,runs=runs),
                                                          allow_nan=False)+'\n')

if __name__=='__main__':main()
