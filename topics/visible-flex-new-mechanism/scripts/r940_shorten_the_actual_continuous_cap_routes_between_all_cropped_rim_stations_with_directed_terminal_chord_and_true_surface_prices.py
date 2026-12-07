"""Use all true rim stations, then shorten candidate paths by moving the individual surface vertices."""
import json,math,sys,time,subprocess
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.sparse.csgraph import dijkstra
from scipy.linalg import solve
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,R,read,root,cdiv,prices,graph
def smooth_rim(b):
    den=125*10**8
    w=117*b["X"][-1]+8*b["X"][-2]
    X=(w*Q+den//2)//den
    # Radius fraction 8/125 of the final 1/64 slab. The X_PP bound follows
    # by averaging the positive/negative signed center second derivatives.
    deriv=int(b["cell_derivative_upper"][-1,2])
    interp=Fraction(8*117*deriv,2*125**2*64**2*10**8)
    e=cdiv((117*b["eX_N"][-1,:,0]+8*b["eX_N"][-2,:,0])*Q,den)+math.ceil(interp*Q)+1
    return X,e
class Field:
    def __init__(self,s):
        nat=s["nominal_native"];free=np.rint(s["exact_free"]*Q).astype(np.int64)
        with open("sites.bin","wb") as f:
            np.array([len(nat)+len(free),len(nat),Q,1218,17443805625,159,5931008],np.int64).tofile(f)
            nat.tofile(f);free.tofile(f)
        self.proc=subprocess.Popen(["./continuous-oracle","sites.bin","stdin","stdout"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
        self.queries=0
    def read(self,X):
        x=np.rint(X*Q).astype(np.int64);n=len(x)
        self.proc.stdin.write(np.array([n],np.int64).tobytes()+x.tobytes());self.proc.stdin.flush()
        s=self.proc.stdout.read(n*23*8)
        if len(s)!=n*23*8:raise RuntimeError("oracle stream truncated")
        vals=np.frombuffer(s,dtype=np.float64).reshape(n,23);self.queries+=n
        if not np.isfinite(vals).all():raise ArithmeticError("non-finite oracle")
        return x,vals
    def proj(self,x):
        for j in range(5):
            gx,v=self.read(x);g=v[:,1:4];n2=np.einsum("ij,ij->i",g,g)
            if n2.min()<.15:raise ArithmeticError("lost level neighborhood")
            if abs(v[:,0]).max()<3e-7:break
            x=gx/Q-(v[:,0]/n2)[:,None]*g
        if np.min(v[:,16])<0:raise ArithmeticError("unbracketed continuous levels")
        return gx,v
    def close(self):
        self.proc.stdin.write(np.zeros(1,np.int64).tobytes());self.proc.stdin.close()
        if self.proc.wait()!=0:raise RuntimeError("failed streaming oracle")
def lengths(x,err,table):
    dx=np.diff(x,axis=0);d=root(np.einsum("ij,ij->i",dx,dx),True)+err[1:]+err[:-1]
    T,lut=table
    if np.max(d)>=T-4:raise ArithmeticError("chord exceeds certified short threshold")
    ids,rem=np.divmod(d*(len(lut)-1),T)
    return cdiv(lut[ids]*(T-rem)+lut[ids+1]*rem,T)
def graph_candidates(X,e,rX,re,table):
    G=graph(X,e,table);n=len(rX)
    dv=rX[:,None,:]-rX[None,:,:];world=np.maximum(0,root(np.einsum("ijk,ijk->ij",dv,dv),False)-re[:,None]-re[None,:])
    best=world.copy();tau=np.zeros((n,n),dtype=np.int16)
    for j in range(1,129):
        val=np.roll(world,(-j,-j),axis=(0,1));mask=val>best;best[mask]=val[mask];tau[mask]=j
    rows=[]
    for group in np.array_split(np.arange(n),24):
        dd,pr=dijkstra(G,indices=group,directed=False,return_predecessors=True)
        if not np.isfinite(dd).all() or np.max(dd)>2**45 or not np.all(dd==np.rint(dd)):raise ArithmeticError("route integer")
        lens=dd[:,:n].astype(np.int64);gap=best[group]-lens-cdiv(lens*1000002,10**12)
        for ii,p in enumerate(group):
            for lo,hi in ((math.ceil(2.5*Q),4*Q),(4*Q,5*Q),(5*Q,8*Q)):
                ok=(best[p]>=lo)&(best[p]<hi)&(np.arange(n)>p)
                if not ok.any():continue
                q=int(np.argmax(np.where(ok,gap[ii],-2**55)));orig=[q]
                while orig[-1]!=p:
                    idx=int(pr[ii,orig[-1]])
                    if idx<0 or len(orig)>len(X):raise ArithmeticError("broken route")
                    orig.append(idx)
                path=orig[::-1];routecost=sum(int(G[j,k]) for j,k in zip(path,path[1:]))
                if routecost!=lens[ii,q]:raise ArithmeticError("route price mismatch")
                rows.append(dict(p=int(p),q=q,phase_steps=int(tau[p,q]),threshold=lo,chord=int(best[p,q]),initial=routecost,
                    gap=int(gap[ii,q]),path=xcopy(X,path)))
    selected=[]
    for t in sorted(set(r["threshold"] for r in rows)):
        cand=sorted((r for r in rows if r["threshold"]==t),key=lambda v:-v["gap"])
        seen=[]
        def ds(a,b):return min((a-b)%n,(b-a)%n)
        for r in cand:
            if all(max(ds(r["p"],p),ds(r["q"],q))>=24 for p,q in seen):
                selected.append(r);seen.append((r["p"],r["q"]))
                if len(seen)==6:break
    return selected,dict(vertices=len(X),edges=G.nnz//2,total_source_labels=n,number_sampled_phases=129,
        all_graph_margins={str(t):max(r["gap"] for r in rows if r["threshold"]==t)/Q for t in set(r["threshold"] for r in rows)})
def xcopy(X,ids):return np.asarray(X[ids],dtype=np.int64).tolist()
def uniform(x,n):
    L=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(x,axis=0),axis=1))]
    take=np.r_[True,np.diff(L)>1e-12];z=np.linspace(0,L[-1],n)
    return np.column_stack([np.interp(z,L[take],x[take,i]) for i in range(3)])
