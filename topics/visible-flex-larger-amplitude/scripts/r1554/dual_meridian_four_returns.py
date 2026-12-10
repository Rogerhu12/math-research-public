"""Four genuine meridian returns, counterphased closed worlds and complete Hodge registration."""
import ast
import hashlib
import json
import math
import os
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp
from scipy.ndimage import map_coordinates,spline_filter
from scipy.optimize import least_squares
from scipy.sparse.linalg import LinearOperator,cg
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist

TAU=2*np.pi
def grid(n):
    return TAU*np.arange(n)/n
base=SimpleNamespace(grid=grid)
# Reuse precisely the archived whole-period Fourier Hodge equation and inverse chart.
source=Path("hodge_ancestor.py").read_text()
nodes=[x for x in ast.parse(source).body if getattr(x,"name","") in
       {"periodic","wrap","coeffs","at","Harmonic"}]
assert len(nodes)==5
exec(compile(ast.Module(nodes,type_ignores=[]),"archived-hodge-core","exec"),globals())
src=ast.parse(Path("meridian_ancestor.py").read_text()).body
literal={x.targets[0].id:ast.literal_eval(x.value) for x in src if isinstance(x,ast.Assign)
         and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ("COSINE_COEFFICIENTS","VERTICAL_RADIUS")}
orig=np.r_[1.,literal["COSINE_COEFFICIENTS"]]
Z=literal["VERTICAL_RADIUS"]
K=np.arange(len(orig))
act=np.array([0,1,2,3,4,5,6,8,10,12])
scale=.13/(1+.18*act*act)
P=len(act)
D=np.zeros((len(orig),P))
D[act,np.arange(P)]=scale

def trig(s):
    ang=np.asarray(s)[...,None]*K
    return np.cos(ang),-np.sin(ang)*K,-np.cos(ang)*K*K

class Shooting:
    def __init__(self,nsteps,n):
        self.nsteps=nsteps
        self.J=np.array([3.,float(n*n-1)])[None,:,None]
        self.w0=3e-5
        self.wh=np.linspace(self.w0,np.pi/2,2*nsteps+1)
        self.step=(np.pi/2-self.w0)/nsteps
        sg=np.array([-1,1])[:,None]
        C,S,T=trig(np.pi/2+sg*self.wh)
        S=S*sg[:,:,None]
        si=np.sin(self.wh);co=np.cos(self.wh)
        self.r0=C@orig
        self.dr=C@D
        top=(T*si[None,:,None]-S*co[None,:,None])/si[None,:,None]**2
        self.t0=top@orig
        self.dt=top@D
        C0,S0,_=trig(np.array([np.pi/2,np.pi/2]))
        self.first_r=C0
        self.first_s=S0*sg
        self.si=si
    def evaluate(self,x):
        r=self.r0+self.dr@x
        where=np.unravel_index(np.argmin(r),r.shape)
        if r[where]<.15:
            value=10.+100.*(.15-r[where])
            return np.full(4,value),np.tile(-100.*self.dr[where],(4,1)),np.zeros(4),np.zeros(4)
        top=self.t0+self.dt@x
        c=top/r
        dc=(self.dt-c[:,:,None]*self.dr)/r[:,:,None]
        v=orig+D@x
        r0=self.first_r@v
        ratio=self.first_s@v/r0
        dratio=(self.first_s@D-ratio[:,None]*(self.first_r@D))/r0[:,None]
        state=np.zeros((2,2,2,P+1))
        p1=np.broadcast_to(self.J[:,:,0]*.5,(2,2))*ratio[:,None]
        dp1=self.J*.5*dratio[:,None,:]
        state[:,:,0,0]=-.5*self.w0**2-p1*self.w0**3/3
        state[:,:,1,0]=1+p1*self.w0
        state[:,:,0,1:]=-dp1*self.w0**3/3
        state[:,:,1,1:]=dp1*self.w0
        def rhs(i,y):
            out=np.empty_like(y)
            out[:,:,0,:]=-self.si[i]*y[:,:,1,:]
            out[:,:,1,:]=self.J*c[:,i,None,None]*y[:,:,0,:]
            out[:,:,1,1:]+=self.J*dc[:,i,None,:]*y[:,:,0,0,None]
            return out
        h=self.step
        for i in range(0,2*self.nsteps,2):
            a=rhs(i,state);b=rhs(i+1,state+a*(h/2))
            d=rhs(i+1,state+b*(h/2));e=rhs(i+2,state+d*h)
            state+=h/6*(a+2*b+2*d+e)
        U,Q=state[:,:,0,0],state[:,:,1,0]
        norm=np.hypot(U,Q)
        ret=U/norm
        jac=Q[...,None]*(Q[...,None]*state[:,:,0,1:]-U[...,None]*state[:,:,1,1:])/norm[...,None]**3
        return ret.ravel(),jac.reshape(-1,P),U.ravel(),Q.ravel()

