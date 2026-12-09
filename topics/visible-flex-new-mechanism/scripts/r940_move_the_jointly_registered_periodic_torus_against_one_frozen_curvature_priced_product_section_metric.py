"""Take a true world and material step against one immutable selected product-section metric."""
from pathlib import Path
import hashlib,json
import numpy as np
from flint import arb,ctx
from compare_a_fixed_metric_from_registered_product_sections import section_table,period_table,WEIGHT,DENSITY,SECTIONS,WAVES
from registered_torus_changed_physical_proof import accepted
from actual_integrable_successor_validator import load_actual
from selected_embedded_reference import load_world,material,frame,costs
from one_fixed_affine_metric_joint_world_and_shears import physical_step,distances
from joint_world_and_material_rows import spectrum_rows,extended,motions,material_ticks,front,det_margin,audit_at
from positive_registered_final_world import CDEN
from continued_registered_periodic_world import unique_rows
from large_periodic_world_loads import Values,Projector,ND
from full_spline_active_program import temporal_support
from full_periodic_world_driver import ticks
from spatial_quadratic_world import class_directions
from real_quadratic_world_trial import sample_H,period_record
from off_knot_physical_rows import preserved
from next_anisotropic_torus import price
from affine_conformal_rows import Basis,mix,SH,DEN,points
from embedded_affine_candidate import eigs
from constant_area_parallel_repair import report

class ImmutableReference:
    def __init__(self,p,seed,K,ts,g):
        ref=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
        prior=np.load(p/'one_fixed_product_section_comparison_tensor_with_an_area_normalized_conformal_density.npz')
        rec=json.loads((p/'an_area_normalized_static_product_section_metric_on_the_actual_complete_registered_torus_family.json').read_text())
        if rec['selected']!=4 or str(prior['physical_controls_SHA256'])!=hashlib.sha256(K.astype('<i8').tobytes()).hexdigest():
            raise ArithmeticError('incorrect target defining world or selected field')
        if tuple(prior['sections'])!=SECTIONS or not np.array_equal(prior['wave_vectors'],WAVES):
            raise ArithmeticError('incorrect physical section and density indices')
        w=prior['weights'];c=prior['density']
        if int(prior['weight_denominator'])!=WEIGHT or int(prior['density_denominator'])!=DENSITY or np.any(w<0) or w.sum()!=WEIGHT:
            raise ArithmeticError('nonpositive or unnormalized defining section weights')
        self.w=w/WEIGHT;self.c=c/DENSITY
        self.seed=seed;self.K=K;self.ts=ts;self.g=g;self.P=ref['physical_tensor']/int(ref['denominator'])
        self.A=Basis(points((105,115),.487),*SH,1)
        ar=self.table(points((111,125),.741))
        self.scale=ar.area(self.w,self.c,g['astar'])[0]
    def table(self,q):
        return section_table(self.seed,self.K,self.ts,self.g,self.g,self.P,self.A,q)[0]
    def at(self,q):
        return self.table(q).value(self.w,self.c,self.scale)[0]
    def period(self,shape):
        return period_table(self.at(points(shape)),shape).H

def fixed_front_at(g,t,ts,C):
    # mix() is a smoothstep of the physical knot clock. The older extra layers
    # use linear interpolation. Represent this one value by a constant pair
    # for the spatial derivatives at this same t.
    coeff=mix(ts,t,C);v=dict(g,extra=[(np.array([0.,1.]),np.stack((coeff,coeff))),*g['extra']])
    v['material_map']=lambda q,time:material(q,time,v)
    return v

def movie_bank(K,ts,g,q,A,times,prior,new=None):
    out=np.empty((len(times),len(q),2,2))
    for i,t in enumerate(times):
        X=fixed_front_at(g,t,ts,prior)
        if new is None:T=frame(K,ts,t,X,q,A)[0]
        else:
            z,J=front(q,t,ts,new,g['locks'])
            T=J@frame(K,ts,t,X,z,A)[0]
        out[i]=T@T.swapaxes(-1,-2)
    return out

def active_sites(Gram,H,q,times):
    lo,hi=eigs(Gram,H);vals=np.stack((1-lo,hi-1),axis=-1);ids=set()
    for V in vals:
        for s in (0,1):ids.update(np.argsort(-V[:,s])[:8].tolist())
    peak=vals.max(axis=1);ii=np.unique(np.r_[np.argsort(-peak[:,0])[:12],np.argsort(-peak[:,1])[:12]])
    return unique_rows(np.vstack((points((33,39),.223),q[sorted(ids)]))),times[ii]

