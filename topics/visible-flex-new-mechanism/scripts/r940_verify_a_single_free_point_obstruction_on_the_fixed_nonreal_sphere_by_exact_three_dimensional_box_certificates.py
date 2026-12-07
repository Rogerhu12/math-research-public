"""Independent exact binary-box certificates for the whole-space endpoint impossibility."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import io
import json
import math
import sys
import time
import zipfile
import numpy as np
from flint import arb,ctx

Q=6553600
def ceil(a,b):
    return -((-int(a))//int(b))
def load_checked(name,desc,member):
    raw=Path(name+".zip").read_bytes()
    assert [len(raw),hashlib.sha256(raw).hexdigest()]==desc
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=[p for p in z.namelist() if p.split("/")[-1]==member]
        assert len(names)==1
        return np.load(io.BytesIO(z.read(names[0])),allow_pickle=False)
def vec(x):
    return list(map(int,x))
def factored_rim(bank,phase):
    assert int(bank["scale"])==100000000 and int(bank["radial_n"])==257 and int(bank["nu"])==1024
    den=125*10**8
    xp=bank["X"];ex=bank["eX_N"]
    second=int(bank["cell_derivative_upper"][-1,2])
    pts=[];err=[]
    for k in range(1024):
        j=(phase+k)%1024
        pts.append([(Q*(117*int(xp[-1,j,a])+8*int(xp[-2,j,a]))+den//2)//den for a in range(3)])
        err.append(ceil(Q*(117*int(ex[-1,j,0])+8*int(ex[-2,j,0])),den)+ceil(Q*8*117*second,2*125**2*64**2*10**8)+1)
    return pts,err
def sag(l,r):
    if not l:return 0
    # Conservative rational lower majorant of distortion is exactly 1/1.000002 here.
    a=arb(int(l))*arb(1000000)/(1000002*2*r)
    if a>=arb.pi()/2:return 2*r
    assert a<arb.pi()/2
    x=arb(2*r)*a.sin()
    k=max(0,math.floor(float(x.lower()))-1)
    assert arb(k)<=x
    return k
def spheres(bank,points,errors,angles,U,L,r,kind):
    # sign +1 is a necessary upper metric ball and -1 is a necessary open-ball exclusion.
    out=[]
    for i,a in enumerate(angles):
        a=int(a);S=int(U[i]);radius=ceil(1000002*S,1000000)+errors[a]
        out.append((1,*points[a],radius,0,i))
    if kind in (1,3):
        for i,a in enumerate(angles):
            a=int(a);rad=max(0,sag(int(L[i]),r)-errors[a]);out.append((-1,*points[a],rad,1,i))
    if kind in (2,3):
        for s in [*range(0,256,24),248,253,255]:
            for a in range(0,1024,8):
                x=vec(bank["X"][s,a]);n=vec(bank["N"][s,a]);ex,en=vec(bank["eX_N"][s,a])
                radius=max(0,r-ceil(Q*ex+r*en,10**8)-1)
                for sg in (1,-1):
                    c=[(Q*xx+sg*r*nn+50000000)//10**8 for xx,nn in zip(x,n)]
                    out.append((-1,*c,radius,2 if sg==1 else 3,s*1024+a))
    return out
def get_root(rows):
    b=min((r for r in rows if r[0]==1),key=lambda r:r[4])
    return [v-b[4] for v in b[1:4]],[v+b[4] for v in b[1:4]],b
def tree(rows,depth,limit):
    lo,hi,b=get_root(rows);table=np.asarray(rows,np.int64)
    C=table[:,1:4];rr=table[:,4]**2;upper=table[:,0]==1
    # All int64 searches are proposals. Every accepted leaf is replayed in unbounded Python integers.
    assert np.max(abs(C))<100000000 and max(map(abs,lo+hi))<200000000 and max(table[:,4])<100000000
    stack=[(lo,hi,0)];seq=[];minimum=None
    while stack and len(seq)<limit:
        low,high,d=stack.pop()
        near=np.maximum(0,np.maximum(low-C,C-high));far=np.maximum(abs(low-C),abs(high-C))
        near2=np.einsum("ij,ij->i",near,near);far2=np.einsum("ij,ij->i",far,far)
        slack=np.where(upper,near2-rr,rr-far2)
        j=int(slack.argmax())
        if int(slack[j])>0:
            seq.append([-1,j]);continue
        if d>=depth:return None
        axis=max(range(3),key=lambda k:high[k]-low[k]);m=(low[axis]+high[axis])//2
        if m<=low[axis] or m>=high[axis]:return None
        lhs=high.copy();lhs[axis]=m;rhs=low.copy();rhs[axis]=m
        seq.append([axis,int(m)]);stack.extend([(rhs,high,d+1),(low,lhs,d+1)])
    return (lo,hi,b,seq) if not stack else None
def replay(rows,cert):
    low,high,b,seq=cert
    assert b in rows and b[0]==1
    assert low==[v-b[4] for v in b[1:4]] and high==[v+b[4] for v in b[1:4]]
    boxes=[(low,high)];leaves=0;min_slack=None;ids=set()
    for level,value in seq:
        lo,hi=boxes.pop()
        if level==-1:
            row=rows[value];ids.add(value)
            c=row[1:4];r=row[4]
            if row[0]==1:
                diff=[max(0,l-v,v-h) for l,h,v in zip(lo,hi,c)]
                g=sum(v*v for v in diff)-r*r
            else:
                diff=[max(abs(l-v),abs(h-v)) for l,h,v in zip(lo,hi,c)]
                g=r*r-sum(v*v for v in diff)
            assert g>0
            leaves+=1;min_slack=g if min_slack is None else min(min_slack,g)
        else:
            assert 0<=level<3 and lo[level]<value<hi[level]
            left=hi.copy();left[level]=value;right=lo.copy();right[level]=value
            boxes.extend([(right,hi),(lo,left)])
    assert not boxes and len(seq)==2*leaves-1
    return leaves,min_slack,ids
def smaller(rows,cert):
    leaves,slack,ids=replay(rows,cert)
    small=sorted(set([tuple(rows[k]) for k in ids]+[tuple(cert[2])]))
    red=tree(small,31,14000)
    if red is None:return rows,cert
    for i in list(reversed(range(len(small)))):
        if i>=len(small):continue
        test=small[:i]+small[i+1:]
        if not any(r[0]==1 for r in test):continue
        r=tree(test,30,8000)
        if r is not None:small=test;red=r
    return small,red

def main(cfg,out):
    ti=time.perf_counter();ctx.prec=144
    native=load_checked("bank",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    # Materialize only the native arrays needed. Compressed members must be inflated once, outside sphere loops.
    bank={k:native[k] for k in ("X","N","eX_N","scale","cell_derivative_upper","radial_n","nu")}
    g=load_checked("prior",cfg["prior"],"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz")
    d=load_checked("distance",cfg["distance"],"whole-fixed-metric-boundary-distance-brackets.npz")
    f=load_checked("transfer",cfg["transfer"],"true-first-last-material-distance-transfer-and-coupled-placement.npz")
    idx=g["material_index"];A=g["source_angles"];U=d["upper"][idx];L0=d["lower"][idx]
    assert np.array_equal(U,g["hard_upper"]) and np.array_equal(A,d["source_angular_index"])
    p0=d["endpoint"][idx];e=d["query_error"][idx]
    assert np.array_equal(p0,g["initial_coordinate"]) and np.array_equal(e,g["initial_error"])
    v=[int(a)-int(b) for a,b in zip(p0[111],p0[143])]
    diameter=math.isqrt(sum(x*x for x in v))-int(e[111])-int(e[143]);assert diameter>8*Q
    pf=f["free_cap_to_rim_lower"];H=f["whole_hard_to_rim_lower"]
    arc=ceil(3999*355*Q,1000*113*1024)
    L=np.maximum(L0,np.stack([(pf[k,:,None]+H[:,A]).min(axis=0)-2*arc for k in range(len(idx))]))
    assert np.array_equal(L,f["new_material_rim_lower"]) and f["valid_free_point"].all()
    X,E=factored_rim(bank,128)
    assert np.array_equal(np.array(X)[A],g["hard_center"][-1]) and np.array_equal(np.array(E)[A],g["hard_error"][-1])
    reports=[];done=False
    for radius in [4*Q//5,diameter//10]:
        for label in cfg["labels"]:
            for kind in (1,2,3):
                rows=spheres(bank,X,E,A,U[label],L[label],radius,kind)
                cert=tree(rows,29,14000)
                if cert is None:continue
                rows,cert=smaller(rows,cert)
                leaves,slack,ids=replay(rows,cert)
                record=dict(label=label,material_index=int(idx[label]),initial_world=p0[label].tolist(),initial_error=int(e[label]),
                    radius_lattice=radius,kind=kind,rows=len(rows),leaves=leaves,minimum_squared_slack=slack,
                    row_counts=[sum(x[5]==k for x in rows) for k in range(4)])
                payload=dict(Q=Q,initial_diameter_lower_lattice=diameter,diameter_pair=[p0[111].tolist(),p0[143].tolist()],
                    diameter_errors=[int(e[111]),int(e[143])],lo=cert[0],hi=cert[1],root_ball=cert[2],spheres=rows,tree=cert[3],**record)
                name=f"directed-closed-cube-tree-impossible-p4-material-point-{label}.json"
                raw=json.dumps(payload,separators=(",",":")).encode();(out/name).write_bytes(raw)
                record["member"]=name;record["bytes"]=len(raw);record["sha256"]=hashlib.sha256(raw).hexdigest()
                reports.append(record);print("VERIFIED_P4_FREE_POINT",json.dumps(record),flush=True)
                break
            if reports:done=True;break
        if done:break
    ret=dict(Q=Q,diameter_lower_lattice=diameter,reports=reports,seconds=time.perf_counter()-ti)
    (out/"summary.json").write_text(json.dumps(ret,indent=2));print("EXACT_INDEPENDENT_REPLAY",json.dumps(ret),flush=True)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
