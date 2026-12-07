"""Construct both material barriers and complete initial Wells references for a changed Enneper radius."""
import json
import itertools
from pathlib import Path
from fractions import Fraction as F
from math import isqrt

import numpy as np
from flint import arb
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
import price,verify,body,close,diameter
from price import S,Z,rounded
from close import picked_functions,diam,OUT


def coefficients(q,R,npan,nu):
    qa=arb(q.numerator)/q.denominator;r=arb(R)/S
    p=[qa*i/npan for i in range(npan+1)]
    rad=np.array([[rounded(t,Z) for t in (v-2*r*v/(1+v*v),v+2*r*v/(1+v*v),v**3/3,v*v,r*(1-v*v)/(1+v*v))] for v in p],np.int64)
    u=[arb.pi()*j/(2*nu) for j in range(nu+1)]
    tr=np.array([[rounded(t,Z) for t in (a.cos(),a.sin(),(3*a).cos(),(3*a).sin(),(2*a).cos())] for a in u],np.int64)
    bound=arb("2.76")*(qa/(2*npan)+qa*arb.pi()/(4*nu));e=int(np.ceil(float(bound.upper())*S))+5
    assert arb(e-4)/S>bound
    return rad,tr,e


def mark_prices(q):
    p=arb(q.numerator)/q.denominator;t=arb(7)/10
    far=2*p*(1+p**4/9-2*p*p*(4*t).cos()/3).sqrt()
    rms=(2*(p*p+p**6/9+p**4/2)-2*(p**4+p**12/81+2*p**8*(4*t).cos()/9).sqrt()-p**4*abs((2*t).cos())).sqrt()
    whole=int(float(rms.lower())*S)-2;far_upper=int(np.ceil(float(far.upper())*S))+2
    assert arb(whole)/S<rms and far<arb(far_upper)/S
    return whole,far_upper


def choose(q,R,Dlist):
    price.Q=verify.Q=q
    diameter.radial_tables=lambda R,n,m:coefficients(q,R,n,m)
    dh=diameter.estimate(R);hard_upper=F(dh["upper"])
    mar,far=mark_prices(q);rt,tf,e=coefficients(q,R,1200,1200);opts=[]
    for delta in (2500,12000,28000):
        L=round(q*q*S)+delta;env=price.envelopes(rt,tf,e,L)
        for D in Dlist:
            if F(D,S)<hard_upper or 3*D>=10*mar:continue
            z=price.choose_envelope(env,R,D)
            if not len(z):continue
            z[:,1]=np.minimum(z[:,1],L-R-12)
            full,H=price.route_lower(z,R,L)
            vals=[]
            for n,m,l in ((9,48,5),(13,64,6),(17,64,7),(25,80,9)):
                v,pick,_=verify.finite_sections(z,n,m,l,R,L)
                vals.append((n,m,l,v))
            print("CHANGED_DISK_EXACT_BARRIER",float(q),L,D,mar,far,float(full),[round(float(w[-1]),8) for w in vals],flush=True)
            opts.append((D,L,z,full,vals))
    if not opts:raise ValueError("no admissible center prescriptions")
    return opts,mar,far,dh


