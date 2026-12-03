"""Replace the bad outer donor by the true entropy graph and reduce the complete physical shoulder spectrum."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import time

import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import torsion_helix_build_a_genuine_ruling_shape_from_the_actual_ends as parent

end,op,whole=parent.end,parent.op,parent.whole
sha=parent.sha
KEYS=("z","zs","zu","zss","zsu","zuu")
PARENT="a26b331f8bbfdeaec888274490026f685f2a504466c8bf217392536c44feb89e"
PARENT_JETS="d47d2bfb502ab4e19f538eb953f6d041400686ebbe16c670da403925ff553f89"
PARENT_CHOICES="1102a52c01604e6639126e99e5262fd4786d035f7c58094f18911201cb8bff3b"
PARENT_DER="05c2adf3ff205917656bf56d49addab8d528db7ec907934a5484587f27aa0dd9"
ENDS="2fd4fca0772e58702eddcfaf54dba179b31464f4b777580657fe08b8482b9f35"
DIG=whole.exterior.ADDR


def restore(a):
    for f,v in ((a.parent,PARENT),(a.jets,PARENT_JETS),(a.choices,PARENT_CHOICES),
                (a.derivatives,PARENT_DER),(a.ends,ENDS),(a.cloud,DIG["cloud"]),
                (a.finite,DIG["finite"]),(a.regular,DIG["regular"]),(a.graft,DIG["graft"])):
        if sha(f)!=v:raise ValueError("Incorrect addressed physical input "+f.name)
    pr=json.loads(a.parent.read_bytes());row,=pr["candidates"]
    if (pr["parents"]["end_state"]!=ENDS or row["actual_new_ruling_second_jets"]["sha256"]!=PARENT_JETS
            or row["nonzero_angular_pick"]["sha256"]!=PARENT_CHOICES
            or pr["new_endpoint_derivative_state"]["sha256"]!=PARENT_DER
            or row["full_stations"]!=384 or row["unchanged_stations"] or row["angular_transition_stations"]):
        raise ValueError("Different parent angular selection")
    def read(p):
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    E,H,C,R=map(read,(a.ends,a.jets,a.choices,a.derivatives))
    if (not np.array_equal(E["s"],R["s"]) or str(H["old_quarter_ref"])!=ENDS or str(R["end_state"])!=ENDS
            or H["s"].shape!=(19392,) or not np.all(H["sector_gate"][:,:,0]==1)
            or np.any(H["sector_gate"][:,:,1:]) or float(H["curvature_budget"])!=4.15):
        raise ValueError("Material handle or two derivatives of the angular cutoff differ")
    with np.load(a.finite,allow_pickle=False) as z:c=z["centers"]
    with np.load(a.regular,allow_pickle=False) as z:
        if str(z["finite_parent_sha256"])!=DIG["finite"]:raise ValueError("Wrong entropy parent")
        w=z["squared_radii"]
    with np.load(a.cloud,allow_pickle=False) as z:
        L=4*float(z["quarter_length"]);r=float(z["support_radius"])
    gr=json.loads(a.graft.read_bytes())
    if gr["new_weight_regular_geometry"]["state_sha256"]!=DIG["regular"]:raise ValueError("Wrong corrected entropy state")
    whole.recovery.REPORT.clear()
    whole.recovery.REPORT.update(rejected_fast_batches=0,full_site_rescued_queries=0,
                                nested_scalar_profile_calls=0,max_rescued_dual_residual=0.)
    soft=whole.recovery.FullSiteSoft(c,w,float(Q(gr["whole_entropic_analytic_skin"]["tau"])))
    return E,H,C,R,L,r,soft,row


def read_integral(profile,t,b,bs,bss,lam,ls,lss):
    edges,_,weights,field=profile.quadrature(b,t)
    v=profile.integrands(field,lam)*weights[...,None]
    I=np.vstack((np.zeros(6),np.cumsum(v.sum(axis=1),axis=0)))
    ii=np.searchsorted(edges,t)
    if not np.array_equal(edges[ii],t):raise ValueError("Unaddressed integral ordinate")
    z,Ib,Il,Ibb,Ibl,Ill=I[ii].T
    l,h,lb,hb,_,_,lt,ht=profile.fields(t,b).T
    q=(1-lam)*l+lam*h
    gp=(1-q*q)**-1.5
    return op.bounded_height(dict(z=z,zs=Ib*bs+Il*ls,zt=q/np.sqrt(1-q*q),
        zss=Ib*bss+Il*lss+Ibb*bs*bs+2*Ibl*bs*ls+Ill*ls*ls,
        zst=gp*(((1-lam)*lb+lam*hb)*bs+(h-l)*ls),ztt=gp*((1-lam)*lt+lam*ht)))


def pure_column(frame,soft,s,u,start,normal):
    P,Ps,Pu,Pss,Psu,Puu,N,Ns,Nss=frame.data(s,u)
    z=start.copy()
    a=P+z[:,None]*N+frame.r*normal
    for _ in range(10):
        X=P+z[:,None]*N
        val,g,hess,a=soft(X,a)
        nu=end.dot(g,N)
        if np.min(nu)<=.1:raise ArithmeticError("The original entropy root lost vertical transversality")
        if np.max(abs(val))<2e-12:break
        z-=val/nu
    else:raise ArithmeticError("The new pure-entropy material column did not converge")
    zs=-end.dot(g,Ps+z[:,None]*Ns)/nu
    zu=-end.dot(g,Pu)/nu
    xs=Ps+z[:,None]*Ns+zs[:,None]*N
    xu=Pu+zu[:,None]*N
    def second(v,w,cart):
        return -(np.einsum("ni,nij,nj->n",v,hess,w)+end.dot(g,cart))/nu
    return dict(z=z,zs=zs,zu=zu,zss=second(xs,xs,Pss+z[:,None]*Nss+2*zs[:,None]*Ns),
        zsu=second(xs,xu,Psu+zu[:,None]*Ns),zuu=second(xu,xu,Puu)),float(np.max(abs(val)))


def to_outward(st,sg):
    return dict(z=st["z"],zs=st["zs"],zt=sg*st["zu"],zss=st["zss"],zst=sg*st["zsu"],ztt=st["zuu"])


def pure_donor(E,H,C,R,soft,r,out):
    s=H["s"];u=H["u"];uu=abs(u);q=np.searchsorted(E["s"],s)
    if not np.array_equal(E["s"][q],s):raise ValueError("Different physical angular nodes")
    ids=np.flatnonzero((end.WIDTH-uu<.024-1e-13)&(end.WIDTH-uu>1e-12))
    # Exactly the outer endpoint uses the already certified root, the inner side and all
    # nonactive columns are copied, and the transition boundary at ell=.024 has zero 2-jet.
    frame=parent.StoredFrame(E,R["kappa_s"],r);source={k:H[k].copy() for k in KEYS}
    donor={k:np.full(len(u),np.nan) for k in KEYS};residual=0.
    for at in range(0,len(ids),80):
        g=ids[at:at+80]
        v,err=pure_column(frame,soft,s[g],u[g],H["z"][g],H["normal"][g])
        for k in KEYS:donor[k][g]=v[k]
        residual=max(residual,err)
    seal=end.post.records(out/"new_pure_entropy_outer_column_jets.npz",index=ids,
        **{k:val[ids] for k,val in donor.items()},s=s[ids],u=u[ids],parent=np.array(PARENT_JETS))
    pro=op.Profile(end.LENGTH,4.15,.004,24)
    for sg,key in ((-1,"negative"),(1,"positive")):
        rows=C[key]
        if not np.array_equal(rows[:,0],np.arange(len(E["s"]))) or not np.all(rows[:,4]==1):
            raise ValueError("Unaddressed saved angular integral roots")
        for j in range(len(E["s"])):
            g=ids[(q[ids]==j)&(sg*u[ids]>0)]
            if not len(g):continue
            t=np.clip(sg*u[g]-end.INNER,0,end.LENGTH)
            z=read_integral(pro,t,E[key+"_q"][j],E[key+"_q_s"][j],R[key+"_q_ss"][j],*rows[j,1:4])
            old=to_outward({k:a[g] for k,a in donor.items()},sg)
            blend=op.open_collar(old,z,t,end.LENGTH,.024,3.)
            for k,v in zip(KEYS,("z","zs","zt","zss","zst","ztt"),strict=True):
                source[k][g]=sg*blend[v] if k in ("zu","zsu") else blend[v]
    return source,q,dict(new_pure_entropy_columns=len(ids),maximum_zero_residual=residual,
                         saved_new_donor=seal,full_site_rescued_queries=whole.recovery.REPORT["full_site_rescued_queries"])


def periodic(x):
    a=abs(x);sg=np.sign(x)
    v=np.where(a<=1,2/3-a*a+.5*a**3,np.where(a<2,(2-a)**3/6,0.))
    d=np.where(a<=1,sg*(-2*a+1.5*a*a),np.where(a<2,-.5*sg*(2-a)**2,0.))
    dd=np.where(a<=1,-2+3*a,np.where(a<2,2-a,0.))
    return v,d,dd


class Basis:
    def __init__(self,s,u,L,ns):
        self.ns=ns;self.L=L
        cuts=np.array([.00030,.0010,.0020,.0038,.0060,.0090,.0130,.0180,.0240,
            .0310,.0390,.0475,.0560,.0640,.0710,.0770,.0820,.0860,.0890,.0912,.0930,.0940,.0947])
        knots=np.r_[np.repeat(cuts[0],3),cuts,np.repeat(cuts[-1],3)]
        self.knots=knots;nc=len(knots)-4;self.nt=nc-6;nt=self.nt
        b=BSpline(knots,np.eye(nc),3,extrapolate=False)
        tt=abs(u)-end.INNER;active=(tt>cuts[0])&(tt<cuts[-1]);ix=np.flatnonzero(active)
        arg=tt[ix];side=(u[ix]>0).astype(int);sig=np.sign(u[ix]);hs=L/ns
        xs=s[ix]/hs;base=np.floor(xs).astype(int);j=np.searchsorted(knots,arg,side="right")-1
        ys=[b(arg,nu=i) for i in range(3)];rows=[];cols=[];values=[[] for _ in KEYS]
        for a in (-1,0,1,2):
            center=base+a;bv,bs,bss=periodic(xs-center);bs/=hs;bss/=hs*hs
            for l in (-3,-2,-1,0):
                k=j+l;good=(k>=3)&(k<nc-3);ab=np.flatnonzero(good)
                if not len(ab):continue
                tv,tu,tuu=[z[ab,k[ab]] for z in ys];tu=tu*sig[ab]
                rows.append(ix[ab]);cols.append((side[ab]*ns+(center[ab]%ns))*nt+k[ab]-3)
                for acc,v in zip(values,(bv[ab]*tv,bs[ab]*tv,bv[ab]*tu,bss[ab]*tv,bs[ab]*tu,bv[ab]*tuu),strict=True):
                    acc.append(v)
        rows=np.concatenate(rows);cols=np.concatenate(cols)
        self.count=2*ns*nt
        self.D={k:sp.coo_matrix((np.concatenate(val),(rows,cols)),shape=(len(s),self.count)).tocsr()
                for k,val in zip(KEYS,values,strict=True)}
        # Exact spline derivative coefficient maps, including all three fixed zero coefficients
        # at each end. Partition of unity bounds each derivative over the whole open domain.
        E=sp.csr_matrix((np.ones(nt),(np.arange(3,nc-3),np.arange(nt))),shape=(nc,nt))
        t1=sp.diags(3/(knots[4:4+nc-1]-knots[1:nc]))@sp.diags([-1.,1.],[0,1],shape=(nc-1,nc))
        t2=sp.diags(2/(knots[4:4+nc-2]-knots[2:nc]))@sp.diags([-1.,1.],[0,1],shape=(nc-2,nc-1))
        p=sp.eye(ns,format="csr");d=(sp.csr_matrix((np.ones(ns),(np.arange(ns),(np.arange(ns)+1)%ns)),shape=(ns,ns))-p)/hs
        local=[];bounds=[]
        for A,B,cap in ((d,E,.05),(p,t1@E,.07),(d@d,E,1.7),(d,t1@E,1.8),(p,t2@t1@E,4.0)):
            ratio=sp.kron(A,B,format="csr");both=sp.block_diag((ratio,ratio),format="csr")
            local.append(both);bounds.extend([cap]*both.shape[0])
        self.guard=sp.vstack(local,format="csr");self.guard_rhs=np.array(bounds)
        self.cell=((u>0).astype(int)*ns+(np.floor(s/hs).astype(int)%ns))*100+np.clip(np.searchsorted(cuts,tt),0,len(cuts))

    def shape(self,coef,seed):
        return {k:seed[k]+self.D[k]@coef for k in KEYS}


def surfaces(E,R,H,q,z):
    return parent.mesh_jets(*(E[k][q] for k in ("gamma","T","N","B","signed_kappa")),
                            R["kappa_s"][q],H["s"],H["u"],z)


def second_form(raw):
    xs,xu=raw["Xs"],raw["Xu"];n=raw["normal"]
    X=np.stack((xs,xu),axis=1);I=X@X.transpose(0,2,1)
    B=np.empty_like(I);B[:,0,0]=end.dot(n,raw["Xss"]);B[:,0,1]=B[:,1,0]=end.dot(n,raw["Xsu"]);B[:,1,1]=end.dot(n,raw["Xuu"])
    return X,I,B


def analyze(raw,H):
    X,I,B=second_form(raw);k=end.BUDGET;l=B[:,0,0];m=B[:,0,1];E=I[:,0,0];F=I[:,0,1];G=I[:,1,1]
    p=k*E+l;n=k*E-l
    ok=(p>1e-11)&(n>1e-11)
    lo=np.full(len(E),np.nan);hi=lo.copy();lo[ok]=-k*G[ok]+(k*F[ok]+m[ok])**2/p[ok]
    hi[ok]=k*G[ok]-(k*F[ok]-m[ok])**2/n[ok]
    j=int(np.argmax(raw["kmax"]));upper=raw["kmax"]>k
    groups={"all":np.ones(len(E),bool),"moving_tent":(H["probe_kind"]&4)!=0,"outer_log":(H["probe_kind"]&2)!=0,
            "inner_log":(H["probe_kind"]&1)!=0,"old_material_rows":H["probe_kind"]==0}
    stats={}
    for key,mask in groups.items():
        ids=np.flatnonzero(mask);idx=int(ids[np.argmax(raw["kmax"][ids])])
        stats[key]=dict(count=len(ids),peak=float(raw["kmax"][idx]),above=int(np.sum(upper[ids])),
            longitudinally_locked=int(np.sum((~ok)&mask)),mixed_locked=int(np.sum(ok&(lo>hi)&mask)),
            transverse_outside_while_interval_exists=int(np.sum(mask&ok&(lo<=hi)&((B[:,1,1]<lo)|(B[:,1,1]>hi)))),
            index=idx,s=float(raw["s"][idx]),u=float(raw["u"][idx]))
    return dict(peak=float(raw["kmax"][j]),count_above=int(np.sum(upper)),min_area=float(np.min(raw["area"])),
                worst=[j,float(raw["s"][j]),float(raw["u"][j]),*raw["kvals"][j].tolist()],groups=stats)


def principal_rows(raw,E,R,q,basis):
    X,I,B=second_form(raw);L=np.linalg.cholesky(I);A=np.linalg.solve(L,B)
    A=np.linalg.solve(L,A.transpose(0,2,1)).transpose(0,2,1)
    kv,evec=np.linalg.eigh((A+A.transpose(0,2,1))/2)
    vec=np.linalg.solve(L.transpose(0,2,1),evec)
    if np.max(abs(kv-raw["kvals"]))>1e-9:raise ArithmeticError("Different physical eigenframe")
    N=E["N"][q];T=E["T"][q];k=E["signed_kappa"][q,None];np1=-k*T+E["B"][q]
    npp=-R["kappa_s"][q,None]*T-(1+k*k)*N
    n=raw["normal"];a=end.dot(n,N);ap=end.dot(n,np1);app=end.dot(n,npp)
    vals=[];rows=[];cells=[]
    for j in range(2):
        vs,vu=vec[:,0,j],vec[:,1,j];kk=kv[:,j]
        tang=vs[:,None]*raw["Xs"]+vu[:,None]*raw["Xu"]
        Y=vs[:,None]**2*raw["Xss"]+2*(vs*vu)[:,None]*raw["Xsu"]+vu[:,None]**2*raw["Xuu"]
        coeff=np.linalg.solve(I,np.einsum("nij,nj->ni",X,Y)[...,None])[...,0];cs,cu=coeff.T
        tN=end.dot(tang,N);tp=end.dot(tang,np1)
        ww=(vs**2*app-cs*ap-2*kk*vs*tp,
            2*vs**2*ap-cs*a-2*kk*vs*tN,
            2*vs*vu*ap-cu*a-2*kk*vu*tN,vs**2*a,2*vs*vu*a,vu**2*a)
        d=sum((basis.D[key].multiply(w[:,None]) for key,w in zip(KEYS,ww,strict=True)),start=sp.csr_matrix(basis.D["z"].shape))
        # One signed supporting direction from each existing principal eigenpair.
        # Repeated eigenvalues may have other directions. Trial acceptance reads both new eigenvalues everywhere.
        sg=np.where(kk<0,-1.,1.)
        rows.append(d.multiply(sg[:,None]).tocsr());vals.append(abs(kk));cells.append(2*basis.cell+j)
    return sp.vstack(rows,format="csr"),np.concatenate(vals),np.concatenate(cells)


def largest_per_cell(values,cells,eligible):
    ids=np.flatnonzero(eligible)
    if not len(ids):return ids
    o=np.lexsort((-values[ids],cells[ids]));j=ids[o]
    return j[np.r_[True,np.diff(cells[j])!=0]]


def step(D,vals,cells,basis,coef,floor,rounds,out,i):
    guard=basis.guard;rhs=basis.guard_rhs;n=basis.count
    active=np.unique(np.r_[largest_per_cell(vals,cells,vals>3.65),np.argsort(-vals,kind="stable")[:120]])
    saved={};dx=None;eta=None
    gb=sp.hstack((sp.vstack((guard,-guard),format="csr"),sp.csr_matrix((2*guard.shape[0],1))),format="csr")
    limits=[(max(-.002,-.012-v),min(.002,.012-v)) for v in coef]+[(floor,None)]
    for rd in range(rounds):
        J=sp.hstack((D[active],-np.ones((len(active),1))),format="csr")
        mat=sp.vstack((J,gb),format="csr");y=np.r_[-vals[active],rhs,rhs]
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=mat,b_ub=y,bounds=limits,method="highs",
                    options={"time_limit":65.,"dual_feasibility_tolerance":1e-8,"primal_feasibility_tolerance":1e-8})
        saved["lp_"+str(rd)]=dict(status=int(sol.status),message=sol.message,rows=len(active))
        if sol.x is None or not np.isfinite(sol.x).all():break
        if np.max(mat@sol.x-y)>2e-5:break
        dx=sol.x[:-1];eta=float(sol.x[-1]);pred=vals+D@dx
        added=largest_per_cell(pred,cells,pred>eta+.0002)
        saved["lp_"+str(rd)].update(restricted_epigraph=eta,all_supporting_direction_peak=float(np.max(pred)),new_violating_cells=len(added))
        if rd+1==rounds or np.all(np.isin(added,active)):break
        active=np.union1d(active,added)
    state=dict(active_rows=active,coef=coef,step=np.zeros(n) if dx is None else dx,
               parent=np.array(PARENT_JETS),knots=basis.knots,longitude_count=np.array(basis.ns))
    saved["working_direction"]=end.post.records(out/("pure_spline_direction_%02d.npz"%i),**state)
    return dx,saved


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("parent","jets","choices","derivatives","ends","cloud","finite","regular","graft","output"):
        ap.add_argument("--"+k,type=Path,required=True)
    ap.add_argument("--longitude",type=int,default=32);ap.add_argument("--iterations",type=int,default=4)
    ap.add_argument("--cuts",type=int,default=3)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True)
    if not 12<=a.longitude<=64 or not 1<=a.iterations<=6 or not 1<=a.cuts<=4:raise ValueError("Unsupported finite minimax configuration")
    start=time.perf_counter_ns()
    rep=dict(source_sha256=sha(__file__),original_exterior_vertex_projections=0,old_endpoint_lambda_solves=0,
             old_donor_column_solves=0,old_third_derivative_solves=0,old_and_new_harmonic_solves=0,iterations=[])
    def save():
        rep["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"return.tmp";tmp.write_text(json.dumps(rep,allow_nan=False,indent=2));tmp.replace(out/"return.json")
    save()
    try:
        E,H,C,R,L,r,soft,previous=restore(a)
        rep["original_returned_shape"]=analyze(H,H);save()
        seed,q,dr=pure_donor(E,H,C,R,soft,r,out)
        rep["pure_entropy_outer_donor"]=dr
        physical=surfaces(E,R,H,q,seed);base=analyze(physical,H)
        floor=previous["retained_original_exterior_peak"]
        rep["new_seed"]=base;rep["original_exterior_sampled_floor"]=floor
        rep["pure_seed_state"]=end.post.records(out/"pure_entropy_outer_seed.npz",**seed,
                                               parent=np.array(PARENT_JETS),s=H["s"],u=H["u"]);save()
        basis=Basis(H["s"],H["u"],L,a.longitude);coef=np.zeros(basis.count);best=base
        def persist(name,raw,z):
            return end.post.records(out/name,**{**raw,**z},coef=coef,knots=basis.knots,longitude_count=np.array(basis.ns),
                       period=np.array(L),probe_kind=H["probe_kind"],log_layer=H["log_layer"],parent=np.array(PARENT_JETS))
        rep["best"]=persist("pure_spline_best_00.npz",physical,seed);save()
        for i in range(1,a.iterations+1):
            D,val,cell=principal_rows(physical,E,R,q,basis)
            dc,st=step(D,val,cell,basis,coef,floor,a.cuts,out,i);st["trials"]=[];rep["iterations"].append(st);save()
            if dc is None:break
            kept=False
            for h in (1.,.5,.25,.125,.0625):
                zz=basis.shape(coef+h*dc,seed)
                # The single global saturation from the previous theorem is identity throughout this
                # certified numerical test domain whenever this guard passes at all stored points.
                if np.max(abs(zz["z"]))>.0421:continue
                rr=surfaces(E,R,H,q,zz);info=analyze(rr,H)
                st["trials"].append(dict(scale=h,peak=info["peak"],count_above=info["count_above"],minimum_area=info["min_area"]))
                if info["peak"]<best["peak"]-1e-5:
                    coef+=h*dc;physical=rr;best=info;kept=True
                    st["accepted"]=True;st["accepted_full_geometry"]=info
                    rep["best"]=persist("pure_spline_best_%02d.npz"%i,physical,zz)
                    break
            if not kept:st["accepted"]=False
            save()
            if not kept or best["peak"]<=end.BUDGET:break
        rep["final"]=best
        rep["status"]="complete finite true-material whole-tensor minimax on the restored exterior"
        rep["scope"]="The globally height-saturated spline is C2, fixed on open end neighborhoods. Full principal spectra here refer to all 19392 stored material nodes; the original 19969 exterior samples stay unchanged. Continuum curvature, all normal chords, and a common metric remain separate."
        save();print("PURE_ENTROPY_SPLINE_RETURN "+json.dumps(rep,separators=(",",":")),flush=True)
    except Exception as e:
        rep["status"]="partial";rep["error"]=repr(e);save();raise

if __name__=="__main__":main()
