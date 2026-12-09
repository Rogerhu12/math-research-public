"""Regular-pole BVP on the amended comparison metric. Full initial rim and its physical rotation are retained."""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import Legendre
from r940_trace_the_complete_corrected_rim_orthogonal_geodesics_and_their_covariant_world_shape_response_on_the_actual_cap import prepare
import r940_attach_the_new_exact_intrinsically_rotational_circle_data_to_both_sides_of_the_actual_seventy_fifth_gamma20_world as edge
OUT="complete-polar-codazzi-moments-and-radial-reconstruction-of-the-real-amended-rim"
def metric(H,h,S,clk,K,n):
    r=np.linspace(0,1,8001);s=S*(1-r);z=r*r
    aa,bb,ap,bp=H.read(z,h,False);ko=H.read(z,h)[0]
    A=np.exp(aa/2)/S;B=r*np.exp(bb/2);As=-A*r*ap/S;Bs=-np.exp(bb/2)*(1+z*bp)/S
    Bss=Bs*As/A-ko*A*A*B;C=clk.radius*(1-float(edge.exact.KG)*s-K*s*s/2);Cs=clk.radius*(-float(edge.exact.KG)-K*s);Css=-clk.radius*K
    w,ws=edge.cutoff(s);q=np.clip((s-edge.WIDTH/3)/(2*edge.WIDTH/3),0,1)
    wss=-60*q*(1-q)*(1-2*q)*9/edge.WIDTH**2
    a=(1-w)*A*A+w;az=(1-w)*2*A*As+ws*(1-A*A)
    d=(1-w)*B*B+w*C*C;dz=(1-w)*2*B*Bs+w*2*C*Cs+ws*(C*C-B*B)
    dzz=(1-w)*2*(Bs*Bs+B*Bss)+w*2*(Cs*Cs+C*Css)+4*ws*(C*Cs-B*Bs)+wss*(C*C-B*B)
    k=ko.copy();k[0]=k[1] if not np.isfinite(k[0]) else k[0];hot=(w>0);k[hot]=-(dzz[hot]/(2*d[hot])-dz[hot]**2/(4*d[hot]**2)-az[hot]*dz[hot]/(4*a[hot]*d[hot]))/a[hot]
    slope=S*np.sqrt(a);circ=np.sqrt(d);v=np.zeros_like(r)
    v[1:]=slope[1:]/circ[1:]-1/r[1:];v[0]=0
    f=cumulative_trapezoid(v,r,initial=0);iso=r*np.exp(f-f[-1])
    if not np.all(np.diff(iso)>0):raise ArithmeticError("invalid comparison polar chart")
    t=np.linspace(0,1,n);rnew=PchipInterpolator(iso,r)(t);U=np.r_[slope[0]*np.exp(f[-1]),circ[1:]/iso[1:]]
    return t,rnew,PchipInterpolator(iso,U)(t),PchipInterpolator(iso,k)(t)
def rim(theta,C,clk,K):
    u=theta.copy()
    for _ in range(4):
        s,d=clk.read(u);u-=(u+s-theta)/(1+d)
    ga=edge.exact.raw(C,u,0,1);E,N,c,b,v,*_=edge.exact.data(C,u)
    c=c[0,:,0];b=b[0,:,0];a=(K+b*b)/c
    return ga[0],np.stack((-E[0],ga[1]/v[0],N[0]),axis=-1),(a+c)/2,(a-c)/2-1j*b
def response(t,U,n,sign,H,dH,qend):
    # Integrating factor t^(sign*n+2) U², with U=C/t strictly positive at the pole.
    m=n*sign;e=m+2;rhs=dH.copy()
    if m:
        rhs[1:]-=m*H[1:]/t[1:,None]
        rhs[0]-=m*dH[0]
    y=np.zeros_like(H);forward=(e>0)
    if not forward:y[-1]=qend
    grid=range(1,len(t)) if forward else range(len(t)-2,-1,-1)
    for i in grid:
        j=i-1 if forward else i+1
        if t[i]==0 and e<0:ratio=0.
        elif e==0:ratio=(U[j]/U[i])**2
        else:ratio=(t[j]/t[i])**e*(U[j]/U[i])**2
        y[i]=ratio*y[j]+(t[i]-t[j])*(rhs[i]+ratio*rhs[j])/2
    return y
