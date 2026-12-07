"""Enclose an isometrically bent flat material disk using the existing donor world balls."""
from pathlib import Path
import importlib.util
import json
import math
import sys
import numpy as np
from flint import arb, ctx
ctx.prec=144
source=Path(__file__).with_name("r940_bound_every_large_positive_exit_disk_pair_using_its_actual_tangent_or_boundary_tangent.py")
spec=importlib.util.spec_from_file_location("world",source)
world=importlib.util.module_from_spec(spec)
spec.loader.exec_module(world)
S=1_000_000
R=375000
B=240000
C=np.array([0,1800000,-200000],dtype=np.int64)

def angle(y):
    if y<=120000:return arb(0)
    if y<=170000:
        t=arb(y-120000)/50000
        return -(t**3-t**4/2)/10
    return -arb(1)/20-2*arb(y-170000)/S

def profiles():
    # Certified positive-y quadrature, monotonically decreasing angle on each step.
    step=25
    y,z=arb(0),arb(0)
    records={}
    for t in range(0,B+1,step):
        a=angle(t)
        if t%2500==0:records[t]=(y,z,a)
        if t<B:
            b=angle(t+step)
            y+=a.cos().union(b.cos())*step/S
            z+=a.sin().union(b.sin())*step/S
    return records

def nearest(v):
    q=round(float(v.mid())*S)
    e=math.ceil(float(abs(v-arb(q)/S).upper())*S)+2
    if not abs(v-arb(q)/S)<arb(e)/S:raise ArithmeticError("Arb integer enclosure")
    return q,e

def certify(inp):
    a,_,_=world.recover(inp,32800,25300)
    x,n=a[:,:3],a[:,3:6]
    er={}
    pts={}
    for i in [-1,0,1]:
        pts[i]=x-world.rounded_div(i*R*n,S)-C
        er[i]=a[:,12]+world.ceildiv(abs(i)*R*a[:,13],S)+2
    tabs=profiles()
    mins={str((i,j)):S*10 for i in [-1,0,1] for j in [-1,0,1] if not(i==j and i)}
    diameter=0
    support=10*S
    for lo in range(-B,B,5000):
        mid=lo+2500
        y,z,psi=tabs[abs(mid)]
        if mid<0:y,psi=-y,-psi
        maxx=math.isqrt(B*B-min(abs(lo),abs(lo+5000))**2)+1
        scores=np.zeros(len(x),dtype=np.int64)
        for j in [-1,0,1]:
            yy,ey=nearest(y-arb(j*R)/S*psi.sin())
            zz,ez=nearest(z+arb(j*R)/S*psi.cos())
            # Arc-length at fixed x expands by at most (1+2r), even when the
            # midpoint x is outside its own disk slice: the full graph exists.
            ecap=ey+ez+2500+abs(j)*1875+2
            for i in [-1,0,1]:
                v=pts[i]
                d=np.stack((np.maximum(0,abs(v[:,0])-maxx),v[:,1]-yy,v[:,2]-zz),axis=-1)
                lower=world.euclidean_upper(d)-3-er[i]-ecap
                if i and j:scores=np.maximum(scores,lower)
                if not(i==j and i):
                    key=str((i,j))
                    mins[key]=min(mins[key],int(np.min(lower))-R*(abs(i)+abs(j)))
                if i==j==-1:
                    d[:,0]=abs(v[:,0])+maxx
                    diameter=max(diameter,int(np.max(world.euclidean_upper(d)+er[i]))+ecap+2*R)
        support=min(support,int(np.min(scores))-4*R)
    ans=dict(microunits_per_length=S,opposed_and_bare_lower=mins,inward_cross_diameter_upper=diameter,
             two_initial_tangent_support_lower=support,donor_inward_diameter_upper=3523778,
             cap_inward_diameter_upper=2*B+4*R)
    if min(mins.values())<=0 or mins['(0, 0)']<=2*R or support<=0 or diameter>=3750000:
        print("CANDIDATE_INCOMPLETE",ans,flush=True)
    return ans

def actual(out):
    from scipy.integrate import quad
    u=2*np.pi*np.arange(512)/512
    rho=np.linspace(0,B/S,65)[:,None]
    fields=[]
    for phase in np.linspace(0,np.pi/4,9):
        th=u+phase
        X=rho*np.cos(th);Y=rho*np.sin(th)
        def av(y):
            p=abs(y)
            t=np.clip((p-.12)/.05,0.,1.)
            return -np.sign(y)*(.1*(t**3-.5*t**4)+2*np.maximum(0.,p-.17))
        def integrate_profile(p,count):
            nodes,weights=np.polynomial.legendre.leggauss(count)
            yy,zz=np.minimum(p,.12),np.zeros_like(p)
            for lower,upper in [(.12,.17),(.17,B/S)]:
                width=np.clip(p-lower,0.,upper-lower)
                pp=lower+width[...,None]*(nodes+1)/2
                alpha=av(pp)
                yy=yy+width*(np.cos(alpha)@weights)/2
                zz=zz+width*(np.sin(alpha)@weights)/2
            return yy,zz
        yy,zz=integrate_profile(abs(Y),24)
        y2,z2=integrate_profile(abs(Y),12)
        if max(np.max(abs(yy-y2)),np.max(abs(zz-z2)))>1e-12:
            raise ArithmeticError("unresolved receiving-curve quadrature")
        yy=yy*np.sign(Y)
        ps=av(Y);t=np.clip((abs(Y)-.12)/.05,0.,1.);k=-2*t**2*(3-2*t)
        T=np.stack((np.zeros_like(Y),np.cos(ps),np.sin(ps)),axis=-1)
        N=np.stack((np.zeros_like(Y),-np.sin(ps),np.cos(ps)),axis=-1)
        ex=np.array([1.,0.,0.]);ct=np.cos(th)[None,:,None];st=np.sin(th)[None,:,None]
        rr=rho[...,None];kk=k[...,None]
        f=np.stack((X,yy,zz),axis=-1)
        d=-ct*ex-st*T;du=rr*(-st*ex+ct*T)
        d2=kk*st**2*N;d1u=st*ex-ct*T-rr*kk*st*ct*N
        du2=rr*d+rr**2*kk*ct**2*N
        rot=np.array([[math.cos(phase),math.sin(phase),0],[-math.sin(phase),math.cos(phase),0],[0,0,1]])
        jet=np.stack((f,d,du,d2,d1u,du2),axis=-2)@rot.T
        jet[:,:,0]+=C/S
        fields.append((jet,N@rot.T))
    js=np.stack([q[0] for q in fields]);ns=np.stack([q[1] for q in fields])
    gss=np.sum(js[:,:,:,1]**2,axis=-1)
    gsu=np.sum(js[:,:,:,1]*js[:,:,:,2],axis=-1)
    guu=np.sum(js[:,:,:,2]**2,axis=-1)
    residue=float(max(np.max(abs(gss-1)),np.max(abs(gsu)),np.max(abs(guu-rho**2))))
    np.savez_compressed(out/"actual-nine-phases-bent-flat-receiver.npz",u=u,rho=rho[:,0],phase=np.linspace(0,np.pi/4,9),six=js,outward=ns)
    return dict(shape=list(js.shape),maximum_physical_Gram_error=residue)

if __name__=="__main__":
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True,parents=True)
    result=certify(sys.argv[1]) if sys.argv[3]=="certify" else actual(dest)
    (dest/(sys.argv[3]+"-curved-receiver.json")).write_text(json.dumps(result,indent=2)+"\n")
    print("CURVED_RECEIVER",sys.argv[3],json.dumps(result),flush=True)
