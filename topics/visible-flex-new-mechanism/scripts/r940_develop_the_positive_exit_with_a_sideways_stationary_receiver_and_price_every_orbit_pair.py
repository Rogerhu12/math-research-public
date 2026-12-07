"""Full orbit chord, self-ball, double tangent and eccentric-pole prices on one new disk."""
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist

def module(name):
    p=Path(__file__).with_name(name+".py")
    s=importlib.util.spec_from_file_location(name,p)
    v=importlib.util.module_from_spec(s);s.loader.exec_module(v);return v

base=module("r940_build_the_large_positive_exit_polar_disk_and_bound_its_radial_field")
pose=module("r940_transport_the_large_mixed_type_disk_into_directed_world_coordinate_balls")
pars=tuple((.2,.17,2.05))
profile=dict(C=".20",d=".17",end=[205,100],B="2.53",K=".070",k=".027")
r=.375;a=.12
c=np.array([0.,1.8,-.2]);ez=np.array([0.,0.,1.])

def pair_geometry(z,N):
    # True outward normal is -N on the donor and +ez on the receiver.
    Y=z-c
    def radial_dist(z):
        h=np.linalg.norm(z[:,:2],axis=1)
        return np.hypot(np.maximum(0,h-a),z[:,2])
    gaps={}
    furthest=np.zeros(len(Y))
    # At any receiver point X2, all tangents are admitted. A single support can pay both turns.
    for i,j in [(0,0),(-1,0),(1,0),(0,-1),(0,1),(1,-1),(-1,1)]:
        v=Y-i*r*N-j*r*ez
        gaps[str((i,j))]=float(np.min(radial_dist(v))-r*(abs(i)+abs(j)))
    for i in (-1,1):
        for j in (-1,1):
            furthest=np.maximum(furthest,np.linalg.norm(Y+i*r*N+j*r*ez,axis=1))
    W=Y+r*N+r*ez
    crossD=np.max(np.hypot(np.linalg.norm(W[:,:2],axis=1)+a,W[:,2]))+2*r
    return gaps,float(np.min(furthest)-a-4*r),float(crossD)

def orbit(a):
    X=a["six"][::4,::4,0]
    P=a["P"][::4];s=a["s"][::4]
    nr,n=X.shape[:2]
    I=np.arange(n);worst=-1.e9;report=None;worstfar=-1.e9;far_w=None
    close_with_long_path=0;count=0
    for i in range(nr):
        for j in range(i,nr):
            delta=np.arange(n//2+1 if i==j else n)
            if i==j:delta=delta[1:]
            D=np.linalg.norm(X[i][None]-X[j][(delta[:,None]+I)%n],axis=-1)
            lo=D.min(axis=1);hi=D.max(axis=1)
            gap=2*r*np.sin(np.minimum(np.pi/2,hi/(2*r)))-lo
            k=int(np.argmax(gap))
            if gap[k]>worst:worst=float(gap[k]);report=[i,j,int(delta[k]),float(lo[k]),float(hi[k])]
            wide=hi>=np.pi*r
            if np.any(wide):
                g=np.where(wide,gap,-np.inf);q=int(np.argmax(g))
                if g[q]>worstfar:worstfar=float(g[q]);far_w=[i,j,int(delta[q]),float(lo[q]),float(hi[q])]
            ang=np.minimum(delta,n-delta)*2*np.pi/n
            path=np.minimum.reduce([np.full(len(delta),s[i]+s[j]),abs(s[i]-s[j])+P[i]*ang,
                                    1.001*np.sqrt((P[i]-P[j])**2+4*P[i]*P[j]*np.sin(ang/2)**2)])
            close_with_long_path+=int(np.count_nonzero((lo<2*r)&(path>=np.pi*r)))
            count+=len(delta)
    return dict(radial_layers=nr,azimuths=n,classes=count,worst=worst,witness=report,
                wide_worst=worstfar,wide_pair=far_w,close_with_long_path=close_with_long_path)

def actual(out):
    low=base.transport(128,70,65,pars)
    raw=base.transport(512,120,129,pars)
    u=raw["u"];x=raw["six"][:,:,0];N=raw["normal"];rim=x[-1];xx=x.reshape(-1,3);nn=N.reshape(-1,3)
    err=float(np.max(np.abs(raw["six"][::2,::4]-low["six"])))
    v=rim-rim.mean(0);t=np.roll(v,-len(v)//8,axis=0)
    nuclear=np.linalg.svd(v.T@t/len(v),compute_uv=False).sum()
    rms=float(np.sqrt(np.sum(v*v+t*t)/len(v)-2*nuclear))
    eig=np.linalg.eigvalsh(raw["shape"])
    use=(x[::4,::4]+r*N[::4,::4]).reshape(-1,3)
    diam=max(np.max(cdist(use[q:q+200],use)) for q in range(0,len(use),200))+2*r
    gaps,anyt,crosser=pair_geometry(xx,nn)
    rep=orbit(raw)
    if err>1e-8 or min(gaps.values())<=0 or anyt<=0 or max(diam,crosser)>=3.75 or rms<=1.125 or rep["worst"]>2e-9 or rep["wide_worst"]>=0:raise ArithmeticError((err,gaps,anyt,diam,crosser,rms,rep))
    np.savez_compressed(out/"actual-positive-side-receiver-disk.npz",**raw,donor_outward_sign=-1,
                        receiver_center=c,receiver_outward=ez,receiver_radius=a,normal_radius=r)
    np.savez_compressed(out/"actual-positive-side-receiver-rim.npz",s=raw["s"][-1],P=raw["P"][-1],Ps=raw["Ps"][-1],
                        u=u,six=raw["six"][-1],normal=N[-1],outward=-N[-1],shape=raw["shape"][-1])
    rec=dict(s=float(raw["s"][-1]),Pprime=float(raw["Ps"][-1]),K=float(raw["K"][-1]),
             shape_min=float(eig.min()),shape_max=float(eig.max()),comparison=err,material_rms=rms,
             finite_inside_self_D=float(diam),finite_inside_cross_D=crosser,
             finite_orbit=rep,receiver_gaps=gaps,all_tangents_support_margin=anyt)
    (out/"actual-side-prices.json").write_text(json.dumps(rec,indent=2)+"\n")
    print("NEW_SIDE_DONOR",json.dumps(rec),flush=True)

if __name__=="__main__":
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    if sys.argv[1]=="radial":base.validated(out,profile)
    elif sys.argv[1]=="actual":actual(out)
    elif sys.argv[1]=="world":pose.main(sys.argv[3],out,int(sys.argv[4]),"0.2",32800)
    else:raise ValueError(sys.argv[1])