def table(t,U,theta,hf,qf,maxmode,orders):
    N=len(t);m=len(theta);K=[];names=[]
    fields=np.zeros((N,m,3));omitted=0.
    for n in range(0,maxmode+1,2):
        z=t*t;d=1-z;tn=t**n;dtn=n*t**(n-1) if n else 0*t
        H=[hf[n].real*tn];D=[hf[n].real*dtn];ns=orders if n<=12 else 0
        for j in range(ns+1):
            pol=Legendre.basis(j);q=pol(2*z-1);g=d*q
            H.append(tn*g);D.append(dtn*g+tn*(-2*t*q+4*t*d*pol.deriv()(2*z-1)))
        H=np.stack(H,axis=1);D=np.stack(D,axis=1)
        qp=response(t,U,n,1,H,D,0)
        if abs(qp[-1,1])<1e-12:raise ArithmeticError("rank loss")
        z0=(qf[n].real-qp[-1,0])/qp[-1,1];zi=-qp[-1,2:]/qp[-1,1]
        def eliminate(F):return np.column_stack((F[:,0]+z0*F[:,1],F[:,2:]+F[:,1,None]*zi))
        hh=eliminate(H);p=eliminate(qp)
        if n:
            terminal=np.zeros(H.shape[1]);terminal[0]=qf[-n].real
            neg=eliminate(response(t,U,n,-1,H,D,terminal))
            co=np.cos(n*theta);si=np.sin(n*theta)
            values=np.stack((2*hh[:,None,:]*co[None,:,None],(p+neg)[:,None,:]*co[None,:,None],(p-neg)[:,None,:]*si[None,:,None]),axis=2)
        else:values=np.stack((np.broadcast_to(hh[:,None,:],(N,m,hh.shape[1])),np.broadcast_to(p[:,None,:],(N,m,p.shape[1])),np.zeros((N,m,hh.shape[1]))),axis=2)
        fields+=values[:,:,:,0]
        for j in range(ns):K.append(values[:,:,:,j+1]);names.append([n,j+1])
    return fields,np.stack(K,axis=-1),names
