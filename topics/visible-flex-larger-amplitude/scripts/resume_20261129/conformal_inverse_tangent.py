"""Directional linearized conformal IVP including both implicit all-mode rim roots."""
import numpy as np
import conformal_inverse_material as cm
import codazzi_global_potential as base


def segment(o,g,gp,dg,dgp,dv,dvt,dr0,db0,n,iterations):
    """Tangent of the converged discrete Volterra equations on one interval."""
    t=o["t"];v=o["V"];vt=o["Vp"];rho=o["rho"];eta=o["eta"];b=o["b"]
    c=np.cos(g);s=np.sin(g);u=vt+eta[:,None]*v
    S=.5*np.sum(v*v*n*n-u*b,axis=1)
    dr=np.broadcast_to(dr0,(len(t),len(dr0))).copy()
    def channels(dr):
        de=c[:,None]*dr-(rho*s)[:,None]*dg
        du=dvt+de[:,None,:]*v[:,:,None]+eta[:,None,None]*dv
        db=db0[None,:,:]+cm.cum(-(n*n)[None,:,None]*dv+
             de[:,None,:]*(vt+2*eta[:,None]*v)[:,:,None]+eta[:,None,None]*dvt+eta[:,None,None]**2*dv,t)
        dS=np.sum((v*n*n)[:,:,None]*dv-.5*(du*b[:,:,None]+u[:,:,None]*db),axis=1)
        return de,du,db,dS
    for k in range(iterations+2):
        de,du,db,dS=channels(dr);nr=dr0+cm.cum(-s[:,None]*dg*S[:,None]+c[:,None]*dS,t)
        err=np.max(abs(nr-dr));dr=nr
        if err<1e-12:break
    de,du,db,dS=channels(dr)
    dm=s[:,None]*dr+(rho*c)[:,None]*dg
    da0=dgp+(c*S/rho)[:,None]*dg+(s/rho)[:,None]*dS-(s*S/rho**2)[:,None]*dr
    dep=(-2*c*s*S-rho*c*gp)[:,None]*dg+c[:,None]**2*dS-(s*gp)[:,None]*dr-(rho*s)[:,None]*dgp
    return dict(rho=dr,eta=de,etap=dep,m=dm,a0=da0,a=du,b=db,y=-n[None,:,None]*dv)


def window(o,window,dr0,db0,n,it):
    t=o["t"];w=t[-1]-t[0];chi,cp,_=cm.bump(t,t[0]+.5*w,.495*w)
    C=window["C"];q=window["A"];den=q-C*n*n;B0=o["b"][0,:]
    # Both windows end at zero. delta f = -delta B0/den - f delta A/den.
    f=-B0/den;k=db0.shape[1];g=np.full(len(t),.33)
    denA=window["implicit_denominator"]
    simple=abs(denA)>=1e-11 and abs(window["scalar_consistency"])<=2e-7
    dF=-db0/den[:,None];zero=np.zeros((len(t),k))
    fixed=segment(o,g,0*g,zero,zero,chi[:,None,None]*dF[None],
              cp[:,None,None]*dF[None],dr0,db0,n,it)
    kinetic=(cp+2*o["eta"]*chi)[:,None]
    forcing=np.trapz(kinetic*fixed["eta"],t,axis=0)
    # Outside the simple-root chart take a frozen-A trial and retain its full
    # scalar consistency derivative. Subsequent evaluations re-solve both roots.
    dq=forcing/denA if simple else np.zeros_like(forcing)
    dF-=f[:,None]*dq[None,:]/den[:,None]
    ret=segment(o,g,0*g,zero,zero,chi[:,None,None]*dF[None],
              cp[:,None,None]*dF[None],dr0,db0,n,it)
    return ret,dict(A=dq,consistency=np.trapz(kinetic*ret["eta"],t,axis=0)-dq,simple=bool(simple))


