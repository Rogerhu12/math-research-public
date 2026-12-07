"""Price complete free closing bodies of the single Enneper disk, with and without inward obstacles."""
import json
from pathlib import Path
from fractions import Fraction
from scipy.spatial import cKDTree
import numpy as np

import close
from close import OUT,picked_functions,diam
from price import route_lower,S


def hard_grid(R,nr,nu):
    p=np.linspace(0,1.15,nr+1)[:,None];u=np.arange(nu)*2*np.pi/nu
    co,si=np.cos(u),np.sin(u);den=1+p*p
    X=np.stack([p*co-p**3*np.cos(3*u)/3,p*si+p**3*np.sin(3*u)/3,p*p*np.cos(2*u)],axis=-1)
    N=np.stack([-2*p*co/den,2*p*si/den,np.broadcast_to((1-p*p)/den,X.shape[:2])],axis=-1)
    X,N=X.reshape(-1,3),N.reshape(-1,3)
    ids=np.r_[0,np.arange(nu,len(X))]
    return X[ids],N[ids],np.c_[ids//nu,ids%nu]


def discretize(rows,depth,nplanes,nangle,nrad):
    ids=np.unique(np.rint(np.linspace(0,len(rows)-1,nplanes)).astype(int));pick=rows[ids]
    angles=2*np.pi*np.arange(nangle)/nangle
    C=[]
    for y,h in pick/S:
        for sy in ([y,-y] if y else [0.]):
            C.append([[0.,sy,-depth]])
            rr=(np.arange(1,nrad+1)*h/nrad)[:,None]
            x=rr*np.cos(angles);z=rr*np.sin(angles)-depth
            C.append(np.stack([x,np.full_like(x,sy),z],axis=-1).reshape(-1,3))
    return np.vstack(C), pick


def finite_barrier(pick,R,L,nangle,nrad):
    # A fully discrete radial-spoke group covers a complete smaller center disk
    # up to a Euclidean distance eta. Reduce its physical-ball radius by eta
    # for this simple universal certificate; the sharper angular sector calculation
    # below controls the outer extent without a first-order angular loss.
    q=23/20;Y=q-q**3/3;rho=abs(L-q*q)
    ys=np.linspace(-Y,Y,2049);curve=np.full(len(ys),-np.inf)
    co=np.cos(np.pi/nangle);si=np.sin(np.pi/nangle)
    for y,h in pick/S:
        dist=np.abs(np.abs(ys)-y)
        b2=R*R-dist*dist
        # For 0<=rho<=h, a point can choose the closest angular spoke and round
        # its orthogonal projection to the nearest radial increment.
        ok=(b2>h*h*si*si+(h/(2*nrad))**2+1e-9)
        cap=h*co+np.sqrt(np.maximum(0,b2-(h*si)**2))
        curve[ok]=np.maximum(curve[ok],cap[ok]-3e-8)
    hull=[]
    points=[(-Y,rho)]+list(zip(ys[1:-1][curve[1:-1]>0],curve[1:-1][curve[1:-1]>0]))+[(Y,rho)]
    for p in points:
        while len(hull)>1:
            a,b=hull[-2:]
            if (b[0]-a[0])*(p[1]-b[1])>=(b[1]-a[1])*(p[0]-b[0]):hull.pop()
            else:break
        hull.append(p)
    return np.linalg.norm(np.diff(hull,axis=0),axis=1).sum()


def main():
    OUT.mkdir(exist_ok=True);close.subsimplices,close.circles=picked_functions("shared.py",("subsimplices","circles"))
    dual,=picked_functions("shared.py",("dual_envelope",));spatial,compress=picked_functions("fill.py",("spatial_candidates","compress"))
    cfg=json.loads(Path("input.json").read_text());R=cfg["R"];rint=int(round(R*S))
    opts=[]
    for fn in Path("obstacle").rglob("free-enneper-obstacle-*.npz"):
        f=np.load(fn)
        if int(f["working_radius"])!=rint:continue
        opts.append((float(Fraction(str(f["path_lower"]))),int(f["diameter_limit"]),int(f["axis_depth"]),fn))
    if not opts:raise ValueError("no certified positive-center disks")
    eligible=[v for v in opts if v[0]>=3.279]
    if eligible:
        D=min(v[1] for v in eligible);chosen=max((v for v in eligible if v[1]==D),key=lambda a:a[0])
    else:chosen=max(opts)
    lower,Dbudget,depth,fn=chosen;L=depth/S;rows=np.load(fn)["stations"]
    X,N,labs=hard_grid(R,48,128);A=X-R*N
    XX,NN,_=hard_grid(R,640,2048);tree=cKDTree(XX+R*NN)
    # Complete hard centers are covered by these floating quadrature nodes with the analytic metric radius
    # below. The additional 3e-8 allows ordinary roundoff in this numerical source stage.
    cover=2.76*(1.15/1280+1.15*np.pi/2048)+3e-8
    reports=[];best=-50.
    def report(key, hardX,hardN,tags, C, width, extra, nr,na):
        nonlocal best
        h=hardX-R*hardN
        extra=compress(extra,.035) if len(extra) else np.empty((0,3))
        # Preserve every designed barrier center, including locations close to the actual hard sphere.
        SITES=np.r_[h,C,extra]
        # Duplicate exact centers alter no extension. Keep the designated hard positions in front.
        if len(C)+len(extra):
            sol=cKDTree(h).query(SITES[len(h):])[0]>2e-9
            free=SITES[len(h):][sol];_,ii=np.unique(np.rint(free/2e-9).astype(np.int64),axis=0,return_index=True)
            SITES=np.r_[h,free[np.sort(ii)]]
        rec,data=dual(SITES,R,984311,retain=True)
        D=diam(SITES)+2*R
        hit=rec["finite_topology"];er=rec["global_gradient_radius"]
        score=er-.1*D-abs(1-hit["regular_boundary_components"])-hit["b1"]
        reports.append(dict(name=key,sites=len(SITES),hard=len(h),D=D,required=D/10,certified_obstacle_route=lower,
                      finite_obstacle_route=width,radius=er,topology=hit,score=score,worst=rec["top_cells"][:4]))
        print("SINGLE_DONOR_COMPLETE_FREE_BODY",key,len(SITES),D,er,width,hit,flush=True)
        if score>best or key.startswith("physical-barrier-refined"):
            if score>best:best=score
            path=OUT/("free-reference-"+key+".npz")
            np.savez_compressed(path,A=data["A"],unperturbed=SITES,T=data["T"],R=R,hardX=hardX,hardN=hardN,
                    hard_labels=tags,radial_intervals=nr,azimuths=na,global_gradient_radius=er,
                    finite_obstacle_lower=width,diameter=D,axis_depth=L)
        (OUT/"all-single-donor-free-references.json").write_text(json.dumps(reports,indent=2))
        return score
    report("original-upper-only",X,N,labs,np.empty((0,3)),0.,np.empty((0,3)),48,128)
    def hullfill(sets,spacing):
        cand=spatial(sets,spacing)
        raw=compress(np.vstack(list(cand.values())),spacing*.60)
        return raw[tree.query(raw)[0]>=2*R+cover]
    raw=hullfill(A,.13)
    report("only-free-compact-backfill",X,N,labs,np.empty((0,3)),0.,raw,48,128)
    bank=[]
    for np0,nu,nr in [(9,48,5),(17,64,7),(25,80,9)]:
        C,pick=discretize(rows,L,np0,nu,nr)
        path=finite_barrier(pick,R,L,nu,nr)
        key=f"{np0}-{nu}-{nr}"
        score=report("physical-barrier-"+key,X,N,labs,C,path,np.empty((0,3)),48,128)
        # Barycentric fill uses only the original hard centers and actual obstacle centers.
        # Every such point remains in the prescribed diameter hull.
        sk=np.r_[A,C[::max(1,len(C)//3000)]]
        fill=hullfill(sk,.115)
        for per in [.0,.18,.40,1.0]:
            d1=cKDTree(A).query(fill)[0]
            d2=cKDTree(C).query(fill)[0]
            E=fill if per>=1 else fill[np.minimum(d1,d2)<per]
            if not len(E):continue
            val=report(f"barrier-free-{key}-{per}",X,N,labs,C,path,E,48,128)
            bank.append((val,key,C,path,E))
        bank.append((score,key,C,path,np.empty((0,3))))
    _,key,C,path,E=max(bank,key=lambda v:v[0]);X,N,labs=hard_grid(R,80,256)
    report("physical-barrier-refined-"+key,X,N,labs,C,path,E,80,256)

if __name__=="__main__":main()
