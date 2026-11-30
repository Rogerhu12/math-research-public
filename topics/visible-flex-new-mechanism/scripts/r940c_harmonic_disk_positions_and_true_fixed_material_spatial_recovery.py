"""Drive the real C shell with two eliminated harmonic coordinates and true physical radius fields."""
from pathlib import Path
import argparse,json
import numpy as np
from r940c_actual_spherical_twists_global_physical_frames_and_full_material_registration import (
    restore,Rate,Twist,Field,Applied,Registered,PositiveMap,Meridian,SavedJets,growth,patches,
    simple,material_rule,error,physical_cloud,joint_geometry,fixed_support,signed_check,subrule,ID)
from r940c_fixed_metric_squared_distance_and_true_sphere_map_on_the_five_spatial_updates import SurfaceSpace
from r940c_complete_free_disk_Dirichlet_angles_and_their_physical_radius_response import (
    DiskModes,Problem,PhysicalDisk,directions)
from r940c_real_spherical_Dirichlet_response_and_both_principal_curvature_spatial_controls import control
from r940c_complete_hard_cap_ambient_spherical_plane_and_positive_radial_motion import world_offers
from r940c_axial_free_disk_positions_and_certified_compact_plane_coordinates import complete_options as axial_options
from r940c_zero_first_jet_ambient_curvature_repairs_on_the_real_harmonic_disk import options as repair_offers
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


def receive(root9,root13,latest,mer):
    w,arr,parent,prior,groups,c=restore(root9,root13,mer,'annular')
    f=next(latest.rglob('r940c-spherical-twists-whole-registration-and-physical-frame.npz'))
    h=json.loads(f.with_name('summary.json').read_text())
    if h['material']!=ID or h['parent']!=46458281734 or h['parent_kind']!='annular':
        raise ValueError('incompatible real sphere branch')
    if h.get('initial',{}).get('spatial_count')!=13:raise ValueError('missing thirteen-state parent')
    with np.load(f,allow_pickle=False) as z:arr={k:z[k].copy() for k in z.files}
    for i,v in enumerate(h['updates']):
        j=str(i);kind=v['kind']
        if kind=='twist':
            axes=[];qq=[]
            for k in range(int(arr['twist_count_'+j])):
                u=j+'_'+str(k);knots=arr['twist_knots_'+u];axes.append(Rate(arr['twist_axis_'+u],float(knots[0]),knots))
                qq.append(arr['twist_control_'+u])
            w=Twist(w,c,axes,qq)
        elif kind=='coordinates':
            sp=SurfaceSpace(arr['cartesian_edges_'+j],int(arr['cartesian_angular_'+j]))
            w=Applied(w,[Field(sp,arr['cartesian_shape_'+j])],[1.])
        elif kind=='full material':
            w=Registered(w,mer,PositiveMap(arr['material_cuts_'+j],arr['material_controls_'+j]))
        else:raise ValueError('unrecognized true accepted change')
    rr=h.get('final') or h['initial']['rows']
    observed=rr+([h['held_out']] if h.get('held_out') else [])
    groups.extend((growth(observed),material_rule(139,293,.631)))
    for row in h['rounds']:
        labels=row.get('physical_axis_labels',[]);by={}
        for k,t,p in labels:by.setdefault(k,[]).append([[t,p]])
        if by:groups.append(patches(by))
    return w,arr,h,groups,c


