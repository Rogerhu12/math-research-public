"""New C2 directional Taylor prices for the two true acoustic feet.

Uses only the saved R592 complete positive envelopes and the saved R602 exact
C2 frame jet envelopes. No scalar producer, Ritz solve, or flow observer is
replayed. The metric is fixed here; moving-root metric terms remain separate.
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball

def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def unique(root,name):
    z=list(root.rglob(name));assert len(z)==1,(name,len(z));return z[0]
def plus_radius(b):
    return np.broadcast_to(b.r,np.shape(b.c))
def outer(a,b):
    return Ball(a.c[:,None],plus_radius(a)[:,None])*Ball(b.c[None,:],plus_radius(b)[None,:])
def symouter(a,b):
    z=outer(a,b)
    return (z+Ball(z.c.T,plus_radius(z).T))/2
def lower(x):
    return (x.c-x.r)*(1-1e-12)-1e-180
def exp_small(x):
    assert float(x.mag())<.01
    term=Ball(1.);value=term
    for k in range(1,14):term=term*x/k;value=value+term
    rem=term*x/14/(1-x/15)
    return value+Ball(0.,float(rem.mag()))
def arraymax(xs):
    return np.max(xs,axis=0)*(1+1e-12)+1e-170

def run(root,out):
    names=["nodes.npy","material-jets.npy","physical-jets.npy",
           "tube-0.03.npy","variation-0.03.npy","metric.json"]
    files={n:unique(root,n) for n in names}
    expected={"nodes.npy":"83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff",
       "material-jets.npy":"c7d5f920634b960a87a1b493d43cfcdc14973b96177b978c08b33ab911365504",
       "physical-jets.npy":"bfd4068c40958c25c1d3eba0616b439986f3530ac3223078bcdad21913dfc2b0"}
    hashes={n:digest(p) for n,p in files.items()}
    for n,sha in expected.items():assert hashes[n]==sha,n
    nodes=np.load(files["nodes.npy"])
    jets=np.load(files["material-jets.npy"],mmap_mode="r")
    physical=np.load(files["physical-jets.npy"],mmap_mode="r")
    tube=np.load(files["tube-0.03.npy"]);var=np.load(files["variation-0.03.npy"])
    rows=json.loads(files["metric.json"].read_text())
    assert nodes.shape==(4120,) and jets.shape==(4119,3,2,6,8)
    assert physical.shape==(4119,3,2,8,8)
    assert tube.shape==(2952,7) and var.shape==(2952,13) and len(rows)==2952
    assert np.min(tube[:,5])>.457019264 and np.min(tube[:,6])>.647640182
    assert np.max(tube[:,4])<5.224934
    strong=Ball(arraymax(np.max(physical[:,0,0],axis=1)))
    e=Ball(1)/1000
    # Real R596 negative-band first gradients fit these already proved bounds.
    pw=Ball(1514)/1000;aw=Ball(515)/1000;umax=Ball(1002)/1000
    # |Delta W|/W <= .01 follows from the eight-jet .001 tube.
    assert float(((2+2*(pw+aw)+2*e)*e/Ball(.647640182)).mag())<.01
    mu=Ball(1)/100;root=(1-mu).sqrt()
    expH=exp_small(Ball(6102)/1000000)
    ky=Ball(float(np.max(var[:,7])))*expH
    kp=3*(Ball(1042496)/1000000)*(Ball(1138)/1000)*expH/Ball(.739814705)
    ly=Ball(np.zeros(8));lp=Ball(np.zeros(8))
    qy=Ball(np.zeros((8,8)));qp=Ball(np.zeros((8,8)))
    yboundary=np.zeros(8);pboundary=np.zeros(8)
    minry=1.;minrp=1.;total=Ball(0.);coverage=[]
    for i,row in enumerate(rows):
        l,r=float(row["l"]),float(row["r"])
        # Pad only the new-frame readout, retaining the original proved body
        # envelope and time weight. This contains the common-anchor root motion.
        inds=np.flatnonzero((nodes[:-1]<=r+1e-10)&(nodes[1:]>=l-1e-10))
        assert len(inds)>0 and l>=nodes[0] and r<=nodes[-1]
        f=Ball(arraymax(jets[inds,0,0]))
        h,p,a,_,pa,aa=[f.at(k) for k in range(6)]
        dt=Ball(tube[i,0])*(1+1e-11)+1e-180
        total=total+dt
        w=Ball(row["w"][0])*(1-Ball(1)/1000000000)
        # The same R592 closed physical box, already enlarged for R596.
        cm=Ball(tube[i,5]);wf=Ball(tube[i,6]);qi=Ball(tube[i,4])
        iq=Ball(var[i,7]);z=Ball(var[i,11])
        c=Ball(var[i,10])+z*iq
        bz,bp,ba=[Ball(var[i,k]) for k in (2,3,4)]
        ti=qi*expH;ni=ti/Ball(.739814705)
        ry=(min(.0029,float(lower(Ball(.02999)/(Ball(2.356)*ti)))))*.999999
        rp=min(ry,float(lower(Ball(.00401975)/(Ball(1.138)*ni)))*.999999)
        assert ry>0 and rp>0
        minry=min(minry,ry);minrp=min(minrp,rp)
        vy=ky/(w*wf.sqrt());vp=kp/(w*wf.sqrt())
        dvy=3*vy/Ball(ry);dvp=3*vp/Ball(rp)
        gy=qi*ky;gp=qi*kp
        # Linear envelope T dominates |W_h-|grad h|^2| in the fixed tube.
        tw=2*h+(2*pw+e)*p/w+(2*aw+e)*a/w
        dm=(pa+umax*a)/(w*w);dc=(aa+umax*p)/(w*w)
        velocity=(dm/cm+c*dc/cm+z*iq*tw/(wf*(1+root)))/(1-e/cm)
        # R_t/C for t=sqrt(-K W), including W_hh=-2|grad h|^2.
        rt=z*iq*((outer(p,p)+outer(a,a))/(2*w*w*wf)
                  +outer(tw,tw)/(8*wf*wf*root*root*root))
        qy=qy+dt*(gy*rt+symouter(velocity,dvy*a+umax*vy*p))
        qp=qp+dt*(gp*rt+symouter(velocity,dvp*a+umax*vp*p))
        lin=bz*h+bp*p+ba*a
        ly=ly+dt*ky*lin
        lp=lp+dt*kp*(3*lin/Ball(rp)+bz*a+bp*pa+ba*aa)
        yboundary=np.maximum(yboundary,(2*vy*a).mag())
        pboundary=np.maximum(pboundary,(2*(dvp*a+vp*aa)).mag())
        coverage.append([l,r,int(inds[0]),int(inds[-1])+1])
    ly=ly+Ball(yboundary*(1+1e-12)+1e-170)
    lp=lp+Ball(pboundary*(1+1e-12)+1e-170)
    # With sum J_i |a_i|<=e, a'Q_y a <= e sum_j a_j max_i Q_ij/J_i.
    rowprice=qy/Ball(strong.c[:,None],plus_radius(strong)[:,None])
    qlinear=Ball(arraymax(rowprice.mag()))
    displacement=ly+e*qlinear
    remainder=qp+symouter(lp,displacement)
    pi=Ball.endpoints(3.141592653589793,3.141592653589794)
    mean=remainder/pi
    result=dict(session="Astra-exact-e68bc6c3-20261206",
       scope="fixed R596 metric; two true characteristic conjugacy equations; exact R602 C2 scalar span",
       inputs=dict(sha256=hashes,R592run=47949691154,R592artifact=16116823595,
                   R602run=47994443470,R602artifact=16137798203),
       consumerSha256=digest(Path(__file__)),
       hypothesis="sum_i J_i |a_i| <= 0.001, h=sum_i a_i qtilde_i",
       frameOrder=list(range(8)),strongJ=strong.mag().tolist(),
       completePhysicalTime=total.hull(),commonXstripLower=[minry,minrp],
       physicalFootDisplacementLinear=displacement.mag().tolist(),
       fixedNorthCoordinateFootRemainderQuadratic=remainder.mag().tolist(),
       signedMeanCyclesRemainderQuadratic=mean.mag().tolist(),
       conjugacyCrossTerm="Each foot adds 3 ||delta H_N'(X)||_infinity times displacement dot |a|; south conjugacy is affine.",
       sourceConventions="X=3 theta, H_N lift period 2pi; per-foot radians, signed difference mean divided by 2pi",
       exclusions=["metric variation and moving roots remain separate",
                   "no rotation-number smoothness on an open ball",
                   "no claim of a full inverse or nonlinear zero"])
    out.mkdir(parents=True,exist_ok=True)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    (out/"coverage.json").write_text(json.dumps(coverage)+"\n")
    print("R603_C2_TRUE_FEET",json.dumps(result),flush=True)

if __name__=="__main__":run(Path(sys.argv[1]),Path(sys.argv[2]))
