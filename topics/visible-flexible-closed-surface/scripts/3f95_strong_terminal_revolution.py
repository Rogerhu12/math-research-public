"""Construct an increasing rotational meridian, taper to the exact M15 rim, and test actual clamped positions."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace as NS
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from scipy.linalg import solve

ROOT=Path(__file__).resolve().parent


def mod(k):
    sp=importlib.util.spec_from_file_location(k,ROOT/(k+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


B=mod("3f95_strong_terminal_mean_position")
if B.digest(B.__file__)!="830a8a7a8740bff3f8f766cf79e18fdd4afa4ff4c54def64332927d5ffd4e213":raise ValueError("Unknown actual fixed metric and native endpoint evaluator")
ALL=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
PARTS=(.72,.8,.85,.88,.9,.94,.95,.96,.98,.99,.995,.999)
TAU=2*np.pi


def smooth(x):
    x=np.clip(x,0.,1.)
    return x**3*(10+x*(-15+6*x))


def collect(o):
    if o.manifest:
        S=mod("3f95_strong_99958_sobolev_continuation")
        m=json.loads(o.manifest.read_text())
        paths={k:Path(v) for k,v in mod("3f95_strong_99958_whole_manifest").checked(m).items()}
        f=S.actual_field(NS(**paths))
        if f.cc>.72 or not f.background_group or f.core[0][1]>.72 or f.background_group[0][1]>.72:raise ValueError("Different exterior marking or lower groups")
        files=[paths[k] for k in ("collar","port","frozen","seed")]
        grid=paths["port"].parent/"d3fine.json";coefs=grid.parent/"d3m15.npz"
        ancestor=Path(m["exact_nest_parent"]) if m["exact_nest_parent"] else None
        budget=S.nest.validate(paths["physical"],ancestor,f.L)
        if ancestor is None:groups=[(f.nw,f.M,f.W)]
        else:
            old,rounded,_=S.nest.recipe(ancestor,f.L)
            groups=[(len(old["overlapC"])+1,int(old["modes"]),old["overlapC"]),(f.nw,f.M,f.W-rounded)]
        n,mo=f.nw,f.M
        parent=B.digest(paths["physical"]);mark=B.digest(paths["chart"])
    else:
        files,grid,coefs=B.original_prefix(NS(work=o.work,legacy_source=o.legacy_source,new_literal=True))
        groups=[];budget=None;n,mo=192,42;parent=B.digest(files[3]);mark="identity on the h24 exterior"
    F=B.setup(files,grid,coefs,True);F.n=n;F.mo=mo;F.active=groups;F.parent=parent;F.positive_chart=mark
    B.emit("actual-terminal-revolution-input",sha256=F.ids,parent=parent,material_chart=mark,
           nested_jet_budget=budget,window=[.72,1.],active_basis=[n,mo])
    return F


def desc(m):
    return [(a,3*j) for j in range(m+1) for a in range(3) if j or a!=1]


class Tensor:
    def __init__(self,F,t,u,orders,with_target=True):
        self.F,self.t,self.u,self.orders=F,np.asarray(t),np.asarray(u),orders
        self.rad={a:F.br.radial(t,F.n,a)/(F.L**a) for a,b in orders}
        self.angle={b:F.br.angular(desc(F.mo),u,b) for a,b in orders}
        self.X={k:np.empty((len(t),len(u),3)) for k in orders}
        engine=F.rp.Replay(F.br,F.real_ends,u)
        self.g=np.empty((len(t),2)) if with_target else None
        existing=[(n,m,C,{b:F.br.angular(desc(m),u,b) for a,b in orders}) for n,m,C in F.active]
        for j in range(0,len(t),8):
            sl=slice(j,j+8);v=t[sl]
            raw=engine.jets(F.seed,v,orders)
            for (a,b),x in zip(orders,raw,strict=True):
                for n,m,C,ang in existing:
                    x+=np.einsum("tk,uck->tuc",F.br.radial(v,n,a)@C/F.L**a,ang[b],optimize=True)
                self.X[a,b][sl]=x
            if with_target:self.g[sl]=F.fixed(F.reference,F.ref,v)
    def add(self,C,a,b):
        return np.einsum("tk,uck->tuc",self.rad[a]@C,self.angle[b],optimize=True)
    def full(self,C):
        return {k:v+self.add(C,*k) for k,v in self.X.items()}


def profile(F):
    x,left=B.greville(F,F.n)
    edges=np.unique(np.r_[B.SITES,PARTS,x[x>=.72],np.linspace(.72,1,431),np.linspace(.99,1.,71),1-np.linspace(0,.0001,129),
                          np.linspace(0,1,F.ref[1]+1),
                          np.linspace(0,1,F.n+1)])
    edges=edges[edges>=.72]
    gl,w=np.polynomial.legendre.leggauss(6)
    tq=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*gl/2)
    all_t=np.unique(np.r_[edges,tq.ravel()]);both=[]
    for k in range(0,len(all_t),8):
        both.append(B.target(F.reference,F.ref,all_t[k:k+8],F.L,F.transition))
    e,g,es,gs,K,D=(np.concatenate([v[i] for v in both]) for i in range(6))
    pos=D>0;lat=np.zeros_like(D);lat[pos]=np.sqrt(D[pos]/(e[pos]*g[pos]))
    kap=np.full_like(D,np.inf);kap[pos]=np.maximum(lat[pos],abs(K[pos])/lat[pos])
    bad=~pos|(kap>=9.52);starts=np.flatnonzero(bad&~np.r_[False,bad[:-1]]);stops=np.flatnonzero(bad&~np.r_[bad[1:],False])
    im=int(np.argmax(kap))
    B.emit("actual-rotation-all-sampled-curvature-regions",nodes=len(all_t),minimum_D=D.min(),
           maximum_sampled_curvature=float(kap[im]) if np.isfinite(kap[im]) else None,maximum_at=all_t[im],
           consecutive_bad_node_runs=[[all_t[a],all_t[b],int(b-a+1)] for a,b in zip(starts,stops)])
    qi=np.searchsorted(all_t,tq);ei=np.searchsorted(all_t,edges)
    return NS(F=F,x=x,left=left,edges=edges,all=all_t,g=g,root=np.sqrt(np.maximum(D,0)),pos=pos,
              qi=qi,ei=ei,weights=F.L*np.diff(edges)[:,None]*w/2)


def meridian(P,start,end):
    F=P.F;t=P.all;w=.000055*((.675+F.L*(1-t))/.5)**(-17)
    positive=1-smooth((t-start)/(end-start))
    if np.any((~P.pos)&(positive>0)):return None
    speed=positive*P.root-(1-positive)*w
    amounts=np.sum(P.weights*speed[P.qi],axis=1)
    return 1.55-np.r_[np.cumsum(amounts[::-1])[::-1],0.]


def vector(F,P,physical,z,cut,width,shape,vertical):
    x=P.x;use=np.flatnonzero(P.left>=cut);xx=x[use]
    ix=np.searchsorted(P.edges,xx);rows=np.searchsorted(physical.t,xx)
    if not np.array_equal(physical.t[rows],xx):raise ArithmeticError("Missing true basis interpolation rings")
    X=physical.X[0,0][rows];phi=physical.u;y=-X.copy()
    r=np.sqrt(P.g[P.ei[ix]])
    if shape=="canonical":
        y[:,:,0]+=r[:,None]
    elif shape=="same-azimuth":
        rho=np.hypot(X[:,:,0],X[:,:,1])
        if rho.min()<=.2:raise ArithmeticError("Horizontal projection became degenerate")
        y[:,:,:2]+=r[:,None,None]*X[:,:,:2]/rho[:,:,None]
    else:raise ValueError(shape)
    target_z=z[ix].copy()
    if vertical=="shoulder-match":
        j=int(np.searchsorted(physical.t,cut));j=min(j,len(physical.t)-1)
        displacement=physical.X[0,0][j,:,2].mean()-np.interp(physical.t[j],P.edges,z)
        target_z+=displacement*(1-smooth((xx-.92)/.067))
    y[:,:,2]+=target_z[:,None]
    vals=np.empty((len(xx),len(desc(F.mo))))
    for h,(a,k) in enumerate(desc(F.mo)):
        A=np.sin(k*phi) if a==1 else np.cos(k*phi)
        vals[:,h]=(2 if k else 1)*(y[:,:,a]@A)/len(phi)
    rhs=smooth((xx-cut)/width)[:,None]*vals
    T=F.br.radial(xx,F.n,0)[:,use]
    C=np.zeros((F.n-1,len(desc(F.mo))))
    C[use]=solve(T,rhs,assume_a="gen")
    if np.max(abs(T@C[use]-rhs))>1e-12 or np.any(C[P.left<cut]):raise ArithmeticError("Incorrect clamped rotational bridge projection")
    return C


def scores(T,Q):
    spectrum=B.spectral(Q);out=[]
    for v in PARTS:
        mask=T.t>=v;j,k=np.unravel_index(np.argmax(spectrum[mask]),spectrum[mask].shape)
        out.append((float(spectrum[mask][j,k]),float(T.t[mask][j]),float(T.u[k])))
    return out


def geometry(T,C):
    x=T.full(C);P,V,U,A,Bp,D=[x[k] for k in ALL]
    n=np.cross(V,U);area=np.linalg.norm(n,axis=-1);n=-n/area[:,:,None]
    l,m,k=[B.dot(h,n) for h in (A,Bp,D)]
    E,G,H=B.dot(V,V),B.dot(U,U),B.dot(V,U)
    tr=(G*l-2*H*m+E*k)/area**2
    disc=np.maximum(0,tr**2/4-(l*k-m*m)/area**2)
    kap=abs(tr)/2+np.sqrt(disc)
    mix=np.hypot(np.hypot(P[:,:,0],P[:,:,1])+2.197,abs(P[:,:,2])+.233)
    return dict(curvature=float(kap.max()),support=float(B.dot(P,n).min()),norm=float(np.linalg.norm(P,axis=-1).max()),
                mixed=float(mix.max()),height=float(P[:,:,2].min()),area=float(area.min()))


def main(o):
    F=collect(o);P=profile(F)
    u=(np.arange(181)+.5)*(np.pi/3)/181
    cuts=((.72,.09),(.72,.16),(.75,.12),(.8,.10),(.84,.08),(.88,.06),(.91,.045))
    xf=np.unique(np.r_[P.x[P.x>=.72],[c for c,w in cuts]])
    physical=Tensor(F,xf,u,((0,0),),False)
    t=np.unique(np.r_[P.edges,(P.edges[1:]+P.edges[:-1])/2])
    T=Tensor(F,t,np.r_[0,u,np.pi/3],((1,0),(0,1)))
    V,U=T.X[1,0],T.X[0,1];e,g=T.g.T;old=B.normalized(V,U,e,g);prior=scores(T,old)
    candidates=[]
    for zs,ze in ((.990,.998),(.995,.9995)):
        z=meridian(P,zs,ze)
        if z is None:continue
        B.emit("actual-tapered-positive-meridian",sign_transition=[zs,ze],
               comparison=[dict(t=v,height=np.interp(v,P.edges,z),actual_mean=float(physical.X[0,0][np.searchsorted(xf,v),:,2].mean()))
                           for v in [c for c,w in cuts]])
        for cut,width in cuts:
            for shape in ("canonical","same-azimuth"):
                for vertical in ("fixed-end","shoulder-match"):
                    C=vector(F,P,physical,z,cut,width,shape,vertical)
                    dv=T.add(C,1,0);du=T.add(C,0,1)
                    record=(zs,ze,cut,width,shape,vertical)
                    for a in (.0625,.125,.25,.5,.75,1.):
                        Q=B.normalized(V+a*dv,U+a*du,e,g)
                        rows=scores(T,Q);candidates.append((rows,record,a,C))
    if not candidates:raise ArithmeticError("No sampled increasing meridian reaches the tapered true mouth")
    # Preserve the best complete exterior, and the best last tenth subject to
    # the whole sampled exterior remaining below its parent.
    chosen=[min(candidates,key=lambda z:z[0][0][0])]
    no_worse=[v for v in candidates if v[0][0][0] <= prior[0][0]*(1+1e-9)]
    if no_worse:chosen.append(min(no_worse,key=lambda z:z[0][PARTS.index(.9)][0]))
    close=[v for v in candidates if v[0][0][0]<=.00033]
    if close:chosen.append(min(close,key=lambda z:z[0][PARTS.index(.95)][0]))
    tv=np.unique(np.r_[B.SITES,PARTS,.72+.28*(np.arange(609)+.367)/609,.9821476091476091,.8805547460595446,1-np.linspace(0,.0001,65)])
    uv=np.unique(np.r_[0.,np.pi/3,TAU*(np.arange(577)+.271)/577])
    valid=Tensor(F,tv,uv,((1,0),(0,1)));ve,vg=valid.g.T
    original=scores(valid,B.normalized(valid.X[1,0],valid.X[0,1],ve,vg))
    tg=np.unique(np.r_[B.SITES,PARTS,np.linspace(.72,1.,351),1-np.linspace(0,.0001,49)])
    geom=Tensor(F,tg,np.r_[0.,np.pi/3,(np.arange(211)+.211)*np.pi/(3*211)],ALL,False)
    screened={}
    def geometry_for(item):
        rr,rec,a,C=item;key=(*rec,a)
        if key not in screened:screened[key]=geometry(geom,a*C)
        return screened[key]
    limits=((candidates,0),(no_worse,PARTS.index(.9)),(close,PARTS.index(.95)))
    for pool,j in limits:
        for item in sorted(pool,key=lambda v:v[0][j][0])[:8]:
            gg=geometry_for(item)
            if (gg["curvature"]<9.52 and gg["support"]>.115 and gg["norm"]<1.737 and
                    gg["mixed"]<3.590 and gg["height"]>.348 and gg["area"]>0):
                chosen.append(item);break
    out=o.work/"positive-terminal-revolution";out.mkdir(parents=True,exist_ok=False)
    already=set()
    for rows,rec,a,C in chosen:
        key=(*rec,a)
        if key in already:continue
        already.add(key);C=a*C
        V2=valid.X[1,0]+valid.add(C,1,0);U2=valid.X[0,1]+valid.add(C,0,1)
        verified=scores(valid,B.normalized(V2,U2,ve,vg));gg=screened.get(key)
        if gg is None:gg=geometry(geom,C)
        path=out/f"actual-clamped-rotation-{len(already)}.npz"
        with path.open("xb") as file:np.savez_compressed(file,C=C,n=F.n,modes=F.mo,corrects=F.parent,frozen=F.ids[2],source=B.digest(__file__))
        B.emit("actual-positive-rotation-and-smooth-true-cuff",source=B.digest(__file__),parent=F.parent,frozen=F.ids[2],
               parameters=key,terminal_field=B.digest(path),clamped_direction=hashlib.sha256(C.astype("<f8").tobytes()).hexdigest(),
               selection_parent=prior[0],selection_candidate=rows[0],independent_radial=len(tv),full_angles=len(uv),
               exterior=[dict(from_t=b,parent=x,field=y) for b,x,y in zip(PARTS,original,verified,strict=True)],
               sampled_geometry=gg,unchanged_true_mouth_two_jets=True,
               scope="complete indicated exterior samples, actual original parent-plus-clamped XYZ correction; continuous geometry and Gram remain open")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("work",type=Path)
    p.add_argument("--manifest",type=Path);p.add_argument("--legacy-source",type=Path)
    o=p.parse_args()
    if o.manifest is None and o.legacy_source is None:p.error("Need the available actual manifest or the frozen h12/h24 solver")
    main(o)