def physical_hot(K,ts,g):
    # Distinct changed-world forecast for the geometric rows. Include the
    # previous physical coordinates only as points and reprice the new jets.
    p=Path('previous');base=np.load(p/'successive_integrable_periodic_worlds_after_registered_spatial_exchange.npz') if (p/'successive_integrable_periodic_worlds_after_registered_spatial_exchange.npz').exists() else None
    extra=[] if base is None else [base['raw_hotspots']]
    if (p/'physical_point_checks_on_the_actual_remaining_successive_world_slabs.json').exists():
        data=json.loads((p/'physical_point_checks_on_the_actual_remaining_successive_world_slabs.json').read_text())
        extra.append([[r['time'],*r['coordinates']] for r in data['points']])
    X=np.vstack([g['BG'].x,points((59,65),.337)]+[np.asarray(x)[:,1:] for x in extra if len(x)])
    g['BG']=Basis(unique_rows(X),*SH,2)
    sel=np.unique(np.r_[ts[::5],ts[[0,1,2,3,139,140,141,191,192,193,194,195,292,-1]],(np.arange(41)+.521)/41])
    best=[]
    from affine_conformal_rows import coordinates,rational_jets,time_row
    for t in sel:
        V=g['BG'].jets(mix(ts,t,K)/DEN);T=V[:,1:3]
        j,a=time_row(g['maps']['knots'],t);b=a@(g['maps']['centers'][j:j+2]/int(g['maps']['denominator']))
        w,_=coordinates(b,V[:,0]);U=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        B=(V[:,3:]@N[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
        k=w[:,None]*np.linalg.eigvalsh(U@B@U.swapaxes(-1,-2))+2*np.sum(((b@b)*V[:,0]-b)*N,axis=-1)[:,None]
        area=rational_jets(g['BA'].jets(mix(ts,t,K)/DEN),b)
        s=np.sqrt(g['astar']/np.linalg.norm(np.cross(area[:,1],area[:,2]),axis=1).mean())
        ratio=g['D']/10*np.max(abs(k),axis=1)/s
        for i in np.argsort(-ratio)[:3]:best.append([t,*g['BG'].x[i],ratio[i]])
    best=np.array(best)
    return best

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    seed,ts,gs,oldtimes=load_world();old,_,_,_,_=accepted()
    ref=ImmutableReference(p,seed,old,ts,gs)
    (K,ts,maps,proof),identity,previous=load_actual()
    if identity['target']!='immutable affine section 144':raise ArithmeticError('this continuation requires the accepted joint world and chart')
    f=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')
    prior=f['material_ticks'];g=dict(gs,proof=proof)
    g['material_map']=lambda q,t:material(q,t,fixed_front_at(gs,t,ts,prior))
    g['D']=float(arb(proof['initial_physical_diameter']).upper())
    area=Basis(points((105,115),.487),*SH,1);g['BA']=area
    full=unique_rows(np.vstack((points((45,49)),points((53,61),.751),g['q'],points((31,35),.363))))
    H=ref.at(full)
    tr=np.unique(np.r_[ts[::4],ts[[0,1,2,3,24,139,140,144,168,192,193,292,-1]],(np.arange(67)+.31)/67])
    q,peaks=active_sites(movie_bank(K,ts,g,full,area,tr,prior),H,full,tr)
    g['q']=q;g['Hinv']=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    hot=physical_hot(K,ts,g);source=hot[np.argsort(-hot[:,3])[:45]]
    wide=dict(g,q=full,Hinv=np.linalg.inv(np.linalg.cholesky(H)))
    wide['BG']=Basis(unique_rows(np.vstack((g['BG'].x,points((71,79),.673)))),*SH,2)
    nodes=np.unique(np.r_[ts[::8],ts[[0,1,2,3,139,140,141,192,193,292,-1]],ts[[np.argmin(abs(ts-t)) for t in peaks]]])
    active=np.unique(np.r_[nodes,peaks,source[:,0],(np.arange(27)+.413)/27])
    stage=np.unique(np.r_[active,ts[::3]])
    held=np.unique(np.r_[ts,oldtimes,(np.arange(107)+.145)/107,tr]);geo=np.unique(np.r_[stage,hot[:,0],(np.arange(51)+.521)/51])
    target=ref.period(g['hgrid']);hv=sample_H(K,ts,active,g['BH'],g['hgrid']);vs=class_directions(hv,target)
    vref=np.log(np.einsum('ij,jk,ik->i',vs,target,vs));proj=Projector();rows=[];ends=[]
    audits=[audit_at(K,ts,float(t),fixed_front_at(g,t,ts,prior),proj) for t in (active[len(active)//3],active[-3])]
    for t in active:
        current=fixed_front_at(g,t,ts,prior);v=Values(mix(ts,t,K),t,current,proj)
        e,de=spectrum_rows(K,ts,current,t,v);rr,dr,_,_=v.geometric();h,dh=v.periods(vs)
        if t==0:d,dd,_=v.diam()
        else:d=np.zeros(1);dd=np.zeros((1,ND))
        rows.append((temporal_support(ts,t,nodes),(e,rr,d,h),(de,extended(dr),extended(dd),extended(dh))))
        if t==0 or t==1:ends.append(v)
    dx,settings=physical_step(rows,motions(ends,proj),len(nodes),vref,.0034)
    print('joint physical and material descent on the immutable product section target',settings,audits,flush=True)
    hg=(43,47);B=Basis(points(hg),*SH,1);Href=ref.period(hg)
    def hscore(Y):
        HH=sample_H(Y,ts,stage,B,hg)
        return [float(distances(HH,Href).max()),*period_record(HH,stage,ts)]
    def context(g,mat):
        if mat is None:return g
        def both(q,t):
            Z,M=front(q,t,ts,mat,g['locks']);X,J=material(Z,t,fixed_front_at(gs,t,ts,prior))
            return X,M@J
        return dict(g,material_map=both)
    ha=hscore(K);before=price(K,ts,active,g,())[0]
    first=costs(movie_bank(K,ts,g,full,area,held,prior),H)
    initial_geometry=price(K,ts,geo,wide,())[0];fresh=None
    mom=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    trials=[];order=[];answer=dict(frozen_period=Href,nodes=nodes,direction=dx,baseline=first,baseline_geometry=initial_geometry)
    for gain in (1.,.5,.25,.125,.0625,.03125):
        C=ticks(ts,nodes,dx[:,:ND],gain);m=material_ticks(ts,nodes,dx[:,ND:],gain)
        margin=det_margin(m,g['locks'].radius);Y=proj.world(K,C)
        pp=price(Y,ts,active,context(g,m),())[0];h=hscore(Y)
        e=float(pp[:,:2].max());geom=float(pp[:,2:4].max()*pp[0,4]/before[0,4])
        trials.append(dict(gain=gain,work=e,geometry_work=geom,period=h,shear_diagonals=margin))
        if e<before[:,:2].max() and h[0]<ha[0] and h[1]<ha[1] and geom<1.003:
            order.append((e+1.35*h[0]+.38*h[1]+100*max(0.,geom-.9994),len(trials)-1))
    selected=None
    for _,j in sorted(order):
        v=trials[j];C=ticks(ts,nodes,dx[:,:ND],v['gain']);m=material_ticks(ts,nodes,dx[:,ND:],v['gain']);Y=proj.world(K,C)
        z=costs(movie_bank(Y,ts,g,full,area,held,prior,m),H);v['held']=float(z.max())
        if z.max()>=first.max()-1e-6:continue
        ep=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],mom,proof)
        D=float(arb(ep['initial_physical_diameter']).upper());mm=[float(arb(u['lower']).lower()) for u in ep['signed']]
        pr=price(Y,ts,geo,context(wide,m),())[0];ee=float(pr[:,2:4].max()*D/g['D'])
        v.update(diameter=D,independent_geometry=ee,signed=mm,image=ep['image_motion'])
        if ee<1 and min(mm)>.3 and arb(ep['image_motion'])>0:
            selected=j;fresh=ep;answer.update(selected_ticks=C,material_ticks=m,after=z,geometry=pr);break
    np.savez_compressed(o/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz',
        **answer,material=full,checked_time=held,geometry_time=geo,period_time=stage,actual_hotspots=hot)
    result=dict(parent=identity,target_artifact=16346630677,initial_endpoint=proof['initial_physical_diameter'],base_harmonic=ha,
        before=float(first.max()),base_geometry=float(initial_geometry[:,2:4].max()),selected=selected,solver=settings,audits=audits,
        held_material=len(full),held_times=len(held),trials=trials,actual_new_endpoint=fresh)
    report(o,'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json',result)
    print('new physical and material acceptance in the fixed product comparison tensor',result['before'],result['base_geometry'],ha,selected,trials,flush=True)
if __name__=='__main__':main()
