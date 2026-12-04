"""Use physical spherical-band controls on all paid layouts and read one new complete spatial layout."""
import json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r938_change_the_actual_spherical_radius_with_a_fixed_world_angular_velocity as R
import r938_linearize_the_complete_actual_strain_when_the_physical_radius_changes as K
import r938_physical_spherical_band_controls_with_exact_intrinsic_first_and_second_derivatives as G
from r938_take_one_convex_physical_radius_step_on_the_paid_complete_angular_field import info,plain,direct_check,balls
from r938_take_an_actual_strain_radius_step_and_read_a_new_complete_spatial_layout import physical_field
from r938_build_the_small_core_world_from_continuous_rim_supports_in_actual_spatial_height import RegisteredRim,MaterialWorld
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import Circle,Model
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling
TAU=2*np.pi

def prepare(W,B,Bs,Bu,x,u,graphs,cfg,out,name):
    t=time.perf_counter_ns();d=G.prepare(W,B,Bs,Bu,graphs,cfg);d.update(x=x,u=u)
    f=out/(name+'-physical-spherical-control-operator.npz')
    np.savez_compressed(f,x=x,u=u,six_original_physical_jets=W,B=B,Bs=Bs,Bu=Bu,
        spherical_six=d['S']['nine'],material_scalar_six_basis=d['F'],
        radius_columns=d['A']['k'],gradient_columns=d['A']['grad'],hessian_columns=d['A']['H'],
        tangential_strain_columns=d['A']['C'],normal_velocity_columns=d['A']['D'])
    d['record'].update(definition=info(f),points=len(x)*len(u),elapsed_ns=time.perf_counter_ns()-t)
    return d

def restore(path,graphs,cfg,out,name):
    with np.load(path,allow_pickle=False) as a:
        key='six_physical_jets' if 'six_physical_jets' in a else 'six_parent_physical_jets'
        W=a[key].copy();x,u=(a[k].copy() for k in ('x','u'))
        B,Bs,Bu=(a[k].copy() for k in ('B','Bs','Bu'))
    return prepare(W,B,Bs,Bu,x,u,graphs,cfg,out,name)

