"""Native hyperbolic propagation on the actual initial interval of the frozen arithmetic R362 target."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np
S=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,S/(name+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def tr(x):
    p=np.zeros_like(x);p[x>=1]=1;d=np.zeros_like(x);dd=np.zeros_like(x);mask=(x>0)&(x<1);u=x[mask]
    a=np.exp(-1/u);b=np.exp(-1/(1-u));h=a/(a+b);j=1/u**2+1/(1-u)**2
    p[mask]=h;d[mask]=h*(1-h)*j;dd[mask]=h*(1-h)*((1-2*h)*j*j-2/u**3+2/(1-u)**3)
    return p,d,dd
def target(oracle,ref,t):
    L=ref[0];out=[]
    def norm(a,b):return np.einsum("tuc,tuc->tu",a,b).mean(axis=1)
    for i in range(0,len(t),8):
        s=t[i:i+8];V,A,U,B,D=oracle.jets(ref,s,[(1,0),(2,0),(0,1),(1,1),(2,1)])
        E=norm(V,V)+2**-60;Es=2*norm(V,A);G=norm(U,U)+2**-60;Gs=2*norm(U,B);Gss=2*(norm(B,B)+norm(U,D))
        x=.16+L*s;f=1+10*x**4;fp=40*x**3;fpp=120*x*x;w=.0001*2/3
        z,zs,zss=tr((s-.0001/3)/w);weight=1-z;ds=-zs/(L*w);dds=-zss/(L*w)**2
        gd=f*f-G;gsd=2*f*fp-Gs;gss=Gss+weight*(2*(fp*fp+f*fpp)-Gss)+2*ds*gsd+dds*gd
        gs=Gs+weight*gsd+ds*gd;es=Es-weight*Es+ds*(1-E);e=E+weight*(1-E);g=G+weight*gd
        curvature=-gss/(2*e*g)+gs*gs/(4*e*g*g)+es*gs/(4*e*e*g)
        out.append(np.column_stack((e,es,g,gs,curvature)))
    return np.concatenate(out)
def cart(z,u):
    c=np.cos(u);s=np.sin(u)
    return np.stack((z[...,0]*c-z[...,1]*s,z[...,0]*s+z[...,1]*c,z[...,2]),axis=-1)
def phases(n,u):
    k=np.arange(n//2+1);w=np.full(len(k),2.);w[[0,-1]]=1.
    return (np.exp(1j*u[:,None]*k)*w)
def solve(o):
    m=module("3f95_strong_material_warp");rp=m.rp;st=module("3f95_strong_streamed_inlet")
    br,_,ends=st.physical_ports(rp,o.collar,o.port,1.55)
    ids=[st.digest(p) for p in (o.collar,o.port,o.frozen)]
    tag=hashlib.sha256(f"{ids[1]}/{float(1.55).hex()}/{st.digest(S/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    ref=rp.read_state(o.frozen,ids[0],tag);L=ref[0];half=np.pi/3
    oracle=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    mesh=np.unique(np.r_[0.,.0001/3,.0001/3+np.linspace(0,2*.0001/3,o.seam_spans+1),np.linspace(0,o.end,o.spans+1)])
    obs=np.array([.211324865405187,.5,.788675134594813])
    nodes=np.unique(np.r_[mesh.ravel(),(mesh[:-1,None]+np.diff(mesh)[:,None]*np.arange(2*o.substeps+1)/(2*o.substeps)).ravel(),
                             (mesh[:-1,None]+np.diff(mesh)[:,None]*obs).ravel()])
    z=target(oracle,ref,nodes);actual=np.concatenate([m.fixed_metric(oracle,ref,nodes[i:i+8]) for i in range(0,len(nodes),8)])
    eq=float(np.max(abs(actual-z[:,[0,2]])))
    if eq>2e-13 or np.max(z[:,4])>=0:raise ValueError(("Not the negative part of the literal arithmetic target",eq,z[:,4].max()))
    def get(t):
        i=np.searchsorted(nodes,t);i=min(i,len(nodes)-1)
        if i and abs(nodes[i-1]-t)<abs(nodes[i]-t):i-=1
        if abs(nodes[i]-t)>4e-16:raise ValueError(("Missing actual RK node",t,nodes[i]))
        return z[i]
    def ingress(u):
        rows=[]
        for i in range(0,len(u),64):rows.append(cart(ends.left(u[i:i+64]),u[i:i+64]))
        return np.concatenate(rows,axis=2)
    n=o.angles;u=2*np.pi*np.arange(n)/n;start=ingress(u)
    T=(np.arange(o.test_angles)+.371)*2*np.pi/o.test_angles;true=ingress(T)
    P0,V0,A0=start[:,0];U0=start[0,1];B0=start[1,1];D0=start[0,2]
    er=V0/np.linalg.norm(V0,axis=1)[:,None];eu=U0-np.sum(U0*er,axis=1)[:,None]*er;eu/=np.linalg.norm(eu,axis=1)[:,None]
    N=np.cross(er,eu);f0=np.sqrt(z[0,2]);q=f0*f0/np.sum(N*D0,axis=1);b=q*np.sum(N*B0,axis=1)/f0
    y=np.column_stack((b,q,np.zeros_like(P0),er,eu,N));k=np.arange(n//2+1);ik=(1j*k*(k<=n//3))[:,None];wave=phases(n,T)
    def rhs(g,y):
        e,es,G,gs,K=g;f=np.sqrt(G);root=np.sqrt(e);a=gs/(2*G*root);mu=-K;b,q=y[:,:2].T
        bu,qu=np.fft.irfft(np.fft.rfft(y[:,:2],axis=0)*ik,n=n,axis=0).T
        er,eu,N=[y[:,j:j+3] for j in (5,8,11)];ell=(b*b-mu*q*q)/q;m=b/q
        return root*np.column_stack(((b*bu-mu*q*qu)/f-a*b*(1+b*b-mu*q*q),(b*qu-q*bu)/f+a*q*(1-b*b+mu*q*q),
                                     er,ell[:,None]*N,m[:,None]*N,-ell[:,None]*er-m[:,None]*eu))
    def jets(t,g,y):
        s=L*t;e,es,G,gs,K=g;root=np.sqrt(e);b,q=y[:,:2].T;er,eu,N=[y[:,j:j+3] for j in (5,8,11)]
        ell=(b*b+K*q*q)/q
        raw=np.stack((y[:,2:5]-s*V0-.5*s*s*A0,root*er-V0-s*A0,e*ell[:,None]*N+es/(2*root)*er-A0))
        return np.fft.rfft(raw,axis=1,norm="forward")
    def baseline(s,i,j):
        if i==0:return true[0,j]+s*true[1,j]+.5*s*s*true[2,j]
        if i==1:return true[1,j]+s*true[2,j]
        return true[2,j]
    current=np.zeros((3,len(k),3),complex);allrows=[current.copy()] if o.full else [];peak=0.;site=None;geom=dict(K=0.,support=10.,area=10.);core=0.;core_at=None;first=None
    for i,(t0,t1) in enumerate(zip(mesh[:-1],mesh[1:])):
        h=L*(t1-t0)/o.substeps
        for j in range(o.substeps):
            t=t0+j*(t1-t0)/o.substeps;dt=(t1-t0)/o.substeps
            g,hg,g2=get(t),get(t+dt/2),get(t+dt)
            k1=rhs(g,y);k2=rhs(hg,y+h*k1/2);k3=rhs(hg,y+h*k2/2);k4=rhs(g2,y+h*k3);y+=h*(k1+2*k2+2*k3+k4)/6
        end=jets(t1,get(t1),y);dh=L*(t1-t0);pair=np.stack((current,end))
        for theta in obs:
            tt=t0+theta*(t1-t0);s=L*tt;E,_,G,_,_=get(tt)
            cs=[np.einsum("ij,ijkc->kc",br.upper.polynomials(np.array([theta]),a)[0].reshape(2,3)*dh**(np.arange(3)-a),pair) for a in (0,1,2)]
            P,V,U,A,B,D=[baseline(s,a,b)+(wave@(cs[a]*(1j*k[:,None])**b)).real for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
            e=np.sum(V*V,axis=1);g=np.sum(U*U,axis=1);f=np.sum(V*U,axis=1);q=e/E-1.;w=g/G-1.
            wall=abs(q+w)/2+np.hypot((q-w)/2,f/np.sqrt(E*G));j=wall.argmax()
            if wall[j]>peak:peak=float(wall[j]);site=[tt,float(T[j])]
            if .00012<tt and wall[j]>core:core=float(wall[j]);core_at=tt
            nn=np.cross(V,U);area=np.linalg.norm(nn,axis=1);nn/=area[:,None];l,m2,n2=[np.sum(nn*x,axis=1) for x in (A,B,D)]
            tr=(g*l-2*f*m2+e*n2)/area**2;pk=abs(tr)/2+np.sqrt(np.maximum(0,tr*tr/4-(l*n2-m2*m2)/area**2))
            geom["K"]=max(geom["K"],float(pk.max()));geom["support"]=min(geom["support"],float(np.min(-np.sum(P*nn,axis=1))));geom["area"]=min(geom["area"],float(np.min(area)))
            if first is None:first=float(wall[j])
        current=end
        if o.full:allrows.append(end.copy())
    if o.full:
        with o.full.open("xb") as fp:np.savez_compressed(fp,mesh=mesh,delta=np.stack(allrows),target=ids[2],inputs=np.array(ids),angles=n,source=st.digest(Path(__file__)))
    if o.out is not None:
        with o.out.open("xb") as f:np.savez_compressed(f,end=t1,delta=pair,mesh=mesh[-2:],target=ids[2],inputs=np.array(ids),angles=n)
    return dict(angles=n,spans=len(mesh)-1,substeps=o.substeps,end=o.end,geometry_samples=geom,peak=peak,at=site,
                interior_peak=core,interior_t=core_at,first_sample=first,frozen_sha=ids[2],K_sampled_range=[float(z[:,4].min()),float(z[:,4].max())],g_equality=eq,
                endpoint_sha=st.digest(o.out) if o.out else None)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("collar","port","frozen"):p.add_argument(key,type=Path)
    p.add_argument("--angles",type=int,default=1536);p.add_argument("--spans",type=int,default=24);p.add_argument("--substeps",type=int,default=3)
    p.add_argument("--seam-spans",type=int,default=16);p.add_argument("--full",type=Path)
    p.add_argument("--test-angles",type=int,default=401);p.add_argument("--end",type=float,default=.0095);p.add_argument("--out",type=Path)
    print(json.dumps(solve(p.parse_args()),allow_nan=False),flush=True)
