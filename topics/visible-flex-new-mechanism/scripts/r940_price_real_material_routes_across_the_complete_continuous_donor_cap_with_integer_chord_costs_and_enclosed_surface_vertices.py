"""Use certified true surface points and integer BLW route costs for this particular continuous donor cap."""
import hashlib,io,json,math,sys,time,zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
ctx.prec=160
Q=6553600; R=814*Q//1000; LUT=4096
def read(path,desc,key):
    data=Path(path).read_bytes()
    if len(data)!=desc[0] or hashlib.sha256(data).hexdigest()!=desc[1]:raise ArithmeticError(path)
    with zipfile.ZipFile(io.BytesIO(data)) as a:
        k=next(f for f in a.namelist() if f.endswith(key))
        with np.load(io.BytesIO(a.read(k))) as z:return {n:z[n] for n in z.files}
def root(v,up):
    x=np.sqrt(v.astype(float)).astype(np.int64)
    x-=x*x>v;x+=(x+1)*(x+1)<=v
    if np.any(x*x>v) or np.any((x+1)*(x+1)<=v):raise ArithmeticError("integer square root")
    return x+(up&(x*x<v))
def cdiv(a,b):return (a+b-1)//b
def prices():
    T=2*R
    table=[]
    for j in range(LUT+1):
        a=arb(2*R)*(arb(j)/LUT).asin()
        hi=math.ceil(float(a.upper()))+1
        if not a<arb(hi):raise ArithmeticError("Arb price table")
        table.append(hi)
    return T,np.array(table,np.int64)
def graph(X,e,table):
    tree=cKDTree(X/Q);pairs=tree.query_pairs(.56,output_type="ndarray")
    _,ids=tree.query(X/Q,k=min(96,len(X)))
    one=np.broadcast_to(np.arange(len(X))[:,None],ids.shape);ok=one<ids
    pairs=np.unique(np.vstack([pairs,np.column_stack([one[ok],ids[ok]])]),axis=0)
    i,j=pairs.T;d=root(np.einsum("ij,ij->i",X[i]-X[j],X[i]-X[j]),True)+e[i]+e[j]
    # One actual true point can be fixed simultaneously at every enclosed nominal vertex.
    T,tab=table;ok=d<T-4;i,j,d=i[ok],j[ok],d[ok]
    l,rem=np.divmod(d*LUT,T)
    cc=cdiv(tab[l]*(T-rem)+tab[l+1]*rem,T)
    g=coo_matrix((cc,(i,j)),shape=(len(X),len(X))).tocsr();return g+g.T
def routes(g,X,mat,far,en,selected):
    rows=[];best=np.full(len(mat),-np.inf)
    for sub in np.array_split(selected,1+len(selected)//48):
        dd,pre=dijkstra(g,directed=False,indices=sub,return_predecessors=True)
        if not np.isfinite(dd).all() or np.max(dd)>2**46 or not np.all(dd==np.rint(dd)):
            raise ArithmeticError("noninteger or disconnected graph")
        d=dd[:,:len(mat)].astype(np.int64)
        for j,(xf,ef) in enumerate(zip(far,en)):
            dv=xf[sub,None,:]-xf[None,:,:]
            flo=np.maximum(0,root(np.einsum("ijk,ijk->ij",dv,dv),False)-ef[sub,None]-ef[None,:])
            # sqrt((1+eps)/(1-eps)) < 1+0.000001000002 
            scaled=d+cdiv(d*1000002,10**12)
            gap=flo-scaled
            gap[np.arange(len(sub)),sub]=-2**50
            best[sub]=np.maximum(best[sub],np.max(gap,axis=1))
            for threshold in (0,math.ceil(np.pi*R),5*Q):
                score=np.where(flo>=threshold,gap,-2**50)
                k,ii=np.unravel_index(np.argmax(score),score.shape);q=int(ii);start=int(sub[k])
                if score[k,q]<=-2**49:continue
                path=[q]
                while path[-1]!=start:
                    off=int(pre[k,path[-1]])
                    if off<0 or len(path)>len(X):raise ArithmeticError("invalid predecessor")
                    path.append(off)
                path=path[::-1];cost=sum(int(g[a,b]) for a,b in zip(path,path[1:]))
                if cost!=d[k,q]:raise ArithmeticError("different route price")
                rows.append(dict(phase=j+1,threshold=threshold,from_material=mat[start].tolist(),to_material=mat[q].tolist(),
                   lower_world=int(flo[k,q]),upper_initial=cost,gap=int(score[k,q]),
                   route=path,nominal_route_xyz_lattice=X[path].tolist()))
    out=[]
    for j in range(1,9):
        for threshold in (0,math.ceil(np.pi*R),5*Q):
            ss=[r for r in rows if r["phase"]==j and r["threshold"]==threshold]
            if ss:out.append(max(ss,key=lambda r:r["gap"]))
    return out,best
def main(cfg,out):
    tick=time.perf_counter();b=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    mesh=read("mesh.zip",cfg["mesh"],cfg["mesh_member"])
    # The public hard cap is P<=3.999. For the terminal station use the certified P=4 bank
    # with radial length allowance .001 on every phase. All lower stations are unchanged.
    mat=np.array([(i,u) for i in range(16,257,16) for u in range(0,1024,8)],dtype=np.int64)
    i,u=mat.T
    def phase(j):
        k=(u+j*16)%1024
        x=(b["X"][i,k]*Q+50000000)//10**8
        e=cdiv(b["eX_N"][i,k,0]*Q,10**8)+1+np.where(i==256,cdiv(Q,1000),0)
        return x,e
    hx,he=phase(0);many=[phase(j) for j in range(1,9)];far=[f[0] for f in many];en=[f[1] for f in many]
    x=np.rint(mesh["V"]*Q).astype(np.int64)
    if not np.all(mesh["V"]==x/Q):raise AssertionError("the new full mesh must use the proved world lattice")
    e=np.ceil(mesh["continuous_zero_distance_upper"]*Q).astype(np.int64)+2  # includes 4e-23 fixed relative smoothing
    selected=np.arange(len(mat));table=prices();allrows=[];reps=[]
    for level in (0,1):
        if level==0:
            _,take=np.unique(np.floor(mesh["V"]/.125).astype(int),axis=0,return_index=True)
        else:take=np.arange(len(x))
        X=np.vstack([hx,x[take]]);err=np.r_[he,e[take]]
        g=graph(X,err,table);rows,best=routes(g,X,mat,far,en,selected)
        allrows.append(rows)
        maxima={str(t):max((r["gap"]/Q for r in rows if r["threshold"]==t),default=None)
                for t in (0,math.ceil(np.pi*R),5*Q)}
        rec=dict(points=len(X),edges=g.nnz//2,sources=len(selected),maxima=maxima,max_true_vertex_error=max(err)/Q)
        reps.append(rec);print("CONFIRMED_TRUE_CAP_PATHS",level,rec,flush=True)
        selected=np.argsort(best,kind="stable")[-240:]
    (out/"directed-paths-and-all-terminal-hard-chords-on-the-new-cap.json").write_text(json.dumps(allrows))
    res=dict(reports=reps,Q=Q,radius_lattice=R,seconds=time.perf_counter()-tick,
             meaning="A positive gap rejects the specified fixed relative-spline C4 initial metric. Each edge uses a certified true endpoint and the recovered smoothing allowance, and r no larger than .814. Negative gaps concern only the actual paths located. The unsmoothed initial metric also admits these upper paths.")
    (out/"summary.json").write_text(json.dumps(res,indent=2));print("TRUE_INITIAL_PATH_PRICES",json.dumps(res),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
