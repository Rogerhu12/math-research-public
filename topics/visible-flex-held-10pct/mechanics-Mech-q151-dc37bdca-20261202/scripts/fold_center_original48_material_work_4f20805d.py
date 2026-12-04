"""Read the missing five-degree material directions at a measured original48 M9 center."""
import argparse
import json
import shutil
import tempfile
import time
from pathlib import Path

import numpy as np

import amplitude_radial_finish_4f20805d as pieces
import fold_center_original48_material_inputs_4f20805d as inputs
from fold_source_checkpoint_4f20805d import atomic_json

work,material,center = inputs.work,inputs.material,inputs.center
cp,fold,require,radial = inputs.cp,inputs.fold,inputs.require,inputs.radial
STEPS=np.array([1e-4,-1e-4,5e-5,-5e-5])


def sweep(a,rule,new,x,V,trials,sig):
    n,m=V.shape
    calls=work.blocks.spans(rule)
    expected=328 if rule.meta['order']==3 else 556
    require(len(calls)==expected and len(rule.u)==128,'Different original source integration')
    st=dict(energy=np.zeros(2),gradient=np.zeros(n),direct=np.zeros(m),absolute_work=np.zeros(m),
            shifts=np.zeros((len(trials),4)),area=np.full((len(trials),4),np.inf),base_area=np.full(1,np.inf))
    file=a.out/'material_work'/sig/'prefix.npz'
    file.parent.mkdir(parents=True,exist_ok=True)
    start=0
    if file.exists():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['contract'])==sig and np.array_equal(z['trials'],trials),'Wrong saved directional work')
            start=int(z['done'])
            for key,v in st.items():
                require(z[key].shape==v.shape and np.isfinite(z[key]).all(),'Invalid work prefix '+key)
                st[key]=z[key].copy()
        require(0<start<=expected,'Invalid saved source block count')
    for index in range(start,expected):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved same-field material work prefix')
        chart,side,part=calls[index]
        piece=pieces.ChartBlock(rule,chart,side,part)
        (block,j0,_),=radial.SplitQuadrature(new,piece,False).blocks()
        jets=work.apply_directions(block.basis,V)
        y,f,um,ub,area=work.forces(block,x)
        st['energy']+=(um.sum(),ub.sum())
        st['gradient']+=block.basis.adj(f)
        st['base_area'][0]=min(st['base_area'][0],float(np.min(area/j0)))
        for force,virtual in zip(f,jets,strict=True):
            J=virtual.reshape(m,-1)
            st['direct']+=J@force.ravel()
            st['absolute_work']+=np.abs(J)@np.abs(force.ravel())
        for t,j in enumerate(trials):
            for k,step in enumerate(STEPS):
                moved=y.copy()
                for d,dj in enumerate(jets,1):
                    moved[d]+=step*dj[j]
                _,jac,em,eb=block.forms_at(moved)
                de=block.s.invariant(em,block.Cm)[0]-um
                db=block.s.invariant(eb,block.Cb)[0]-ub
                st['shifts'][t,k]+=de.sum()+db.sum()
                st['area'][t,k]=min(st['area'][t,k],float(np.min(jac/j0)))
        if (index+1)%4==0 or index+1==expected:
            work.checkpoint(file,contract=sig,trials=trials,done=index+1,**st)
    require(st['base_area'][0]>0,'Original material field lost orientation')
    return st,dict(completed=expected,restored=start,checkpoint=str(file.relative_to(a.out)),sha256=radial.sha(file))


def summarize(p,order,new,field,src,D,V,ok,columns,trials,st,receipt):
    x,m,_,oldg=src
    obs=m['latest_observation']
    energies=st['energy']/1000
    for i,key in enumerate(('membrane_J','bending_J')):
        require(abs(energies[i]-obs[key])<=max(2e-18,1e-7*abs(obs[key])),'Measured positive energy not reproduced')
    g=st['gradient']; d0=len(oldg)
    err=float(np.max(abs(g[:d0]-oldg)))
    require(err<1e-8 and np.isfinite(g).all(),'Original complete signed gradient failed source replay')
    old_l2=float(np.linalg.norm(D.T@oldg))
    off,rows=new.projected_equator(np.deg2rad(p['degree']))
    results=[]
    for j,column in enumerate(columns):
        item=dict(column)
        direct=st['direct'][j]
        by_old=oldg@V[:d0,j]+g[d0:]@V[d0:,j]
        leak=item['old_section_leakage_weight']*old_l2
        rounderr=32*np.finfo(float).eps*(st['absolute_work'][j]+np.abs(V[:,j])@np.abs(g))*receipt['completed']
        uncertainty=float(abs(by_old-direct)+leak+rounderr)
        item.update(direct_work=float(direct),old_gradient_plus_new_coordinate_work=float(by_old),summation_error_estimate=float(rounderr),
                    retained_section_leakage_bound=float(leak))
        if j in trials:
            k=trials.index(j)
            delta=st['shifts'][k]
            fd=(delta[::2]-delta[1::2])/(2*STEPS[::2])
            allowed=[]
            for ss in STEPS:
                xf=field+ss*V[:,j]
                allowed.append(dict(actual_C_S_mm=(off+rows@xf).tolist(),
                                    gauge_inf=float(np.max(abs(new.gauge@xf))),
                                    registration_min_eigen_mm2=float(new.strains(xf)['registration_min_eigen_mm2'])))
            bad=max(np.max(abs(np.asarray(r['actual_C_S_mm'])-[p['C_mm'],0.])) for r in allowed)
            require(bad<1e-8 and max(r['gauge_inf'] for r in allowed)<1e-8 and
                    min(r['registration_min_eigen_mm2'] for r in allowed)>0 and st['area'][k].min()>0,
                    'Finite trial left fixed C/S or lost physical pose')
            uncertainty+=float(max(abs(fd[1]-direct),abs(fd[1]-fd[0])))
            item.update(finite_steps=STEPS.tolist(),same_section_energy_change_J=(delta/1000).tolist(),
                        centered_source_derivatives=fd.tolist(),finite_pose=allowed,min_area_ratios=st['area'][k].tolist(),
                        sampled_energy_decrease=bool(np.min(delta)<0))
        item.update(uncertainty=uncertainty,engineering_stationarity_excluded=
                    bool(ok[j] and abs(direct)-uncertainty>radial.GATE),
                    inner_stationarity_excluded=bool(ok[j] and abs(direct)-uncertainty>m['solver_tolerances']['inner']))
        results.append(item)
    return dict(source_order=order,center_x_sha256=m['x_sha256'],fixed_C_S_mm=(off+rows@field).tolist(),
                source_membrane_J=float(energies[0]),source_bending_J=float(energies[1]),old_gradient_replay_inf=err,
                stored_fixed_section_projected_l2=old_l2,gradient_sha256=radial.digest(g),block_receipt=receipt,
                actual_work=results,any_resolved_direction_excludes_engineering_stationarity=
                any(row['engineering_stationarity_excluded'] for row in results))