@measured('true_complete_disk_shapes_for_the_two_harmonic_fields_and_prescribed_radii')
def trial(shape,mer,c,grids,rows,prior,shots,sg):
    rank=[];small=[];full=[];pre=[]
    def preview(i):
        w,tag,saved=shots[i]
        try:r=simple(w,sg)[0]
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            small.append(dict(model=tag,error=str(exc)));return
        eta=r['eta'];k=r['max_principal']*prior['tau'];small.append(dict(model=tag,eta=eta,kappa_tau=k))
        if np.isfinite(eta+k) and eta<error(rows)+.003:
            pre.append((eta+.16*max(0.,k-1.),i,r))
            if k<max(1.002,prior['curvature_ratio']+.005):rank.append((max(0.,k-.995)+1.3*eta,i))
    for i in range(len(shots)):preview(i)
    # Restore thickness at the current real peaks and at two proposed harmonic shapes.
    # Each composition is a new physical trial and its full tensor and geometry are re-read below.
    choices=[(shape,dict(kind='retained prior shape'),('identity',),rows)]
    for fam in ('ambient','material-polynomial','axial embedded disk'):
        v=next((u for u in sorted(pre,key=lambda u:u[0]) if shots[u[1]][1]['kind']==fam),None)
        if v is not None:
            _,i,r=v;w,tag,param=shots[i];choices.append((w,tag,param,rows+[r]))
    for base,baseinfo,param,peaks in choices:
        for w,meta,coeff in repair_offers(mer,base,peaks,prior['tau'],error(rows)):
            i=len(shots);shots.append((w,dict(kind='spatial curvature',underlying=baseinfo,repair=meta),('repair',param,coeff)))
            preview(i)
    chosen=sorted(rank)[:6]
    for kind in ('material-polynomial','ambient','spatial curvature','axial embedded disk'):
        row=next((a for a in sorted(rank) if shots[a[1]][1]['kind']==kind),None)
        if row is not None and row not in chosen:chosen.append(row)
    axial=[(row['eta']+.16*max(0.,row['kappa_tau']-1.),i) for i,row in enumerate(small)
           if 'eta' in row and row['model']['kind']=='axial embedded disk']
    if axial and all(i!=min(axial)[1] for _,i in chosen):chosen.append(min(axial))
    winner=None
    for _,i in chosen:
        w,tag,param=shots[i];rr=simple(w,grids);eta=error(rr);t=dict(model=tag,eta=eta);full.append(t)
        isaxial=param[0]=='axis-graph' or (param[0]=='repair' and param[1][0]=='axis-graph')
        if eta>error(rows)+.003 and not isaxial:continue
        cloud=physical_cloud(w,rr,121);g=joint_geometry([cloud]);support=fixed_support(w,[grids[0],grids[-1]],c)
        if isaxial:
            ax=param[1] if param[0]=='axis-graph' else param[1][1]
            axial_support=fixed_support(w,[grids[0],grids[-1]],np.array([0.,0.,1.24-ax[0]]))
            t['axial_support']=axial_support
            if axial_support['minimum']>support['minimum']:support=axial_support
        t.update(geometry=g,support=support)
        if eta>error(rows)+.003:continue
        if not (g['grip_pass'] and g['held_fraction']>.30 and g['partner_margin']>=0 and
                g['ball_defect']<=3.e-8 and support['minimum']>g['tau']):continue
        cur=g['curvature_ratio'];before=prior['curvature_ratio']
        if not ((cur<1 and eta<error(rows)-1e-5) or (before>1 and cur<before-.00015)):
            continue
        chk=signed_check(w);t['physical_two_jet']=chk
        if max(x['max'] for x in chk)>7.e-4:continue
        score=(not g['finite_pass'],max(cur-.995,0.)+1.2*eta)
        if winner is None or score<winner[0]:winner=(score,w,param,rr,g,t)
    return winner,small,full


def remember(arr,j,param):
    if param[0]=='repair':
        _,base,data=param;remember(arr,j+'_base',base)
        for key,v in zip(('center','normal','hessian','radius','weight'),data,strict=True):arr['harmonic_repair_'+key+'_'+j]=v
    elif param[0]=='ambient':
        _,centers,radii,co=param
        arr['harmonic_xyz_centers_'+j]=centers;arr['harmonic_xyz_radii_'+j]=radii;arr['harmonic_sphere_coefficients_'+j]=co
    elif param[0]=='material-polynomial':
        _,nr,nt,ww,co=param;arr['harmonic_modes_'+j]=np.array([nr,nt]);arr['harmonic_windows_'+j]=np.asarray(ww).reshape(-1,2)
        arr['harmonic_sphere_coefficients_'+j]=co
    elif param[0]=='axis-graph':
        l,mix,cuts,co,steps=param[1];arr['axis_geometry_'+j]=np.array([l,mix,len(steps)])
        arr['axis_clock_cuts_'+j]=cuts;arr['axis_clock_coefficients_'+j]=co
        for i,(ctr,rad,travel) in enumerate(steps):
            key=j+'_'+str(i);arr['axis_plane_centers_'+key]=ctr;arr['axis_plane_radii_'+key]=rad;arr['axis_plane_deltas_'+key]=travel
    elif param[0]!='identity':raise ValueError('unsupported physical update')
    arr['harmonic_spatial_kind_'+j]=np.array(param[0])