sg=grid(241)
ct,st,tt=trig(sg)
def geometry(x):
    v=orig+D@x
    r=ct@v;rs=st@v;rss=tt@v
    zs=Z*np.cos(sg);zss=-Z*np.sin(sg)
    speed=np.hypot(rs,zs)
    km=abs(rs*zss-zs*rss)/np.maximum(speed,1e-4)**3
    kp=abs(zs)/np.maximum(r*speed,1e-4)
    return np.r_[np.maximum(km-2.35,0)*.08,np.maximum(kp-2.35,0)*.08,
                 np.maximum(.42-r,0)*.8,np.maximum(.40-speed,0)*.8]

def select(n):
    shoot=Shooting(193,n)
    rows=[]
    for seed in [np.zeros(P),.6*np.cos(np.arange(P)*1.7)]:
        cache={}
        def call(x):
            key=tuple(x)
            if cache.get("key")==key:return cache["result"]
            res,jac,_,_=shoot.evaluate(x)
            g=geometry(x)
            h=1e-6
            gj=np.stack([(geometry(x+h*z)-geometry(x-h*z))/(2*h) for z in np.eye(P)],axis=-1)
            result=(np.r_[res,g,.00004*x],np.vstack((jac,gj,.00004*np.eye(P))))
            cache.update(key=key,result=result)
            return result
        fit=least_squares(lambda x:call(x)[0],seed,jac=lambda x:call(x)[1],bounds=(-3.,3.),
                          max_nfev=70,ftol=4e-12,gtol=4e-12,xtol=4e-12)
        fine=Shooting(769,n).evaluate(fit.x)
        row=dict(x=fit.x.tolist(),seed=seed.tolist(),evaluations=fit.nfev,status=fit.status,
                 fine_projective_four=fine[0].tolist(),fine_raw_four=fine[2].tolist(),
                 fine_final_derivatives=fine[3].tolist(),geometry_penalty=float(max(geometry(fit.x))),
                 valid_shooting_radius=bool(np.min(shoot.r0+shoot.dr@fit.x)>=.15),cost=float(fit.cost))
        rows.append(row)
        print("FOUR_RETURNS",n,json.dumps(row),flush=True)
    chosen=min(rows,key=lambda a:np.linalg.norm(a["fine_projective_four"])+a["geometry_penalty"])
    if not chosen["valid_shooting_radius"]:
        Path("full-return.json").write_text(json.dumps(dict(input=n,words=rows,domain_failure="both words fail the radial guard"),indent=2)+"\n")
        raise SystemExit(0)
    return chosen,rows

def world_fields(v,n):
    s=grid(1024);g=np.where(s>np.pi,TAU-s,s)
    result=[]
    for m in (2,n):
        u=np.zeros(s.shape);W=np.zeros(s.shape)
        for sign,mask in [(-1,g<=np.pi/2),(1,g>np.pi/2)]:
            def prof(w):
                c,d,dd=trig(np.pi/2+sign*np.asarray(w))
                return c@v,sign*(d@v),dd@v
            r,d,_=prof(0.)
            L=m*m-1;p1=.5*L*d/r;start=2e-5
            def ode(w,y):
                r,d,dd=prof(w);si=np.sin(w);co=np.cos(w)
                return [-si*y[1],L*(dd*si-d*co)*y[0]/(r*si*si)]
            sol=solve_ivp(ode,(start,np.pi/2),[-start**2/2-p1*start**3/3,1+p1*start],
                          method="DOP853",rtol=2e-12,atol=5e-14,dense_output=True)
            if not sol.success:raise ValueError(sol.message)
            w=np.abs(g[mask]-np.pi/2);U,Q=sol.sol(np.maximum(w,start))
            U=np.where(w<start,-w*w/2-p1*w**3/3,U);Q=np.where(w<start,1+p1*w,Q)
            r,d,_=prof(w)
            cross=np.divide(-d*U,np.sin(w),out=np.zeros_like(w),where=w>0)
            u[mask]=U*np.where(s[mask]>np.pi,-1,1)
            W[mask]=-(r*Q+L*cross)/(m*m*Z)
        # This defines a single smooth periodic physical word even when the approximate
        # return is nonzero. No exact Jacobi field or exact endpoint is inferred.
        result.append([np.fft.rfft(f)/len(s) for f in (u,W)])
    return np.array(result)[:,:,:39].copy()

def fourier(c,s,d=0):
    k=np.arange(len(c))
    e=np.exp(1j*s[:,None]*k)*(1j*k)**d
    return 2*np.real(e@c)-np.real(c[0])*(d==0)

def position(v,mods,fields,size,epsilon,phase):
    q,s=np.meshgrid(grid(size),grid(size),indexing="ij");sv=s[0]
    radius=trig(sv)[0]@v
    R=np.broadcast_to(radius,q.shape).copy()
    T=np.zeros_like(q);z=np.broadcast_to(Z*np.sin(sv),q.shape).copy()
    for i,m in enumerate(mods):
        U,W=(fourier(c,sv) for c in fields[i])
        ang=m*q+(1 if i==0 else -1)*np.pi*phase
        R+=epsilon*U*np.cos(ang)
        T-=epsilon*U/m*np.sin(ang)
        z+=epsilon*W*np.cos(ang)
    return np.stack((R*np.cos(q)-T*np.sin(q),R*np.sin(q)+T*np.cos(q),z),axis=-1)

