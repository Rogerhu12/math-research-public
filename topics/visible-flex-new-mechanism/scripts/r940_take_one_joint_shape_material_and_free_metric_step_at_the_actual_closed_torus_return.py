"""Reconstruct and compare complete physical, registered and target fields after one joint step."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
from textwrap import dedent
import json
import numpy as np
from flint import ctx
import r940_assemble_a_single_registered_torus_response_with_independent_physical_and_material_directions_on_the_same_active_tensor_rays as active
import r940_control_the_complete_area_and_mean_curvature_ranges_in_the_constrained_time_pair_and_three_gram_world_update as global_step

material=active.material
ind=material.independent
field=active.field
pair=active.pair
base=active.base
shear=material.shear
joint=field.joint
crit=pair.critical
OUT="joint-nonlinear-material-and-world-return-of-the-complete-closed-torus"

def prefix(folder,stem):return Path(folder)/stem
def read(stem):return json.loads(stem.with_suffix(".json").read_text())
def chart_factory(nk,marks):
    env=dict(shear.__dict__,NX=12,NY=9,NT=nk)
    exec(dedent(getsource(shear.TwoAnchors)),env)
    return env["TwoAnchors"](marks)

def at_time(coeff,t,knots):
    return sum(a*coeff[k] for k,a in field.knot_pair(t,knots))

def real_update(w,t,knots,centers,co,width):
    change=np.zeros_like(w)
    for k,a in field.knot_pair(t,knots):
        for start in range(0,len(w),220):
            s=slice(start,start+220)
            change[s]+=a*field.global_field.unit_field(w[s],centers[k],co[k],width)
    return w+change

class Returned:
    def __init__(self):
        self.earlier=ind.Model()
        sharp=prefix("fresh-pair-contacts",ind.OUT)
        mp=prefix("fresh-material",material.OUT)
        wp=prefix("fresh-integral",global_step.OUT)
        ri,rm,rw=[read(q) for q in (sharp,mp,wp)]
        if not all(r["complete"] for r in (ri,rm,rw)):
            raise ValueError("the three unique scientific parents must finish first")
        mfile=(mp if rm["accepted"] else sharp).with_suffix(".npz")
        wfile=wp.with_suffix(".npz") if rw["accepted"] else mfile
        with np.load(wfile) as f:
            self.w,self.H,self.z,self.t,self.knots=[f[k] for k in ("final_six","final_common_two","material","phases","real_knot_times")]
        self.chart=chart_factory(len(self.knots),self.z[:2])
        self.old_map=None;self.last_world=None
        if rm["accepted"]:
            with np.load(mfile) as f:
                if list(self.chart.piv)!=list(f["material_pivot_ids"]):raise ValueError("wrong mark basis")
                self.old_map=f["material_free_coefficients"]
        if rw["accepted"]:
            with np.load(wfile) as f:self.last_world=f["world_centers"],f["complete_vectors"],float(f["gaussian_width"])
            raw=rw["endpoint_certificate"]
        else:
            [f]=Path("true-gaussian").glob("*.json");raw=json.loads(f.read_text())
            if raw["physical_update_runs"]!=[48274102493,48279781125,48281844062] or not raw["complete"]:
                raise ValueError("unrecognized directed sixteenth parent")
        self.ep={k:raw[m] for k,m in (("diameter_upper","D0_upper"),("material_lower","material_lower"),("image_lower","image_lower"))}
        self.stamps=np.rint(self.t*ind.CLOCK).astype(int)
        if np.max(abs(self.stamps/ind.CLOCK-self.t))>2e-14:raise ValueError("nonintegral physical clock")
        self.parents=dict(marked_relabelling=int(rm["accepted"]),global_shape=int(rw["accepted"]))
    def at(self,i,z):
        t=self.t[i]
        if self.old_map is None:
            w=self.earlier.at(self.stamps[i],z)
        else:
            q,J,K=self.chart.map(z,at_time(self.old_map,t,self.knots))
            w=shear.pullback(self.earlier.at(self.stamps[i],q),J,K)
        if self.last_world is not None:
            centers,v,width=self.last_world
            w=real_update(w,t,self.knots,centers,v,width)
        return w

def geom(values):return max(values[k] for k in ("focal","rolling","opposite"))
def admissible(measured,peak,pair_floor,old,old_floor):
    d=max(0.,geom(old)-1.)
    if d:
        return measured<1+d-1e-6 and peak<old["peak"]+.00065 and pair_floor<old_floor+.00065
    return measured<=1 and peak<old["peak"]-2e-7 and pair_floor<old_floor-2e-7

def main():
    ctx.prec=174;parent=Returned();W,H,z,t,knots=parent.w,parent.H,parent.z,parent.t,parent.knots
    r=float(Q(parent.ep["diameter_upper"])/10);crit.R=base.RADIUS=r;base.geometric_pairs=crit.critical_pairs
    model=field.FullWorld(W,H,z,t,knots,r);chart=parent.chart
    indices=np.unique([0,1,len(z)//3,len(z)-1]);replay=0.
    for i in (0,len(t)//3,len(t)//2,len(t)-1):
        y=parent.at(i,z[indices]);ref=W[i,indices];replay=max(replay,float(np.max(abs(y-ref)/(1+abs(ref)))))
    if replay>3e-7:raise ArithmeticError(("the exact inherited registered fields disagree",replay))
    ll,ff,oo,xx=base.extrema(W,H);old=base.stats(ll,ff,oo,xx)
    tab=pair.all_pairs(W);oldpair=float(tab[0].max())
    v,q,m,info=active.combined_response(model,chart,W,H,z,oo,xx,old["peak"],tab,12,9)
    print("JOINT RESPONSE ON FULL TENSOR AND SHAPE GUARDS",info,flush=True)
    rec=dict(complete=False,accepted=0,additional_parent_levels=parent.parents,replay_error=replay,
       old_metrics=old,old_pair=pair.describe(tab),direction=info,proposed=[],actual=[])
    def save():Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":")))
    save()
    np.savez_compressed(OUT+"-direction.npz",real_knot_times=knots,gaussian_width=model.width,world_centers=model.centers,
        world_vectors=v,shared_coefficients=q,shared_basis_material=model.metric_idx,material_coefficients=m,pivots=chart.piv)
    dw=model.direction(v);dh=joint.delta_metric(model.basis,q)
    budget=field.directed_budget(parent.ep,model.centers,v,model.width)
    # Check the combined differential at true arguments on both sides of zero.
    B=chart.basis(z);audit=[]
    for i,p in ((0,1),(len(t)//2,len(z)//3),(len(t)-1,len(z)//2)):
        ray=tab[3][p];pert=at_time(m,t[i],knots);X=W[i,p]
        raw=2*((ray@X[1:3])@(ray@dw[i,p,1:3]))/np.linalg.norm(ray@X[1:3])**2
        target=raw+material.ray_load(X,ray,B,p)@pert.ravel()
        val=[]
        for sign in (-1.,1.):
            eps=2e-4*sign
            y,J,K=chart.map(z[p:p+1],eps*pert)
            off=real_update(parent.at(i,y),t[i],knots,model.centers,eps*v,model.width)
            vec=ray@(J[0]@off[0,1:3]);val.append(np.log(vec@vec))
        audit.append(float(abs((val[1]-val[0])/4e-4-target)))
    if max(audit)>2e-5:raise ArithmeticError(("joint true six-jet direction mismatch",audit))
    rec["independent_derivative_errors"]=audit;save()
    candidates=[]
    for a in (1.,.5,.25,.125,.0625,.03125):
        cert=budget(a);positive=chart.positive(a*m)
        if not cert["certified"] or min(positive)<=0 or joint.positive(a*q)<=0:continue
        rr=float(Q(cert["D0_upper"])/10);crit.R=base.RADIUS=rr
        y=W+a*dw;h=H+a*dh;L=np.linalg.inv(np.linalg.cholesky(h[:,0]));l,f,o,x=base.extrema(y,h)
        inherited=base.stats(l,f,o,x);mgeo=geom(inherited)
        item=dict(alpha=a,inherited_physical_geometry=inherited,directed_macro=cert["display"],positive_chart=[str(vv) for vv in positive])
        rec["proposed"].append(item);save()
        if mgeo>max(1.,geom(old)-1e-6):continue
        approx=np.empty_like(y[:,:,1:3])
        for i in range(len(t)):
            yp,J,K=chart.map(z,a*at_time(m,t[i],knots))
            shift=(yp-z+.5)%1-.5;w=y[i];T=w[:,1:3]
            sec=np.stack((w[:,3],w[:,4],w[:,4],w[:,5]),axis=1).reshape(len(z),2,2,3)
            approx[i]=J@(T+np.einsum("pj,pajc->pac",shift,sec,optimize=True))
        mat=L@(approx@base.transpose(approx))@base.transpose(L)
        local=np.max(abs(np.log(np.linalg.eigvalsh(mat))),axis=(1,2))
        ix=np.arange(len(z));u=tab[3]
        hi=np.einsum("pi,pij->pj",u,approx[tab[2],ix]);lo=np.einsum("pi,pij->pj",u,approx[tab[1],ix])
        pred=float(.5*np.log(np.sum(hi*hi,axis=1)/np.sum(lo*lo,axis=1)).max());del approx,mat
        item["only_for_trial_order"]=[float(local.max()),pred]
        candidates.append((10*max(0.,mgeo-1)+local.max()+pred,a,np.argsort(-local),cert,inherited));save()
    for score,a,order,cert,inherited in sorted(candidates,key=lambda v:v[0])[:2]:
        rr=float(Q(cert["D0_upper"])/10);crit.R=base.RADIUS=rr
        h=H+a*dh;L=np.linalg.inv(np.linalg.cholesky(h[:,0]));d=max(0.,geom(old)-1.)
        cap=old["peak"]+(.00065 if d else -2e-7)
        name=OUT+"-partial.npy";Y=np.lib.format.open_memmap(name,mode="w+",dtype=float,shape=W.shape)
        peak=0.;marks=0.;visited=[];phase_prices=[]
        rec["current"]=dict(alpha=a,visited=visited,phase_prices=phase_prices)
        for i in order:
            i=int(i);point,J,K=chart.map(z,a*at_time(m,t[i],knots))
            off=real_update(parent.at(i,point),t[i],knots,model.centers,a*v,model.width)
            Y[i]=shear.pullback(off,J,K)
            marks=max(marks,float(np.max(abs(Y[i,:2,0]-(W[i,:2,0]+a*dw[i,:2,0])))))
            T=Y[i,:,1:3];lg=float(abs(np.log(np.linalg.eigvalsh(L@(T@base.transpose(T))@base.transpose(L)))).max())
            peak=max(peak,lg);visited.append(i);phase_prices.append(lg)
            if len(visited)%12==1:Y.flush();save();print("TRUE SIMULTANEOUS SHAPE AND MATERIAL TRIAL",a,len(visited),i,peak,marks,flush=True)
            if peak>=cap:break
        item=dict(alpha=a,phases_priced=len(visited),measured_peak_lower=peak,exact_mark_replay_error=marks)
        rec["actual"].append(item)
        if marks>2e-6:raise ArithmeticError(("the physical landmark track changed under registration",marks))
        if len(visited)==len(t):
            l,f,o,x=base.extrema(Y,h);final=base.stats(l,f,o,x)
            table=pair.all_pairs(Y);p=pair.describe(table);mg=max(geom(final),geom(inherited))
            item.update(complete_record=final,all_time_pairs=p,worst_two_coverings=mg)
            if admissible(mg,final["peak"],p["half_log"],old,oldpair):
                rec.update(accepted=1,selected_alpha=a,selected=final,full_pair=p,endpoint_certificate=cert)
                np.savez_compressed(OUT+".npz",final_six=Y,final_common_two=h,material=z,phases=t,real_knot_times=knots,
                    world_centers=model.centers,complete_vectors=a*v,gaussian_width=model.width,
                    shared_coefficients=a*q,shared_basis_material=model.metric_idx,material_free_coefficients=a*m,material_pivot_ids=chart.piv)
        rec.pop("current");del Y;Path(name).unlink();save()
        if rec["accepted"]:break
    rec["complete"]=True;save()
    print("FINAL JOINT MATERIAL WORLD AND POSITIVE TENSOR RESULT",rec["accepted"],rec["actual"],flush=True)
if __name__=="__main__":main()
