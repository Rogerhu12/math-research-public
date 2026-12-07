"""Directed hard prices, self-ball first contact, and the entire orbit short-chord gate."""
from pathlib import Path
import importlib.util,json,math,sys
import numpy as np
from flint import arb,ctx
from numba import njit
ctx.prec=128
file="r940_bound_every_large_positive_exit_disk_pair_using_its_actual_tangent_or_boundary_tangent.py"
spec=importlib.util.spec_from_file_location("common_world_prices",Path(__file__).with_name(file))
k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
k.R=375000;k.Pterminal=2050000
norm2=k.d2
S=k.S;R=k.R;Pterminal=k.Pterminal
def prices(a,nrad,raw):
    x,n=a[:,:3],a[:,3:6];ex,en=a[:,12],a[:,13]
    c0=np.array([0,1800000,-200000],np.int64);ez=np.array([0,0,1],np.int64)
    hsphere=np.array([0,0,-200000],np.int64)
    d=x-c0
    # The actual outward direction at the donor is minus the stored normal.
    vals={};fx=np.zeros(len(a),dtype=np.int64)
    for i in (-1,0,1):
        X=d-k.rounded_div(i*R*n,S);E=ex+abs(i)*k.ceildiv(R*en,S)+2
        rh=k.euclidean_upper(X[:,:2]);lo=np.maximum(0,rh-3)
        assert np.all(lo**2<=k.sqnorm(X[:,:2]))
        for j in (-1,0,1):
            if i and j:
                zz=X-j*R*ez
                fx=np.maximum(fx,np.maximum(0,k.euclidean_upper(zz)-3-E))
            if i==j and i:continue
            dz=X[:,2]-j*R
            dist=k.euclidean_upper(np.stack((np.maximum(0,lo-120000),dz),axis=-1))-3
            vals[str((i,j))]=int(np.min(dist-E)-R*(abs(i)+abs(j)))
        if i==-1:
            dc=int(np.max(k.euclidean_upper(np.stack((rh+120000,X[:,2]+R),axis=-1))+E))+2*R
    # A small exact search over vertical ball centers is a full enclosure for the inward donor centers.
    ins=x+k.rounded_div(R*n,S)
    err=ex+k.ceildiv(R*en,S)+2
    selfD=min(int(2*np.max(k.euclidean_upper(ins-np.array([0,0,h]))+err)+2*R) for h in range(-400000,400001,20000))
    ids=(np.arange(8)*128)*nrad+nrad-1
    pts=a[ids,:3];ref=8*pts-pts.sum(axis=0);other=np.roll(ref,-1,axis=0)
    cov=ref.T@other
    if max(abs(int(v)) for v in np.r_[cov[:2,2],cov[2,:2]])!=0:raise ArithmeticError("D2 angular symmetry")
    det=int(cov[0,0])*int(cov[1,1])-int(cov[1,0])*int(cov[0,1])
    nuc=(arb(sum(int(x)**2 for x in cov[:2,:2].flat)+2*abs(det))).sqrt()+abs(int(cov[2,2]))
    rawms=(arb(sum(int(x)**2 for x in ref.flat)+sum(int(x)**2 for x in other.flat))-2*nuc)/(512*S*S)
    errm=arb(int(raw[:,-1,10].max()))/100000000+arb(3)/S
    rms=k.mathfloor(rawms.sqrt()-2*errm)
    ct_min=int(np.min(fx))-120000-4*R
    res=dict(inward_self_D=selfD/S,inward_cross_D=dc/S,seven_cross_gaps={x:y/S for x,y in vals.items()},
             worst_both_tangent_support_margin=ct_min/S,rim_eight_mark_RMS=rms)
    if min(vals.values())<=0 or vals['(0, 0)']<2*R or ct_min<=0 or max(dc,selfD)>=3750000 or rms<=1.125:
        raise ArithmeticError(res)
    return res

