"""Classify every native material pair by actual oriented center separation or an intrinsic short route."""
import hashlib
import io
import json
import math
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
ctx.prec=144
S=100000
Ri=93000
Ro=99800
r=82000
B=arb(100010042)/10**8
pi_up=arb(22)/7

def upper(v):
    i=math.ceil(float(v.upper())*S)+1
    if not arb(i)/S>v:raise ArithmeticError("rounding up")
    return i
def cdiv(a,b):return (a+b-1)//b
def root_up(v):
    z=np.sqrt(v.astype(float)).astype(np.int64)+1
    if np.any(z*z<v):raise ArithmeticError("integer square root")
    return z
def material_routes(bank):
    X=bank["X"];e=bank["eX_N"][:,:,0]
    # Compare true successive radial geodesic arcs with their chord and the proved curvature bound.
    lengths=[]
    for i in range(256):
        d=X[i+1,0]-X[i,0]
        chord=arb(sum(int(a)**2 for a in d)).sqrt()/10**8+arb(int(e[i,0]+e[i+1,0]))/10**8
        lengths.append(min(cdiv(4*S,256),upper(2/B*(B*chord/2).asin())))
    cum=np.r_[0,np.cumsum(lengths,dtype=np.int64)]
    # Valid diagonal routes interpolate true radial arclength s and angle linearly.
    nr,nu=65,256;pts=np.arange(nr*nu).reshape(nr,nu)
    aa=[];bb=[];cc=[]
    for dl in (0,1,2,4,8,16,32):
        for du in (0,1,2,3,4,6,8,12,16,24,32,48,64):
            if not dl and not du:continue
            lr=np.arange(nr-dl);L=cum[4*(lr+dl)]-cum[4*lr]
            P=(lr+dl)*4
            angular=cdiv(P*du*44*S,64*7*256)
            v=root_up(L*L+angular*angular)
            for sg in ((1,-1) if dl and du else (1,)):
                a=pts[:nr-dl].ravel();b=np.roll(pts[dl:],-sg*du,axis=1).ravel()
                aa.append(a);bb.append(b);cc.append(np.repeat(v,nu))
    a=np.concatenate(aa);b=np.concatenate(bb);cost=np.concatenate(cc)
    g=coo_matrix((cost,(a,b)),shape=(nr*nu,nr*nu)).tocsr()
    dist=dijkstra(g,directed=False,indices=np.arange(nr)*nu)
    if not np.isfinite(dist).all() or not np.all(dist==np.round(dist)):raise ArithmeticError("integer graph distances")
    return np.asarray(dist,dtype=np.int64).reshape(nr,nr,nu)