def resume(a,tmp):
    run,attempt,case,_,_=a.resume.split('/')
    f=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    mf=json.loads(f.read_bytes())
    sha=radial.sha(f)
    require(mf['script_sha256']==radial.sha(Path(__file__)) and
            mf['case']==a.resume.split('/')[2] and str(mf['run_id'])==a.resume.split('/')[0],
            'Different work prefix producer')
    names=[n for n in mf['outputs'] if n.startswith(('material_work/','native_material_borders/')) and n.endswith('.npz')]
    if names:
        folder,proof=inputs.fetch.fetch_members(a,a.resume,names,tmp)
        require(proof['receipt_sha256']==sha,'Wrong archived work prefixes')
        for name in names:
            dest=a.out/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(folder/name,dest)


def run(a,p,tmp):
    if a.resume: resume(a,tmp)
    plan,levels,mfsha=inputs.read_center(a,p,tmp)
    old,D,parts,rules,records=inputs.old_model(a,p,plan,levels,tmp)
    new,geometry=material.extend(old)
    border,border_proof=inputs.native_borders(a,p,old,new,parts)
    del parts
    V,ok,columns=inputs.directions(old,new,D,border,geometry,p['degree'])
    del border
    field=np.r_[levels[3][0],np.zeros(len(material.DEGREES))]
    of,rr=new.projected_equator(np.deg2rad(p['degree']))
    require(np.max(abs(of+rr@field-[p['C_mm'],0.]))<1e-8 and np.max(abs(new.gauge@field))<1e-8,
            'Augmented field changed its original constraints')
    fold.wall(new,p['h_mm'])
    nearest=[material.DEGREES.index(angle) for angle in (p['degree']-5,p['degree']+5)]
    trials=[j for j in nearest if ok[j]]
    native=dict(geometry=geometry,source_snapshot_sha256=p['material_source'],native_reference_h_mm=old.h,
                measured_native_borders=border_proof,original_parent_replay=records)
    atomic_json(a.out/'material_coordinate_replay.json',native)
    disk={}
    for order in (3,5):
        if order==5:
            allowed=[j for j,row in enumerate(disk['G3']['actual_work']) if ok[j]]
            if allowed:
                best=max(allowed,key=lambda j:abs(disk['G3']['actual_work'][j]['direct_work']))
                if best not in trials: trials.append(best)
        sig=center.nested.signature([a.plan_sha,order,rules[order].meta,p['x_sha256'],radial.digest(V),trials,STEPS.tolist()])
        st,coverage=sweep(a,rules[order],new,field,V,trials,sig)
        doc=summarize(p,order,new,field,levels[order],D,V,ok,columns,trials,st,coverage)
        atomic_json(a.out/('G'+str(order)+'_measured_material_work.json'),doc)
        disk['G'+str(order)]=doc
    out=dict(actual=p['actual'],receipt_sha256=mfsha,degree=p['degree'],h_mm=p['h_mm'],C_mm=p['C_mm'],
             original_x_sha256=p['x_sha256'],retained_physical_dimension=old.size,
             source_directions=len(material.DEGREES),native_resolved_directions=int(np.count_nonzero(ok)),
             independently_rejected_both_sources=[deg for i,deg in enumerate(material.DEGREES)
                if all(disk[k]['actual_work'][i]['engineering_stationarity_excluded'] for k in ('G3','G5'))],
             scope='Fixed C/S and six body gauges. Small individual work does not bound every linear combination.',
             new_equilibria=0,new_complete_spectra=0,new_critical_thickness=None)
    atomic_json(a.out/'measured_material_work_pair.json',out)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--resume')
    ap.add_argument('--minutes',type=float,default=245.)
    a=ap.parse_args()
    if not a.plan.is_absolute(): a.plan=a.base/a.plan
    a.deadline=time.monotonic()+a.minutes*60.
    require(radial.sha(a.plan)==a.plan_sha,'Different signed material test')
    p=json.loads(a.plan.read_bytes())
    require(all(radial.sha(a.base/key)==v for key,v in p['sources'].items()) and
            radial.sha(a.base/p['fold_plan'])==p['fold_plan_sha256'],'Different physical source')
    a.grid_dir.mkdir(parents=True,exist_ok=True); a.out.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp: run(a,p,Path(tmp))
    except TimeoutError as exc:
        atomic_json(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        atomic_json(a.out/'incomplete.json',dict(status='failed',reason=str(exc)))
        raise


if __name__=='__main__':
    main()
