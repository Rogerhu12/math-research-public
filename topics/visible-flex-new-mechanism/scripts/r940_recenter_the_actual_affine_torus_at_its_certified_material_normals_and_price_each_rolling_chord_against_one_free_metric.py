"""Recenter at the selected G2 world and include actual normal/point displacement rows."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from flint import arb,ctx

import r940_release_the_initial_torus_affine_shape_in_every_world_coordinate_under_a_complete_directional_diameter_bound as parent

common=parent.common
distributed=parent.distributed
previous=parent.previous
transfer=parent.transfer
NREG,SLOTS=135,138
AffineJet,AffineRows=parent.AffineJet,parent.AffineRows
direction_rows=parent.direction_rows
single="one-recentered-world-under-the-actual-enclosed-normal-and-chord-conditions"
OUTPUT="recentered-affine-worlds-under-the-genuine-middle-registered-normal-and-rolling-chords"
R=Q(191,200)

def rational(x):
    return x if isinstance(x,Q) else parent.rational(x)
def qarray(a):
    return np.vectorize(rational,otypes=[object])(a)
def aballmat(a):
    return [[parent.bound(rational(v)) for v in row] for row in a]
def addv(a,b):
    return [v+w for v,w in zip(a,b,strict=True)]
def scale_xyz(x,mat,field):
    return [v+w+f for v,w,f in zip(x,parent.row_vector(x,mat),field,strict=True)]
def values(basis,controls,k):
    return [sum(weight.a[k]*controls[i][axis] for i,weight in basis) for axis in range(3)]
def move_six(sites,co):
    M=aballmat(co[6,NREG:]);C=aballmat(co[6,:NREG])
    return [(n,b,[scale_xyz(row,M,values(b,C,k)) for k,row in enumerate(w)]) for n,b,w in sites]
def stage_set(layers):
    return [qarray(a) for a in layers]
def combine(layers,k):
    # At endpoints (and at any shared time knot) this is the exact composed affine shape and local displacement.
    c=np.zeros((SLOTS,3),object)
    for full in layers:
        a=full[k];c=c+c@a[NREG:]+a
    return c

class Budget:
    def __init__(self,base,layers):
        self.base=base;self.layers=stage_set(layers);self.guides=base.guides;self.margin=base.margin
    def price(self,co):
        layers=[*self.layers,qarray(co)]
        eq=np.zeros((13,SLOTS,3),object)
        for k in (0,-1):eq[k]=combine(layers,k)
        # The existing endpoint budget is written for binary control numbers.
        # Evaluate the same proof with the composite coefficients as exact Fractions.
        scope=dict(parent.__dict__,rational=rational,ball_matrix=aballmat)
        src=getsource(parent.EndpointBudget.price)
        from textwrap import dedent
        src=dedent(src)
        src=src.replace("matrices=[np.linalg.norm(mat) for mat in co[:,NREG:]]",
            "matrices=[np.linalg.norm(np.asarray(mat,float)) for mat in co[:,NREG:]]")
        exec(src,scope)
        out=scope['price'](self.base,eq)
        envelope=max(sum(x*x for x in l[k,NREG:].flat) for l in layers for k in range(13))
        out['all_affine_factors_positive_by_frobenius']=bool(envelope<1)
        out['certified']=bool(out['certified'] and envelope<1)
        out['largest_individual_affine_frobenius_squared_upper']=str(envelope)
        return out

class ConfirmedNormals(parent.CertifiedMiddleContacts):
    def __init__(self,latest,earlier,layers):
        super().__init__(latest)
        old=self.core.old
        base=json.loads(previous.one("interval-middle-phase-world-chords-and-all-normal-cones.json").read_text())
        if len(base['all_world_boxes'])!=123 or base['source']!=48216376570:raise ValueError("unrecognized registered chord source")
        # Earlier E plus F are additive in registered material coordinates on the raw D world.
        additive=transfer.sum_controls([*earlier,*latest],6)
        self.points=[]
        for a,b in zip(base['all_world_boxes'],base['material_boxes'],strict=True):
            z=[old.ball_from_ints(*pair) for pair in b]
            zj=[self.core.Jet.lift(v) for v in z]
            basis=[(i*9+j,x*y) for i,x in self.core.cardinal_jet(zj[0],15) for j,y in self.core.cardinal_jet(zj[1],9)]
            x0=[old.ball_from_ints(*pair) for pair in a]
            x=addv(x0,old.interval_value(additive,z,15,9))
            self.points.append((basis,x))
        for layer in layers:
            self.sites=move_six(self.sites,layer)
            M=aballmat(layer[6,NREG:]);C=aballmat(layer[6,:NREG])
            self.points=[(b,scale_xyz(x,M,values(b,C,0))) for b,x in self.points]
        for n,b,w in self.sites:
            if not all(x.overlaps(y) for x,y in zip(w[0],self.points[n][1],strict=True)):raise ArithmeticError(("registered point and normal refer to different materials",n))
    def rolling_rows(self,system):
        allrows=[];rhs=[];names=[];records=[]
        to_float=lambda v:np.array([float(x.mid()) for x in v])
        allpoints=np.stack([to_float(x) for _,x in self.points])
        for n,basis,w in self.sites:
            W=np.stack([to_float(row) for row in w])
            T=W[1:3];G=T@T.T
            normal=np.cross(*T);normal/=np.linalg.norm(normal)
            d=allpoints-W[0]
            dd=np.einsum('ij,ij->i',d,d)
            if np.any(np.delete(dd,n)<=1.e-16):raise ArithmeticError(("duplicate registered points",n))
            dd[n]=1
            rate=2*float(R)*(d@normal)/dd;rate[n]=0
            nearest=np.argsort(-abs(rate),kind="stable")[:10]
            directions=np.array([j for j in np.unique(np.r_[nearest,np.flatnonzero(abs(rate)>.92)]) if j!=n and dd[j]<9.])
            for j in directions:
                sign=1 if rate[j]>=0 else -1
                factor=sign*2*float(R)/dd[j]
                load=factor*(normal-2*(normal@d[j])*d[j]/dd[j])
                Tload=-factor*np.outer(np.linalg.solve(G,T@d[j]),normal)
                coeff=np.zeros((SLOTS,3))
                for k,b in self.points[j][0]:coeff[k]+=float(b.a[0].mid())*load
                for k,b in basis:coeff[k]+= -float(b.a[0].mid())*load+float(b.a[1].mid())*Tload[0]+float(b.a[2].mid())*Tload[1]
                coeff[NREG:]=np.outer(d[j],load)+T.T@Tload
                q=sparse.lil_matrix((1,system.nvar+2))
                q[0,6*SLOTS*3:7*SLOTS*3]=coeff.ravel();q[0,system.nvar]=-1
                allrows.append(q.tocsr());rhs.append(1-abs(rate[j]));names.append(("true_chord_ratio",n,int(j),sign))
                if len(records)<2:
                    rng=np.random.default_rng(4304+len(records));probe=rng.normal(size=coeff.shape)*.002
                    local=lambda b,k:sum(float(h.a[k].mid())*probe[i] for i,h in b)
                    dv=d[j]@probe[NREG:]+local(self.points[j][0],0)-local(basis,0)
                    dt=T@probe[NREG:]+np.stack([local(basis,1),local(basis,2)])
                    def fun(s):
                        TT=T+s*dt;nn=np.cross(*TT);nn/=np.linalg.norm(nn);vv=d[j]+s*dv
                        return sign*2*float(R)*(nn@vv)/(vv@vv)
                    e=1e-5
                    if abs((fun(e)-fun(-e))/(2*e)-np.sum(coeff*probe))>3e-6:raise ArithmeticError("the actual signed-chord load failed the perturbation check")
                    records.append((n,int(j)))
        self.rolling_row_count=len(names)
        return sparse.vstack(allrows,format="csc"),np.asarray(rhs),names
    def price(self,co):
        if not np.any(co) and hasattr(self,"known_zero"):return self.known_zero
        out=super().price(co)
        v=move_six(self.sites,co)
        M=aballmat(co[6,NREG:]);C=aballmat(co[6,:NREG])
        pts=[scale_xyz(x,M,values(b,C,0)) for b,x in self.points]
        low=arb(0);high=arb(0);unpriced=[];which=None;past=[];count=0
        for n,b,w in v:
            nn=self.core.cross(w[1],w[2]);length=parent.magnitude(nn)
            if not length>0:raise ArithmeticError(("normal interval rank",n))
            normal=[q/length for q in nn]
            for j,p in enumerate(pts):
                if j==n:continue
                d=[q-u for q,u in zip(p,w[0],strict=True)]
                dd=self.core.dot(d,d)
                if not dd>0:
                    unpriced.append((n,j));continue
                value=2*parent.bound(R)*abs(self.core.dot(normal,d))/dd
                count+=1
                if value.lower()>low:
                    low=value.lower();which=(n,j)
                high=max(high,value.upper())
                if value>1:past.append((n,j))
        out.update(rolling_pairs=count,possible_pairs=len(self.sites)*(len(pts)-1),
              rolling_ratio_lower=str(parent.lower(low)),rolling_ratio_upper=str(parent.upper(high)),
              representative_lower_attainer=which,strict_rolling_exclusions=past,overlapping_boxes=unpriced)
        out["geometry_lower_max"]=str(max(Q(out['lower_max']),Q(out['rolling_ratio_lower'])))
        return out

initial_normal_receipt={"lower_max":"9961331167/10000000000","upper_max":"1998641771/2000000000","strict_working_exclusions":[],"verified_working_focal_at":[0,1,2,5,6,41,42,43,46,47,82,83,84,87,88],"materials":15,"rolling_pairs":1830,"possible_pairs":1830,"rolling_ratio_lower":"9923324389/10000000000","rolling_ratio_upper":"3551248659/2500000000","representative_lower_attainer":[2,33],"strict_rolling_exclusions":[],"overlapping_boxes":[],"geometry_lower_max":"9961331167/10000000000"}

def optimize(world,h,z,t,budget,strict_contacts):
    OUTPUT=single
    weight=distributed.quadrature(t,z)
    raw_solve=getsource(common.solve)
    def replace(a,b):
        nonlocal raw_solve
        raw_solve=distributed.replace_once(raw_solve,a,b)
    replace("n=system.nvar;N=n+2","n=system.nvar;N=n+2\n    coverage,upper=direction_rows(system,budget)\n    roll,rhs,roll_names=strict_contacts.rolling_rows(system);A=sparse.vstack((A,coverage,roll),format='csc');b=np.r_[b,upper,rhs]\n    tight_J,tight_h,tight_names=strict_contacts.pencils(system);J=sparse.vstack((J,tight_J),format='csc');h=np.r_[h,tight_h]")
    replace("    identity=sparse.eye(N,format=\"csc\")",
        "    bounds[:3*NREG]=np.minimum(bounds[:3*NREG],.00135)\n    identity=sparse.eye(N,format=\"csc\")")
    replace('    linear_names.append(("macro",))','    linear_names.append(("macro",))\n    linear_names.extend(("initial_affine_width_tangent",i) for i in range(len(upper)))\n    linear_names.extend(roll_names)\n    cone_names.extend(tight_names)')
    replace("q=np.zeros(N);q[col]=1.", "q=np.zeros(N);q[col]=1.\n        if col==-1:q[:n]+=system.distributed_gradient")
    replace("return x,dict(exact_linearized_epigraph_lower=certified",
        "return x,dict(exact_linearized_objective_lower=certified,objective=('geometry' if col==-2 else 'peak_plus_weighted_RMS_linearization')")
    solve_scope=dict(common.__dict__,budget=budget,direction_rows=direction_rows,NREG=NREG,strict_contacts=strict_contacts)
    exec(raw_solve,solve_scope)
    controlled=solve_scope["solve"]
    checks=[]
    def solve(rows,keys,p,scale):
        if not np.array_equal(rows.m.W[np.argmin(abs(t-.5))],np.eye(13)[6]) or rows.m.W.min()<0 or abs(rows.m.W.sum(axis=1)-1).max()>1e-13:
            raise ArithmeticError("the retained 13-knot time basis changed")
        if not hasattr(rows,"distributed_gradient"):
            g,fd=distributed.rms_jet(rows.m,weight);rows.distributed_gradient=distributed.WEIGHT*g
            checks.extend(fd)
        return controlled(rows,keys,p,scale)
    def assessed(m,y,logs):
        p,active=common.assess(m,y,logs)
        p["distributed_rms"]=distributed.rms(logs,weight)
        return p,active
    run_source=getsource(common.main)
    def exchange(a,b):
        nonlocal run_source
        run_source=distributed.replace_once(run_source,a,b)
    exchange("X,h,z=load_input();t=np.arange(97)/96","X,h,z,t=actual_input()")
    exchange("m=physics.material.JetTensor(","m=AffineJet(")
    exchange("rows=local.LocalRows(m);fd=local.verify(rows,R)","rows=AffineRows(m);fd=local.verify(rows,R)")
    exchange("origin,active=assess(m,X,m.R)","origin,active=assess(m,X,m.R)\n    origin[\'true_middle_focal\']=strict_contacts.price(np.zeros((13,SLOTS,3)));origin[\'geometry_deficit\']=max(origin[\'geometry_deficit\'],float(Q(origin[\'true_middle_focal\'][\'lower_max\']))-1)")
    exchange('price["log"]<origin["log"]+.048','price["log"]<origin["log"]+.012')
    exchange("held=97","held=len(t)")
    exchange('name="full-sparse-material-tensor-actual-97-phase-result"', 'name=OUTPUT')
    exchange("for alpha in (1.,.5,.25,.125,.0625,.03125):","for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):")
    exchange("co,hs=m.parts(alpha*d)","co,hs=m.parts(alpha*d)\n            price['directed_endpoints']=budget.price(co)\n            price['true_middle_focal']=strict_contacts.price(co)\n            price['geometry_deficit']=max(price['geometry_deficit'],float(Q(price['true_middle_focal']['geometry_lower_max']))-1)")
    exchange('score=(price["geometry_deficit"],price["log"])','score=(price["geometry_deficit"],price["log"]+WEIGHT*price["distributed_rms"])')
    exchange('score=(price["log"],price["geometry_deficit"])','score=(price["log"]+WEIGHT*price["distributed_rms"],price["geometry_deficit"])')
    exchange('if good and KR<=','if good and price["directed_endpoints"]["certified"] and KR<=')
    scope=dict(common.__dict__,actual_input=lambda:(world,h,z,t),AffineJet=AffineJet,AffineRows=AffineRows,SLOTS=SLOTS,solve=solve,
               budget=budget,assess=assessed,strict_contacts=strict_contacts,Q=Q,OUTPUT=OUTPUT,WEIGHT=distributed.WEIGHT)
    exec(run_source,scope)
    scope["main"]()
    return checks

def main():
    ctx.prec=164
    common.R,common.D=.955,9.55
    ep=json.loads(previous.one("two-actual-material-updates-directed-endpoint-motion.json").read_text())
    f=json.loads(previous.one(distributed.OUTPUT+".json").read_text())
    prev=json.loads(previous.one(parent.OUTPUT+".json").read_text())
    gbank=json.loads(previous.one("true-initial-difference-body-directional-cover.json").read_text())
    if not prev["complete"] or prev["best"]["turn"]!=1 or f["accepted_count"]!=3:
        raise ArithmeticError("the affinely moved physical parent or its original comparison is missing")
    with np.load(previous.one("post-interval-contact-torus-continuation.npz")) as e,np.load(previous.one(distributed.OUTPUT+".npz")) as b,np.load(previous.one(parent.OUTPUT+".npz")) as g:
        earlier=e['extra_world_layers'];latest=b['extra_world_layers'];co=g['physical_material_coefficients']
        world=g['final_six'];h=g['final_common_two'];z=g['material'];t=g['phase']
    if len(gbank['directions'])!=gbank['leaves'] or gbank['nodes']!=4*(gbank['nodes']-gbank['leaves'])+12:
        raise ArithmeticError("incomplete saved difference-body cover")
    allf=[*earlier,*latest];labels,chords=parent.actual_chords(ep,allf)
    end=transfer.sum_controls(allf,-1)
    terminal=max(Q(ep['terminal_diameter_lower'])-transfer.material.control_diameter(end),parent.lower(parent.magnitude(chords[1])))
    base=parent.EndpointBudget(gbank['directions'],Q(gbank['ambient_margin']),gbank['unit'],labels,chords,terminal)
    layers=[co];hsteps=[];history=[]
    initial=Budget(base,layers).price(np.zeros_like(co))
    for k in ('global_D0_upper','global_material_motion_lower','global_image_motion_lower'):
        if Q(initial[k])!=Q(prev['best']['directed_endpoints'][k]):raise ArithmeticError(("exact affine endpoint recomposition",k))
    def checkpoint(done):
        meta=dict(parent=48229319216,return_points=123,interval_normals=15,phase_count=len(t),material_count=len(z),comparison_freed=True,
            selected_parent_is_one_affine_increment=True,child_affine_layers=len(layers)-1,source_endpoints=initial,
            histories=history,complete=done,full_continuous_reach_or_common_metric_certified=False)
        Path(OUTPUT+".json").write_text(json.dumps(meta,indent=2))
        np.savez_compressed(OUTPUT+".tmp.npz",phases=t,material=z,final_six=world,final_common_two=h,
            extra_local_affine_layers=np.asarray(layers[1:]),extra_common_tensor_layers=np.asarray(hsteps))
        Path(OUTPUT+".tmp.npz").replace(OUTPUT+".npz")
    checkpoint(False)
    for stage in range(2):
        budget=Budget(base,layers)
        contacts=ConfirmedNormals(latest,earlier,layers)
        if stage==0:contacts.known_zero=initial_normal_receipt
        origin=contacts.price(np.zeros_like(co))
        print("DIRECTED ACTUAL NORMAL AND ROLLING START",stage,json.dumps(origin),flush=True)
        checks=optimize(world,h,z,t,budget,contacts)
        science=json.loads(Path(single+".json").read_text())
        if not science['complete']:raise ArithmeticError("incomplete recentered scientific stage")
        info=dict(stage=stage,origin=science['origin'],best=science['best'],derivative_checks=checks,
            actual_registered_rolling_rows=contacts.rolling_row_count,directed_before=origin,raw_attempts=science['attempts'])
        history.append(info)
        if science['best'] is None:
            checkpoint(True);break
        with np.load(single+".npz") as a:
            layers.append(a["physical_material_coefficients"])
            hsteps.append(a["shared_metric_coefficients"])
            world=a["final_six"];h=a["final_common_two"]
        print("NEW ACTUAL RECENTERED AFFINE TORUS",stage,science['best']['log'],science['best']['directed_endpoints'],flush=True)
        checkpoint(False)
    checkpoint(True)
    print("RESULT "+json.dumps(dict(real_successors=len(layers)-1,
        stages=[dict(start=h['origin'],end=h['best'],registered_rows=h['actual_registered_rolling_rows']) for h in history])),flush=True)

if __name__=="__main__":
    main()