def packets(s,t,rho,dr,packs,z,D):
    # Exact active-profile derivative with respect to reference rho, including
    # the normalizing argmax on the selected real branch. Packet center
    # choices are discrete active-set parameters and are remeasured after a step.
    h=t[-1]-t[0];u=(t-t[0])/h;v=2*np.pi*u
    g=.33+.085*np.sin(v)**3
    gp=.255*(2*np.pi/h)*np.sin(v)**2*np.cos(v)
    gpp=.255*(2*np.pi/h)**2*(2*np.sin(v)*np.cos(v)**2-np.sin(v)**3)
    c=np.cos(g);cp=-np.sin(g)*gp;cpp=-np.cos(g)*gp**2-np.sin(g)*gpp
    kernel=rho**2*c*c-rho*cp;kgrad=2*rho*c*c-cp
    kp=2*rho**2*c*cp-rho*cpp;kgp=4*rho*c*cp-cpp
    dv=np.zeros((len(t),s.N,D.shape[1]));dp=0*dv
    for j,(n,f,ft,ang,fee,mid) in enumerate(packs):
        J,Jp,Jpp=cm.bump(t,t[0]+mid*h,.115*h)
        active=J>0;den=np.where(active,kernel-n*n,1.)
        ff=np.where(active,Jp/den,0.);ffp=np.where(active,Jpp/den-Jp*kp/den**2,0.)
        dff=np.where(active,-Jp*kgrad/den**2,0.)
        dffp=np.where(active,-Jpp*kgrad/den**2-Jp*kgp/den**2+2*Jp*kp*kgrad/den**3,0.)
        idx=np.argmax(abs(ff));scale=max(abs(ff[idx]),1e-12);ds=np.sign(ff[idx])*dff[idx]
        derivative=(dff-ff/scale*ds)/scale;derivative_p=(dffp-ffp/scale*ds)/scale
        dv[:,n-1,:]=f[:,None]*D[-4+j]+z[-4+j]*derivative[:,None]*dr
        dp[:,n-1,:]=ft[:,None]*D[-4+j]+z[-4+j]*derivative_p[:,None]*dr
    return g,gp,dv,dp


def apply(s,z,goal,o,D):
    seg=o["segments"];n=s.n;it=s.iterations;nd=D.shape[1];t=s.t;b=base.nword(s.sp)
    g,gp,V,Vp,_=s.data(z,goal)
    # V and Vt are affine in words. Unit differences here are algebraic exact
    # directional evaluation of that affine map, with zero target angle.
    vl=[];vpl=[]
    for d in D.T:
        _,_,v,vp,_=s.data(d,0.);vl.append(v);vpl.append(vp)
    dv=np.stack(vl,axis=2);dp=np.stack(vpl,axis=2)
    q=s.rs@z[b:-5];qt=s.rst@z[b:-5];h=np.tanh(q);dq=s.rs@D[b:-5];dqt=s.rst@D[b:-5]
    dg=.33*(1-h*h)[:,None]*dq
    dgp=.33*(1-h*h)[:,None]*(dqt-2*(h*qt)[:,None]*dq)
    dr=np.zeros(nd);db=np.zeros((s.N,nd))
    first=segment(seg[0],g,gp,dg,dgp,dv,dp,dr,db,n,it);parts=[first];As=[]
    def addwin(k,j):
        prev=parts[-1]
        q,A=window(seg[k],o["facts"]["consistency"][j],prev["rho"][-1],prev["b"][-1],n,it)
        parts.append(q);As.append(A)
    addwin(1,0)
    prev=parts[-1];dr=prev["rho"][-1];db=prev["b"][-1]
    g,gp,dv,dp=packets(s,seg[2]["t"],seg[1]["rho"][-1],dr,o["pulses"],z,D)
    zero=np.zeros((len(g),nd))
    parts.append(segment(seg[2],g,gp,zero,zero,dv,dp,dr,db,n,it))
    addwin(3,1)
    tt=seg[4]["t"];h=tt[-1]-tt[0];rg,rp,_=cm.ramp((tt-tt[0])/h)
    zero=np.zeros((len(tt),nd));empty=np.zeros((len(tt),s.N,nd));prev=parts[-1]
    parts.append(segment(seg[4],.33*(1-rg),-.33*rp/h,zero,zero,empty,empty,
                 prev["rho"][-1],prev["b"][-1],n,it))
    out={key:np.concatenate([p[key] if k==0 else p[key][1:] for k,p in enumerate(parts)],axis=0)
         for key in parts[0]}
    out["x"]=cm.cum(out["eta"],o["t"]);out["As"]=As;return out
