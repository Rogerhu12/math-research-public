"""Move the complete periodic world and its material chart against a single frozen spatial tensor."""
from pathlib import Path
import hashlib,json
import numpy as np
from flint import arb,ctx
from affine_conformal_rows import points,SH,Basis,mix
from spatially_weighted_true_section_reference import Tensor,prepare_jets,GRID,WEIGHT,NEW,SECTIONS,period_table
from actual_joint_fixed_product_torus_world import fixed_front_at
from selected_embedded_reference import load_world,material,frame
from registered_torus_changed_physical_proof import accepted
from actual_integrable_successor_validator import load_actual
from joint_world_and_material_rows import spectrum_rows,motions,extended,det_margin,material_ticks
from large_periodic_world_loads import Values,Projector,ND
from full_periodic_world_driver import ticks
from full_spline_active_program import temporal_support
from spatial_quadratic_world import class_directions
from one_fixed_affine_metric_joint_world_and_shears import distances
from real_quadratic_world_trial import sample_H,period_record
from off_knot_physical_rows import preserved
from continued_registered_periodic_world import unique_rows
from next_anisotropic_torus import price
from actual_full_material_world_gram_operator import SectionDerivative,solve_full
from actual_reduced_gram_torus_quadratic_program import correction
from constant_area_parallel_repair import report

def digest(z):return hashlib.sha256(z.astype('<i8').tobytes()).hexdigest()

