"""Continue the actual returned free disk with a common Cartesian representation and a material-eliminated spatial step."""
import argparse
import json
from pathlib import Path
import time

import numpy as np

from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import (
    current,Meridian,ID,growth,material_rule,SavedJets,simple,error,physical_cloud,joint_geometry,
    make_atoms,Linearization,paid_models,judge)
from r940c_same_material_motion_and_physical_control_for_the_actual_disk import evaluate,schur_rows
from r940c_true_cartesian_disk_transfer_and_physical_coefficient_directions import (
    propose,compare,retention,Body)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify


def write(out,st,arrays):
    st['science']=SCIENCE
    st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
    p=out/'summary.partial'
    p.write_text(json.dumps(st,allow_nan=False,default=listify,separators=(',',':'))+'\n')
    p.replace(out/'summary.json')
    tmp=out/'fields.partial.npz'
    np.savez_compressed(tmp,**arrays)
    tmp.replace(out/'r940c-complete-cartesian-disk-and-material-eliminated-spatial-field.npz')


def main(original,thirteen,screw,disk,out):
    out.mkdir(parents=True,exist_ok=True)
    a={};st=dict(material=ID,source_run=46485861287,complete=False,updates=[],rounds=[],
                 continuous_reach_verified=False,continuous_metric_verified=False)
    started=time.monotonic()
    try:
        mer=Meridian();w,_,old,gs,c=current(original,thirteen,screw,disk,mer)
        st['parent']=dict(complete=old['complete'],space=old['true_parent']['source_space']+len(old['accepted']),
                          maps=old['true_parent']['source_maps'],exclusive_ns=old['exclusive_scientific_ns'])
        rr=simple(SavedJets(w,gs),gs);original_rows=[];last_physical=None
        geo=evaluate(w,rr,121)
        st['initial']=dict(rows=rr,geometry=geo);write(out,st,a)
        for i in range(5):
            if i and time.monotonic()-started>4400:
                st['stop_reason']='saved current spatial field before starting another full comparison';break
            level=min(1,i);new=growth(rr+original_rows);gs.append(new)
            rr+=simple(w,[new]);geo=evaluate(w,rr,121)
            record=dict(round=i,initial_peak=error(rr),initial_geometry=geo);st['rounds'].append(record)
            base=None;win=None; schur_first=(i%2==1)
            for method in (('normal','spline') if schur_first else ('spline','normal')):
                if method=='spline':
                    try:
                        base,offers,record['spline_models']=propose(w,rr,geo,level)
                        write(out,st,a)
                        got,record['spline_previews'],record['spline_replays']=compare(w,base,offers,gs,rr,geo,c)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        record['spline_error']=type(exc).__name__+': '+str(exc);got=None
                    if got is None:continue
                    _,_,rr,geo,fraction,newbody,trial=got
                    key=str(len(st['updates']))
                    if fraction!=1.:
                        a['C_base_n_'+key]=np.array(base.n);a['C_base_coefficients_'+key]=base.coeff
                    a['C_new_n_'+key]=np.array(newbody.n);a['C_new_coefficients_'+key]=newbody.coeff
                    a['C_transfer_fraction_'+key]=np.array(fraction)
                    w=retention(w,base,newbody,fraction);last_physical=None;original_rows=[]
                    win=dict(method='Cartesian disk',spatial=True,material_map=False,fraction=fraction,
                             exact_zero_step_inherited=bool(fraction==0.),finite_grid=newbody.n,trial=trial)
                else:
                    cached=SavedJets(w,gs);atoms,record['normal_supports']=make_atoms(cached,mer,rr,geo['tau'],level)
                    M=Linearization(cached,mer,atoms,rr,geo['tau'],level)
                    M.material_alignment=schur_rows(cached,mer,atoms,geo)
                    opts,record['Schur_models']=paid_models(M,cached,mer);write(out,st,a)
                    got,record['Schur_previews'],record['Schur_replays']=judge(cached,mer,atoms,opts,gs,rr,geo,c)
                    if got is None:continue
                    _,w,last_physical,rr,original_rows,geo,reg,q,u,trial=got
                    key=str(len(st['updates']))
                    for k,value in (('centers',atoms.centers),('matrices',atoms.matrix),('normals',atoms.normal),
                                     ('degrees',atoms.degree),('amplitudes',q),('material_shifts',u)):
                        a['C_Schur_'+k+'_'+key]=value
                    win=dict(method='normal and material',spatial=True,material_map=reg,trial=trial)
                if win is not None:break
            if win is None:
                record['stop']='neither actual spatial family passed its finite comparisons';write(out,st,a);break
            st['updates'].append(win);write(out,st,a)
        held=simple(w,[material_rule(157,331,.718)])[0]
        st.update(complete=True,final=rr,held_out=held,geometry=evaluate(w,rr+[held],131,
                  previous=(last_physical,original_rows) if last_physical is not None else None,dense=True))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        write(out,st,a)
        print(json.dumps({k:st.get(k) for k in ('complete','parent','updates','held_out','geometry','exclusive_scientific_ns','error')},
                         default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('original','thirteen','screw','disk','out'):p.add_argument(name,type=Path)
    args=p.parse_args();main(args.original,args.thirteen,args.screw,args.disk,args.out)