def deriv(x,axis):
    k=np.fft.fftfreq(len(x),1/len(x))
    mult=1j*k.reshape((-1,1,1) if axis==0 else (1,-1,1))
    return np.fft.ifft(np.fft.fft(x,axis=axis)*mult,axis=axis).real

def diagnostics(X):
    A=deriv(X,0);B=deriv(X,1)
    aa=np.sum(A*A,axis=-1);ab=np.sum(A*B,axis=-1);bb=np.sum(B*B,axis=-1)
    normal=np.cross(A,B);area=np.linalg.norm(normal,axis=-1)
    if area.min()<1e-5:raise ValueError("Immersion degenerates on the evaluation grid")
    normal/=area[...,None]
    H=Harmonic(aa,ab,bb,2e-10,380)
    dots=lambda y:np.sum(y*normal,axis=-1)
    e,f,g=dots(deriv(A,0)),dots(deriv(A,1)),dots(deriv(B,1))
    den=area**2
    tr=(bb*e-2*ab*f+aa*g)/den
    det=(e*g-f*f)/den
    curvature=np.max((abs(tr)+np.sqrt(np.maximum(tr**2-4*det,0)))/2)
    potential=np.stack(np.meshgrid(grid(41),grid(41),indexing="ij"))
    inverse,err=H.inverse(potential)
    lam=at(coeffs(np.log(H.lam)),inverse)
    out=np.stack([at(coeffs(X[...,j]),inverse) for j in range(3)],axis=-1)
    matrix=np.array([[H.avgt,H.avgv],[0.,1.]])
    return dict(lam=lam,pos=out,matrix=matrix,scalar=dict(C=float(curvature),
            area_min=float(area.min()),hodge_res=H.rel_res,chart_min=H.chart_min_jac,
            cg=int(H.cginfo),inverse=float(err),volume=float(np.mean(np.sum(X*np.cross(A,B),axis=-1))*TAU**2/3)))

def main():
    n=int(os.environ["SCIENCE_INPUT"].removeprefix("m2-"))
    picked,allwords=select(n)
    x=np.array(picked["x"]);v=orig+D@x;fields=world_fields(v,n)
    norms=sum(np.max(np.hypot(fourier(z[0],grid(512)),fourier(z[1],grid(512)))) for z in fields)
    dproxy=np.max(np.sqrt((ct@v+(ct@v)[:,None])**2+(Z*np.sin(sg)-(Z*np.sin(sg))[:,None])**2))
    print("START_BODY",n,"raw D sample",dproxy,"unit marked maximum upper",norms,flush=True)
    body=[]
    for fraction in [.08,.28]:
        epsilon=fraction*dproxy/(2*norms)
        for N in [97,129]:
            phase_results=[];initial=None
            for phase in np.linspace(0,1,9):
                try:
                    X=position(v,[2,n],fields,N,epsilon,phase)
                    h=diagnostics(X)
                    if initial is None:initial=h
                    mat=h["matrix"]@np.linalg.inv(initial["matrix"])
                    ev=np.linalg.eigvalsh(mat.T@mat)
                    ratio=np.exp(np.clip(initial["lam"]-h["lam"],-200,200))
                    relative=max(np.max(abs(ratio*ev[k]-1)) for k in range(2))
                    p=initial["pos"][::4,::4].reshape(-1,3);z=h["pos"][::4,::4].reshape(-1,3)
                    chord=np.max(abs(cdist(p,p)-cdist(z,z)))/2
                    a=p-p.mean(axis=0);b=z-z.mean(axis=0);u,_,vt=np.linalg.svd(a.T@b)
                    rms=np.sqrt(np.mean(np.sum((a@(u@vt)-b)**2,axis=-1)))
                    row=dict(phase=float(phase),G_registered=float(relative),material_lower=float(max(chord,rms)),
                             volume_difference=float(h["scalar"]["volume"]-initial["scalar"]["volume"]),**h["scalar"])
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    row=dict(phase=float(phase),domain_failure=str(exc))
                    if phase==0:phase_results.append(row);break
                phase_results.append(row)
            body.append(dict(grid=N,fraction=fraction,eps=epsilon,phases=phase_results))
            print("REGISTERED",n,N,fraction,json.dumps([(z["phase"],z.get("G_registered"),z.get("material_lower")) for z in phase_results]),flush=True)
    np.savez_compressed("fixed-physical-word.npz",meridian=v,Z=Z,m=np.array([2,n]),fields=fields)
    value=dict(input=n,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               physical_control_modes=act.tolist(),physical_control_scales=scale.tolist(),words=allwords,
               selected=picked,body=body,scope="New finite physical words. Sampled registered metric and curvature; no continuous reach or full path certificate.")
    Path("full-return.json").write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
if __name__=="__main__":main()
