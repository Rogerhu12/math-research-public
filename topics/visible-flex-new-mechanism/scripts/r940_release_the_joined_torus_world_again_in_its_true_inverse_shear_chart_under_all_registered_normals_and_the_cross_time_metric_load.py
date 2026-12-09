"""Move the actually joined torus under its genuine inverse marking and its material phase-pair metric stresses."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from flint import arb,ctx
import r940_recenter_the_actual_affine_torus_at_its_certified_material_normals_and_price_each_rolling_chord_against_one_free_metric as previous_solver
import r940_compose_the_actual_two_anchor_material_shears_with_the_returned_recentered_worlds_and_measure_the_complete_pairwise_metric_floor as join
import r940_certify_the_remaining_middle_material_two_jets_of_the_affine_torus_and_test_all_ordered_normal_chords as full
import r940_tighten_the_unresolved_affine_torus_chords_with_the_normal_of_the_true_parallel_level_and_the_small_registered_material_correction as sharp

parent=previous_solver.parent;distributed=parent.distributed;common=parent.common;previous=parent.previous
NREG,SLOTS=135,138
AffineJet,AffineRows=parent.AffineJet,parent.AffineRows
direction_rows=parent.direction_rows
core=full.core;old=full.old;exact=full.exact;shear=join.shear;transfer=full.transfer
one=exact.unique
OUT="whole-physical-successor-of-the-two-marked-periodic-shears-and-two-real-affine-shape-steps"
single=OUT
R=Q(191,200);PAIR_WEIGHT=.65
def spline(C,x,y):
    a=core.cardinal_jet(x,shear.NX);b=core.cardinal_jet(y,shear.NY)
    return sum(v*w*old.A(C[i*shear.NY+j]) for i,v in a for j,w in b)
def inverse_component(w,other,C,axis,slope):
    # y+V(x,y) and x+U(x,y) are real degree-one lifts. The mean-value
    # enclosure applies to every parameter value and uses the global monotonicity.
    xx=float(w.a[0].mid());o=float(other.a[0].mid())
    c=np.array(list(map(float,C)))
    for _ in range(12):
        z=np.array([[xx,o] if axis==0 else [o,xx]])
        b=shear.tensor.fit.spline_all(z,shear.NX,shear.NY)
        delta=(xx+float((b[0]@c)[0])-float(w.a[0].mid()))/(1+float((b[axis+1]@c)[0]))
        xx-=delta
        if abs(delta)<1e-15:break
    v=core.Jet.lift(old.A(exact.exact(xx)))
    oth=core.Jet.lift(other.a[0]);zero=core.Jet.lift(arb(0))
    S=spline(C,v,oth) if axis==0 else spline(C,oth,v)
    radius=(abs(v.a[0]+S.a[0]-w.a[0])/old.A(slope)).upper()
    center=v.a[0]+arb(0,radius)
    X=core.Jet([center if axis==0 else other.a[0],arb(1),arb(0),arb(0),arb(0),arb(0)])
    Y=core.Jet([other.a[0] if axis==0 else center,arb(0),arb(1),arb(0),arb(0),arb(0)])
    ev=spline(C,X,Y);der=ev.a[1:3];H=[[ev.a[3],ev.a[4]],[ev.a[4],ev.a[5]]];g=der[axis]+1
    if not g>0:raise ArithmeticError("the local interval derivative cannot be inverted")
    first=[(w.a[j]-der[1-axis]*other.a[j])/g for j in (1,2)]
    pairs=[[first[k],other.a[k+1]] if axis==0 else [other.a[k+1],first[k]] for k in range(2)]
    second=[]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
        rhs=w.a[k]-der[1-axis]*other.a[k]-sum(pairs[i][h]*H[h][v]*pairs[j][v] for h in range(2) for v in range(2))
        second.append(rhs/g)
    return core.Jet([center,*first,*second])
def inverse_material(z,C,bounds):
    y=inverse_component(z[1],z[0],C[:,1],1,bounds[1])
    x=inverse_component(z[0],y,C[:,0],0,bounds[0])
    return [x,y]

class NewContacts(previous_solver.ConfirmedNormals):
    def __init__(self,bank,layers,co,marks):
        self.core=core;self.sites=[];self.points=[];self.normals=[]
        anchors=shear.TwoAnchors(marks)
        full_c=anchors.M@np.vectorize(exact.exact,otypes=[object])(co[6])
        bounds=anchors.positive(co)
        if min(bounds)<=0:raise ArithmeticError("the global inverse chart or its source is missing")
        conditioned=json.loads(one("conditioned-normals-and-remaining-rolling-chords-on-the-actual-G2-affine-torus.json").read_text())
        for entry in bank["sources"]:
            n=entry['label'];W=full.arr(entry['physical_six']);z=[core.Jet(row) for row in full.arr(entry['registered_material_twojet'])]
            W[0],normal=full.arr(conditioned['conditioned_positions_and_normals'][str(n)])
            original_basis=[(i*9+j,x*y) for i,x in core.cardinal_jet(z[0],15) for j,y in core.cardinal_jet(z[1],9)]
            for layer in layers:
                normal=self.change_normal(W,normal,original_basis,layer)
                W=previous_solver.move_six([(n,original_basis,W)],layer)[0][2]
            inverse=inverse_material(z,full_c,bounds)
            basis=[(i*9+j,x*y) for i,x in core.cardinal_jet(inverse[0],15) for j,y in core.cardinal_jet(inverse[1],9)]
            self.sites.append((n,basis,W));self.points.append((basis,W[0]));self.normals.append(normal)
        if [s[0] for s in self.sites]!=list(range(123)):raise ArithmeticError("the material positions do not have the required indexing")
    def change_normal(self,W,n,b,co):
        A=previous_solver.aballmat(co[6,NREG:]);C=previous_solver.aballmat(co[6,:NREG])
        for i in range(3):A[i][i]+=1
        T=sharp.matrix_product(W[1:3],A)
        D=[previous_solver.values(b,C,i) for i in (1,2)]
        V=sharp.normal_correction(T,D)
        return sharp.unit(sharp.row_product(sharp.row_product(n,sharp.cof(A)),sharp.cof(V)))
    def price(self,co):
        out=parent.CertifiedMiddleContacts.price(self,co)
        cand=previous_solver.move_six(self.sites,co)
        normals=[self.change_normal(w,nn,b,co) for (i,b,w),nn in zip(self.sites,self.normals,strict=True)]
        best=arb(0);worst=arb(0);wi=None;strict=[];covered=0
        for (i,b,w),n in zip(cand,normals,strict=True):
            for j,c,row in cand:
                if i==j:continue
                d=[y-x for x,y in zip(w[0],row[0])]
                dd=core.dot(d,d)
                if not dd>0:raise ArithmeticError(("two registered materials remain indistinguishable",i,j))
                rate=2*old.A(R)*abs(core.dot(n,d))/dd
                if rate.lower()>best:best=rate.lower();wi=(i,j)
                worst=max(worst,rate.upper())
                if rate<1:covered+=1
                elif rate>1:strict.append((i,j))
        out.update(rolling_ratio_lower=str(parent.lower(best)),rolling_ratio_upper=str(parent.upper(worst)),
            rolling_pairs=len(cand)*(len(cand)-1),strictly_covered=covered,strict_rolling_exclusions=strict,lower_witness=wi,
            geometry_lower_max=str(max(Q(out['lower_max']),parent.lower(best))))
        return out
    def rolling_rows(self,system):
        return super().rolling_rows(system)
class TwoChartsBudget:
    def __init__(self,base,layers):
        self.base=base;self.guides=base.guides;self.margin=base.margin
        original=previous_solver.stage_set(layers)
        self.on=[previous_solver.combine(original,k) for k in (0,-1)]
    def price(self,co):
        M=previous_solver.qarray(co)
        products=[];controls=[];new=[];norm=[]
        for a,k in zip(self.on,(0,-1)):
            A=np.eye(3,dtype=int)+M[k,NREG:];combined=(np.eye(3,dtype=int)+a[NREG:])@A-np.eye(3,dtype=int)
            products.append(previous_solver.aballmat(combined));controls.append((a[:NREG]@A).tolist());new.append(M[k,:NREG].tolist())
            norm.append(parent.magnitude([old.A(x) for x in combined.flat]))
        B=self.base
        radial=arb(0)
        for u,h,eta in B.unit:
            dv=parent.row_vector(u,products[0])
            radial=max(radial,(h*(parent.magnitude([p+q for p,q in zip(u,dv)])+eta*norm[0])).upper())
        osc=[exact.control_diameter(controls[i])+exact.control_diameter(new[i]) for i in (0,1)]
        diameter=parent.upper(radial+(1+norm[0])*B.margin+old.A(osc[0]))
        lengths=[]
        for j in (0,1):
            v=B.chords[j];aff=parent.row_vector(v,products[j]);aa,bb=exact.value(controls[j],B.labels,15,9)
            cc,dd=exact.value(new[j],B.labels,15,9)
            lengths.append(parent.magnitude([y+b+old.A(f-e+h-g) for y,b,e,f,g,h in zip(v,aff,aa,bb,cc,dd)]))
        motion=parent.lower(max((lengths[1]-lengths[0]).lower(),(lengths[0]-lengths[1]).lower())/2)
        terminal=(1-norm[1])*B.terminal_lower-old.A(osc[1])
        image=parent.lower((terminal-old.A(diameter))/2)
        positive=max(sum(x*x for x in M[k,NREG:].flat) for k in range(len(M)))<1
        return dict(global_D0_upper=str(diameter),global_material_motion_lower=str(motion),global_image_motion_lower=str(image),
           certified=bool(positive and diameter<=Q(191,20) and motion>=3*diameter/10 and image>0),
           affine_time_positive=positive,spatial_control_argument="separate old and new registered hulls")

class PairLoads:
    def __init__(self,W,model):
        G=join.gram(W);self.pairs=[];vals=[];vectors=[]
        for p in range(G.shape[1]):
            f=G[:,p];d=join.det(f);a=f[:,0,0];b=f[:,0,1];c=f[:,1,1]
            q=a[:,None]*c[None,:]+c[:,None]*a[None,:]-2*b[:,None]*b[None,:]
            ratio=(q+np.sqrt(np.maximum(0,q*q-4*d[:,None]*d[None,:])))/(2*d[:,None])
            i,j=np.unravel_index(ratio.argmax(),ratio.shape)
            self.pairs.append((i,j));vector=eigh(f[j],f[i])[1][:,-1]
            vectors.append(vector);vals.append(.5*np.log(ratio[i,j]))
        self.index=np.array(self.pairs);self.p=np.arange(len(vectors));self.v=np.array(vectors)
        self.rate=np.asarray(vals);w=np.exp((self.rate-self.rate.max())/.009);self.w=w/w.sum()
        a=np.zeros_like(W[:,:,1:3])
        for col,sign in ((0,-1),(1,1)):
            t=self.index[:,col]
            T=W[t,self.p,1:3];u=np.einsum('pi,pic->pc',self.v,T)
            l=np.sum(u*u,axis=1)
            a[t,self.p]+=sign*(self.w/l)[:,None,None]*(self.v[:,:,None]*u[:,None,:])
        tload=sum(model.B[k+1].T@a[:,:,k].transpose(1,0,2).reshape(len(model.L),-1) for k in range(2))
        local=np.einsum('tk,ptd->kpd',model.W,tload.reshape(NREG,len(model.W),3),optimize=True)
        affine=np.einsum('tpdc,tpde->tce',W[:,:,1:3],a,optimize=True)
        affine=np.einsum('tk,tce->kce',model.W,affine,optimize=True)
        self.load=np.r_[np.concatenate((local,affine),axis=1).ravel(),np.zeros(model.nvars-model.nd)]
        rng=np.random.default_rng(72531);vec=rng.uniform(-1,1,size=model.nvars)
        co,_=model.parts(vec);dw=model.spatial(co);ds=2e-6
        self.err=float(abs((self.value(W+ds*dw)-self.value(W-ds*dw))/(2*ds)-self.load@vec))
        if self.err>2e-7:raise ArithmeticError(("cross-time material load",self.err))
    def value(self,W):
        mag=[]
        for k in (0,1):
            ray=np.einsum('pi,pic->pc',self.v,W[self.index[:,k],self.p,1:3])
            mag.append(np.sum(ray*ray,axis=1))
        return .5*float(self.w@np.log(mag[1]/mag[0]))

def run():
    ctx.prec=166;common.R,common.D=.955,9.55
    joined=json.loads(one(join.OUT+".json").read_text());j=np.load(one(join.OUT+".npz"))
    g=np.load(one(parent.OUTPUT+".npz"));ep=json.loads(one("two-actual-material-updates-directed-endpoint-motion.json").read_text())
    d=json.loads(one("true-initial-difference-body-directional-cover.json").read_text())
    w,h,z,t=j["final_six"],j["final_common_two"],j["material"],j["phases"]
    if joined['selected_stage']!=2 or w.shape!=(121,1612,6,3):raise ValueError("only the selected two-step composed actual torus is admitted")
    layers=list(j["physical_layers"]);cc=j["material_shear_coefficients"];co=g["physical_material_coefficients"]
    data=json.loads(one(full.NAME+".json").read_text())
    with np.load(one("post-interval-contact-torus-continuation.npz")) as e,np.load(one(full.F+".npz")) as f:
        ls=[*e["extra_world_layers"],*f["extra_world_layers"]]
    labels,chords=parent.actual_chords(ep,ls);C=transfer.sum_controls(ls,-1)
    end=max(Q(ep['terminal_diameter_lower'])-exact.control_diameter(C),parent.lower(parent.magnitude(chords[1])))
    orig=parent.EndpointBudget(d['directions'],Q(d['ambient_margin']),d['unit'],labels,chords,end)
    budget=TwoChartsBudget(orig,[co,*layers])
    contacts=NewContacts(data,layers,cc,z[:2])
    initial=budget.price(np.zeros_like(co))
    if initial['global_D0_upper']!=joined['results'][1]['selected_directed_physical_endpoints']['global_D0_upper']:
        raise ArithmeticError("the physical directional diameter did not survive the marked change of coordinates")
    reference=AffineJet(w,h[:,0],z,t)
    pair=PairLoads(w,reference)
    start=contacts.price(np.zeros_like(co))
    print("TRUE JOINED PARENT",json.dumps(dict(endpoints=initial,normals=start,pair_fd=pair.err,pair_weighted=pair.value(w))),flush=True)
    step=inspect_optimization()
    scope=dict(previous_solver.__dict__,single=OUT,PAIR_WEIGHT=PAIR_WEIGHT,pair=pair)
    exec(step,scope)
    checks=scope['optimize'](w,h,z,t,budget,contacts)
    saved=json.loads(Path(OUT+".json").read_text())
    updated=dict(source=48233595510,source_shape=48231774356,source_material=48230976636,original_pair_witness_count=len(pair.w),
            original_maximum_two_time_half_log=float(pair.rate.max()),phase_pair_gradient_error=pair.err,source_registered_intervals=start,
            precomposed_inverse_marking=True,original_endpoints=initial,rms_load_checks=checks,strict_continuous_reach_or_ppm=False)
    if saved["best"] is not None:
        W=np.load(OUT+".npz")["final_six"]
        updated["actual_endpoint_pairwise_floor"]=join.pair_floor(join.gram(W),W)
    saved.update(updated)
    Path(OUT+".json").write_text(json.dumps(saved,indent=2))
    print("JOINED RESULT "+json.dumps(dict(best=saved["best"],pair_floor=updated.get("actual_endpoint_pairwise_floor"),
       source_pair=updated["original_maximum_two_time_half_log"],pair_fd=pair.err,registered_rows=contacts.rolling_row_count)),flush=True)

def inspect_optimization():
    text=getsource(previous_solver.optimize)
    def rep(a,b):
        nonlocal text
        text=distributed.replace_once(text,a,b)
    rep("rows.distributed_gradient=distributed.WEIGHT*g","rows.distributed_gradient=distributed.WEIGHT*g+PAIR_WEIGHT*pair.load")
    rep('p["distributed_rms"]=distributed.rms(logs,weight)','p["distributed_rms"]=distributed.rms(logs,weight);p["supported_phase_pair_functional"]=pair.value(y)')
    rep('score=(price["geometry_deficit"],price["log"]+WEIGHT*price["distributed_rms"])',
        'score=(price["geometry_deficit"],price["log"]+WEIGHT*price["distributed_rms"]+PAIR_WEIGHT*price["supported_phase_pair_functional"])')
    rep('score=(price["log"]+WEIGHT*price["distributed_rms"],price["geometry_deficit"])',
        'score=(price["log"]+WEIGHT*price["distributed_rms"]+PAIR_WEIGHT*price["supported_phase_pair_functional"],price["geometry_deficit"])')
    rep('OUTPUT=OUTPUT,WEIGHT=distributed.WEIGHT','OUTPUT=OUTPUT,WEIGHT=distributed.WEIGHT,PAIR_WEIGHT=PAIR_WEIGHT')
    return text

if __name__=="__main__":
    run()
