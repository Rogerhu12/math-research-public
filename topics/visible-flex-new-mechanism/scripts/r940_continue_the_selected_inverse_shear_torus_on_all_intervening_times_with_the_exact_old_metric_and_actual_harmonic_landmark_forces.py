"""Continue the selected physical torus, with every intervening time and both measured marked harmonic loads."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import r940_release_the_joined_torus_world_again_in_its_true_inverse_shear_chart_under_all_registered_normals_and_the_cross_time_metric_load as pre
import r940_rebuild_every_intervening_time_and_an_independent_spatial_grid_on_the_true_inverse_shear_torus_world as fine
import r940_keep_directional_torus_support_widths_joint_with_both_registered_control_hulls_under_every_actual_affine_update as directional
import r940_integrate_the_true_signed_distance_hessian_and_ambient_second_derivative_on_short_chords_of_the_joined_world as direct

old=pre.old;parent=pre.parent;one=pre.one;sharp=pre.sharp;previous=pre.previous_solver;join=pre.join;raw=join.raw
NREG=pre.NREG;core=pre.core;surface=raw.surface
OUT="expanded-time-world-and-common-metric-under-the-two-actual-harmonic-marked-position-forces"
HARM_WEIGHT=.55

def full_target(z):
    model=surface.Model()
    h=surface.complete_target_jet(model,z)
    def correction(g,co):return surface.metric_correction(g,z,co.reshape(9,6,3),True)
    with np.load(one("true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz")) as c:
        h=correction(h,c['shared_metric_coefficients'])
    with np.load(Path("actual-first-full-tensor-step")/"full-sparse-material-tensor-actual-97-phase-result.npz") as c:
        h=correction(h,c['shared_metric_coefficients'])
    for tag in ("post-interval-contact-torus-continuation",join.shear.DISTRIBUTED):
        with np.load(one(tag+".npz")) as c:
            for co in c['extra_common_tensor_layers']:h=correction(h,co)
    with np.load(one(join.shear.PARENT+".npz")) as g:
        h=correction(h,g['shared_metric_coefficients'])
    with np.load(one(join.OUT+".npz")) as j:
        stage=h.copy()
        for co in j['shared_metric_layers']:stage=correction(stage,co)
        u=float(j['comparison_blend'])
        h=(1-u)*h+u*stage
    with np.load(one(pre.OUT+".npz")) as b:
        return correction(h,b['shared_metric_coefficients'])

class LayeredBudget(pre.TwoChartsBudget):
    def __init__(self,base,before,after):
        super().__init__(base,before)
        self.after=previous.stage_set(after)
    def price(self,co):
        M=previous.qarray(co);recent=[*self.after,M]
        products=[];controls=[];new=[];norm=[]
        for old_data,k in zip(self.on,(0,-1)):
            B=np.eye(3,dtype=int)+old_data[NREG:];ca=old_data[:NREG].copy();cb=np.zeros_like(ca)
            for layer in recent:
                a=np.eye(3,dtype=int)+layer[k,NREG:]
                B=B@a;ca=ca@a;cb=cb@a+layer[k,:NREG]
            delta=B-np.eye(3,dtype=int)
            products.append(previous.aballmat(delta));controls.append(ca.tolist());new.append(cb.tolist())
            norm.append(parent.magnitude([old.A(x) for x in delta.flat]))
        B=self.base;radial=arb(0)
        for u,h,eta in B.unit:
            dv=parent.row_vector(u,products[0])
            radial=max(radial,(h*(parent.magnitude([p+q for p,q in zip(u,dv)])+eta*norm[0])).upper())
        osc=[pre.exact.control_diameter(controls[i])+pre.exact.control_diameter(new[i]) for i in (0,1)]
        record=directional.price(B,products[0],controls[0],new[0],osc[0],norm[0],core,parent,old)
        diameter=record["upper"]
        former=parent.upper(radial+(1+norm[0])*B.margin+old.A(osc[0]))
        if abs(record["separate"]-former)>Q(1,10**9):raise ArithmeticError("directional source differs from the parent proof")
        lengths=[]
        for j in (0,1):
            v=B.chords[j];aff=parent.row_vector(v,products[j]);aa,bb=pre.exact.value(controls[j],B.labels,15,9)
            cc,dd=pre.exact.value(new[j],B.labels,15,9)
            lengths.append(parent.magnitude([y+b+old.A(f-e+h-g) for y,b,e,f,g,h in zip(v,aff,aa,bb,cc,dd)]))
        motion=parent.lower(max((lengths[1]-lengths[0]).lower(),(lengths[0]-lengths[1]).lower())/2)
        image=parent.lower(((1-norm[1])*B.terminal_lower-old.A(osc[1])-old.A(diameter))/2)
        positive=all(max(sum(x*x for x in layer[k,NREG:].flat) for k in range(len(layer)))<1 for layer in recent)
        return dict(global_D0_upper=str(diameter),global_material_motion_lower=str(motion),global_image_motion_lower=str(image),
           certified=bool(positive and diameter<=Q(191,20) and motion>=3*diameter/10 and image>0),
           separate_D0_upper=str(former),priced_directions=record["refined"],total_directions=record["directions"],
           affine_time_positive=positive,old_argument_and_new_argument_control_hulls_merged_only_within_each_chart=True)

class MarkedForces:
    def __init__(self,w,z,t,m):
        data=np.load(one(fine.OUT+"-marked-loads.npz"))
        grid=data["primary_material"];attrs=data["five_invariants"];columns=data["step_columns"]
        allz={tuple(q):i for i,q in enumerate(z)}
        self.ids=np.array([allz[tuple(x)] for x in grid])
        self.registry=fine.marked.PeriodicMarkedGrid(grid,z[:2])
        if not np.array_equal(t,data["phase"]) or columns.shape!=(len(t),5,pre.SLOTS,3):
            raise ValueError("marked shape loads no longer match the full 241-time bank")
        h=data["harmonic_energy"]
        self.hscale=2*np.median(np.sqrt(h[:,0,0]*h[:,1,1]))
        gap=[]
        for v in attrs:gap.append([self.price(v,bb)[0] for bb in attrs])
        i,j=map(int,np.unravel_index(np.argmax(gap),np.shape(gap)))
        self.pairs=[(i,j,.65),(0,len(t)-1,.35)]
        tt=np.zeros((len(t),pre.SLOTS,3))
        for i,j,weight in self.pairs:
            _,fi,fj=self.price(attrs[i],attrs[j])
            tt[i]+=weight*np.einsum("k,kfc->fc",fi,columns[i])
            tt[j]+=weight*np.einsum("k,kfc->fc",fj,columns[j])
        load=np.einsum('tk,tfc->kfc',m.W,tt,optimize=True)
        self.load=np.r_[load.ravel(),np.zeros(m.nvars-m.nd)]
        rng=np.random.default_rng(362447);d=rng.uniform(-1,1,size=m.nvars);dw=m.spatial(m.parts(d)[0])
        ds=7e-7
        self.fd=abs((self.value(w+ds*dw)-self.value(w-ds*dw))/(2*ds)-self.load@d)
        if self.fd>4e-6:raise ArithmeticError(("complete marked shape load",self.fd))
    def price(self,a,b):
        omega=np.pi*(a[:2]-b[:2]);r=np.r_[np.sin(omega)/np.pi,.5*np.log(a[2]/b[2]),(a[3]-b[3])/self.hscale,.5*(a[4]-b[4])]
        n=np.sqrt(.002**2+r@r);g=r/n
        fa=g*np.r_[np.cos(omega),.5/a[2],1/self.hscale,.5]
        fb=-g*np.r_[np.cos(omega),.5/b[2],1/self.hscale,.5]
        return float(n-.002),fa,fb
    def value(self,w):
        values={t:self.registry.solve(w[t,self.ids,1:3],False)[0] for i,j,v in self.pairs for t in (i,j)}
        return sum(v*self.price(values[i],values[j])[0] for i,j,v in self.pairs)
def actual_data_and_budgets(z):
    j=np.load(one(join.OUT+".npz"));g=np.load(one(parent.OUTPUT+".npz"));stage=np.load(one(pre.OUT+".npz"))
    if "physical_material_coefficients" not in stage:raise ValueError("the improved real world is missing")
    after=stage["physical_material_coefficients"];before=list(j["physical_layers"]);co=g["physical_material_coefficients"]
    ep=json.loads(one("two-actual-material-updates-directed-endpoint-motion.json").read_text())
    d=json.loads(one("true-initial-difference-body-directional-cover.json").read_text())
    bank=json.loads(one(pre.full.NAME+".json").read_text())
    fifteen=json.loads(one("directed-true-middle-material-jets-and-curvatures-at-four-successive-torus-worlds.json").read_text())
    with np.load(one("post-interval-contact-torus-continuation.npz")) as e,np.load(one(pre.full.F+".npz")) as f,np.load(one(
            "supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as su:
        ls=[*e["extra_world_layers"],*f["extra_world_layers"]]
        raw_controls=[su['reduced_controls'],su['complete_controls'],*ls]
    labels,chords=parent.actual_chords(ep,ls);ce=pre.transfer.sum_controls(ls,-1)
    end=max(Q(ep['terminal_diameter_lower'])-pre.exact.control_diameter(ce),parent.lower(parent.magnitude(chords[1])))
    base=parent.EndpointBudget(d['directions'],Q(d['ambient_margin']),d['unit'],labels,chords,end)
    budget=LayeredBudget(base,[co,*before],[after])
    contacts=pre.NewContacts(bank,before,j["material_shear_coefficients"],z[:2])
    # Compose all original-chart affine factors before normal transport. The new
    # inverse-chart correction is then differentiated in its actual material coordinates.
    scope=dict(old.__dict__,__file__=core.__file__)
    exec(getsource(old.genuine_raw_inputs),scope);scope['genuine_raw_inputs']()
    outer=previous.qarray(co[6]);A=np.eye(3,dtype=int)+outer[135:]
    C=np.array(pre.transfer.sum_controls(raw_controls,6),dtype=object)@A+outer[:135]
    data,_=direct.all_states(bank,fifteen,C,A,[previous.qarray(c[6]) for c in before])
    normals=[]
    for k,(n,b,w) in enumerate(contacts.sites):
        w[0]=[sharp.intersect(a,c) for a,c in zip(w[0],data[n]["pos"])]
        oldn=[sharp.intersect(a,c) for a,c in zip(contacts.normals[k],data[n]["normal"])]
        normals.append(contacts.change_normal(w,oldn,b,after))
    contacts.sites=previous.move_six(contacts.sites,after);contacts.normals=normals
    contacts.points=[(b,w[0]) for _,b,w in contacts.sites]
    return budget,contacts

def run():
    ctx.prec=166;pre.common.R,pre.common.D=.955,9.55
    raw.clear_source_duplicates()
    with np.load(one(fine.OUT+".npz")) as d:
        z=d["material"];t=d["phase_numerator_384"]/384
        w=d["registered_six"];saved=d["original_shared_twojet"];n=int(d["old_material_count"])
        if len(t)!=241 or len(z)!=2125 or n!=1612 or not bool(d['physical_child_selected']):
            raise ValueError("only the complete selected physical two-grid evaluation is accepted")
    h=full_target(z)
    error=float(np.max(abs(h[:n]-saved)/(1+abs(saved))))
    if error>2e-10:raise ArithmeticError(("arbitrary-material target reconstruction",error))
    K,area=surface.intrinsic_curvature(h)
    hlog=join.logs(join.gram(w),h[:,0])
    im=np.unravel_index(abs(hlog).argmax(),hlog.shape)
    print("FULL RECONSTRUCTED METRIC",error,float(abs(hlog[im])),list(map(int,im)),[float(K.min()),float(K.max())],flush=True)
    budget,contacts=actual_data_and_budgets(z)
    zero=np.zeros((13,pre.SLOTS,3))
    endpoint=budget.price(zero)
    parent_out=json.loads(one(pre.OUT+".json").read_text())
    if endpoint["separate_D0_upper"]!=parent_out["best"]["directed_endpoints"]["global_D0_upper"]:
        raise ArithmeticError("the consecutive affine products or material arguments differ")
    ref=pre.AffineJet(w,h[:,0],z,t);pairs=pre.PairLoads(w,ref);harm=MarkedForces(w,z,t,ref)
    initial_contacts=contacts.price(zero);print("SHARP NEW MIDDLE CONTACTS",json.dumps(initial_contacts),flush=True)
    print("FIVE TRUE MARKED INVARIANTS",harm.pairs,harm.value(w),harm.fd,flush=True)
    def replace(s,a,b):return pre.distributed.replace_once(s,a,b)
    solve=pre.inspect_optimization()
    solve=replace(solve,"PAIR_WEIGHT*pair.load","PAIR_WEIGHT*pair.load+HARM_WEIGHT*harm.load")
    solve=replace(solve,'p["supported_phase_pair_functional"]=pair.value(y)','p["supported_phase_pair_functional"]=pair.value(y);p["marked_intrinsic_discrepancy"]=harm.value(y)')
    solve=solve.replace('PAIR_WEIGHT*price["supported_phase_pair_functional"]','PAIR_WEIGHT*price["supported_phase_pair_functional"]+HARM_WEIGHT*price["marked_intrinsic_discrepancy"]')
    solve=replace(solve,"WEIGHT=distributed.WEIGHT,PAIR_WEIGHT=PAIR_WEIGHT","WEIGHT=distributed.WEIGHT,PAIR_WEIGHT=PAIR_WEIGHT,HARM_WEIGHT=HARM_WEIGHT")
    scope=dict(previous.__dict__,single=OUT,PAIR_WEIGHT=pre.PAIR_WEIGHT,pair=pairs,HARM_WEIGHT=HARM_WEIGHT,harm=harm)
    exec(solve,scope);checks=scope['optimize'](w,h,z,t,budget,contacts)
    result=json.loads(Path(OUT+".json").read_text())
    if not result.get("complete") or result["held"]!=241:raise ArithmeticError("the real 241-phase physical solve did not finish")
    result.update(physical_parent=48234142864,new_time_source=48236667424,full_comparison_reconstruction_relative_error=error,
        marked_active_pairs=harm.pairs,marked_world_load_fd=harm.fd,pair_world_load_fd=pairs.err,chosen_harmonic_weight=HARM_WEIGHT,
        true_time_indexed_middle_contacts=initial_contacts,initial_two_chart_endpoint_certificate=endpoint,
        complete_spatial_and_time_tube_or_common_metric_certified=False)
    if result["best"] is not None:
        with np.load(OUT+".npz") as actual:
            new=actual["final_six"]
            result["new_actual_all_time_pair_floor"]=join.pair_floor(join.gram(new),new)
    Path(OUT+".json").write_text(json.dumps(result,indent=2))
    print("EXPANDED COMPLETE UPDATE",json.dumps(dict(origin=result["origin"],best=result["best"],pair=result.get("new_actual_all_time_pair_floor"),
           marked_pairs=harm.pairs,actual_fd=harm.fd,target_recovery=error),separators=(",",":")),flush=True)
if __name__=="__main__":
    run()