def run():
    st=time.perf_counter();w,x,H,q0,q1,q,h,reg,parent,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim()
    u=np.arange(2048)*2*np.pi/2048;_,_,hh,qq=rim(u,C,clk,K);hf=np.fft.fft(hh)/2048;qf=np.fft.fft(qq)/2048
    n,m=93,96;theta=np.arange(m)*2*np.pi/m;t,r,U,k=metric(H,h,w.S,clk,K,n);b,A,names=table(t,U,theta,hf,qf,32,5)
    rr=np.repeat(r[1:-1],m);uu=np.tile(theta,len(r)-2);F=edge.reference(w,x,w.S*(1-rr),uu)
    p1,p2=F[:,1],F[:,2];N=np.cross(p1,p2);N/=np.linalg.norm(N,axis=1)[:,None];G=F[:,1:3]@F[:,1:3].swapaxes(1,2)
    L,M,P=np.einsum("nki,ni->nk",F[:,3:6],N).T
    physical=((G[:,1,1]*L-2*G[:,0,1]*M+G[:,0,0]*P)/(2*np.linalg.det(G))).reshape(len(r)-2,m)
    B=A[1:-1,:,0].reshape(-1,len(names));guess=np.linalg.lstsq(B, (physical-b[1:-1,:,0]).ravel(),rcond=1e-8)[0]
    def geom(z):
        v=b+A@z;hs,re,im=v.transpose(2,0,1);rad=np.sqrt(re*re+im*im+1e-22)
        g=hs*hs-rad*rad-k[:,None];ex=np.maximum(abs(hs)+rad-1/1.01,0)
        return hs,re,im,rad,g,ex
    weight=np.sqrt(np.maximum(.12,t*U*U))[:,None]
    def fun(z):
        hs,re,im,rad,g,ex=geom(z);return np.r_[(weight*g).ravel(),(weight*ex).ravel(),.003*z]
    def jac(z):
        hs,re,im,rad,g,ex=geom(z);u=A[:,:,0];v=A[:,:,1];w=A[:,:,2]
        j=2*(hs[:,:,None]*u-re[:,:,None]*v-im[:,:,None]*w)
        j2=(np.sign(hs)[:,:,None]*u+(re[:,:,None]*v+im[:,:,None]*w)/rad[:,:,None])*(ex>0)[:,:,None]
        return np.vstack(((weight[:,:,None]*j).reshape(-1,len(z)),(weight[:,:,None]*j2).reshape(-1,len(z)),.003*np.eye(len(z))))
    sol=least_squares(fun,guess,jac=jac,max_nfev=120,xtol=1e-11,ftol=1e-11)
    initial_cost=float(np.linalg.norm(fun(guess)));final_cost=float(np.linalg.norm(fun(sol.x)))
    results=[]
    for nr,na in ((n,m),(191,256)):
        ang=np.arange(na)*2*np.pi/na;t,r,U,k=metric(H,h,w.S,clk,K,nr);bt,At,nn=table(t,U,ang,hf,qf,32,5)
        hs,u,v=(bt+At@sol.x).transpose(2,0,1);ga=hs**2-u**2-v**2-k[:,None]
        X,frame,hm,qm=rim(ang,C,clk,K);rim_h=max(abs(hs[-1]-hm));rim_q=max(abs(u[-1]+1j*v[-1]-qm))
        frames=[frame.copy()];world=[X.copy()];ell=cumulative_trapezoid(U,t,initial=0)
        for j in range(nr-2,-1,-1):
            dl=ell[j]-ell[j+1];a=((hs+u)[j]+(hs+u)[j+1])/2;b0=(v[j]+v[j+1])/2
            rot=dl*np.column_stack((b0,-a,np.zeros_like(a)))
            half=Rotation.from_rotvec(rot/2).as_matrix();mid=frame@half;X=X+dl*mid[:,:,0];frame=mid@half
            frames.append(frame.copy());world.append(X.copy())
        world=np.array(world[::-1]);frames=np.array(frames[::-1]);freq=np.fft.fftfreq(na,1/na);freq[na//2]=0
        dtheta=np.fft.ifft(np.fft.fft(world,axis=1)*(1j*freq)[None,:,None],axis=1).real
        cov=t*U;angerr=np.linalg.norm(dtheta-cov[:,None,None]*frames[:,:,:,1],axis=-1)
        results.append(dict(radial=nr,angles=na,max_gauss=float(abs(ga).max()),rms_gauss=float(np.sqrt(np.mean(ga*ga))),
         focal=float(1.01*(abs(hs)+np.hypot(u,v)).max()),rim_mean=float(rim_h),rim_deviator=float(rim_q),
         maximum_angular_position_frame_defect=float(angerr.max()),pole_enclosing_radius=float(np.linalg.norm(world[0]-world[0].mean(axis=0),axis=1).max()),
         max_relative_angular_frame_outside_pole_t_0p05=float(np.max(angerr[t>.05]/cov[t>.05,None]))))
    result=dict(parent=48368042985,integrable_metric_constraint="Codazzi moments with azimuthal cutoff 32; true spatial Gauss and pole closure re-evaluated",even_mode_rim_mirror_residual=float(max(abs(hf.imag).max(),abs(qf.imag).max(),abs(hf[1::2]).max(),abs(qf[1::2]).max())),
        initial_cost=initial_cost,final_cost=final_cost,solver_evaluations=sol.nfev,results=results,runtime_s=time.perf_counter()-st)
    Path(OUT+".json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False));np.savez_compressed(OUT+".npz",controls=sol.x,control_modes=names,radial=t,world=world,frame=frames,mean=hs,polar_deviator=u+1j*v)
    print("COMPLETE CORRECTED CAP CODAZZI BOUNDARY VALUE RESPONSE",json.dumps(result,separators=(",",":")),flush=True)
if __name__=="__main__":run()
