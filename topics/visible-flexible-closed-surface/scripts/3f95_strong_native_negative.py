"""Native-level continuation of R327 through a fixed long negative-curvature warp.

The initial Darboux frame is the actual end of that same native quartic flow.
Only the previous and current physical quintic jets are kept in memory.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from scipy.integrate import quad
ROOT=Path(__file__).resolve().parent
def load(name):
    p=ROOT/(name+".py");sp=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def fourier(data):return np.fft.rfft(data,axis=1,norm="forward")
def run(o):
    native=load("3f95_short_collar");mat=load("2ecf-r262-material-curvature-k617-cut")
    st=load("3f95_strong_streamed_inlet");geom=mat.NormalCurve();base=native.prev
    path=ROOT/"3f95_short_collar.py";original=path.read_text()
    if original.count("coefficients.append(cs)")!=1:raise ValueError("Unexpected R334 recorder")
    s=original.replace("coefficients.append(cs)","if j==nr:coefficients.append(cs)")
    s=s.replace("return mesh, np.array(coefficients)","return state, coefficients[-1]")
    ns=dict(__name__="native_frame",__file__=str(path));exec(compile(s,str(path),"exec"),ns)
    n=o.angles
    if n%24:raise ValueError("Use the registered quartic discretization")
    y,c0=ns["reconstructed_flow"](geom,n,n//24,8)
    u=2*np.pi*np.arange(n)/n;P,T,acc,_=base.own_central(geom,u)
    test=(np.arange(o.test_angles)+.371)*2*np.pi/o.test_angles;Ptest,Ttest,_,_=base.own_central(geom,test)
    k=np.arange(n//2+1);der=(1j*k*(k<=n//3))[:,None]
    wave=np.where((k==0)|(k==k[-1]),1.,2.)[:,None]*np.exp(1j*k[:,None]*test);wave=wave.T
    const=.617;scale=o.decay;d0=120*.16**2;p0=40*.16**3;f0=1+10*.16**4
    def metric(x):
        a=o.second;ex=np.exp(-x/scale);f=f0+p0*x+.5*a*x*x+(d0-a)*scale*(x-scale*(1-ex))
        p=p0+a*x+(d0-a)*scale*(1-ex);dd=a+(d0-a)*ex
        return f,p/f,dd/f
    def rhs(x,y):
        f,a,mu=metric(x);b,q=y[:,:2].T
        bu,qu=np.fft.irfft(np.fft.rfft(y[:,:2],axis=0)*der,n=n,axis=0).T
        ell=(b*b-mu*q*q)/q;m=b/q
        er,eu,N=[y[:,h:h+3] for h in (5,8,11)]
        return np.column_stack(((b*bu-mu*q*qu)/f-a*b*(1+b*b-mu*q*q),(b*qu-q*bu)/f+a*q*(1-b*b+mu*q*q),
               er,ell[:,None]*N,m[:,None]*N,-ell[:,None]*er-m[:,None]*eu))
    def jets(x,y):
        f,a,mu=metric(x);b,q=y[:,:2].T;er,eu,N=[y[:,h:h+3] for h in (5,8,11)]
        ell=(b*b-mu*q*q)/q;m=b/q
        sc=fourier(np.stack((-f*f*a*er+(f*f/q)[:,None]*N-acc, f*a*eu+(f*m)[:,None]*N,ell[:,None]*N)))
        sc[0,1:]/=-k[1:,None]**2;sc[1,1:]/=1j*k[1:,None]
        sc[0,0]=np.mean(y[:,2:5]-P,axis=0)-np.array([0,0,base.C+base.L+x])
        sc[1,0]=er.mean(axis=0)-np.array([0,0,1]);sc[:2,0,:2]=0.
        return sc
    def hashtrace(cs):return hashlib.sha256(np.ascontiguousarray(cs).view(np.uint8)).hexdigest()
    inlet=jets(0.,y);difference=float(abs(inlet-c0).max())
    reference=None
    if n==6144:
        rp=load("3f95_strong_replay_raised");_,_,ends=st.physical_ports(rp,o.collar,o.port,1.55)
        reference=dict(registered=hashtrace(ends.core.spectrum[-1]),native=hashtrace(c0),different=bool(np.any(c0!=ends.core.spectrum[-1])))
        if reference["different"]:raise ValueError("Native end disagrees with the actual 6144 collar")
    radius=1.23*o.end;mesh=np.linspace(0,radius,o.spans+1);h=radius/(o.spans*o.substeps)
    prev=None;zones={};stats=[];peak=0.;where=None;maximumCurvature=0.;minimumSupport=np.inf;maximumNorm=0.;maximumMixed=0.
    for j,x in enumerate(mesh):
        c=jets(x,y) if j else c0
        f,a,mu=metric(x);b,q=y[:,:2].T
        ell=(b*b-mu*q*q)/q;normal=1/q
        principal=float((abs(ell+normal)/2+np.hypot((ell-normal)/2,b/q)).max())
        actual=np.fft.irfft(c[0],n=n,axis=0,norm="forward")+P;actual[:,2]+=base.C+base.L+x
        support=float((-(actual*y[:,11:14]).sum(axis=1)).min())
        size=float(np.linalg.norm(actual,axis=1).max());mixed=float(np.hypot(2.197+np.linalg.norm(actual[:,:2],axis=1),actual[:,2]+.233).max())
        minimumSupport=min(minimumSupport,support);maximumNorm=max(maximumNorm,size);maximumMixed=max(maximumMixed,mixed);maximumCurvature=max(maximumCurvature,principal)
        if j%max(o.spans//16,1)==0 or j==o.spans:stats.append(dict(x=x,principal=principal,support=support,norm=size,mixed=mixed,minQ=float(q.min())))
        if j:
            dx=x-mesh[j-1];w=base.polynomials(np.array([.413]),0)[0].reshape(2,3)*dx**np.arange(3)
            dw=base.polynomials(np.array([.413]),1)[0].reshape(2,3)*dx**(np.arange(3)-1)
            radial=np.einsum("ij,ijkc->kc",dw,np.stack((prev,c)));pos=np.einsum("ij,ijkc->kc",w,np.stack((prev,c)))
            V=(wave@radial).real;V[:,2]+=1.;U=Ttest+(wave@(pos*(1j*k[:,None]))).real
            xx=mesh[j-1]+.413*dx;f0s,_,_=metric(xx)
            e=(V*V).sum(axis=1)-1;g=(U*U).sum(axis=1)/f0s**2-1;s=(V*U).sum(axis=1)/f0s
            er=abs(e+g)/2+np.hypot((e-g)/2,s);ix=int(er.argmax())
            if er[ix]>peak:peak=float(er[ix]);where=[xx,float(test[ix])]
            label=str(int(10*xx/radius));zones[label]=max(zones.get(label,0.),float(er[ix]))
        if j==o.spans:break
        prev=c
        for ix in range(o.substeps):
            z=(j*o.substeps+ix)*h
            k1=rhs(z,y);k2=rhs(z+h/2,y+h*k1/2);k3=rhs(z+h/2,y+h*k2/2);k4=rhs(z+h,y+h*k3)
            y+=h*(k1+2*k2+2*k3+k4)/6
            if not np.isfinite(y).all() or y[:,1].min()<=.02:raise ArithmeticError("Native positive branch failed at "+str(z))
    if o.end_state:
        with o.end_state.open("xb") as fp:np.savez_compressed(fp,mesh=mesh[-2:],deltaSpectrum=np.stack((prev,c)),end=np.array(radius),
            nativeAngular=n,entrySHA=st.digest(Path(__file__)),sourceSHA=st.digest(path))
    raw=quad(lambda x:np.sqrt(120*x*x/(1+10*x**4))/np.sqrt(const**2-(40*x**3)**2),0,.16,epsabs=1e-11)[0]
    def density(x):
        f,a,mu=metric(x);return np.sqrt(mu)/np.sqrt(const**2-(a*f)**2)
    return dict(design="new fixed negative warp",angles=n,spans=o.spans,substeps=o.substeps,endNormal=o.end,
        length=radius,warp=[o.second,o.decay],initialPrimitiveRoundoff=difference,initialNativeSHA=hashtrace(c0),registered6144=reference,
        endStateSHA=st.digest(o.end_state) if o.end_state else None,sourceSHA=st.digest(Path(__file__)),zones=zones,peak=peak,at=where,
        sampledMaximumPrincipal=maximumCurvature,sampledMinimumSupport=minimumSupport,sampledNorm=maximumNorm,sampledMixed=maximumMixed,
        characteristicDistance=raw+quad(density,0,radius,epsabs=1e-11)[0],stats=stats)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","out"):p.add_argument(n,type=Path)
    p.add_argument("--angles",type=int,default=768);p.add_argument("--spans",type=int,default=96);p.add_argument("--substeps",type=int,default=10)
    p.add_argument("--end",type=float,default=.32);p.add_argument("--test-angles",type=int,default=389);p.add_argument("--end-state",type=Path)
    p.add_argument("--second",type=float,default=.6);p.add_argument("--decay",type=float,default=.015)
    o=p.parse_args();r=run(o)
    with o.out.open("x") as fp:json.dump(r,fp,indent=2);fp.write("\n")
    print(json.dumps({k:r[k] for k in ("angles","peak","at","sampledMaximumPrincipal","sampledMinimumSupport","sampledNorm","characteristicDistance","registered6144")}))