def hard(q,nr,nu):
    p=np.linspace(0,q,nr+1)[:,None];u=2*np.pi*np.arange(nu)/nu
    c,s=np.cos(u),np.sin(u);w=1+p*p
    X=np.stack([p*c-p**3*np.cos(3*u)/3,p*s+p**3*np.sin(3*u)/3,p*p*np.cos(2*u)],-1)
    N=np.stack([-2*p*c/w,2*p*s/w,np.broadcast_to((1-p*p)/w,X.shape[:2])],-1)
    ids=np.r_[0,np.arange(nu,(nr+1)*nu)]
    return X.reshape(-1,3)[ids],N.reshape(-1,3)[ids],np.c_[ids//nu,ids%nu]


def circles(X,T):
    x=X[T];d=T.shape[1]-1
    if d==1:
        z=(x[:,0]+x[:,1])/2;return z,np.sum((x[:,0]-z)**2,axis=1),np.ones(len(T),bool)
    v=(x[:,1:]-x[:,:1]).astype(np.longdouble);e,f=v[:,0],v[:,1]
    dot=lambda a,b:np.sum(a*b,axis=1)
    norm=lambda a:dot(a,a)
    g=np.cross(e,f)
    if d==2:
        den=2*norm(g)
        if np.any(den==0):raise ArithmeticError("exact collinear float input in a Delaunay triangle")
        shift=(norm(e)[:,None]*np.cross(f,g)+norm(f)[:,None]*np.cross(g,e))/den[:,None]
        inside=(dot(e,f)>=0)&(dot(-e,f-e)>=0)&(dot(-f,e-f)>=0)
    else:
        h=v[:,2];bc=np.cross(f,h);ca=np.cross(h,e);den=dot(e,bc)
        if np.any(den==0):raise ArithmeticError("exact coplanar float input in a Delaunay tetrahedron")
        shift=(norm(e)[:,None]*bc+norm(f)[:,None]*ca+norm(h)[:,None]*g)/(2*den[:,None])
        b=np.stack([dot(shift,t)/den for t in (bc,ca,g)],1);inside=(b.min(1)>=-1e-11)&(b.sum(1)<=1+1e-11)
    return np.array(x[:,0]+shift,float),np.array(norm(shift),float),inside


def safe(reflected,depth,R,B,cover):
    rr=R/S
    def allow(Y):
        if not len(Y):return Y
        keep=B.query(Y)[0]>=2*rr+cover
        Z=Y[keep];out=[]
        for y in np.array_split(Z,max(1,len(Z)//320)):
            dx=np.abs(np.abs(y[:,0,None])-reflected[None,:,0]/S)
            rho=np.hypot(y[:,1],y[:,2]-depth)
            dr=np.maximum(0,rho[:,None]-reflected[None,:,1]/S)
            out.append(y[(dx*dx+dr*dr).min(1)>=(2*rr+.00002)**2])
        return np.vstack(out)
    return allow


def run(q,R,Dlist):
    global OUT
    OUT.mkdir(exist_ok=True)
    opts,mar,far,dh=choose(q,R,Dlist);rr=R/S;fx=float(q)
    allopts=[];candidates=[]
    for D,L,z,full,vals in opts:
        allopts.append(dict(D=D,L=L,full=str(full),finite=[(n,m,l,str(v)) for n,m,l,v in vals]))
        for n,m,l,v in vals:
            if v*S>far+220:candidates.append((D,n*m*l,-float(v),L,z,full,n,m,l))
    if not candidates:
        print("NO_CHANGED_INPUT_PAYS_BOTH_WEAK_LENGTHS",fx,flush=True)
        (OUT/"all-candidates.json").write_text(json.dumps(allopts));return
    best=min(candidates,key=lambda a:a[:4])
    D,_,neg,L,rows,full,n,m,l=best;floor=-neg;depth=L/S
    np.savez_compressed(OUT/"actual-signed-physical-obstacle-stations.npz",q=fx,R=rr,stations=rows,L=L,D=D,
                        finite_selection=[n,m,l],far_upper=far/S,macro_lower=mar/S,full_path_lower=float(full),finite_path_lower=floor)
    (OUT/"all-candidates.json").write_text(json.dumps(dict(hard_D=dh,choices=allopts,fourier_mark_lower=mar/S,
                common_weak_final_chord_upper=far/S),indent=2))
    X,N,labels=hard(fx,48,128);A=X-rr*N
    C,pick=body.discretize(rows,depth,n,m,l)
    Xh,Nh,_=hard(fx,320,1024);outer=cKDTree(Xh+rr*Nh)
    cover=2.76*(fx/(2*320)+fx*np.pi/1024)+3e-7
    admit=safe(rows,depth,R,outer,cover)
    close.subsimplices,=picked_functions("shared.py",("subsimplices",));close.circles=circles
    dual,=picked_functions("shared.py",("dual_envelope",));spatial,compress=picked_functions("fill.py",("spatial_candidates","compress"))
    core=np.r_[A,C];hull=ConvexHull(core);vs=core[hull.vertices]
    cg=spatial(vs,.11)
    fill0=admit(compress(np.vstack(list(cg.values())),.065))
    # A second allowed population can leave the original convex hull. Pairwise separation
    # within this population follows from one diameter ball; separation to every old
    # center is checked against all the vertices of the original hull.
    cen=np.array([0.,0.,-.29]);bound=D/S-2*rr
    grid=np.stack(np.meshgrid(*[np.arange(-bound/2,bound/2,.069)]*3,indexing="ij"),-1).reshape(-1,3)
    grid=grid[np.linalg.norm(grid,axis=1)<bound/2-.002]+cen
    grid=admit(grid)
    keep=[]
    for block in np.array_split(grid,max(1,len(grid)//250)):
        off=cdist(block,vs).max(1)<bound-.001
        # Previous fillers are in the initial source hull.
        keep.append(block[off])
    outside=np.vstack(keep)
    allfill=compress(np.r_[fill0,outside],.045)
    log=[]
    def measure(key,xx,nn,tags,fill,includeC=True):
        hardA=xx-rr*nn
        base=np.r_[hardA,C] if includeC else hardA.copy()
        SITES=np.r_[base,fill];_,i=np.unique(np.rint(SITES/1e-9).astype(np.int64),axis=0,return_index=True)
        SITES=SITES[np.sort(i)]
        res,data=dual(SITES,rr,984311,retain=True)
        d=diam(data["A"])+2*rr;r=res["global_gradient_radius"];margin=r-d/10
        topo=res["finite_topology"]
        print("SIGNED_BOTH_COMPLETE_BODY",fx,key,len(SITES),d,r,margin,topo,"finite_route",floor if includeC else 0,flush=True)
        log.append(dict(key=key,r=r,D=d,margin=margin,topo=topo,active=res["top_cells"][:8]))
        np.savez_compressed(OUT/f"complete-two-signs-{key}.npz",A=data["A"],original_centers=SITES,
                            hardX=xx,hardN=nn,labels=tags,R=rr,D=d,global_gradient_radius=r,weak_path=floor if includeC else 0,
                            T=data["T"],axis_depth=depth,q=fx)
        (OUT/"complete-measured-spheres.json").write_text(json.dumps(log,indent=2))
        return res,data,margin,fill
    first=measure("convex-fill",X,N,labels,fill0)
    current=measure("diameter-lens-fill",X,N,labels,allfill)
    if first[2]>current[2]:current=first
    for stage in range(5):
        r,d0,score,F0=current
        if score>=.003:break
        pool=[]
        rng=np.random.default_rng(221+stage)
        for row in r["top_cells"]:
            pts=d0["A"][row["ids"]]
            for a in [pts.mean(0),*(.5*(p+v) for p,v in itertools.combinations(pts,2))]:
                dirs=rng.normal(size=(400,3));dirs/=np.linalg.norm(dirs,axis=1)[:,None]
                x=np.concatenate([a+z*dirs for z in (.0,.02,.05,.085,.13,.19,.25)])
                pool.extend(x[np.linalg.norm(x-cen,axis=1)<bound/2-.002])
        if not len(pool):break
        Z=admit(compress(np.asarray(pool),.022))
        Z=np.vstack([a[cdist(a,vs).max(1)<bound-.001] for a in np.array_split(Z,max(1,len(Z)//250))])
        Z=Z[cKDTree(d0["A"]).query(Z)[0]>.013]
        if not len(Z):break
        test=measure("active-"+str(stage),X,N,labels,np.r_[F0,Z])
        if test[2]>current[2]+1e-7:current=test
        else:break
    xx,nn,tags=hard(fx,88,256);measure("independent-hard-refinement",xx,nn,tags,current[3])

if __name__=="__main__":
    cfg=json.loads(Path("input.json").read_text());qq=F(cfg["q"])
    Ds={"11/10":list(range(4380000,4680001,40000)),"43/40":list(range(4240000,4430001,30000))}
    run(qq,500000,Ds[str(qq)])
