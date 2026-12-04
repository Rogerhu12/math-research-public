"""Take one unsplit actual-strain radius step on the union of paid layouts, then read a fresh complete spatial grid."""
import json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r938_change_the_actual_spherical_radius_with_a_fixed_world_angular_velocity as R
import r938_linearize_the_complete_actual_strain_when_the_physical_radius_changes as K
import r938_minimize_the_actual_metric_strain_of_a_cartesian_world_velocity_on_saved_complete_support_layouts as P
from r938_take_one_convex_physical_radius_step_on_the_paid_complete_angular_field import info,plain,direct_check,balls
from r938_build_the_small_core_world_from_continuous_rim_supports_in_actual_spatial_height import RegisteredRim,MaterialWorld
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import Circle,Model
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling
TAU=2*np.pi

def rebase(F,A,co):
    F=F.copy();F[:,:,0]=np.einsum('nij,j->ni',F,co)
    A={k:v.copy() for k,v in A.items()}
    for v in A.values():v[...,0]=np.einsum('...j,j->...',v,co)
    return F,A

def restore_operator(path,co):
    keys=dict(k='radius_columns',grad='gradient_columns',H='hessian_columns',
              C='tangential_strain_columns',D='normal_velocity_columns')
    with np.load(path,allow_pickle=False) as a:
        x,u=a['x'].copy(),a['u'].copy()
        F=a['material_scalar_six_basis'].copy()
        A={k:a[v].copy() for k,v in keys.items()}
        S=dict(nine=a['spherical_six'].copy(),sigma=a['spherical_metric'].copy(),
               gamma=a['spherical_christoffel'].copy())
        V={k:a[v].copy() for k,v in dict(B='original_world_velocity',Bs='original_world_velocity_s',
                                        Bu='original_world_velocity_u').items()}
    F,A=rebase(F,A,co)
    return dict(x=x,u=u,S=S,V=V,F=F,A=A)

def physical_field(W,x,u,L,native,par,co,nrad,degree):
    G=P.geometry(W);Q,Qs,Qu=P.scalar_basis(x,u,L,nrad,degree)
    left,leftu,right,rightu=P.endpoints(native,par,u);c=x*x*(3-2*x);cs=6*x*(1-x)/L
    nc=Q.shape[1];v=co[1:1+3*nc].reshape(3,nc).T
    core=co[-3:].copy();core[2]+=1
    right=np.einsum('nki,k->ni',right,core);rightu=np.einsum('nki,k->ni',rightu,core)
    B=((1-c[:,None,None])*left[None]+c[:,None,None]*right[None]).reshape(-1,3)+Q@v
    Bs=(cs[:,None,None]*(right[None]-left[None])).reshape(-1,3)+Qs@v
    Bu=((1-c[:,None,None])*leftu[None]+c[:,None,None]*rightu[None]).reshape(-1,3)+Qu@v
    q=P.dot(G['N'],B);qs=P.dot(G['Ns'],B)+P.dot(G['N'],Bs);qu=P.dot(G['Nu'],B)+P.dot(G['N'],Bu)
    return B-q[:,None]*G['N'],Bs-qs[:,None]*G['N']-q[:,None]*G['Ns'],Bu-qu[:,None]*G['N']-q[:,None]*G['Nu']

