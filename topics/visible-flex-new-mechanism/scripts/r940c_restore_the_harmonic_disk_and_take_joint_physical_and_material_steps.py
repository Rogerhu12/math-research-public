"""Restore each accepted free-disk spatial change and remove the finite material direction from the new physical fit."""
import argparse,json
from pathlib import Path
import numpy as np
from r940c_harmonic_disk_positions_and_true_fixed_material_spatial_recovery import (
    receive,Meridian,ID,PhysicalDisk,DiskModes,growth,patches,material_rule,SavedJets,simple,error,
    subrule,physical_cloud,joint_geometry,fixed_support,signed_check)
from r940c_complete_free_disk_Dirichlet_angles_and_their_physical_radius_response import axes
from r940c_complete_hard_cap_ambient_spherical_plane_and_positive_radial_motion import Ambient
from r940c_zero_first_jet_ambient_curvature_repairs_on_the_real_harmonic_disk import CurvatureRepair
from r940c_axial_free_disk_positions_and_certified_compact_plane_coordinates import Axial,PlaneStep,RadialClock
from r940c_material_disk_maps_and_smooth_local_spatial_normal_shifts import NormalWorld,MaterialWorld,make_atoms
from r940c_same_material_motion_and_physical_control_for_the_actual_disk import evaluate,advances,objective,schur_rows
from r940c_schur_elimination_of_the_material_direction_at_the_actual_physical_shape import Linearization
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


def one(w,mer,c,a,k):
    kind=str(a['harmonic_spatial_kind_'+k])
    if kind=='identity':return w
    if kind=='repair':
        base=one(w,mer,c,a,k+'_base')
        state=[a['harmonic_repair_'+q+'_'+k] for q in ('center','normal','hessian','radius','weight')]
        return CurvatureRepair(base,*state)
    if kind=='ambient':
        return Ambient(w,c,a['harmonic_xyz_centers_'+k],a['harmonic_xyz_radii_'+k],a['harmonic_sphere_coefficients_'+k])
    if kind=='material-polynomial':
        v=a['harmonic_modes_'+k];mode=DiskModes(int(v[0]),int(v[1]),a['harmonic_windows_'+k])
        return PhysicalDisk(w,mer,c,axes(c),mode,a['harmonic_sphere_coefficients_'+k])
    if kind=='axis-graph':
        l,m,n=a['axis_geometry_'+k];steps=[];rad=(np.hypot(1.13,l)+l)/1.13
        for i in range(int(n)):
            code=k+'_'+str(i);steps.append(PlaneStep(a['axis_plane_centers_'+code],a['axis_plane_radii_'+code],a['axis_plane_deltas_'+code],rad))
        clock=RadialClock(a['axis_clock_cuts_'+k],a['axis_clock_coefficients_'+k])
        return Axial(w,mer,l,steps,clock=clock,radial_mix=m)
    raise ValueError('unknown accepted harmonic disk shape')


@measured('C_restore_real_Dirichlet_disk_positions_and_all_accepted_updates')
def current(orig,child,screw,disk,mer):
    w,_,s,gs,c=receive(orig,child,screw,mer)
    f=next(disk.rglob('r940c-harmonic-stereographic-disk-and-real-radius-state.npz'))
    h=json.loads(f.with_name('summary.json').read_text());p=h['true_parent']
    if (not h['complete'] or len(h['accepted'])!=3 or h['material']!=ID or
            h['source_run']!=46468127147 or p['source_space']!=16 or p['source_maps']!=0):
        raise ValueError('expected the actual Dirichlet continuation of the sixteen spatial states')
    with np.load(f,allow_pickle=False) as npz:a={k:npz[k].copy() for k in npz.files}
    for i,rec in enumerate(h['accepted']):
        if not rec['spatial'] or rec['material_map']:raise ValueError('unexpected disk spatial change')
        w=one(w,mer,c,a,str(i))
    r=h.get('final') or h['initial']['rows'];old=r+([h['held_out']] if h.get('held_out') else [])
    # Every previously paid metric and curvature peak is kept as a physical label.
    prior=list(h['initial']['rows'])
    gs.extend((growth(old+prior),material_rule(141,299,.725)))
    return w,a,h,gs,c


def models(M,world,mer):
    check=M.signed(world,mer)
    if not all(np.isfinite(check[k]) and check[k]<.001 for k in ('three_metric_entries','two_spatial_curvatures')):
        return [],dict(actual_signed=check,reason='fixed material or physical derivative unresolved')
    offers=[];history=[]
    for curve,chart,normal,power,space in ((.38,.016,.021,3,False),(1.8,.015,.015,3,False),
            (5.,.028,.014,5,False),(.78,.012,.009,6,False),(.035,.019,.022,6,False),
            (.65,.018,.025,5,True),(3.5,.035,.02,5,True)):
        q,shift,info=M.direction(curve,chart,normal,power,space)
        j=len(history);history.append(info)
        for gain in (1.,.55,.27,.12,.05,.018):
            shape_gain=gain*q
            if not np.any(abs(shape_gain)>1.e-11):continue
            pair=shift*gain
            predictions=M.score(shape_gain,pair)
            offers.append((shape_gain,pair,j,gain,predictions))
    return offers,dict(actual_signed=check,systems=history)


