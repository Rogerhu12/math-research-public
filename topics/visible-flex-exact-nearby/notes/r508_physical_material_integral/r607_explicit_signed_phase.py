"""Evaluate R607's moving-turn finite parts using its actual piecewise polynomial jets."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from r607_negative_gauss_time import one
from r607_explicit_two_wave_sources import digest, verified

ROOTS = (4.671418214845624, 6.230920331077978)
ROOT_FEE = (3.0e-13, 1.9e-12)
P46 = np.array([3.672288e-10,1.216776e-8,2.150871e-9,3.833449e-6,9.742321e-7,2.127839e-7])
UP = 1.0000002


def angular_raw(left, right, bubble, width):
    # Rows of actual P6 derivatives up to d_tau^3, columns d_theta^0,1,2.
    n = 3*np.arange(355)
    angles = np.stack([np.ones(355), n, n*n])
    endpoint = np.maximum(abs(left), abs(right))
    k = np.arange(2,7)
    value = endpoint + np.einsum("k,kmb->mb", 2/(2*k-1), abs(bubble))
    result = [np.max(angles@value,axis=1)]
    for order in (1,2,3):
        degree = order-1
        c = np.array([0. if j-1<degree else math.factorial(j-1+degree)/
            (2**degree*math.factorial(degree)*math.factorial(j-1-degree)) for j in k])
        arr=np.einsum("k,kmb->mb", c, abs(bubble))*(2/width)**order
        if order == 1:
            arr+=(abs(right-left)+1e-14*(abs(right)+abs(left)))/width
        result.append(np.max(angles@arr,axis=1))
    return np.asarray(result)*UP+1e-134


def load_field(root):
    gauss=verified(root,"negative-gauss-time-budgets.npz","2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a")
    with np.load(gauss) as f:
        l,r,terms,corner=f["left"],f["right"],f["terms"][0],f["narrow"]
    low=verified(root,"explicit-control-jet-rows.npz","a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd")
    with np.load(low) as f:grid=f["grid"];T=f["upper"][:,0,:,1]
    field=one(root,"short-collars.json");rec=json.loads(field.read_text())
    trace=verified(root,"values.npy",rec["referenceTrace"])
    nodes=np.load(verified(root,"nodes.npy","83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"))
    n=np.searchsorted(nodes,l,"right")-1;j=np.searchsorted(grid,l,"right")-1
    s=np.load(verified(root,"material-jets.npy",rec["files"]["material-jets.npy"]),mmap_mode="r")
    power=np.load(verified(root,"collar-powers.npy",rec["files"]["collar-powers.npy"]))
    h=np.diff(nodes)
    # All six old R591 normalized perturbation caps except Hss are
    # checked directly. Only actual short sleeves may require extra Hss.
    z=T[j][:,[0,1,2,7,4,3]]+s[n,0,0].max(axis=-1)
    iw,u=1.112,1.003
    norm=np.stack([z[:,0],iw*z[:,1],iw*z[:,2],iw**2*(z[:,3]+u*z[:,1]),
                   iw**2*(z[:,4]+u*z[:,2]),iw**2*(z[:,5]+u*z[:,1])],axis=1)*UP+1e-132
    # Earlier Gauss terms are positive. Their factors individually bound
    # the corresponding unsigned covariant Hessian of t-s on regular cells.
    norm[~corner,3]=np.minimum(norm[~corner,3],terms[~corner,0]/7.61*UP)
    norm[:,4]=np.minimum(norm[:,4],terms[:,2]/(2*1.145)*UP)
    norm[:,5]=np.minimum(norm[:,5],terms[:,1]/8.154*UP)
    outer=(r>=ROOTS[0]+.0009-5e-14)&(l<=ROOTS[1]-.0009+5e-14)
    accept=np.max(norm[outer],axis=0);accept[3]=np.max(norm[outer&~corner,3])
    price=np.maximum(norm[:,3]-P46[3],0.)*UP+1e-138
    print("R607_B_EXTERIOR_CONTAINMENT",json.dumps(dict(max=accept.tolist(),
          caps=P46.tolist(),sleeve=np.max(norm[outer&corner,3]),correctable=int(np.sum(outer&corner)))),flush=True)
    if np.any(accept>P46):raise ValueError("exterior six-slot envelope")
    tail=[dict(l=float(max(a,ROOTS[0]+.0009-1e-14)),r=float(min(b,ROOTS[1]-.0009+1e-14)),dH=float(x))
          for a,b,x,keep in zip(l,r,price,outer&corner) if keep]
    rows=[]
    values=np.load(trace,mmap_mode="r");need=set()
    for side,ref in enumerate(ROOTS):
        need.update(np.nonzero((nodes[:-1]<ref+.001)&(nodes[1:]>ref-.001))[0])
    regular={}
    for pth in root.rglob("summary.json"):
        f=pth.with_name("interiors.npy")
        if not f.exists():continue
        cfg=json.loads(pth.read_text());lo,hi=cfg["first"],cfg["end"]
        touched=[i for i in need if lo<=i<hi]
        if not touched:continue
        if cfg["nodalTraceSHA"]!=rec["referenceTrace"] or digest(f)!=cfg["interiorSha256"]:
            raise ValueError("different signed P6 root polynomial")
        b=np.load(f,mmap_mode="r")
        for i in touched:regular[i]=angular_raw(values[i],values[i+1],b[i-lo],h[i])
    if set(regular)!=need:raise ValueError("incomplete root cells")
    for side,ref in enumerate(ROOTS):
        sign=1-2*side
        reach=.00090000002;shift=ROOT_FEE[side]+1e-14
        old=np.unique(np.r_[l,r]); cuts=[0.,reach]
        for b in old[abs(old-ref)<reach+shift]:
            u=(b-ref)*sign
            for c in (u-shift,u+shift):
                if 0<c<reach:cuts.append(c)
        cuts=np.unique(cuts);rs=[]
        for a,b in zip(cuts[:-1],cuts[1:]):
            x,y=sorted((ref+sign*a,ref+sign*b));ix=np.flatnonzero((l<=y+shift+1e-14)&(r>=x-shift-1e-14))
            env=[]
            for kk in ix:
                ii=n[kk];g=j[kk];low=T[g]
                v=np.array([[low[0],low[2],low[3]],[low[1],low[4],low[6]],
                            [low[7],138*low[7],138**2*low[7]],
                            [low[7],138*low[7],138**2*low[7]]])
                v[3]*=18/(grid[g+1]-grid[g])
                if corner[kk]:
                    # Only order 0,1,2 of the scalar enters outside the core.
                    if a<.000020000001:raise ValueError("core intersects a C2 sleeve")
                    raw=s[ii,0,0].max(axis=-1);wide=s[ii,2,0].max(axis=-1)
                    extra=np.array([[raw[0],raw[2],raw[5]],[raw[1],raw[4],min(1062*raw[4],72*wide[4])],
                                    [raw[3],1062*raw[3],1062**2*raw[3]],[0.,0.,0.]])
                else:extra=regular[ii]
                env.append(v+extra)
            if not env:raise ValueError("missing moving root row")
            rs.append(dict(l=float(a),r=float(b),jet=(np.max(env,axis=0)*UP+1e-126).tolist()))
        rows.append(rs)
    out=root/"phase-data";out.mkdir(exist_ok=True)
    (out/"root-jets.json").write_text(json.dumps(rows))
    (out/"excess.json").write_text(json.dumps(tail))
    print("R607_B_ROOT_QUINTIC",json.dumps([np.max([q["jet"] for q in x if q["l"]<.00002],axis=0).tolist() for x in rows]),flush=True)



# The existing Q160 metric oracle is used only on the two root collars and
# on the actual thin sleeves, never to regenerate the old common-panel table.
METRIC_SOURCE = r"""
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const [notes,out]=process.argv.slice(1),read=p=>JSON.parse(fs.readFileSync(p));
const orig=await import(pathToFileURL(notes+'/2026-12-07-e68bc6c3-R549-projected-finite-part.mjs'));
const data=read(notes+'/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const old=read(notes+'/2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
const opt={eta:'8.449e-13',southShift:'3e-13',northShift:'1.9e-12'};
fs.writeFileSync(out+'/aligned-collars.json',JSON.stringify(orig.generateAlignedCaps(data,old,opt)));
const clock=orig.amplitudeCells(data),abs=x=>Math.max(...x.map(Math.abs));
let total=0,minQ=1e4,peak=0,time=0;
function price(l,r,d,depth){
 if(r<=l)return;
 let x;try{x=clock(l,r);}catch(err){if(depth>=24)throw err;const mid=(l+r)/2;price(l,mid,d,depth+1);price(mid,r,d,depth+1);return;}
 const shell=r>6.2157&&l<6.2300,eta=8.449e-13,xi=shell?1.699863e-7:0;
 const q=(-x.k[1]-eta*abs(x.eta[1])-xi)*.99999998-1e-12;
 if(q<=0){if(depth>24)throw Error('curvature split');const m=(l+r)/2;price(l,m,d,depth+1);price(m,r,d,depth+1);return;}
 const kp=(abs(x.kp)+eta*abs(x.eta[2])+xi*2*5.91*2048)*1.00000002+1e-12;
 const n=Math.sqrt(q),w=1.726,W=.628,C=7.61,cm=.385,Q=w*C/Math.sqrt(W),p=1.516*w;
 const qmax=(-x.k[0]+eta*abs(x.eta[1])+xi)*1.00000002+1e-12;
 const umax=abs(x.u)+eta*abs(x.eta[0])+xi/64+1e-12;
 const gamma=umax+2*p*(qmax/.898**2+(.0004+C*1.000001*d)/W)/cm;
 const der=Q*p*(.5*kp/q+gamma)/(2*W*n)+1.5*w**3*C/(n*W**1.5);
 const fee=(r-l)*der*d*1.00001/9.4247779607693+1e-22;
 total+=fee;minQ=Math.min(minQ,q);peak=Math.max(peak,kp);time+=r-l;
}
for(const row of read(out+'/excess.json'))price(row.l,row.r,row.dH,0);
console.log('R607_B_SLEEVE',JSON.stringify({total:total*1.00001,minQ,peak,time:time*1.00001}));
fs.writeFileSync(out+'/sleeve.json',JSON.stringify({price:total*1.00001+1e-19}));
"""


def phase(root,notes):
    import subprocess
    out=root/"phase-data"
    subprocess.run(["node","--input-type=module","-e",METRIC_SOURCE,str(notes),str(out)],check=True)
    import projected_aligned_phase as base
    from r508_material_scalar import AngleField,Scalar
    # The projected-equation third derivative is replaced by derivatives
    # of the actual explicit finite function. Keep all other Pair formulas.
    code=Path(base.__file__).read_text()
    first=code.index("    zv,zp,za,zx,zm,zc=zin")
    last=code.index("    def field",first)
    code=code[:first]+"    z0=zin; q0=[0.]*6\n"+code[last:]
    namespace=dict(vars(base));namespace["__name__"]="actual_R607_root_observer"
    exec(compile(code,str(base.__file__),"exec"),namespace)
    endpoint=namespace["endpoint"];rays=json.loads((out/"aligned-collars.json").read_text())
    zrows=json.loads((out/"root-jets.json").read_text())
    m=verified(root,"meta.json","ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b")
    j=verified(root,"jets.bin","55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5")
    af=AngleField(Scalar(m,j),512,arcs=True);prices=[]
    for side,(geo,states) in enumerate(zip(rays,zrows)):
        L=.0009;eps=.00002;pad=1e-17
        aa,bb=endpoint(af,geo[0],side,np.asarray(states[0]["jet"]),0.,0.,True)
        head=aa[0]*2/(3*L**1.5)+2*(aa[1]+bb[0])/math.sqrt(L)
        core=0.;outer=0.
        for k in range(180):
            a0=k*.000005;b0=(k+1)*.000005
            for e in states:
                l=max(a0,e["l"]);r=min(b0,e["r"])
                if r<=l:continue
                iscore=k<4
                A,B=endpoint(af,geo[k],side,np.asarray(e["jet"]),l,r,iscore)
                if iscore:
                    # Fubini after subtracting A(0), A'(0), B(0); keep
                    # the contribution of core derivatives into the exterior.
                    core+=(8/3*A[2]+4*B[1])*(r-l)/(math.sqrt(r)+math.sqrt(l))
                else:
                    weight=2*(r-l)/(math.sqrt(l*r)*(math.sqrt(r)+math.sqrt(l)))
                    outer+=weight*((2/3)*(A[1]+aa[1])+B[0]+bb[0])
        R=geo[-1];klo=R["kap"][0][0]-max(map(abs,R["deltaKap"][0]))
        q=(L-4.1e-10)*klo;kp=max(map(abs,R["k"][1]))+max(map(abs,R["deltaK"][1]))+1e-12
        Q=1.726*7.61/math.sqrt(.628);Qlo=.997*.385/math.sqrt(7.04)
        qmax=(L+4.1e-10)*(R["kap"][0][1]+max(map(abs,R["deltaKap"][0])))
        D=qmax/.997**2+.002/.628
        g=.41+2*1.516*1.726*D/.385;ell=2*1.726*(1.516*1.17+.516*7.61)/.628
        vh=Q*(kp/(2*q)+g)**2/(8*math.sqrt(q))+1.726**3*(3*D+qmax/.997**2)/(2*math.sqrt(.628*q))+math.sqrt(qmax)*ell**2/(8*Qlo)
        edge=(ROOT_FEE[side]+2e-14)*vh
        val=(head+core+outer+edge)*1.000003/9.4247779607693+1e-10
        prices.append(val)
        print("R607_B_TRUE_COLLAR", side,json.dumps(dict(head=head,core=core,outer=outer,edge=edge,price=val)),flush=True)
    extra=json.loads((out/"sleeve.json").read_text())["price"]
    total=(sum(prices)+extra+.00056112+22365.31914*1.699863e-7)*1.000002+1e-10
    print("R607_TRUE_SIGNED_PHASE",json.dumps(dict(delta=total,lower=.6988785077340-total,
          upper=.7008350776317+total,admitted=total<.006520)),flush=True)


if __name__=="__main__":
    path=Path(sys.argv[1]);load_field(path);phase(path,Path(sys.argv[2]))