class Frozen:
    def __init__(self,path,seed,old,half,ts,g,chart):
        z=np.load(path/'spatially_varying_nonnegative_section_controls_on_the_actual_joint_torus.npz')
        if (str(z['old_physical_sha']),str(z['physical_sha']),str(z['prior_chart_sha']))!=(digest(old),digest(half),digest(chart)):
            raise ArithmeticError('the fixed comparison sections have different source coordinates')
        w=z['weights']/int(z['weight_denominator'])
        if tuple(z['grid'])!=GRID or tuple(z['base_sections'])!=SECTIONS or tuple(z['added_sections'])!=NEW or w.min()<0 or w.sum(0).min()<.769 or w.sum(0).max()>1.251:
            raise ArithmeticError('fixed positive section control set')
        self.w=w;self.sha=digest(z['weights']);self.c=z['density']/int(z['density_denominator'])
        geom=np.load(path/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
        M=geom['physical_tensor']/int(geom['denominator'])
        self.args=(seed,old,half,ts,g,chart,M,Basis(points((101,113),.321),*SH,1))
        self.s=self.model(points((111,121),.421)).area(w,g['astar'])[0]
    def model(self,q):
        return Tensor(prepare_jets(*self.args,q),q,self.c)
    def at(self,q):
        M=self.model(q);z=M.state(self.w)
        return (self.s*M.ef)[:,None,None]*z[:,[0,1,1,2]].reshape(-1,2,2)
    def period(self,shape):return period_table(self.at(points(shape)),shape).H

def context_at(g,ts,t,layers):
    a=g
    for c in layers:a=fixed_front_at(a,t,ts,c)
    return a

def quadrature_weights(q,uniform):
    from scipy.spatial import cKDTree
    distance,index=cKDTree(q%1.,boxsize=1.).query(uniform%1.)
    if distance.max()>1e-8 or len(np.unique(index))!=len(index):raise ArithmeticError('uniform material sites were dropped')
    w=np.zeros(len(q));w[index]=1./len(index);return w

def stats(K,ts,g,chart,times,q,A,L):
    e=[];m=[];high=np.zeros(len(q));local=np.zeros(len(times));mass=g['held_quadrature_weights']/np.linalg.det(L);mass/=mass.sum()
    for i,t in enumerate(times):
        a=context_at(g,ts,t,chart);v=frame(K,ts,t,a,q,A)[0];v=L@v
        r=v@v.swapaxes(-1,-2)-np.eye(2);lam=np.linalg.eigvalsh(r);err=np.max(abs(lam),axis=1)
        high=np.maximum(high,err);local[i]=err.max();m.append(mass@np.sum(r*r,axis=(1,2)));e.append([float(-lam[:,0].min()),float(lam[:,1].max())])
    tm=np.diff(np.r_[times[0],.5*(times[1:]+times[:-1]),times[-1]])
    M=np.asarray(m);return dict(peak=float(np.max(e)),rms=float(np.sqrt(tm@M/tm.sum())),sides=np.asarray(e).max(0).tolist()),high,local

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    seed,ts,g,oldt=load_world();old,_,_,_,_=accepted();(half,_,_,proof),identity,_=load_actual()
    if identity['target']!='immutable affine section 144':raise ArithmeticError('wrong harmonic and shape parent')
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    ref=Frozen(p,seed,old,half,ts,g,prior);K=half;layers=[prior];proj=Projector()
    f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    last=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    if last['selected'] is not None:
        K=proj.world(K,f['selected_ticks']);layers.append(f['material_ticks']);proof=last['actual_new_endpoint']
    g['proof']=proof;g['D']=float(arb(proof['initial_physical_diameter']).upper())
    A=Basis(points((97,109),.437),*SH,1);g['BA']=A
    qheld=unique_rows(np.vstack((points((41,49),.417),points((53,59),.613),g['q'][::2])))
    g['held_quadrature_weights']=quadrature_weights(qheld,points((53,59),.613))
    Lwide=np.linalg.inv(np.linalg.cholesky(ref.at(qheld)))
    pre=np.unique(np.r_[ts[::7],ts[[1,2,3,23,140,144,168,192,193,194,292,-1]],(np.arange(43)+.43)/43])
    _,hotq,hott=stats(K,ts,g,layers,pre,qheld,A,Lwide)
    q=unique_rows(np.vstack((points((21,25),.37),qheld[np.argsort(-hotq)[:96]])))
    g['area_quadrature_weights']=quadrature_weights(q,points((21,25),.37))
    g['q']=q;g['Hinv']=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    spots=f['actual_hotspots'];geo=unique_rows(np.vstack((g['BG'].x,points((45,53),.591),spots[:,1:3])));g['BG']=Basis(geo,*SH,2)
    wide=dict(g,BG=Basis(unique_rows(np.vstack((geo,points((61,67),.749)))),*SH,2),q=qheld,Hinv=Lwide)
    peak_times=pre[np.argsort(-hott)[:10]]
    peak_indices=[np.argmin(abs(ts-t)) for t in peak_times]
    required=[0,1,2,3,23,24,139,140,141,144,168,191,192,193,194,195,227,230,235,292,327,-1]
    nodes=np.unique(np.concatenate((ts[::11],ts[required],ts[peak_indices])))
    work=np.unique(np.r_[nodes,(np.arange(38)+.283)/38,spots[np.argsort(-spots[:,3])[:10],0]])
    test=np.unique(np.r_[ts,oldt,(np.arange(89)+.517)/89])
    gt=np.unique(np.r_[work,ts[::4],spots[:,0],(np.arange(51)+.655)/51]);hg=(39,45);H=ref.period(hg)
    HH=sample_H(K,ts,work,g['BH'],g['hgrid']);Hsmall=ref.period(g['hgrid'])
    vs=class_directions(HH,Hsmall);vref=np.log(np.einsum('ij,jk,ik->i',vs,Hsmall,vs))
    st=[];rows=[];ends=[];audits=[]
    for i,t in enumerate(work):
        a=context_at(g,ts,t,layers);v=Values(mix(ts,t,K),t,a,proj);J=SectionDerivative(K,ts,t,a,v,proj)
        if i in (0,len(work)//2,len(work)-1):audits.append(J.audit(940+i))
        e,de=spectrum_rows(K,ts,a,t,v);k,dk,_,_=v.geometric();h,dh=v.periods(vs)
        if i==0:d,dd,_=v.diam()
        else:d=np.zeros(1);dd=np.zeros((1,ND))
        rows.append((temporal_support(ts,t,nodes),(e,k,d,h),(de,extended(dk),extended(dd),extended(dh))))
        if i in (0,len(work)-1):ends.append(v)
        J.compress();st.append(J)
    motion=motions(ends,proj);dirs=[];ls=[]
    for power in (0.,4.):
        u,meta=solve_full(st,ts,nodes,power,maxiter=96);dirs.append(u);ls.append(meta)
        print('true global coupled three-Gram least squares',meta,flush=True)
    dx,qp=correction(rows,motion,st,ts,nodes,vref,dirs,.0045);del st,rows
    def env(c,ls):
        a=dict(c);a['material_map']=lambda xy,t:material(xy,t,context_at(g,ts,t,ls));return a
    workgeo=price(K,ts,gt,env(wide,layers),())[0];basegeo=float(workgeo[:,2:4].max())
    bh=Basis(points(hg),*SH,1)
    def hscore(Y):
        U=sample_H(Y,ts,gt,bh,hg);return [float(distances(U,H).max()),*period_record(U,gt,ts)]
    before=stats(K,ts,g,layers,test,qheld,A,Lwide)[0];hb=hscore(K)
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    trials=[];sel=None;ep=None
    raw=dict(nodes=nodes,direction=dx,previous_sha=digest(K),target_sha=ref.sha,
        work_material=q,work_time=work,held_material=qheld,held_time=test,geometry_time=gt,base_geometry=workgeo)
    for gain in (1.,.5,.25,.125,.0625,.03125):
        if not qp['feasible'] or abs(dx).max()<1e-9:break
        C=ticks(ts,nodes,dx[:,:ND],gain);M=material_ticks(ts,nodes,dx[:,ND:],gain);Y=proj.world(K,C);nextls=layers+[M]
        margins=det_margin(M,g['locks'].radius)
        quick=stats(Y,ts,g,nextls,pre,qheld,A,Lwide)[0];hh=hscore(Y);u=dict(gain=gain,forecast=quick,period=hh,margins=margins);trials.append(u)
        if quick['peak']>before['peak']+1e-5 or quick['rms']>before['rms']+.002 or hh[0]>=hb[0] or hh[1]>=hb[1]:continue
        val=stats(Y,ts,g,nextls,test,qheld,A,Lwide)[0];u['held']=val
        if val['peak']>=before['peak']-1e-7 or val['rms']>=before['rms']-1e-7:continue
        end=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,proof)
        dd=float(arb(end['initial_physical_diameter']).upper());ss=[float(arb(a['lower']).lower()) for a in end['signed']]
        geom=price(Y,ts,gt,env(wide,nextls),())[0];k=float(geom[:,2:4].max()*dd/g['D'])
        u.update(geometry=k,diameter=dd,signed=ss,image=end['image_motion'])
        if k<1 and min(ss)>.3 and arb(end['image_motion'])>0:
            sel=len(trials)-1;ep=end;raw.update(selected_ticks=C,material_ticks=M,selected_geometry=geom,world_sha=digest(Y));break
    np.savez_compressed(o/'true_full_three_component_gauss_newton_torus_world_and_registered_shear_directions.npz',**raw)
    info=dict(previous_selection=last['selected'],previous_world_sha=digest(K),target_sha=ref.sha,
        audit=audits,least_squares=ls,reduced_program=qp,base=before,geometry=basegeo,baseline_H=hb,
        trials=trials,chosen=sel,endpoint=ep,material_sites=len(qheld),held_times=len(test))
    report(o,'the_physical_full_three_gram_gauss_newton_correction_relative_to_one_fixed_positive_spatial_section_metric.json',info)
    print('actual integrated three-Gram world and shear step',audits,qp,before,hb,trials,sel,flush=True)
if __name__=='__main__':main()
