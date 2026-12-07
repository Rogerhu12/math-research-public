"""Price the actual nonradial shoulder and its exactly registered ruled field; no new donor solve."""
import json
import math
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import resample
from scipy.spatial import cKDTree, ConvexHull
from scipy.spatial.distance import cdist

r=.375
center=np.array([0.,1.8,-.2])
radii=np.r_[0.,.002,.005,.01,.02,.03,.04,.05,.065,.08,.10,.12,.15,.18,.22,.26,.30,.35,.40,.5,.6,.75]
def curve(a,der=0):
    n=8192
    values=resample(a,n,axis=0)
    knots=np.linspace(0,2*np.pi,n+1)
    obj=CubicSpline(knots,np.concatenate([values,values[:1]]),axis=0,bc_type="periodic")
    return lambda x:obj(x%(2*np.pi),der)

def spatial_envelope(pts):
    v=pts[ConvexHull(pts).vertices]
    diam=0.;labels=None
    for j in range(0,len(v),128):
        d=cdist(v[j:j+128],v)
        if d.max()>diam:
            l=np.unravel_index(d.argmax(),d.shape)
            diam=float(d[l]);labels=[v[j+l[0]].tolist(),v[l[1]].tolist()]
    return diam+2*r,labels

def build_tree(X,N):
    return {i:cKDTree(X+i*r*N,compact_nodes=True) for i in (-1,0,1)}

