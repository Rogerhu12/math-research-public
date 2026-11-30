"""Whole Cartesian spatial Jacobian for the original frozen radial metric on a real short-arm parent."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
from scipy.sparse import csr_matrix

HERE=Path(__file__).resolve().parent
def load(k):
    sp=importlib.util.spec_from_file_location(k,HERE/(k+".py"));m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m);return m

J=load("3f95_strong_true_phase_position_jacobians")
H=load("3f95_strong_marked_ring_continuation")
T,C,S=J.T,J.C,H.S
FIXED="1da58bd643e48cc9cff9f26532ee1bff41e2622f3bc613fb686a88e9bd1e56c9"
ORIGINAL="2d9f977409cb05cb7c4e91ac0dccdb6b7476e13b1af783653e4e46ea27c2938c"


def old_space(d,field):
    old=np.zeros_like(field.W)
    kept=np.zeros_like(d)
    for j,(axis,k) in enumerate(field.desc):
        slot=0 if k==0 else 2*(k//3)-(0 if axis==1 else 1)
        old[:,j]=d[:,slot,axis]
        kept[:,slot,axis]=old[:,j]
    return old,kept


def heterogeneous(D,C0,index):
    # Every angular sine/cosine and Cartesian component. Native physical s
    # and theta are contracted only after evaluating the true marked Jacobian.
    m=(C0.shape[1]-1)//2
    k=3*np.arange(1,m+1)
    outputs=[[],[]]
    for start in range(0,len(index),256):
        row=index[start:start+256]
        active=D.lo[row,None]+np.arange(6)
        cv=np.einsum("ik,ikqc->iqc",D.r[row],C0[active],optimize=True)
        ds=np.einsum("ik,ikqc->iqc",D.dr[row],C0[active],optimize=True)
        a=D.ph[row,None]*k
        trig=np.ones((len(row),1+2*m));dt=np.zeros_like(trig)
        trig[:,1::2],trig[:,2::2]=np.cos(a),np.sin(a)
        dt[:,1::2],dt[:,2::2]=-k*trig[:,2::2],k*trig[:,1::2]
        x=np.einsum("iq,iqc->ic",trig,cv)
        dv=np.einsum("iq,iqc->ic",trig,ds)
        du=np.einsum("iq,iqc->ic",dt,cv)+T.turn(x)
        p,q,r,z=D.J[row].T
        outputs[0].append(p[:,None]*dv+q[:,None]*du)
        outputs[1].append(r[:,None]*dv+z[:,None]*du)
    return tuple(np.concatenate(col) for col in outputs)


def scan(D,dv,du):
    base=D.V0,D.U0
    q,j,k=S.legacy.quadratics(*base,dv,du)
    alphas=[0.,.0078125,.015625,.03125,.0625,.125,.25,.5,.75,1.,1.25]
    scores=[]
    for a in alphas:
        peak,sites=D.scores(q+a*(j+a*k))
        scores.append((peak,sites))
    return alphas,scores


def bind(o):
    H.augment_observer()
    # Add the true two-phase witness and all measured c218 peaks, even on a
    # different descendant of the same complete metric. Original grids remain.
    original=S.actual_field
    def field(args):
        z=original(args);old=z.grids
        def grids():
            out=old();t,u=out[-1]
            x=97517943931329135/4611686018427387904
            p=[(x,(2*j+1)*np.pi/(6*2048)) for j in (302,598)]
            p+=[(.025806652806652806,5.8962268213832765),(.02683298969072165,.41118274931924237),
                (.027550515463917524,.43087170895625576),(.026041666666666664,3.7964058249424304),
                (.004106330935251799,.4902795877032853),(.004506632016632016,.49317108911071517)]
            a,b=np.array([(v+dv,w+dw) for v,w in p for dv in (0.,.00015,-.00015) for dw in (0.,.0008,-.0008)]).T
            out[-1]=(np.r_[t,a],np.r_[u,b])
            return out
        z.grids=grids;return z
    S.actual_field=field
    meta,inp,files,F=H.body_inputs(o.manifest,o.work)
    if meta["complete_fixed_metric"]!=FIXED or meta["frozen"]!=ORIGINAL or not F.mark_identical:
        raise ValueError("This actual full-space test requires the original 2d9 target, complete metric and identity mark")
    D=S.prod.independent_observer(F.clock)
    return meta,inp,files,F,D


def radial_tables(shape,br):
    shape.B=tuple(csr_matrix(br.radial(shape.t,shape.n,j)/shape.L**j) for j in range(3))
    return shape


def train(data,n,m,iterations,weight,damp):
    t=np.unique(np.r_[np.linspace(0,1,n+1),np.linspace(.00002,.18,113),T.HOT,.025806652806652806])
    nu=6*m+120
    u=(np.arange(nu)+.173)*2*np.pi/nu
    v,w=data.tensor(t,u)
    F=data.F
    g=np.concatenate([F.fixed(F.reference,F.ref,t[i:i+10]) for i in range(0,len(t),10)])
    tv,tw=np.zeros_like(v),np.zeros_like(w)
    tv[:,:,0]=np.sqrt(g[:,0,None]);tw[:,:,1]=np.sqrt(g[:,1,None])
    shape=radial_tables(T.Shapes(n,m,t,u,data.L),F.br)
    op=J.ActualJacobian(shape,T.Riesz(n,m,data.L),v,w,tv,tw,ratio=weight)
    cand,rec=op.solve(iterations,damp)
    T.emit("actual-original-frozen-radial-full-XYZ-Jacobian",complete_metric=FIXED,target=ORIGINAL,spatial_shape=list(cand.shape),**rec)
    return cand


def owned_geometry(data,delta):
    t=np.unique(np.r_[np.linspace(0,1,197),np.linspace(.000021,.16,74),T.HOT])
    u=(np.arange(513)+.27)*2*np.pi/513
    raw=C.S.complete(data,t,u)
    n,m=len(delta)+1,(delta.shape[1]-1)//2
    add=C.all_six(radial_tables(C.evaluation_shapes(n,m,t,u,data.L),data.F.br),delta)
    p,v,w,a,b,d=[x+y for x,y in zip(raw,add)]
    area=np.linalg.norm(np.cross(v,w),axis=-1);N=-np.cross(v,w)/area[...,None]
    E,B,G=T.dot(v,v),T.dot(v,w),T.dot(w,w);l,mm,nn=T.dot(N,a),T.dot(N,b),T.dot(N,d)
    av=(G*l-2*B*mm+E*nn)/(2*area**2)
    K=abs(av)+np.sqrt(np.maximum(0,av**2-(l*nn-mm**2)/area**2))
    s=dict(K=float(K.max()),area=float(area.min()),support=float(T.dot(N,p).min()),
           norm=float(np.linalg.norm(p,axis=-1).max()),mixed=float(np.hypot(np.hypot(p[:,:,0],p[:,:,1])+2.197,abs(p[:,:,2])+.233).max()),
           height=float(p[:,:,2].min()))
    return s["K"]<9.52 and s["support"]>.115 and s["norm"]<1.737 and s["mixed"]<3.590 and s["height"]>.348 and s["area"]>.05,s

def up(x):return np.nextafter(x,np.inf)
def down(x):return np.nextafter(x,-np.inf)


def odd_bounds(coef,length):
    n=len(coef)+1
    lo=np.pad(coef,((3,3),(0,0),(0,0)))
    hi=lo.copy();knots=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
    freq=1+np.r_[0,np.repeat(3*np.arange(1,(coef.shape[1]+1)//2),2)]
    out={}
    for order in range(3):
        val=np.maximum(abs(lo),abs(hi))
        for b in range(3-order):
            sums=np.zeros(len(val))
            weights=freq**b
            for j in range(len(weights)):
                for xyz in range(3):
                    sums=up(sums+up(val[:,j,xyz]*weights[j]))
            out[f"{order},{b}"]=float(sums.max())
        if order==2:break
        p=5-order;cnt=len(lo)-1
        den=knots[p+1:p+1+cnt]-knots[1:1+cnt]
        if np.min(den)<=0:raise ArithmeticError("Unexpected clamped derivative denominator")
        k0=down(down(p/up(den))/length)[:,None,None]
        k1=up(up(p/down(den))/length)[:,None,None]
        dl,dh=down(lo[1:]-hi[:-1]),up(hi[1:]-lo[:-1])
        lo=down(np.minimum(dl*k0,dl*k1));hi=up(np.maximum(dh*k0,dh*k1))
        knots=knots[1:-1]
    return out


def padded_source(cg,ordinary,padding,extra,executed):
    # Keep the original exact-nesting and R330 repair margin in every jet.
    # Add only the parity remainder of that particular coordinate derivative.
    prev=2e-12 if padding is None else padding
    table={(r,b):float(up(prev+extra[f"{r},{b}"])) for r in range(3) for b in range(3-r)}
    code=ordinary(cg,None)
    marker="        s=once(s,marker,injected+marker)"
    raw="lo(x-2e-12),hi(y+2e-12)"
    radii=repr(table)
    new=f"lo(x-({radii})[r,b]),hi(y+({radii})[r,b])"
    patch="    s=once(s,"+repr(raw)+","+repr(new)+")\n"
    out=cg.once(code,marker,"        injected+="+repr(patch)+"\n"+marker)
    compile(out,str(HERE/"3f95_strong_99958_current_geometry.py"),"exec")
    executed.append(({f"{r},{b}":v for (r,b),v in table.items()},hashlib.sha256(out.encode()).hexdigest()))
    return out


def verify_general(meta,inp,files,field,delta,given,folder):
    # The actual position is the exactly specified even center file plus
    # the explicit finite off-parity coefficients, on the same literal knots.
    base,sym=old_space(delta,field)
    odd=delta-sym
    with (folder/"odd.npz").open("xb") as f:np.savez_compressed(f,coefficients=odd,knots=np.linspace(0,1,field.nw+1))
    extra=odd_bounds(odd,field.L)
    p=folder/"center.npz"
    S.full.save_child(field,p,field.W+base,S.digest(inp.physical),S.digest(Path(__file__)),inp.nest_parent,S.nest)
    arm=H.mount.module("3f95_strong_reduced_arm_geometry",H.mount.BASE)
    spec,checks,_,_=H.mount.physical_binding(arm,S,meta,files,folder,None)
    H.mount.mount(arm,spec,checks)
    if spec["complete_metric_SHA256"]!=FIXED:raise ArithmeticError("Different complete shortened problem")
    gp=folder/"padded-center-geometry.json"
    previous=S.full.geometry_source;executed=[]
    S.full.geometry_source=lambda cg,padding=None:padded_source(cg,previous,padding,extra,executed)
    try:good=arm.certify(S,inp,p,gp)
    finally:S.full.geometry_source=previous
    record=json.loads(gp.read_text())
    if len(executed)!=1 or (record["remaining"]==0)!=good or record["overlapSHA"]!=S.digest(p):
        raise ArithmeticError("The six-jet normal neighborhood was not executed on the indicated center")
    table,source=executed[0]
    original_padding=record["additional_coordinate_padding"]
    required=2e-12 if original_padding is None else original_padding
    if any(table[k]!=float(up(required+extra[k])) for k in extra):
        raise ArithmeticError("The actual physical odd modes or exact-nesting margin differ")
    record.update(complete_odd_field_SHA256=S.digest(folder/"odd.npz"),extra_odd_jet_bounds=extra,
                  full_six_final_coordinate_padding=table,whole_six_padding_source_sha256=source)
    gp.write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
    identity=dict(fixed=FIXED,parent=meta["physical_sha"],center=S.digest(p),odd=S.digest(folder/"odd.npz"),
                  mark=meta["chart_sha"],base_family=arm.family_id(S,inp,p),analysis_source=S.digest(Path(__file__)))
    result=dict(complete_family=T.identifier(identity),position_identity=identity,odd_coordinate_bounds=extra,
                whole_geometry=good,shape_proof=S.digest(gp),sampled=given)
    (folder/"selected-complete-physical-family.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return result


def run(o):
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(o.manifest,None)
    meta,inp,files,F,D=bind(o)
    field=F.clock
    n,m=field.nw,field.M
    direction=train(data,n,m,o.iterations,o.weight,o.damp)
    old,kept=old_space(direction,field)
    anti=direction-kept
    # A direct weak symmetry breaking proposal competes on the same physical
    # grids. Both parities are genuinely free in the full fitted direction.
    test_idx=np.linspace(0,len(D.t)-1,71,dtype=int)
    a,b=heterogeneous(D,kept,test_idx);c,d=D.delta(old,test_idx)
    check=max(np.max(abs(a-c)),np.max(abs(b-d)))
    if check>1e-11:raise ArithmeticError(("Full and projected physical coefficient evaluators disagree",check))
    T.emit("full-physical-basis-symmetric-subspace-independent-check",actual_pairing=check,
           even_norm=float(np.linalg.norm(kept)),antisymmetric_norm=float(np.linalg.norm(anti)),degrees=int(direction.size))
    candidates=[]
    for name,q in (("all-XYZ-parities",direction),("exact-symmetric-subspace",kept)):
        if name=="exact-symmetric-subspace":
            dv,du=D.delta(old)
        else:
            dv,du=heterogeneous(D,q,np.arange(len(D.t)))
        alphas,scores=scan(D,dv,du)
        initial=np.array(scores[0][0])
        for a,(score,sites) in zip(alphas[1:],scores[1:],strict=True):
            if max(score)<max(initial)-2e-14 and score[0]<initial[0]-2e-14:
                candidates.append((max(score),a,name,q,score))
        T.emit("true-full-space-static-grid-pricing",kind=name,all_before=initial.tolist(),
               best_union=min(max(s[0]) for s in scores),all_rays=[[a,v[0]] for a,v in zip(alphas,scores,strict=True)])
    for idx,(_,alpha,name,cand,est) in enumerate(sorted(candidates,key=lambda v:v[0])):
        if idx>=8:break
        trial=alpha*cand;base,kept=old_space(trial,field);odd=trial-kept
        ev,eu=D.delta((field.W+base)-field.W)
        if np.any(odd):
            av,au=heterogeneous(D,odd,np.arange(len(D.t)));ev=ev+av;eu=eu+au
        scored,at=D.scores(S.legacy.components(D.V0+ev,D.U0+eu))
        margin=S.nest.spectral_roundoff(D,inp.rational_bounds,max(initial))
        if max(scored)+2*margin>=max(initial) or scored[0]+2*margin>=initial[0]:continue
        # Include addition-rounding in the actual position used for display.
        rounded=old_space(trial,field)[1].copy()
        difference=(field.W+base)-field.W
        for j,(axis,k) in enumerate(field.desc):
            ix=0 if k==0 else 2*(k//3)-(0 if axis==1 else 1)
            rounded[:,ix,axis]=difference[:,j]
        ok,geom=owned_geometry(data,rounded+odd)
        if not ok:continue
        folder=o.work/f"candidate-{idx}";folder.mkdir()
        proof=verify_general(meta,inp,files,field,trial,dict(peaks=scored,sites=at,geometry=geom),folder)
        T.emit("actual-full-XYZ-candidate-with-its-own-geometry",kind=name,alpha=alpha,**proof)
        if proof["whole_geometry"]:break


def fixture():
    b=H.R.mod("3f95_short_bridge")
    n,m=24,7;L=1.23
    rng=np.random.default_rng(81)
    co=rng.normal(size=(n-1,1+2*m,3))*1e-4
    t=np.array([.02,.15,.36,.77,.983]);u=np.array([.03,.36,.8,1.7,.54])
    D=NS(t=t,ph=u,J=rng.normal(size=(len(t),4)))
    knots=np.linspace(0,1,n+1)
    D.lo=np.clip(np.searchsorted(knots,t,side="right")-4,0,n-7)
    ids=D.lo[:,None]+np.arange(6)
    D.r=np.take_along_axis(b.radial(t,n,0),ids,1)
    D.dr=np.take_along_axis(b.radial(t,n,1)/L,ids,1)
    v,w=heterogeneous(D,co,np.arange(len(t)))
    c=C.evaluation_shapes(n,m,t,u,L)
    # evaluation_shapes assumes uniform angles when sufficiently numerous;
    # this deliberately sparse irregular fixture uses its direct Fourier branch.
    c=radial_tables(c,b)
    native=c.jets(co)
    vv,ww=native[0][np.arange(len(t)),np.arange(len(t))],native[1][np.arange(len(t)),np.arange(len(t))]
    p,q,h,z=D.J.T
    err=max(np.max(abs(v-p[:,None]*vv-q[:,None]*ww)),np.max(abs(w-h[:,None]*vv-z[:,None]*ww)))
    F=NS(W=np.zeros((n-1,len(H.R.desc(m)))),desc=H.R.desc(m))
    _,sym=old_space(co,F);odd=co-sym
    bounds=odd_bounds(odd,L)
    jets=C.all_six(c,odd)
    keys=("0,0","1,0","0,1","2,0","1,1","0,2")
    if err>2e-12 or any(np.linalg.norm(val,axis=-1).max()>bounds[key] for key,val in zip(keys,jets,strict=True)):
        raise ArithmeticError(("Full angle, radial Jacobian or directed odd radius failed",err,bounds))
    built=[]
    compiled=padded_source(S.prod.cg,S.full.geometry_source,3e-12,bounds,built)
    if len(built)!=1 or any(built[0][0][key]<=bounds[key] for key in keys):
        raise ArithmeticError("Missing one of the six outward position or derivative radii")
    T.emit("full-odd-and-even-physical-basis-fixture",marked_tangent_error=err,bounds=bounds,assembled= built[0])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fixture",action="store_true");p.add_argument("--manifest",type=Path);p.add_argument("--work",type=Path)
    p.add_argument("--iterations",type=int,default=430);p.add_argument("--weight",type=float,default=16.)
    p.add_argument("--damp",type=float,default=.004)
    o=p.parse_args()
    if o.fixture:fixture()
    elif o.manifest and o.work:run(o)
    else:p.error("Supply a literal complete 2d9 parent manifest and output directory")