def arrays(bank,dr,du,boundary=False):
    X,N,dd=bank["X"],bank["N"],bank["cell_derivative_upper"]
    rr=np.array([256]) if boundary else np.arange(0,256,dr)
    aa=np.arange(0,1024,du);l,u=np.meshgrid(rr,aa,indexing="ij");l=l.ravel();u=u.ravel()
    r1=l if boundary else l+dr
    lr=np.stack([l,l,r1,r1],axis=1);uu=np.stack([u,(u+du)%1024,u,(u+du)%1024],axis=1)
    data={}
    for k in (-1,0,1):
        sk={-1:-Ri,0:0,1:Ro}[k]
        v=(100000*X[lr,uu]+sk*N[lr,uu]+50000000)//100000000
        data[k]=v
    pad=[]
    for a in rr:
        j=max(0,min(255,int(a)))
        d=dd[j:j+1] if boundary else dd[j:j+dr]
        p=0 if boundary else dr
        dpp=arb(int(d[:,2].max()))/10**8;duu=arb(int(d[:,3].max()))/10**8
        ev=(arb(4*p)/256)**2*dpp/8+(arb(44*du)/(7*1024))**2*duu/8
        pad.append(upper(ev*max(Ri,Ro)/88000+arb(26)/10**6)+2)
    vr=np.repeat(pad,len(aa)).astype(np.int64)
    lc=np.clip((l+r1+4)//8,0,64);uc=((2*u+du+4)//8)%256
    da=np.maximum(np.abs(l-4*lc),np.abs(r1-4*lc))
    um=(2*u+du)//2
    dc=np.abs((um-4*uc+512)%1024-512)+cdiv(du,2)
    reach=cdiv(4*da*S,256)+cdiv(r1*4*dc*44*S,256*7*1024)
    return dict(data=data,pad=vr,lc=lc,uc=uc,reach=reach,u=u,nr=len(rr),nu=len(aa),dr=dr,du=du)
def separated(q0,q1,err,goal):
    # Proposal direction is arbitrary. All support inequalities below use the resulting integers.
    diff=q1.sum(axis=1)-q0.sum(axis=1);v=np.linalg.norm(diff,axis=1)
    axes=np.rint(100000*diff/np.maximum(v[:,None],1)).astype(np.int64)
    normhi=root_up(np.sum(axes*axes,axis=1))
    qb=np.min(np.einsum("nik,nk->ni",q1,axes),axis=1)
    qa=np.max(np.einsum("nik,nk->ni",q0,axes),axis=1)
    return qb-qa>(goal+err)*normhi
def subids(idx,src,dst,boundary):
    sr=src["dr"]//dst["dr"] if not boundary else 1;su=src["du"]//dst["du"]
    k,u=np.divmod(idx,src["nu"])
    return np.stack([(k*sr+i)*dst["nu"]+su*u+j for i in range(sr) for j in range(su)],axis=1)
def check(bank,routes,boundary,out):
    if boundary:levels=[(1,k) for k in (64,32,16,8,4,2,1)]
    else:levels=[(16,64),(8,32),(4,16),(2,8),(1,4),(1,2),(1,1)]
    # Rigorous separate short-rim bound; kappa_g <= sqrt(B^2+P^-2) since Z'=-2PK.
    ri,ro=arb(Ri)/S,arb(Ro)/S
    br=arb(int(bank["cell_derivative_upper"][-1,4]))/10**8
    kg=(B*B+arb(1)/16).sqrt();bc=(br*br+kg*kg).sqrt()
    nd=2*arb(2).sqrt()*br/4+kg*br+br*br
    lim=1
    for i in range(1,201):
        ell=arb(i)/100;v=bc*ell/2
        if not (v<arb.pi()/2 and (v.sin()/v)**2-ri*ro*br**2-abs(ro-ri)*br-(ro+ri)*(bc*br+nd)*ell/6>0):break
        lim=i
    previous=None;pending=None;rows=[]
    for d,(dr,du) in enumerate(levels):
        cur=arrays(bank,dr,du,boundary);nn=len(cur["pad"])
        if previous is None:
            pairs=np.stack(np.meshgrid(np.arange(nn),np.arange(nn),indexing="ij"),axis=-1).reshape(-1,2)
            pairs=np.column_stack([pairs,np.full(len(pairs),1)])
        else:
            a=subids(pending[:,0],previous,cur,boundary);b=subids(pending[:,1],previous,cur,boundary)
            pairs=np.column_stack([np.broadcast_to(a[:,:,None],(len(a),a.shape[1],b.shape[1])).ravel(),
                                   np.broadcast_to(b[:,None,:],(len(b),a.shape[1],b.shape[1])).ravel(),
                                   np.repeat(pending[:,2],a.shape[1]*b.shape[1])])
        pending=[];count=[0]*5
        for block in np.array_split(pairs,1+len(pairs)//9000):
            i,j,m=block.T
            if not len(i):continue
            er=cur["pad"][i]+cur["pad"][j];left=m.copy()
            if boundary:
                gapu=np.abs((cur["u"][i]-cur["u"][j]+512)%1024-512)+du
                close=4*gapu*44*100<lim*7*1024
                left[close]=0;count[0]+=int(close.sum())
            else:
                length=routes[cur["lc"][i],cur["lc"][j],(cur["uc"][j]-cur["uc"][i])%256]+cur["reach"][i]+cur["reach"][j]
                close=(m&1!=0)&(length<156000)
                left[close]&=~1;count[0]+=int(close.sum())
                # 3.14159 is a rational lower bound on pi.
                cheap=(m&2!=0)&(length*100000<314159*r)
                left[cheap]&=~2;count[2]+=int(cheap.sum())
            sel=np.where(left&1)[0]
            if len(sel):
                test=separated(cur["data"][-1][i[sel]],cur["data"][1][j[sel]],er[sel],Ri+Ro)
                left[sel[test]]&=~1;count[1]+=int(test.sum())
            sel=np.where(left&2)[0]
            if len(sel):
                test=separated(cur["data"][0][i[sel]],cur["data"][0][j[sel]],er[sel],2*r)
                left[sel[test]]&=~2;count[3]+=int(test.sum())
            k=np.where(left!=0)[0]
            if len(k):pending.append(np.column_stack([i[k],j[k],left[k]]))
        pending=np.vstack(pending) if pending else np.empty((0,3),dtype=np.int64)
        row=dict(dr=dr,du=du,pairs=len(pairs),counts=count,remaining=len(pending))
        rows.append(row);print("ALL_TRUE_DISK_PAIRS",boundary,row,flush=True)
        previous=cur
        if not len(pending):break
        if len(pending)>300000:break
    if len(pending):np.savez_compressed(out/("pending-rim.npz" if boundary else "pending-full.npz"),pairs=pending,dr=dr,du=du)
    return dict(traces=rows,remaining=len(pending),signed_left=int(np.count_nonzero(pending[:,2]&1)),metric_left=int(np.count_nonzero(pending[:,2]&2)),
                rim_length=str(arb(lim)/100),br=str(br))
def main(c,out):
    tick=time.perf_counter();b=Path("input-native.zip").read_bytes()
    if len(b)!=c["bytes"] or hashlib.sha256(b).hexdigest()!=c["sha256"]:raise ArithmeticError("native bank")
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        name=next(k for k in z.namelist() if k.endswith("directed-native-entire-disk-and-both-normal-centers.npz"))
        with np.load(io.BytesIO(z.read(name))) as dat:bank={k:dat[k] for k in ("X","N","eX_N","cell_derivative_upper")}
    with zipfile.ZipFile("input-costs.zip") as z:
        name=next(k for k in z.namelist() if k.endswith("directed-intrinsic-native-route-costs.npz"))
        with np.load(io.BytesIO(z.read(name))) as dat:costs=dat["costs"]
    if hashlib.sha256(Path("input-costs.zip").read_bytes()).hexdigest()!=c["costs_sha256"]:raise ArithmeticError("cost input")
    global Ri,Ro
    Ri,Ro=c["interior_units"],c["exterior_units"]
    full=check(bank,costs,False,out);rim=check(bank,costs,True,out)
    res=dict(full=full,rim=rim,seconds=time.perf_counter()-tick,
        scope="Unequal true source-ball test with its own rim comparison. Original complete metric condition reused only for the bounded local arclengths.")

    (out/"summary.json").write_text(json.dumps(res,indent=2));print("ALL_NATIVE_DIRECTED_PAIR_END",full["signed_left"],rim["signed_left"],full["metric_left"],res["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