def physical_windows(mer,rows,tau):
    candidates=[]
    for row in rows:
        for name,val in (('curvature_site',row['max_principal']*tau),('eta_site',row['eta']+.79)):
            k,t,p=row[name];x=float(mer.chart(k,np.array([t]))[0][0])
            width=min(.037 if k=='tube' else .012,.8*x,.8*(1-x))
            if width>.002:candidates.append((float(val),x,width,k))
    chosen=[]
    for _,x,width,k in sorted(candidates,reverse=True):
        if len(chosen)>=5:break
        if all(abs(x-y)>.60*min(width,h) for y,h in chosen):chosen.append((x,width))
    return chosen


def main(orig,source,latest,out,run):
    out.mkdir(parents=True,exist_ok=True);arr={}
    st=dict(material=ID,source_run=run,complete=False,accepted=[],rounds=[],continuous_reach_verified=False,continuous_metric_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        tmp=out/'summary.partial';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json');np.savez_compressed(out/'r940c-harmonic-stereographic-disk-and-real-radius-state.npz',**arr)
    try:
        if run!=46468127147:raise ValueError('unexpected public sphere continuation run')
        mer=Meridian();w,arr,old,gs,c=receive(orig,source,latest,mer)
        gs.append(material_rule(137,283,.653));w=SavedJets(w,gs);rr=simple(w,gs)
        gg=joint_geometry([physical_cloud(w,rr,121)])
        st['true_parent']=dict(complete=old['complete'],source_space=13+sum(q['spatial'] for q in old['updates']),
            source_maps=sum(q['material'] for q in old['updates']),recorded_exclusive_ns=old['exclusive_scientific_ns'])
        st['initial']=dict(geometry=gg,source_geometry=old.get('geometry'),rows=rr);save()
        for i in range(3):
            gs=gs+[growth(rr)];w=SavedJets(w,gs);rr+=simple(w,[gs[-1]]);gg=joint_geometry([physical_cloud(w,rr,121)])
            windows=physical_windows(mer,rr,gg['tau']);modes=DiskModes(5+i,6+i,windows);disk=Problem(w,mer,c,modes,22+4*i,57+12*i)
            opts,hist=directions(disk);rec=dict(disk=hist,zero_geometry=gg,physical_meridian_windows=windows);st['rounds'].append(rec);save()
            fitgroups=[gs[0],gs[2],gs[5],gs[-2],gs[-1]]
            fields,model=control(w,mer,disk,opts,fitgroups,gg['tau'],error(rr),gg['curvature_ratio'])
            sites=[q[v] for q in rr for v in ('eta_site','curvature_site')]
            sg=[subrule(gs,rr)];w=SavedJets(w,gs+sg)
            reduced_keys={(k,id(t),id(p)):None for k,t,p,g in sg[0]}
            polynomial_cache=reduced_keys.copy();ambient_cache=reduced_keys.copy()
            shots=world_offers(w,mer,disk,opts,sites,ambient_cache);rec['model']=model
            if i==0:
                new_axial,rec['axial_proposals']=axial_options(w,mer,c);shots.extend(new_axial);save()
            for co,q in fields:
                for gain in (1.,.58,.29,.12,.045,.015,.005):
                    a=gain*co
                    shots.append((PhysicalDisk(w,mer,c,disk.E,modes,a,polynomial_cache),dict(kind='material-polynomial',gain=gain,fit=q),
                                  ('material-polynomial',modes.radial,modes.angular,modes.windows,a)))
            got,rec['preview'],rec['physical']=trial(w,mer,c,gs,rr,gg,shots,sg)
            if got is None:rec['exit']='actual five-patch metric, two curvatures and ball/support comparisons';save();break
            _,w,param,rr,gg,r=got;w.preview=None;j=str(i)
            if param[0]=='repair' and hasattr(w.w,'preview'):w.w.preview=None
            remember(arr,j,param);st['accepted'].append(dict(spatial=True,material_map=False,trial=r));save()
        h=simple(w,[material_rule(149,307,.677)])[0];st.update(complete=True,final=rr,held_out=h,geometry=joint_geometry([physical_cloud(w,rr+[h],131)]))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','true_parent','accepted','final','held_out','geometry','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('original',type=Path);p.add_argument('thirteen',type=Path);p.add_argument('current',type=Path)
    p.add_argument('out',type=Path);p.add_argument('run',type=int);a=p.parse_args();main(a.original,a.thirteen,a.current,a.out,a.run)
