"""Physical Frenet collocation and signed finite all-triangle witness restoration on the restored broad shell."""
import argparse,hashlib,json,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import put
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_finite_latitude_poses_on_the_broad_shoulder import Posed
from r935_positive_two_coordinate_spline_changes_on_the_same_material import Registered
from r935_solve_the_whole_actual_broad_shoulder import observe,observer,FAIL
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface
from r935_public_all_coefficients_periodic_spatial_solve import linear_system,jac_check
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_fd
from r935_full_log_metric_and_ordered_contact_spline_derivatives import check_log
from r935_bounded_signed_contact_rows_and_close_material_pairs import check_contacts
from r935_whole_shell_search_on_the_bounded_flat_return_material import geometry_passes
from r935_wide_turn_physical_restoration_on_the_same_complete_material import improves,compact,metrics
from r935_closed_latitude_curvature_and_all_cartesian_columns import body,candidates,check
from r935_all_triangle_witness_and_jensen_diameter_restoration import directions
from r935_exact_center_curvature_correction_on_the_actual_shell import generate as fix_curvature
from r935_move_the_complete_ungripped_cylinder_on_the_same_material import WaistTranslation,hard_paths,check as check_waist


def pose_history(S,art,cfg):
    rec=cfg['pose']
    if art.stat().st_size!=rec['size'] or hashlib.sha256(art.read_bytes()).hexdigest()!=rec['sha256']:
        raise ValueError('incorrect whole-latitude artifact')
    with zipfile.ZipFile(art) as f:
        ns=[n for n in f.namelist() if n.split('/')[-1]=='summary.json']
        if len(ns)!=1:raise ValueError('unclear pose state')
        old=json.loads(f.read(ns[0]))
    if old['material']!=S.base.tag() or old['parent']['artifact']!=cfg['parent']['id']:
        raise ValueError('physical source uses different initial surface or target')
    for a in old['accepted']:
        typ={'Cartesian':Surface,'chart':Registered,'pose':Posed}[a['kind']]
        S=typ(S,Basis(*a['breaks']),a['q'])
    verified=None
    if old.get('status')=='completed finite same-material shape search' and old['stages']:
        sample=old['stages'][-1][-1]['parts']['entire']
        t=S.orbit(np.array([sample['y']]),np.array([sample['phi']]),0.)['six'][0,1:3]
        verified=float(np.max(abs(t@t.T-sample['actual_Gram'])))
        if not np.isfinite(verified) or verified>3e-10:raise ArithmeticError('last pose/registration shape disagrees with original held-out point')
    return S,dict(run=rec['run'],source_status=old.get('status'),source_count=len(old['accepted']),restored_gram_error=verified,
                  additions=[(a['kind'],a['mode'],a['k'],a['it']) for a in old['accepted']])