@measured('C_rank_Schur_spatial_and_joint_directions_by_actual_five_patch_shapes_and_both_physical_registrations')
def judge(world,mer,atoms,offers,gs,rr,geom,c):
    if not offers:return None,[],[]
    # Full two-jet curvature in the original material sample is already in predictions. Scores for changed
    # material coordinates only order candidates here; the physical comparisons below use each exact map.
    def costs(item):
        a=item[-1];v=a['actual_at_original_labels'];e=a['metric_with_first_material_variation']
        return e,v,max(0.,v-.992)+1.35*e+.16*np.sqrt(a['mean_square'])
    ids=set()
    for col in range(3):
        kk=sorted(range(len(offers)),key=lambda j:costs(offers[j])[col])
        ids.update(kk[:5])
        for q in set(item[2] for item in offers):
            ids.add(next(i for i in kk if offers[i][2]==q))
    small=[subrule(gs,rr)];data=[];ranked=[];world=SavedJets(world,gs+small)
    prior_eta=error(rr)
    for j in sorted(ids):
        q,u,idx,gain,pred=offers[j];move=NormalWorld(world,mer,atoms,q)
        registered=bool(np.max(abs(u),initial=0.)>1.e-12)
        try:
            rr0=simple(move,small)[0];v=MaterialWorld(move,mer,atoms,u) if registered else move
            r=simple(v,small)[0] if registered else rr0
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            data.append(dict(index=j,error=str(exc)));continue
        k0=max(r['max_principal'],rr0['max_principal'])*geom['tau']
        data.append(dict(index=j,system=idx,gain=gain,positions_changed=True,material_chart_changed=registered,
                         shape_curvature_original_labels=rr0['max_principal'],observed=r,estimated=pred,
                         chart_Lipschitz_per_factor=getattr(v,'lip',0.),chart_factors=getattr(v,'steps',0)))
        if r['eta']<=prior_eta+.006 and k0<=max(1.002,geom['curvature_ratio']+.006):
            ranked.append((max(0.,k0-.994)+1.2*r['eta'],j,registered,move,v))
    chosen=sorted(ranked,key=lambda z:z[0])[:4]
    for flag in (False,True):
        row=next((v for v in sorted(ranked,key=lambda z:z[0]) if v[2]==flag),None)
        if row is not None and row[1] not in [v[1] for v in chosen]:chosen.append(row)
    winner=None;full=[]
    for _,j,reg,move,v in chosen:
        q,u,idx,gain,pred=offers[j];rows=simple(v,gs);eta=error(rows);rec=dict(index=j,system=idx,gain=gain,
            material=reg,eta=eta,worst=max(rows,key=lambda a:a['eta']));full.append(rec)
        if eta>prior_eta+.002:continue
        before=simple(move,gs) if reg else rows
        g=evaluate(v,rows,115,previous=(move,before) if reg else None);cur=g['curvature_ratio']
        rec.update(geometry=g,original_physical_peak=max(before,key=lambda a:a['max_principal']))
        if not advances(prior_eta,geom,eta,g):continue
        fd=signed_check(v);rec['physical_two_jet']=fd
        if any(not np.isfinite(k['max']) or k['max']>.001 for k in fd):continue
        score=(not g['finite_pass'],objective(eta,g))
        if winner is None or score<winner[0]:winner=(score,v,move,rows,before,g,reg,q,u,rec)
    return winner,data,full


def main(orig,child,screw,disk,out):
    out.mkdir(parents=True,exist_ok=True);a={};st=dict(material=ID,complete=False,updates=[],rounds=[],
            continuous_reach_verified=False,continuous_metric_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(t['exclusive_ns'] for t in SCIENCE.values())
        tmp=out/'summary.partial';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        np.savez_compressed(out/'r940c-material-stress-and-spatial-normal-fields.npz',**a)
    try:
        mer=Meridian();w,a,h,gs,c=current(orig,child,screw,disk,mer)
        st['parent']=dict(space=h['true_parent']['source_space']+len(h['accepted']),maps=h['true_parent']['source_maps'],
                          exclusive_ns=h['exclusive_scientific_ns'],complete=h['complete'])
        w=SavedJets(w,gs);rr=simple(w,gs);geo=evaluate(w,rr,121)
        st['initial']=dict(rows=rr,geometry=geo);save();previous_shape=None;original=[]
        for it in range(3):
            new=growth(rr+original);gs.append(new);w=SavedJets(w,gs)
            rr+=simple(w,[new]);atoms,sources=make_atoms(w,mer,rr,geo['tau'],min(it,1))
            M=Linearization(w,mer,atoms,rr,geo['tau'],min(1,it));M.material_alignment=schur_rows(w,mer,atoms,geo);offers,mod=paid_models(M,w,mer)
            info=dict(systems=mod,supports=sources,number_of_normal_atoms=atoms.n,number_of_material_atoms=len(atoms.map_indices))
            st['rounds'].append(info);save()
            got,info['previews'],info['trials']=judge(w,mer,atoms,offers,gs,rr,geo,c)
            if got is None:info['exit']='no spatial recovery passed the full metric and geometry comparisons';save();break
            _,w,previous_shape,rr,original,geo,reg,q,u,rec=got
            j=str(it)
            for k,value in (('centers',atoms.centers),('matrices',atoms.matrix),('normals',atoms.normal),('degrees',atoms.degree),('amplitudes',q),('material_shifts',u)):
                a['normal_stress_'+k+'_'+j]=value
            st['updates'].append(dict(spatial=True,material=reg,trial=rec));save()
        heldout=material_rule(153,331,.642);new=simple(w,[heldout])[0]
        st.update(complete=True,final=rr,held_out=new,geometry=evaluate(w,rr+[new],131,previous=(previous_shape,original) if previous_shape is not None else None,dense=True))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','parent','updates','held_out','geometry','exclusive_scientific_ns')},
                   default=listify,allow_nan=False,separators=(',',':')),flush=True)


paid_models=measured('C_two_material_coordinate_Schur_factorizations_and_real_signed_spatial_directions')(models)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('original','thirteen','screw','disk','out'):p.add_argument(name,type=Path)
    a=p.parse_args();main(a.original,a.thirteen,a.screw,a.disk,a.out)