def signed(X,N,trees):
    results={};worst={}
    for i,j in [(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]:
        d,ids=trees[j].query(X+i*r*N,workers=2)
        idx=int(d.argmin())
        key=str((i,j));results[key]=float(d[idx]-r*(abs(i)+abs(j)))
        worst[key]=[idx,int(ids[idx])]
    return results,worst

def develop(inp,donor,cap,j,delta,out):
    f=np.load(inp/f"real-nonradial-and-ruled-phase-{j}.npz")
    phase=float(f['phase']);root=f['six'][-1]
    P=float(np.mean(np.linalg.norm(root[:,2],axis=-1)))
    T=root[:,1];E=root[:,2]/P;N=-f['outward'][-1]
    p=float(np.mean(np.sum(root[:,4]*E,axis=-1)))
    k0=f['shape_nmk'][-1,:,2];m=f['shape_nmk'][-1,:,1]
    beta=m/k0
    # Spectral interpolation is evaluated on a fine periodic grid; cubic roundoff
    # on the 8192 auxiliary nodes is checked against the true unit-frame norm.
    evaluate=curve(np.concatenate((root[:,0],T,E,N,k0[:,None],beta[:,None]),axis=-1))
    bval=curve(beta);bder=curve(beta,1);r0=P/p
    u=2*np.pi*np.arange(512)/512
    ca=np.cos(phase);sa=np.sin(phase);rot=np.array([[ca,sa,0],[-sa,ca,0],[0,0,1.]])
    dx=((donor['six'][:,:,0]-center)@rot.T+center).reshape(-1,3)
    dn=(-donor['normal']@rot.T).reshape(-1,3)
    lowerx=cap['six'][j,:,:,0].reshape(-1,3);lowern=cap['outward'][j].reshape(-1,3)
    hardtrees=build_tree(dx,dn);capstrees=build_tree(lowerx,lowern)
    baseX=f['six'][:,:,0].reshape(-1,3);baseN=f['outward'].reshape(-1,3)
    trans={label:signed(baseX,baseN,tree)[0] for label,tree in (("donor",hardtrees),("receiver",capstrees),("transition",build_tree(baseX,baseN)))}
    fields=[];outs=[];reports=[];allX=[baseX];allN=[baseN]
    for x in radii:
        left=u-math.pi/(2*p);right=u+math.pi/(2*p)
        def foot(w):
            b=bval(w)
            l=(2*r0*x+x*x)/(r0+np.sqrt(r0*r0+(1+b*b)*(2*r0*x+x*x)))
            return l,b
        for _ in range(47):
            w=(left+right)/2;l,b=foot(w)
            hi=w-np.arctan(l*b/(r0+l))/p>u
            right=np.where(hi,w,right);left=np.where(hi,left,w)
        w=(left+right)/2;l,b=foot(w)
        val=evaluate(w)
        X,T,E,N=np.split(val[:,:12],4,axis=1)
        kval=val[:,12]
        A=p*(1+b*b)-bder(w);cc=np.cos(p*(u-w));ss=np.sin(p*(u-w))
        tt=cc[:,None]*T+ss[:,None]*E;ee=-ss[:,None]*T+cc[:,None]*E
        X=X+l[:,None]*(T-b[:,None]*E);pp=P+p*x
        h=P*kval/(P+l*A);a=b*cc+ss;e=cc-b*ss
        q=h*a*a;v=h*a*e;k=h*e*e
        six=np.stack((X,tt,pp*ee,q[:,None]*N,p*ee+pp*v[:,None]*N,
                      -pp*p*tt+pp**2*k[:,None]*N),axis=1)
        fields.append(six);outs.append(-N)
        allX.append(X);allN.append(-N)
        old,w1=signed(X,-N,hardtrees)
        low,w2=signed(X,-N,capstrees)
        # The body includes the complete previously traversed part of the annulus.
        activeX=np.concatenate(allX);activeN=np.concatenate(allN)
        strip,w3=signed(X,-N,build_tree(activeX,activeN))
        dia=None;wit=None
        if j==0:
            hd=np.concatenate([dx-r*dn,lowerx-r*lowern])
            hull=hd[ConvexHull(hd).vertices]
            dia,wit=spatial_envelope(np.concatenate([hull,activeX-r*activeN]))
        gram=max(np.max(abs(np.sum(tt*tt,axis=-1)-1)),np.max(abs(np.sum(tt*ee,axis=-1))),
                 np.max(abs(np.sum(ee*ee,axis=-1)-1)))
        reports.append(dict(radial=float(x),initial_inside_diameter=dia,diameter_witness=wit,
                    max_principal=float(np.max(abs(q+k))),orthonormal_Gram=float(gram),
                    donor=old,receiver=low,ruled_self=strip,donor_witness=w1,receiver_witness=w2,
                    self_witness=w3,full_transition_signed=trans,min_determinant=float(np.min(P+l*A))))
    np.savez_compressed(out/f"full-registered-side-physical-{j}.npz",phase=phase,delta=delta,u=u,
                        flat_arclength=radii,six=np.stack(fields),outward=np.stack(outs),
                        transition_six=f['six'],transition_normal_out=f['outward'])
    return reports

def main(inp,out,index):
    dest=Path(out);dest.mkdir(exist_ok=True,parents=True);p=Path(inp)
    donor=np.load(next(p.rglob("actual-positive-side-receiver-disk.npz")))
    cap=np.load(next(p.rglob("actual-nine-phases-bent-flat-receiver.npz")))
    src=next(p.rglob("real-nonradial-and-ruled-phase-0.npz")).parent
    j=int(index);delta=float(np.load(src/"real-nonradial-and-ruled-phase-0.npz")['delta'])
    report=develop(src,donor,cap,j,delta,dest)
    (dest/"physical-all-pieces.json").write_text(json.dumps(report,indent=2)+"\n")
    compact=[]
    for s in report:
        worst=lambda z:min(t for k,t in z.items() if k!='(0, 0)')
        compact.append([s["radial"],s["initial_inside_diameter"],worst(s["donor"]),worst(s["receiver"]),worst(s["ruled_self"]),s["orthonormal_Gram"]])
    print("PHYSICAL_EXTENSION",j,delta,json.dumps(compact),flush=True)
if __name__=="__main__":
    for j in range(3*int(sys.argv[3]),3*int(sys.argv[3])+3):
        main(sys.argv[1],str(Path(sys.argv[2])/str(j)),j)