def new_layout(tmp,cfg,parent,out):
    t=time.perf_counter_ns()
    with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as a:
        r=float(a['radius']);L=float(a['physical_length'])
        XL,NL,uL,theta=(a[k].copy() for k in ('left_X','left_N','left_u','left_theta'))
        XR,NR,uR=(a[k].copy() for k in ('right_X','right_N','right_u'))
        opt=dict(cross_width=float(a['cross_width']),same_width=float(a['same_width']))
        coarse=int(a['coarse_circle_angles'])
    with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
        par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
    with np.load(tmp/'native'/cfg['paid_native']['name'],allow_pickle=False) as a:native=NativeRuling.restore(a)
    with np.load(tmp/'physical'/cfg['paid_physical']['name'],allow_pickle=False) as a:
        co=a['coefficients'].copy();br=int(a['radial_basis']);bd=int(a['angular_degree'])
    rims=[RegisteredRim(XL,NL,uL,r),RegisteredRim(XR,NR,uR,r)]
    curves=[Circle(theta,XL-r*NL,coarse),Circle(uR,XR-r*NR,coarse)]
    model=Model(SimpleNamespace(r=r,rims=rims),curves,opt);world=MaterialWorld(model,L,'height')
    nr,nu,shift=cfg['new_layout']
    x=np.unique(np.r_[(np.arange(nr)+.367)/nr,cfg['new_extra_radial']]);u=TAU*(np.arange(nu)+shift)/nu
    W=world.physical(L*x,u)[0];B,Bs,Bu=physical_field(W,x,u,L,native,par,co,br,bd)
    S=R.spherical_geometry(W);V=R.world_velocity_fields(S,B,Bs,Bu)
    Z=R.scalar_basis(x,u,L,cfg['radial_basis'],cfg['angular_degree'],cfg['unchanged_collar'])
    F=np.concatenate((S['k'][:,:,None],Z),axis=2);A=R.strain_forms(S,V,F);F,A=rebase(F,A,parent)
    f=out/'new-independent-complete-parent-and-radius-operator.npz'
    np.savez_compressed(f,x=x,u=u,six_parent_physical_jets=W,B=B,Bs=Bs,Bu=Bu,
        material_scalar_six_basis=F,spherical_six=S['nine'],spherical_metric=S['sigma'],
        **{'radius_columns':A['k'],'gradient_columns':A['grad'],'hessian_columns':A['H'],
           'tangential_strain_columns':A['C'],'normal_velocity_columns':A['D']})
    record=dict(definition=info(f),points=len(x)*len(u),height_inverse_error=world.world.error,
        elapsed_ns=time.perf_counter_ns()-t,minimum_spherical_metric_eigenvalue=S['minimum_spherical_metric_eigenvalue'])
    return dict(x=x,u=u,S=S,V=V,F=F,A=A,record=record)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_velocity_programs=0,
        old_radius_programs=0,old_support_layouts=0,new_actual_strain_programs=0,trials=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('ACTUAL_STRAIN_RADIUS_PROGRESS',json.dumps(dict(status=doc['status'],trials=len(doc['trials']),
            elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('radius','paid_working'),('radius','paid_independent'),('radius','paid_selected'),
            ('physical','paid_physical'),('native','paid_native'),('world','paid_world'),('core','paid_core')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed paid input '+key)
        with np.load(tmp/'radius'/cfg['paid_selected']['name'],allow_pickle=False) as a:parent=a['coefficients'].copy()
        a=restore_operator(tmp/'radius'/cfg['paid_working']['name'],parent)
        b=restore_operator(tmp/'radius'/cfg['paid_independent']['name'],parent)
        A={k:np.concatenate((a['A'][k],b['A'][k])) for k in a['A']}
        V={k:np.concatenate((a['V'][k],b['V'][k])) for k in ('B','Bs','Bu')}
        doc['status']='paid_working_and_former_independent_sites_combined';save()
        co,rec,Z,guard,scale=K.solve(A,V,cfg);doc['new_actual_strain_programs']=1;doc['program']=rec
        f=out/'complete-unsplit-strain-step-and-linearization.npz'
        np.savez_compressed(f,coefficients_relative_to_parent=co,parent_coefficients=parent,
            complete_linearized_normalized_strain=Z,column_scale=scale,
            spherical_gradient_center=guard['z'],gradient_trust=guard['delta'],metric_lower_bound=guard['M'])
        doc['complete_step']=info(f);doc['status']='new_actual_strain_step_saved';save()
        if rec['status'] not in ('optimal','optimal_inaccurate'):
            doc['status']='no_solved_actual_strain_step';return
        fresh=new_layout(tmp,cfg,parent,out);doc['new_independent_layout']=fresh['record']
        base=np.zeros_like(co);base[0]=1
        rb,_=R.true_read(A,base,V);fb,_=R.true_read(fresh['A'],base,fresh['V'])
        doc['base_comparison']=dict(combined_paid=rb,new_independent=fb);doc['status']='new_independent_parent_saved';save()
        selected=None
        for j,amp in enumerate(cfg['new_step_fractions']):
            trial=base+amp*(co-base);total=parent.copy();total[1:]+=trial[1:]
            rr,_=R.true_read(A,trial,V);fr,_=R.true_read(fresh['A'],trial,fresh['V'])
            W=R.actual_six(fresh['S'],fresh['F'],trial);direct,N,eta,curv=direct_check(W,fresh['V'])
            rec1=dict(fraction=amp,combined_paid=rr,new_independent=fr,direct_actual=direct,
                scalar_vs_actual_strain_difference=float(abs(fr['maximum_normalized_half_lie']-direct['maximum_normalized_half_lie'])),
                scalar_vs_actual_curvature_difference=float(abs(fr['maximum_absolute_principal_curvature']-direct['maximum_absolute_principal_curvature'])))
            rec1['finite_geometry_pass']=all(r['maximum_absolute_principal_curvature']<=cfg['curvature_budget'] and
                r['minimum_support']>=cfg['tube_radius'] and r['maximum_origin_radius']<=cfg['bounding_radius'] for r in (rr,direct))
            rec1['actual_strain_decrease']=direct['maximum_normalized_half_lie']<fb['maximum_normalized_half_lie']-cfg['required_decrease']
            f=out/('new-unsplit-physical-radius-world-'+str(j)+'.npz')
            np.savez_compressed(f,x=fresh['x'],u=fresh['u'],coefficients=total,six_physical_jets=W,
                normals=N,half_lie=eta,curvatures=curv,B=fresh['V']['B'],Bs=fresh['V']['Bs'],Bu=fresh['V']['Bu'],
                physical_length=cfg['physical_length'],radial_basis=cfg['radial_basis'],
                angular_degree=cfg['angular_degree'],unchanged_collar=cfg['unchanged_collar'])
            rec1['definition']=info(f);doc['trials'].append(rec1);save()
            if rec1['finite_geometry_pass'] and rec1['actual_strain_decrease']:
                selected=(j,W,N);break
        doc['selected_trial']=None if selected is None else selected[0]
        if selected is not None:
            j,W,N=selected;nr,nu=len(fresh['x']),len(fresh['u'])
            ids=np.arange(nr*nu).reshape(nr,nu)[::cfg['ball_radial_stride'],::cfg['ball_angular_stride']].ravel()
            X=W[0,ids];N=N[ids]
            with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as q:
                XL=q['left_X'][::cfg['left_ball_stride']];NL=q['left_N'][::cfg['left_ball_stride']]
            with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as q:
                C=q['six_physical_jets'];H=float(q['H'])
                CN=np.cross(C[2],C[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
                CX=C[0].reshape(-1,3)[::cfg['core_ball_stride']];CN=CN.reshape(-1,3)[::cfg['core_ball_stride']]
            X=np.vstack((X,CX,XL,[0.,0.,H]));N=np.vstack((N,CN,NL,[0.,0.,1.]))
            reflection=np.array([1.,1.,-1.])
            doc['mixed_reflected_ball_tests']=balls(np.vstack((X,X*reflection)),np.vstack((N,N*reflection)),cfg['tube_radius'])
        doc['status']='complete_unsplit_actual_strain_step_and_new_independent_spatial_read'
        doc['scope']='The union of both old layouts constrains a new true strain derivative, with both actual tensor and actual metric varied. A genuinely new spatial layout is evaluated only once for independent geometric readings of the new step. Old velocity, old radius programs and old height layouts are not repeated. Neither a common-period action nor original hard C2 collars are supplied.'
    finally:
        save();print('ACTUAL_STRAIN_RADIUS_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