def coordinates(a,base):
    v=np.load(next(Path(base).rglob("directed-radial-cells.npz")))['V_J_A_K']
    sc=10**10
    vl=np.floor(v[:,0]*sc).astype(np.int64)-1;vh=np.ceil(v[:,1]*sc).astype(np.int64)+1
    assert np.all(vl/sc<=v[:,0]) and np.all(vh/sc>=v[:,1])
    vl=np.r_[np.full(16,9990000000,np.int64),vl];vh=np.r_[np.full(16,10000100000,np.int64),vh]
    lower=np.r_[0,np.cumsum(vl)];upper=np.r_[0,np.cumsum(vh)]
    n=(a[:,16]*16000+S//2)//S
    # Integral sum V_i/16000. The two outward endpoint errors carry each full Voronoi cell.
    dl=(lower[n]*1)//(16000*(sc//S))-k.ceildiv(1001*a[:,17],1000)-2
    du=k.ceildiv(upper[n],16000*(sc//S))+k.ceildiv(1001*a[:,17],1000)+2
    return np.maximum(dl,0),du

@njit
def paths(src,dl,du,st,ids,ang,nrad):
    cnt=np.zeros(4,np.int64);bad=np.zeros((48,2),np.int64);nb=0
    threshold=1178095
    # threshold < pi * 375000; all speeds in P coordinates <=1.001.
    for i in range(257*nrad):
        stack=np.empty(96,np.int64);stack[0]=0;sp=1
        rx=src[i,12]+750000
        while sp:
            sp-=1;q=stack[sp];node=st[q];d2=0
            for jj in range(3):
                t=max(0,node[jj]-src[i,jj],src[i,jj]-node[jj+3]);d2+=t*t
            if d2>rx*rx:cnt[0]+=1;continue
            if node[6]:
                stack[sp]=node[7];stack[sp+1]=node[8];sp+=2;continue
            for jj in range(node[7],node[8]):
                j=ids[jj]
                if norm2(src[i,:3]-src[j,:3])>(rx+src[j,12])**2:cnt[0]+=1;continue
                if du[i]+du[j]<threshold:cnt[1]+=1;continue
                nphi=abs(src[i,18]-src[j,18]);nphi=min(nphi,1024-nphi)
                p=src[i,16]+src[i,17]+1;q1=src[j,16]+src[j,17]+1
                ds=max(du[i]-dl[j],du[j]-dl[i])
                arc=(min(p,q1)*44*(nphi+1))//(7*1024)+2
                if ds+arc<threshold:cnt[1]+=1;continue
                dp=abs(src[i,16]-src[j,16])+src[i,17]+src[j,17]+2
                u=(p*ang[nphi]+S-1)//S;v=(q1*ang[nphi]+S-1)//S
                if dp*dp+4*u*v<(threshold*1000//1001)**2:cnt[2]+=1;continue
                if nb<48:bad[nb,0]=i;bad[nb,1]=j
                nb+=1;cnt[3]+=1
    return cnt,bad[:min(nb,48)]
def main(inp,out,mode,sector="0",parts="1"):
    sector,parts=int(sector),int(parts)
    if not 0<=sector<parts:raise ValueError("angular sector")
    i0,i1=257*sector//parts,257*(sector+1)//parts
    p=Path(out);p.mkdir(exist_ok=True,parents=True)
    a,nrad,raw=k.recover(inp,32800,25300)
    if np.max(np.abs(a[:,:12]))>=5000000:raise ArithmeticError("integer dot envelope")
    if mode=="hard":report=prices(a,nrad,raw)
    elif mode in ["position","opposite"]:
        tag=int(mode=="opposite")
        x,n=a[:,:3],a[:,3:6]
        src=x+k.rounded_div(tag*R*n,S);tar=x-k.rounded_div(tag*R*n,S)
        er=a[:,12]+k.ceildiv(tag*R*a[:,13],S)+2
        tr,idx=k.tree(tar,er);v,bad=k.query(a,src,tar,er,tr,idx,tag,nrad,i0,i1)
        report=dict(first_angle=i0,exclusive_last_angle=i1,counts=v.tolist(),open_examples=[(a[i,16:].tolist(),a[j,16:].tolist()) for i,j in bad])
    else:
        dl,du=coordinates(a,inp)
        sin_upper=[]
        for n in range(513):
            v=arb(1) if n>=511 else (arb(n+1)*arb.pi()/1024).sin()
            q=math.ceil(float(v.upper())*S)+2
            if not arb(q)/S>v:raise ArithmeticError("angular ceiling")
            sin_upper.append(q)
        tr,idx=k.tree(a[:,:3],a[:,12])
        v,bad=paths(a,dl,du,tr,idx,np.array(sin_upper,np.int64),nrad)
        report=dict(counts=v.tolist(),open_examples=[(a[i,16:].tolist(),a[j,16:].tolist()) for i,j in bad])
    (p/(mode+"-directed-world.json")).write_text(json.dumps(report,indent=2)+"\n")
    print("DIRECTED_WORLD_RESULT",mode,json.dumps(report)[:3000],flush=True)
if __name__=="__main__":main(*sys.argv[1:])
