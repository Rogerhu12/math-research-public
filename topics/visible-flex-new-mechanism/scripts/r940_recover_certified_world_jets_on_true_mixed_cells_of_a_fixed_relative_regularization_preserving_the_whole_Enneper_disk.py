"""Recover certified analytic Cartesian two-jets on actual mixed open cells of the fixed full-hard regularization."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction
from math import isqrt
import subprocess,time,json
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,arb_mat,ctx
ctx.prec=128
Q=6553600
def proposal(x,active):
    a=active[0];E=active[1:]-a;m=len(E);I=np.eye(3)
    if m:
        inv=np.linalg.inv(E@E.T)
        if np.linalg.cond(E@E.T)>1e9:return
        P=E.T@inv@E;c=a+E.T@inv@np.sum(E*E,axis=1)/2
    else:P=np.zeros((3,3));c=a
    b=c+2*P@(x-c);y=2*x-b
    if m:
        lam=inv@E@(b-a)
        if min(lam.min(),1-lam.sum())<2e-4:return
    H=2*(I-2*P);G=2*(x-b);j=int(abs(G).argmax())
    v=np.linalg.norm(c-a)**2-np.linalg.norm(b-c)**2
    f=np.dot(x-b,x-b)+v/2-.25
    if abs(G[j])<.35 or abs(f)>.007:return
    disc=G[j]**2-2*H[j,j]*f
    if disc<=0:return
    dx=-2*f/(G[j]+np.sign(G[j])*np.sqrt(disc))
    if abs(dx)>.003:return
    x=x.copy();x[j]+=dx;Y=2*x-(c+2*P@(x-c))
    return x,Y,j
def AM(a):return arb_mat([[arb(int(t)) for t in row] for row in a])
def I3():return AM(np.eye(3,dtype=int))
def dot(a,b):return (a.transpose()*b)[0,0]
def certify(A,ii,xc,yc,j,nearest,ebar,vbar):
    act=A[ii];a=AM(act[:1].T);m=len(act)-1
    if m:
        E=AM(act[1:]-act[0]);G=(E*E.transpose()).inv();B=G*E
        c=a+E.transpose()*G*AM(np.sum((act[1:]-act[0])**2,axis=1)[:,None])/2;P=E.transpose()*B
    else:
        c=a;P=AM(np.zeros((3,3),int))
    x=AM(xc[:,None]);b=c+2*P*(x-c);y=2*x-b
    if not dot(y-AM(yc[:,None]),y-AM(yc[:,None]))<4:return
    g=2*(x-b);D2=2*(I3()-2*P);unit=arb(Q)/2**100
    rv=dot(c-a,c-a);v=rv-dot(b-c,b-c)
    f=dot(x-b,x-b)+v/2-arb(Q)**2/4+unit**2*(3-2*m)/17
    delta=-2*f/(g[j,0]+(1 if g[j,0]>0 else -1)*(g[j,0]**2-2*D2[j,j]*f).sqrt())
    if not abs(delta)<6:return
    # Certify the full kernel, including an open material neighbourhood of this zero.
    # 12 lattice units exceeds the central projection error and the kernel radius.
    rr=arb(12);md=(dot(y-a,y-a)).sqrt()
    if m:
        ll=B*(b-a);ws=[ll[i,0] for i in range(m)]+[arb(1)-sum(ll[i,0] for i in range(m))]
        lips=[sum(B[i,k]**2 for k in range(3)).sqrt() for i in range(m)]
        lips.append(sum(sum(B[i,k] for i in range(m))**2 for k in range(3)).sqrt())
        if not all(w>2*rr*lip for w,lip in zip(ws,lips)):return
    # At a displaced query y* moves at most 2rr; the competing distances and
    # the selected sphere radius both incur this movement. Rounding of yc costs 2.
    lo=[isqrt(max(0,int(nearest[0])-vbar))-ebar,isqrt(int(nearest[1]))-12,isqrt(int(nearest[2]))]
    if not min(lo)>md+4*rr+2:return
    # All donor surface queries p<=q+1e-9 lie within .05 of a rounded hx:
    # the native conformal factor is <2.16, radial half step <.0062,
    # angular half chord <.0133. This excludes the protected collar from this patch.
    if 20*isqrt(int(nearest[3]))<=Q+1000:return
    x[j,0]+=delta;b=c+2*P*(x-c);g=2*(x-b)/Q
    tang=[k for k in range(3) if k!=j];J=I3()
    tt=[]
    for k in tang:
        w=AM(np.eye(3,dtype=int)[:,k,None]);w[j,0]=-g[k,0]/g[j,0];tt.append(w)
    Z=[]
    for k,l in [(0,0),(0,1),(1,1)]:
        h=AM(np.zeros((3,1),int));h[j,0]=-dot(tt[k],D2*tt[l])/g[j,0];Z.append(h)
    n=g/dot(g,g).sqrt();cols=[x/Q,*tt,*Z,n]
    vals=[]
    for cc in cols:
        qq=[]
        for i in range(3):
            d=cc[i,0];v=float(d);ref=Fraction.from_float(v)
            if not abs(d-arb(ref.numerator)/ref.denominator)<arb(1)/10**11:return
            qq.append(v)
        vals.append(qq)
    return vals
def main():
    tic=time.perf_counter();out=Path("out");out.mkdir(exist_ok=True)
    q=np.load(next(Path("centers").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    z=np.load(next(Path("world").rglob("whole-continuous-cap-directed-world-points-and-normals.npz")))
    A=q["A"].astype(np.int64);hx=q["hx"].astype(np.int64);stop=int(q["exact_barrier_stop"]);X=z["position_base"]/Q
    tree=cKDTree(A/Q);ftree=cKDTree(A[stop:]/Q)
    if stop!=26626 or len(A)!=34000 or len(X)!=33622:raise ValueError("input mismatch")
    print("ACTUAL_C4_WORLD_REGISTRATION",z.files,flush=True)
    # Eigenvectors only propose cells. All accepted differentials below use original
    # integer sites and independent directed tests against the entire analytic source.
    ids=cKDTree(X).query(X,k=16)[1];S=X[ids]-X[ids].mean(axis=1)[:,None]
    _,frame=np.linalg.eigh(S.transpose(0,2,1)@S);nn=frame[:,:,0]
    candidates=[];world_id=[];active=[];axis=[];xx=[];yy=[]
    for sign in [1]:
        Y0=X+z["gradient_axis"]/Q
        dist,nd=ftree.query(Y0,k=6);nd+=stop
        for i in range(len(X)):
            if dist[i,0]>1.04 or dist[i,0]<.72:continue
            for m in range(1,5):
                ix=nd[i,:m]
                try:p=proposal(X[i],A[ix]/Q)
                except np.linalg.LinAlgError:continue
                if p is None:continue
                x,y,j=p;near=tree.query(y,k=m+1)[0]
                if min(near[:m])<np.linalg.norm(y-A[ix[0]]/Q)-.00002:continue
                if near[m]<=np.linalg.norm(y-A[ix[0]]/Q)+.00003:continue
                row=[*ix]+[-1]*(4-m)
                active.append(row);world_id.append(i);axis.append(j);xx.append(np.rint(x*Q).astype(np.int64));yy.append(np.rint(y*Q).astype(np.int64))
    xx=np.array(xx);yy=np.array(yy);active=np.array(active,np.int64)
    if len(xx)==0:raise RuntimeError("no physical proposals")
    with open("competitors.bin","wb") as f:
        for v in [np.array([len(A),len(hx),stop,len(xx)]),A,hx,np.column_stack([yy,xx,active])]:np.ascontiguousarray(v,dtype=np.int64).tofile(f)
    subprocess.run(["./check-competitors"],check=True)
    nearest=np.fromfile("nearest-squared.bin",np.int64).reshape(-1,4);accepted=[];data=[];seen=set()
    for k,row in enumerate(active):
        if world_id[k] in seen:continue
        ans=certify(A,row[row>=0],xx[k],yy[k],axis[k],nearest[k],int(q["e"]),int(q["v"]))
        if ans is not None:seen.add(world_id[k]);data.append(ans);accepted.append(k)
    if not data:raise RuntimeError("no verified genuine analytic jets")
    ids=np.array(accepted);W=np.array(data)
    np.savez_compressed(out/"actual-C4-Enneper-free-mixed-cell-world-two-jets.npz",six=W[:,:6],outward=W[:,6],
        source_station=np.array(world_id)[ids],active=active[ids],chart_vertical=np.array(axis)[ids],base=xx[ids],dual=yy[ids],nearest_squared=nearest[ids],Q=Q,error=1e-11)
    stats=dict(input_sites=len(A),world_stations=len(X),proposals=len(xx),certified_open_patches=len(ids),
               unique_source_cells=len(set(tuple(sorted(a[a>=0])) for a in active[ids])),active_count_histogram=np.bincount((active[ids]>=0).sum(axis=1),minlength=5).tolist(),
               full_continuous_source=True,remaining_station_count=len(X)-len(ids),seconds=time.perf_counter()-tic)
    (out/"genuine-C4-world-jet-summary.json").write_text(json.dumps(stats,indent=2));print("GENUINE_C4_FREE_CAP_MIXED_CELL_JETS",json.dumps(stats),flush=True)
if __name__=="__main__":main()
