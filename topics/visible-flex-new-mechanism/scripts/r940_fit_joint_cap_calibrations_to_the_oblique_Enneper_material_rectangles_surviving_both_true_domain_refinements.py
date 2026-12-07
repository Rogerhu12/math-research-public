"""Find joint combinations of already feasible true free-cap fields, then recheck the combined integer field."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
import sys,math,ast,itertools,json
from flint import arb
from prepare_oblique import Q,grid_endpoint
PERMS=list(itertools.permutations(range(3)))
def tools():
    tree=ast.parse(Path("tangent.certificate.py").read_text())
    names=("make_shell","tangent_certificate","isup")
    fs=[a for a in tree.body if isinstance(a,ast.FunctionDef) and a.name in names]
    exec(compile(ast.Module(fs,[]),"primitive-verified-norm.py","exec"),globals())
def actual_norms(diff,co):
    result=np.empty(len(co),np.int64)
    for z,((a,b,c),(_,x,y,w,e)) in enumerate(zip(diff,co)):
        a,b,c,x,y,w,e=map(int,(a,b,c,x,y,w,e));gg=a*a+b*b+c*c;nn=x*x+y*y+w*w
        if nn>e*e:
            dot=abs(a*x+b*y+c*w);u=max(0,nn*gg-dot*dot)
            cs=math.isqrt(u);cs+=cs*cs<u
            normal=max(0,(dot*math.isqrt(nn-e*e)-cs*e)//nn)
            gg-=normal*normal
        sz=math.isqrt(gg);result[z]=sz+(sz*sz<gg)
    return result
def level_prices(pot,tet,cones,h,pay,sp,E):
    v=pot[tet];grad=actual_norms(np.diff(v,axis=1),cones);glob=int(grad.max());mi=int(pot.min())-1
    count=400;wid=(int(pot.max())-mi+count+1)//count;ends=(v.min(axis=1)-mi)//wid;tail=(v.max(axis=1)-mi)//wid
    assert tail.max()<count
    bound=np.zeros(count,np.int64)
    for i in range(int((tail-ends).max())+1):
        k=ends+i;mark=k<=tail;np.maximum.at(bound,k[mark],grad[mark])
    scale=2**42;slo=[scale//int(a) for a in np.maximum(bound,max(1,(glob+3)//4))];cum=[0]
    for a in slo:cum.append(cum[-1]+a*wid*h)
    def value(raw):
        k=max(0,min(count-1,(raw-mi*h)//(wid*h)))
        return cum[k]+(raw-(mi+k*wid)*h)*slo[k]
    pl=np.array([value(int(a)-sp*int(e))//scale for a,e in zip(pay,E)],np.int64)
    ph=np.array([-((-value(int(a)+sp*int(e)))//scale) for a,e in zip(pay,E)],np.int64)
    return glob,pl,ph,bound
def main():
    tools();out=Path("out");out.mkdir(exist_ok=True)
    cfg=json.loads(Path("input.json").read_text());nang=4096
    fine=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")));d=int(fine["depth"]);h=16*Q//(1<<d)
    allc=fine["cube_indices"];alln=fine["cone"].reshape(-1,6,5)
    active_cube=np.any(alln[:,:,0]!=0,axis=1)
    finefiles=sorted(Path("newloads").rglob("calibration-*.npz"))
    fine_nodes=np.load(finefiles[0])["nodes"]
    # Recover exactly the whole space on which the targeted new fields are affine.
    parent512=np.arange(512);cells={tuple(c):i for i,c in enumerate(allc)}
    for i in parent512:
        from prepare_oblique import integer_point
        v,e=integer_point(88,arb(128)*(2*int(i)+1)/512,False);v+=8*Q
        for key in itertools.product(*[range((int(a)-e)//h,(int(a)+e)//h+1) for a in v]):active_cube[cells[key]]=True
    cube=allc[active_cube];cones=alln[active_cube].reshape(-1,5)
    xyz,tet,codes=make_shell(cube,d);box=set(map(tuple,cube))
    if not np.array_equal(fine_nodes,xyz):raise ArithmeticError("new field material atlas mismatch")
    # Extend every fine field to the full eight-child volume before evaluating the
    # 4096 true rim endpoints. The extension agrees on every possible surface
    # tetrahedron. Its full spatial norm is independently priced at the endpoints.
    from scipy.spatial import cKDTree
    compact=xyz.copy();cube=allc;cones=alln.reshape(-1,5)
    xyz,tet,codes=make_shell(cube,d);box=set(map(tuple,cube))
    _,lift=cKDTree(compact).query(xyz,k=1);lift=lift.astype(np.int64)
    if not np.array_equal(compact[lift[tet[cones[:,0]!=0]]],xyz[tet[cones[:,0]!=0]]):raise ArithmeticError("active physical values lost during extension")
    live=cones[:,0]!=0;sl=cones[live,1:].astype(float);nn=np.linalg.norm(sl[:,:3],axis=1)
    unit=sl[:,:3]/np.maximum(nn,1)[:,None];unit[nn==0]=[1.,0.,0.];sine=np.minimum(1.,sl[:,3]/np.maximum(nn,1));cos=np.sqrt(np.maximum(0.,1-sine*sine))
    co=np.load(next(Path("world").rglob("entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz")))
    xy0,t0,idx0=make_shell(co["cube_indices"],d-1);stride=(1<<(d-1))+1
    # Exact prolongation at a half-grid point is the average of its two enclosing
    # vertices along the appropriate Freudenthal diagonal.
    bottom=xyz//2;top=bottom+xyz%2
    def ids(cloud):
        ii=np.searchsorted(idx0,(cloud[:,0]*stride+cloud[:,1])*stride+cloud[:,2])
        if not np.array_equal(xy0[ii],cloud):raise ArithmeticError("missing coarse subdivision vertex")
        return ii
    vlo,vhi=ids(bottom),ids(top)
    cn={z[0]:z[-1] for z in json.loads(next(Path("fine").rglob("38-repriced-certified-potential-norms.json")).read_text())}
    cf0=sorted(Path("oldloads").rglob("*-375.npz"))+sorted(Path("world").rglob("verified-Enneper-free-tangent-potential-*.npz"))
    ff=sorted(Path("newloads").rglob("*-360.npz"))
    if not ff:raise ArithmeticError("no fine physical fields")
    basis=[]
    for f in cf0:
        p=np.load(f)
        if not np.array_equal(p["nodes"],xy0):raise ArithmeticError("prior material chart mismatch")
        val=p["integer_potential"].astype(float);val=(val[vlo]+val[vhi])*h/(Q*cn[f.name]);basis.append(val-val[0])
    for f in ff:
        p=np.load(f)
        if not np.array_equal(p["nodes"],compact):raise ArithmeticError("fine material chart mismatch")
        v=p["integer_potential"][lift].astype(float)*h/(Q*int(p["edge_norm_ceil"]));basis.append(v-v[0])
    basis=np.stack(basis,axis=1)
    IArr=[];JArr=[];req=[];prev=[]
    for t in ("3-5","31-50"):
        pp=np.load(next(Path("angles").rglob("continuous-residual-angle-rectangles-"+t+"-4096.npz")))
        ii,jj=pp["i"],pp["j"];target=(pp["upper_center_chord"]+int(pp["endpoint_cover_cost"]))*Q
        ss=int(pp["scale"]);target=(target+ss-1)//ss;lower=pp["lower_center_cap"]*Q//ss
        hp=next(Path("half").rglob("half-plane-and-axial-"+t+".npz"),None)
        keep=np.ones(len(ii),bool)
        if hp is not None:keep=np.load(hp)["proof_type"][ii//8,jj//8]==0
        rp=next(Path("sections").rglob("every-oblique-Enneper-section-witness.npz"),None)
        if rp is not None:
            ww=np.load(rp)["witness"];sect={(int(i),int(j)):int(l) for i,j,_,l,_,_,_ in ww}
            lower=np.maximum(lower,[sect.get((int(i),int(j)),0) for i,j in zip(ii,jj)])
        layer=next(Path("layers").rglob("level-dependent-remaining-Enneper-rim-"+t+".npz"),None)
        if layer is not None:
            z=np.load(layer);lay={(int(i),int(j)):int(v) for i,j,v in zip(z["i"],z["j"],z["lower"])}
            lower=np.maximum(lower,[lay.get((int(i),int(j)),0) for i,j in zip(ii,jj)])
        # An entire old 512-cell may already have been paid by the new fine spatial fields.
        if t=="3-5":
            new=np.load(next(Path("newloads").rglob("updated-complete-rim-pair-ledger.npz")))
            keep&=new["certified_continuum_margin"][ii//8,jj//8]<0
        # The complete-surface injectivity estimate acts on the hard geodesic as well.
        # Reprice it at the actual tiny child cells, where the two endpoint arcs are shorter.
        from flint import ctx
        ctx.prec=128
        hardq=arb(43)/40;P=hardq*(1+hardq**2);loss=2*P*arb.pi()/nang
        def high(x):
            v=math.ceil(float(x.upper()))+1
            if not x<=v:raise ArithmeticError("invalid upward lattice price")
            return v
        def low(x):return -high(-x)
        U=np.empty(nang,np.int64);mon=np.zeros(nang,bool);T=arb(3)/5 if t=="3-5" else arb(31)/50
        inj=low(arb(4299)/10000*arb.pi()*ss)
        for dtheta in range(nang):
            delta=2*arb.pi()*min(dtheta,nang-dtheta)/nang
            # Three polygonal hard paths. Each inscribed segment has a closed exact
            # conformal length and any rounded interior vertex is strictly inside p<=q.
            ax=hardq*(delta/2).cos();by=hardq*(delta/2).sin()
            usual=2*by*(1+(3*ax**2+by**2)/3)
            candidates=[usual]
            for bend in [arb(1)/6,arb(1)/3,arb(1)/2]:
                vs=[(ax,by)]
                for kk in [3,2,1,0,-1,-2,-3]:
                    z=arb(kk)/4;v=(ax*(1-bend*by**2*(1-z*z)),by*z)
                    vs.append(v)
                vs.append((ax,-by));L=arb(0)
                for (a,b),(c,dv) in zip(vs,vs[1:]):
                    dx=abs(a-c).upper();dy=abs(b-dv).upper()
                    L+=(dx*dx+dy*dy).sqrt()*(1+(a*a+b*b+a*c+b*dv+c*c+dv*dv)/3)
                candidates.append(L)
            U[dtheta]=min(high((v+loss)*ss) for v in candidates)
            ph=2*arb.pi()*(2*dtheta%nang)/nang;error=4*arb.pi()/nang
            mon[dtheta]=(ph-error>=arb.pi() and ph+error+2*T<=2*arb.pi())
        uc=U[(jj-ii)%nang];future=pp["upper_center_chord"]+high(loss*ss)
        old_count=int(keep.sum());keep&=(uc>=inj)&(uc+future>=2*inj)&(~mon[(ii+jj+1)%nang])
        print("FINE_PHYSICAL_HARD_GEODESIC_AND_MONOTONE_PHASE",t,old_count-int(keep.sum()),flush=True)
        IArr.append(ii[keep]);JArr.append(jj[keep]);req.append(target[keep]);prev.append(lower[keep])
    # Interpolate rim potentials, allowing for the full spatial endpoint error.
    rim=[];weight=[];E=[]
    for i in range(nang):
        v,w,e,_=grid_endpoint(None,88,arb(128)*(2*i+1)/nang,0,box,d,codes,xyz);rim.append(v);weight.append(w);E.append(e)
    rim=np.array(rim);weight=np.array(weight);E=np.array(E);B=np.einsum("ij,ijk->ik",weight,basis[rim])/h
    fst=tet[:,:-1];lst=tet[:,1:]
    # Verify all new individual fields against every surviving child.
    for f in finefiles:
        p=np.load(f);pot=p["integer_potential"][lift];norm=int(p["edge_norm_ceil"]);df=pot[lst]-pot[fst]
        if abs(df).max()>1000000000:raise ArithmeticError("extended spatial slope overflow")
        sp=isup(int(np.sum(df*df,axis=1).max()));pay=(pot[rim]*weight).sum(axis=1)
        for t,(ii,jj) in enumerate(zip(IArr,JArr)):
            est=(abs(pay[ii]-pay[jj])-sp*(E[ii]+E[jj]))//norm
            prev[t]=np.maximum(prev[t],est)
    # The LP uses a dispersed training subset only. The per-candidate integer
    # certificate below always uses every single actually possible tetrahedron.
    train=np.arange(0,len(unit),cfg["work_stride"])
    dd=((basis[lst[live]]-basis[fst[live]])*(Q/h))[train]
    N=unit[train];ss=sine[train];cc=cos[train];nvar=B.shape[1]
    cuts=[np.eye(nvar),-np.eye(nvar)];rhs=[np.full(nvar,7.),np.full(nvar,7.)]
    def separation(v):
        g=np.einsum("ijk,k->ij",dd,v,optimize=True)
        z=np.einsum("ij,ij->i",g,N);ht=g-z[:,None]*N;hn=np.linalg.norm(ht,axis=1)
        same=abs(z)*cc<=hn*ss
        ray=np.where(same[:,None],g/np.maximum(1e-13,np.linalg.norm(g,axis=1))[:,None],cc[:,None]*ht/np.maximum(1e-13,hn)[:,None]+(np.sign(z)*ss)[:,None]*N)
        return np.einsum("ij,ij->i",g,ray),ray
    visited=[];history=[]
    for step in range(cfg["targets"]):
        scope=0 if np.any(req[0]>prev[0]) else 1
        ii,jj=IArr[scope],JArr[scope];gap=(req[scope]-prev[scope])/Q
        score=gap.copy()
        for p,q in visited:
            wrap=lambda x:np.minimum(abs(x),nang-abs(x))
            dz=np.minimum(np.maximum(wrap(ii-p),wrap(jj-q)),np.maximum(wrap(ii-q),wrap(jj-p)))
            score-=.055*np.maximum(0,1-dz/70)
        score[gap<=0]=-np.inf
        if not np.isfinite(score).any():break
        ix=int(np.argmax(score));p,q=int(ii[ix]),int(jj[ix]);visited.append((p,q))
        ob=B[q]-B[p];best=None;val=-math.inf
        for it in range(cfg["cut_rounds"]):
            ans=linprog(-ob,A_ub=np.vstack(cuts),b_ub=np.concatenate(rhs),bounds=[(None,None)]*nvar,method="highs")
            if not ans.success:raise ArithmeticError("failed stationary dual allocation")
            a,ray=separation(ans.x);L=a.max()
            if L<=1e-13:break
            size=ob@ans.x/L
            if size>val:best=ans.x/L;val=size
            if L<1.0001:break
            pick=np.argpartition(a,-32)[-32:];pick=pick[a[pick]>1+1e-5]
            rows=np.einsum("ij,ijk->ik",ray[pick],dd[pick]);cuts.extend([rows,-rows]);rhs.extend([np.ones(len(rows))]*2)
        if best is None:continue
        pot=np.rint((basis@best)*1e7).astype(np.int64)
        if abs(pot).max()>1500000000:raise ArithmeticError("potential overflow")
        df=pot[lst]-pot[fst]
        if abs(df).max()>1000000000:raise ArithmeticError("combined spatial slope overflow")
        sp=isup(int(np.sum(df*df,axis=1).max()));pay=(pot[rim]*weight).sum(axis=1)
        norm,pl,ph,bound=level_prices(pot,tet[live],cones[live],h,pay,sp,E)
        if norm<=0:continue
        before=[int(np.sum(a>b)) for a,b in zip(req,prev)]
        for t,(ii,jj) in enumerate(zip(IArr,JArr)):
            prev[t]=np.maximum(prev[t],(abs(pay[ii]-pay[jj])-sp*(E[ii]+E[jj]))//norm)
            prev[t]=np.maximum(prev[t],np.maximum(pl[ii]-ph[jj],pl[jj]-ph[ii]))
        after=[int(np.sum(a>b)) for a,b in zip(req,prev)]
        np.savez_compressed(out/f"certified-two-mesh-combination-{step}.npz",nodes=xyz,integer_potential=pot,h=h,depth=d,Q=Q,edge_norm_ceil=norm,
          global_spatial_norm_ceil=sp,level_bounds=bound,level_price_low=pl,level_price_high=ph,selected_pair=[p,q],coefficients=best,physical_source_blobs=[f.name for f in cf0+ff])
        rec=dict(step=step,target=[p,q],previous=before,remaining=after,field_dimension=nvar,objective=val)
        print("TRUE_TWO_MESH_COMBINED_CAP_CALIBRATION",json.dumps(rec),flush=True);history.append(rec)
    for t,name in enumerate(["3-5","31-50"]):
        left=prev[t]<req[t];np.savez_compressed(out/f"complete-residual-at-4096-{name}.npz",
          i=IArr[t][left],j=JArr[t][left],target=req[t][left],cap_lower=prev[t][left],Q=Q,n=nang)
        print("COMPLETE_RESIDUAL_ENNEPER_MATERIALS",name,int(left.sum()),float((req[t]-prev[t])[left].max(initial=0)/Q),flush=True)
    (out/"two-physical-spatial-domains-and-final-angular-pairs.json").write_text(json.dumps(history,indent=2))
if __name__=="__main__":main()