def run(cfg,initial,parent):
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(exist_ok=True,parents=True)
    F=Material(book,cfg['panels']);S,first=restore(F,initial,cfg);S,second=pose_history(S,parent,cfg)
    st=dict(material=F.tag(),first=first,second=second,accepted=[],trials=[],levels=[],checks=[],linear_programs=[],
            whole_qualification=False,continuous=False)
    save=lambda:put(out/'summary.json',st)
    print('restored complete Cartesian and latitude state',second,flush=True);save()
    try:
        for k,lv in enumerate(cfg['levels']):
            knots=np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B])
            bas=Basis(knots,lv['angular_modes']);nets=[observer(book,lv,cfg,bas,F,i) for i in range(3)]
            ph=np.linspace(0.,np.pi,lv['phases']).tolist()
            # The old held-out material extremum becomes a named input. A new grid remains independent.
            for net in nets[:2]:
                net.y=np.unique(np.r_[net.y,cfg['named_curvature_y']])
                h=np.diff(net.y);net.wy=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
                net.id=['actual previous curvature neighborhood',net.id,net.y.tolist()]
                ph+=list(np.remainder(np.asarray(cfg['named_curvature_p'])-net.p[0],2*np.pi))
            ph=sorted(set(float(b) for b in ph if 0<=b<=np.pi))
            gr,z=observe(S,nets[:2],ph)
            # The entire non-gripped waist may change pose while its true intrinsic
            # circumference and the positions and markings of the two grip disks stay fixed.
            waist_offers=[]
            for dx,dy in cfg['free_waist_xy']:
                for start,end in lv['waist_windows']:
                    xy=[dx,dy];new=WaistTranslation(S,xy,start,end)
                    bounds=hard_paths(new)
                    if sum(abs(a) for a in bounds['cumulative_cylinder_shift'])>cfg['waist_l1_trust']:
                        continue
                    signed=max(check_waist(S,g,xy,start,end) for g in gr)
                    if not np.isfinite(signed) or signed>1e-9:raise ArithmeticError('incorrect full waist finite Gram translation')
                    g1,z1=observe(new,nets[:2],ph);m=metrics(z1)
                    good=improves(z1,z) and m[3]<=metrics(z)[3]+.04
                    wr=dict(k=k,kind='complete ungripped waist',xy=xy,start=start,end=end,eligible=bool(good),
                            finite_geometry=bool(geometry_passes(z1['physical'])),gram_identity_debit=signed,
                            recomputed_winding_bound=bounds,**compact(z1))
                    st['trials'].append(wr)
                    if good:waist_offers.append(((not wr['finite_geometry'],8*m[0]+m[1]+.30*m[2]),new,g1,z1,wr))
            if waist_offers:
                _,S,gr,z,wr=min(waist_offers,key=lambda a:a[0])
                st['accepted'].append(dict(k=k,it=-1,kind='waist',xy=wr['xy'],window=[wr['start'],wr['end']],
                                           finite_geometry=wr['finite_geometry']))
                print('actual displaced entire waist and preserved fixed disks',wr,flush=True)
            save()
            for it in range(lv['iterations']):
                ds=linear_system(gr,S,bas)
                bo=[]
                for trial,fields,meta in fix_curvature(S,gr,ds,z['physical'],lv):
                    gg,zz=observe(trial,nets[:2],ph);m=metrics(zz);yes=improves(zz,z)
                    rec=dict(k=k,it=it,kind='exact center curvature repair',eligible=bool(yes),
                             finite_geometry=bool(geometry_passes(zz['physical'])),**meta,**compact(zz))
                    st['trials'].append(rec)
                    if yes:bo.append(((not rec['finite_geometry'],8*m[0]+m[1]+.30*m[2]),trial,gg,zz,fields,rec))
                if bo:
                    _,S,gr,z,fields,rec=min(bo,key=lambda e:e[0])
                    st['accepted'].append(dict(k=k,it=it,kind='exact curvature repair',fields=fields,
                                               finite_geometry=rec['finite_geometry']))
                    print('true compact curvature repair',k,it,rec,flush=True);save();ds=linear_system(gr,S,bas)
                errs=[*jac_check(gr,ds,S,bas,cfg['directions'][:1],cfg['signed_step']),
                    *check_log(gr,ds,bas,S,cfg['directions'][:1],cfg['signed_step']),
                    *check(S,gr,ds,bas,cfg['directions'][1],cfg['signed_step']),
                    hold_fd(S,gr,bas,z['physical'],cfg['directions'][1],cfg['signed_step']),
                    check_contacts(S,gr,bas,lv['pairs_per_sign'],lv['contact_band'],
                                   cfg['directions'][0],cfg['signed_step'])['relative']]
                st['checks'].append(dict(k=k,it=it,errors=errs));save()
                if not np.isfinite(errs).all() or max(errs)>cfg['jac_tol']:
                    print('signed complete Cartesian check failed',k,it,errs,flush=True);break
                gc=candidates(S,gr,ds,bas,z['physical'],lv)
                try:
                    macro,records=directions(S,gr,ds,bas,[v for v,_ in gc],lv)
                except FAIL as ex:macro=[];records=[dict(error=str(ex))]
                st['linear_programs'].append(dict(k=k,it=it,records=records));save()
                offered=[]
                for kind,pool in [('full opposite triangle support',macro),('periodic curvature and physical cuts',gc)]:
                    for idx,(q,meta) in enumerate(pool):
                        for f in cfg['fractions']:
                            candidate=Surface(S,bas,f*q)
                            try:
                                gg,zz=observe(candidate,nets[:2],ph);m=metrics(zz)
                                ok=improves(zz,z)
                                row=dict(kind=kind,mode=idx,fraction=f,eligible=bool(ok),true_finite_geometry=geometry_passes(zz['physical']),
                                         fixed_finite_target=F.tag(),**compact(zz))
                                if ok:offered.append(((not row['true_finite_geometry'],8*m[0]+m[1]+.30*m[2]),candidate,gg,zz,f*q,row))
                            except FAIL as ex:row=dict(kind=kind,mode=idx,fraction=f,error=str(ex))
                            st['trials'].append(dict(k=k,it=it,**row))
                        if kind.startswith('periodic'):
                            st['checks'][-1].setdefault('circle_operators',[]).append(meta)
                if not offered:
                    print('no additional eligible finite world step',k,it,flush=True);save()
                    if bo:continue
                    break
                _,S,gr,z,q,row=min(offered,key=lambda v:v[0])
                st['accepted'].append(dict(k=k,it=it,grid=bas.name,q=q.tolist(),method=row['kind'],mode=row['mode'],
                                           finite_geometry=row['true_finite_geometry']))
                print('true all-angle or all-triangle physical step',k,it,row,flush=True);save()
            level=[]
            for j,net in enumerate(nets):
                angle=ph if j<2 else np.linspace(0.,np.pi,2*lv['phases']+1).tolist()
                gg,zz=observe(S,[net],angle);g=gg[0]
                six=S.orbit(g.y,g.p,0.)['six'];info=body(six,g,F)['stats']
                section=boundary_and_sections(S,g)
                row=dict(physical=zz['physical'][0],gram=zz['gram'][0],metrics=compact(zz),curvature_equation=info,parts=section)
                level.append(row);print('actual whole-image and latitude result',k,j,row['metrics'],info,section['entire'],flush=True)
            st['levels'].append(level);st['exports']=write_meshes(S,nets[-1],[0.,np.pi/2,np.pi],out,snapshot);save()
        st['status']='complete finite original material and both registered phases'
    except Budget as ex:st['status']='budget at '+str(ex)
    except FAIL as ex:st['status']='retained unresolved '+str(ex)
    finally:
        st['costs']=dict(book.work);st['calls']=dict(book.calls);save();print(st.get('status'),len(st['accepted']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--initial',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.initial,a.parent)