def shorten(field,r,rX,re,table,out):
    p,q=r["p"],r["q"];old=np.array(r["path"])/Q;best=r["initial"]
    hist=[];saved=None;start=old
    for spacing in (.27,.17,.105):
        count=max(7,int(np.sum(np.linalg.norm(np.diff(start,axis=0),axis=1))/spacing)+1)
        x=uniform(start,count);x[0]=rX[p]/Q;x[-1]=rX[q]/Q
        m=count-2
        for step in range(30):
            gx,v=field.proj(x[1:-1]);ix=np.vstack([rX[p],gx,rX[q]]);x=ix/Q
            err=np.r_[re[p],v[:,16].astype(np.int64)+2,re[q]]
            cost=int(lengths(ix,err,table).sum())
            if cost<best:
                best=cost;saved=(ix.copy(),err.copy());start=x.copy()
            g=v[:,1:4];n=g/np.linalg.norm(g,axis=1)[:,None];e1=np.cross(n,np.eye(3)[np.argmin(abs(n),axis=1)])
            e1/=np.linalg.norm(e1,axis=1)[:,None];base=np.stack([e1,np.cross(n,e1)],axis=1)
            # Minimize the exact polygonal Dirichlet energy restricted to all tangent planes.
            H=np.eye(2*m)*2.002
            for j in range(m-1):
                off=-(base[j]@base[j+1].T);H[2*j:2*j+2,2*j+2:2*j+4]=off
                H[2*j+2:2*j+4,2*j:2*j+2]=off.T
            load=np.einsum("nij,nj->ni",base,x[:-2]+x[2:]-2*x[1:-1]).ravel()
            d=solve(H,load,assume_a="pos").reshape(m,2);change=np.einsum("nij,ni->nj",base,d)
            s=np.linalg.norm(change,axis=1).max()
            if s<4e-6:break
            x[1:-1]+=min(.78,.055/s)*change
        hist.append([spacing,step,best/Q])
        if r["chord"]>best+cdiv(best*1000002,10**12):break
    name=f"true-rim-shortened-{p}-{q}.npz"
    if saved is not None:np.savez_compressed(out/name,xyz_lattice=saved[0],error_lattice=saved[1],Q=Q,p=p,q=q,phase_steps=r["phase_steps"])
    rec={k:v for k,v in r.items() if k!="path"}
    rec.update(upper_final=best,gap_final=int(r["chord"]-best-cdiv(best*1000002,10**12)),history=hist,
               true_route_file=name if saved is not None else None)
    print("ACTUAL_RIM_PRICE",p,q,rec["phase_steps"],r["chord"]/Q,r["initial"]/Q,best/Q,rec["gap_final"]/Q,flush=True)
    return rec
def main(cfg,out):
    tick=time.perf_counter();b=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    k=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    s=read("continuous.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    rx,re=smooth_rim(b)
    # Each free mesh position certificate is for the nearest Q-lattice query to its saved V.
    vx=np.rint(k["V"]*Q).astype(np.int64);ve=np.ceil(k["continuous_zero_distance_upper"]*Q).astype(np.int64)+2
    table=prices();rows,info=graph_candidates(np.vstack([rx,vx]),np.r_[re,ve],rx,re,table)
    (out/"every-rim-source-selected-paths.json").write_text(json.dumps(rows))
    field=Field(s);res=[]
    try:
        for r in rows:
            res.append(shorten(field,r,rx,re,table,out))
    finally:field.close()
    (out/"summary.json").write_text(json.dumps(dict(complete_graph=info,results=res,oracle_points=field.queries,seconds=time.perf_counter()-tick),indent=2))
    print("ALL_RIM_ACTUAL_SHORTENING",info,"peak",max(r["gap_final"] for r in res)/Q,"oracle",field.queries,"seconds",time.perf_counter()-tick,flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