def fresh(tmp,graphs,cfg,out):
    start=time.perf_counter_ns()
    with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as a:
        r=float(a['radius']);L=float(a['physical_length'])
        XL,NL,uL,theta=(a[k].copy() for k in ('left_X','left_N','left_u','left_theta'))
        XR,NR,uR=(a[k].copy() for k in ('right_X','right_N','right_u'))
        opt=dict(cross_width=float(a['cross_width']),same_width=float(a['same_width']))
        coarse=int(a['coarse_circle_angles'])
    with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
        par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
    with np.load(tmp/'native'/cfg['paid_native']['name'],allow_pickle=False) as a:native=NativeRuling.restore(a)
    with np.load(tmp/'physical'/cfg['paid_first']['name'],allow_pickle=False) as a:
        co=a['coefficients'].copy();br=int(a['radial_basis']);bd=int(a['angular_degree'])
    rims=[RegisteredRim(XL,NL,uL,r),RegisteredRim(XR,NR,uR,r)]
    curves=[Circle(theta,XL-r*NL,coarse),Circle(uR,XR-r*NR,coarse)]
    model=Model(SimpleNamespace(r=r,rims=rims),curves,opt);world=MaterialWorld(model,L,'height')
    nr,nu,shift=cfg['new_layout'];x=np.unique(np.r_[(np.arange(nr)+.619)/nr,cfg['new_extra_radial']])
    u=TAU*(np.arange(nu)+shift)/nu;W=world.physical(L*x,u)[0]
    B,Bs,Bu=physical_field(W,x,u,L,native,par,co,br,bd)
    d=prepare(W,B,Bs,Bu,x,u,graphs,cfg,out,'new-independent')
    d['record'].update(complete_new_layout_elapsed_ns=time.perf_counter_ns()-start,
                       height_inverse_error=world.world.error)
    return d

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_height_layouts=0,old_velocity_programs=0,
        old_material_radius_programs=0,new_physical_basis_programs=0,paid_input_operators=[],trials=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('SPHERICAL_BASIS_PROGRESS',json.dumps(dict(status=doc['status'],trials=len(doc['trials']),
            elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('physical','paid_first'),('physical','paid_second'),('recent','paid_third'),
                           ('native','paid_native'),('world','paid_world'),('core','paid_core')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed input '+key)
        graphs,record=G.rim_graphs(tmp/'world'/cfg['paid_world']['name']);doc['physical_rim_graphs']=record
        data=[]
        for name,folder,key in [('first','physical','paid_first'),('second','physical','paid_second'),('third','recent','paid_third')]:
            d=restore(tmp/folder/cfg[key]['name'],graphs,cfg,out,name);data.append(d)
            doc['paid_input_operators'].append(d['record']);doc['status']='new_physical_basis_on_paid_points';save()
        A={k:np.concatenate([d['A'][k] for d in data]) for k in data[0]['A']}
        V={k:np.concatenate([d['V'][k] for d in data]) for k in ('B','Bs','Bu')}
        co,record,Z,guard,scale=K.solve(A,V,cfg);doc['new_physical_basis_programs']=1;doc['program']=record
        f=out/'physical-spherical-band-radius-step.npz'
        np.savez_compressed(f,coefficients=co,normalized_actual_strain_linearization=Z,column_scale=scale,
            gradient_trust=guard['delta'],gradient_center=guard['z'],metric_lower_bound=guard['M'],
            radial_basis=cfg['radial_basis'],angular_degree=cfg['angular_degree'],spherical_collar=cfg['spherical_collar'])
        doc['complete_step']=info(f);doc['status']='physical_basis_program_saved';save()
        if record['status'] not in ('optimal','optimal_inaccurate'):
            doc['status']='no_solution_from_physical_basis_program';return
        held=fresh(tmp,graphs,cfg,out);doc['new_independent_operator']=held['record']
        base=np.zeros_like(co);base[0]=1
        old,_=R.true_read(A,base,V);h0,_=R.true_read(held['A'],base,held['V'])
        doc['base_comparison']=dict(combined_paid=old,new_independent=h0);save()
        selected=None
        for j,amp in enumerate(cfg['new_step_fractions']):
            trial=base+amp*(co-base);wr,_=R.true_read(A,trial,V);hr,_=R.true_read(held['A'],trial,held['V'])
            W=R.actual_six(held['S'],held['F'],trial);direct,N,eta,curv=direct_check(W,held['V'])
            q=dict(fraction=amp,combined_paid=wr,new_independent=hr,direct_actual=direct,
                scalar_vs_actual_strain_difference=float(abs(hr['maximum_normalized_half_lie']-direct['maximum_normalized_half_lie'])),
                scalar_vs_actual_curvature_difference=float(abs(hr['maximum_absolute_principal_curvature']-direct['maximum_absolute_principal_curvature'])))
            q['finite_geometry_pass']=all(r['maximum_absolute_principal_curvature']<=cfg['curvature_budget'] and
                r['minimum_support']>=cfg['tube_radius'] and r['maximum_origin_radius']<=cfg['bounding_radius'] for r in (wr,direct))
            q['actual_strain_decrease']=direct['maximum_normalized_half_lie']<h0['maximum_normalized_half_lie']-cfg['required_decrease']
            f=out/('new-physical-spherical-radius-world-'+str(j)+'.npz')
            np.savez_compressed(f,x=held['x'],u=held['u'],coefficients=trial,six_physical_jets=W,normals=N,
                half_lie=eta,curvatures=curv,B=held['V']['B'],Bs=held['V']['Bs'],Bu=held['V']['Bu'],
                radial_basis=cfg['radial_basis'],angular_degree=cfg['angular_degree'],spherical_collar=cfg['spherical_collar'])
            q['definition']=info(f);doc['trials'].append(q);save()
            if q['finite_geometry_pass'] and q['actual_strain_decrease']:selected=(j,W,N);break
        doc['selected_trial']=None if selected is None else selected[0]
        if selected is not None:
            j,W,N=selected;nr,nu=len(held['x']),len(held['u'])
            ids=np.arange(nr*nu).reshape(nr,nu)[::cfg['ball_radial_stride'],::cfg['ball_angular_stride']].ravel()
            X=W[0,ids];N=N[ids]
            with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as a:
                XL=a['left_X'][::cfg['left_ball_stride']];NL=a['left_N'][::cfg['left_ball_stride']]
            with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
                C=a['six_physical_jets'];H=float(a['H']);CN=np.cross(C[2],C[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
                CX=C[0].reshape(-1,3)[::cfg['core_ball_stride']];CN=CN.reshape(-1,3)[::cfg['core_ball_stride']]
            X=np.vstack((X,CX,XL,[0.,0.,H]));N=np.vstack((N,CN,NL,[0.,0.,1.]))
            ref=np.array([1.,1.,-1.])
            doc['mixed_reflected_balls']=balls(np.vstack((X,X*ref)),np.vstack((N,N*ref)),cfg['tube_radius'])
        doc['status']='complete_physical_spherical_band_step_with_new_spatial_validation'
        doc['scope']='New scalar controls use actual world longitude and vertical unit direction between the two true spherical rim graphs. Their intrinsic gradient and Hessian are analytic and checked against the derivatives of the same Cartesian position. Three paid layouts are constraints, and a fourth genuinely new layout is the independent read. All inherited original hard-collar, common-period and full-surface metric issues remain open.'
    finally:
        save();print('SPHERICAL_BASIS_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
