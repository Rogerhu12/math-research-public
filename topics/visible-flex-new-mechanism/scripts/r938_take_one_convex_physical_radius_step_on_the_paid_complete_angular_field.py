"""Use the paid complete angular field once to change the actual spatial radius under convex geometric guards."""
import json,sys,time,hashlib
from pathlib import Path
import numpy as np
from r938_minimize_the_full_lie_derivative_of_a_general_angular_velocity_on_the_actual_small_support import features
import r938_change_the_actual_spherical_radius_with_a_fixed_world_angular_velocity as R

def info(p):
    raw=p.read_bytes();return dict(name=p.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def plain(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,dict):return {k:plain(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [plain(v) for v in x]
    return x

def prepare(path,co,L,oldbasis,cfg,out,name):
    t=time.perf_counter_ns()
    with np.load(path,allow_pickle=False) as a:
        x,u,W,up,upu=(a[k].copy() for k in ('x','u','six_physical_jets','upper_fields','upper_field_u'))
    Q=features(x,u,L,up,upu,oldbasis[0],oldbasis[1])
    v,vs,vu=(np.einsum('nki,k->ni',q,co) for q in Q);del Q
    S=R.spherical_geometry(W)
    Z=R.scalar_basis(x,u,L,cfg['radial_basis'],cfg['angular_degree'],cfg['unchanged_collar'])
    F=np.concatenate((S['k'][:,:,None],Z),axis=2)
    V=R.world_velocity(W,v,vs,vu,S);A=R.strain_forms(S,V,F)
    f=out/(name+'-complete-spherical-radius-operator.npz')
    np.savez_compressed(f,x=x,u=u,material_scalar_six_basis=F,
        radius_columns=A['k'],gradient_columns=A['grad'],hessian_columns=A['H'],
        tangential_strain_columns=A['C'],normal_velocity_columns=A['D'],
        original_world_velocity=V['B'],original_world_velocity_s=V['Bs'],original_world_velocity_u=V['Bu'],
        spherical_six=S['nine'],spherical_metric=S['sigma'],spherical_christoffel=S['gamma'])
    rec=dict(definition=info(f),points=len(x)*len(u),elapsed_ns=time.perf_counter_ns()-t,
             minimum_spherical_metric_eigenvalue=S['minimum_spherical_metric_eigenvalue'])
    return dict(S=S,V=V,A=A,F=F,x=x,u=u,W=W,record=rec)

def direct_check(W,V):
    X,S,U,SS,SU,UU=W
    N=np.cross(U,S);area=np.linalg.norm(N,axis=1);N=N/area[:,None]
    g=np.empty((len(X),2,2));g[:,0,0]=R.dot(S,S);g[:,0,1]=g[:,1,0]=R.dot(S,U);g[:,1,1]=R.dot(U,U)
    II=R.matrix(np.stack((-R.dot(N,SS),-R.dot(N,SU),-R.dot(N,UU)),axis=1))
    Z=R.matrix(np.stack((R.dot(S,V['Bs']),.5*(R.dot(S,V['Bu'])+R.dot(U,V['Bs'])),R.dot(U,V['Bu'])),axis=1))
    eta=np.max(abs(np.linalg.eigvalsh(R.normalized(g,Z-R.dot(N,V['B'])[:,None,None]*II))),axis=1)
    curv=np.linalg.eigvalsh(R.normalized(g,II))
    return dict(maximum_normalized_half_lie=float(eta.max()),
                maximum_absolute_principal_curvature=float(np.max(abs(curv))),
                minimum_area=float(area.min()),minimum_support=float(R.dot(N,X).min()),
                maximum_origin_radius=float(np.linalg.norm(X,axis=1).max())),N,eta,curv

def balls(X,N,r,batch=80):
    maxima=np.array([-np.inf,-np.inf]);pairs=[None,None];xx=R.dot(X,X)
    for lo in range(0,len(X),batch):
        hi=min(len(X),lo+batch);D=np.maximum(xx[lo:hi,None]+xx[None,:]-2*X[lo:hi]@X.T,0)
        V=X[lo:hi]@N.T-R.dot(X,N)[None,:]
        for sign in range(2):
            E=(2*r if sign==0 else -2*r)*V-D
            E[np.arange(hi-lo),np.arange(lo,hi)]=-np.inf
            at=np.unravel_index(np.argmax(E),E.shape)
            if E[at]>maxima[sign]:maxima[sign]=E[at];pairs[sign]=[lo+int(at[0]),int(at[1])]
    return dict(maximum_signed_ball_defect=maxima.tolist(),pairs=pairs,points=len(X),radius=r)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_velocity_linear_programs=0,
        old_support_geometry_layouts=0,old_shoulder_developments=0,new_radius_programs=0,trials=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('RADIAL_SHAPE_PROGRESS',json.dumps(dict(status=doc['status'],programs=doc['new_radius_programs'],
             trials=len(doc['trials']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('angular','paid_training'),('angular','paid_independent'),('angular','paid_velocity'),
                           ('world','paid_world'),('core','paid_core')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed paid input '+key)
        with np.load(tmp/'angular'/cfg['paid_velocity']['name'],allow_pickle=False) as a:
            oldco=a['coefficients'].copy();L=float(a['physical_length']);oldbasis=(int(a['radial_basis']),int(a['angular_degree']))
        work=prepare(tmp/'angular'/cfg['paid_training']['name'],oldco,L,oldbasis,cfg,out,'working')
        doc['working_operator']=work['record'];doc['status']='working_operator_saved';save()
        co,rec,guard,scale=R.solve_radius(work['A'],work['V'],cfg)
        doc['new_radius_programs']=1;doc['radius_program']=rec
        f=out/'complete-convex-radius-step-and-trust.npz'
        np.savez_compressed(f,coefficients=co,column_scale=scale,old_velocity_coefficients=oldco,
            spherical_gradient_center=guard['z'],metric_lower_bound=guard['M'],gradient_trust=guard['delta'],
            normal_ratio_lower_bound=guard['c'],reciprocal_radius_lower_bound=guard['low'],
            reciprocal_radius_upper_bound=guard['high'],physical_length=L,radial_basis=cfg['radial_basis'],
            angular_degree=cfg['angular_degree'],unchanged_collar=cfg['unchanged_collar'])
        doc['complete_step']=info(f);doc['status']='one_radius_program_saved';save()
        if rec['status'] not in ('optimal','optimal_inaccurate'):
            doc['status']='the_radius_program_returned_without_an_accepted_solution';return
        held=prepare(tmp/'angular'/cfg['paid_independent']['name'],oldco,L,oldbasis,cfg,out,'independent')
        doc['independent_operator']=held['record']
        base=np.zeros_like(co);base[0]=1
        wr0,_=R.true_read(work['A'],base,work['V']);hr0,_=R.true_read(held['A'],base,held['V'])
        doc['base_comparison']=dict(working=wr0,independent=hr0);save()
        selected=None
        for j,amp in enumerate(cfg['new_step_fractions']):
            trial=base+amp*(co-base);wr,_=R.true_read(work['A'],trial,work['V'])
            hr,detail=R.true_read(held['A'],trial,held['V']);W=R.actual_six(held['S'],held['F'],trial)
            direct,N,eta,curv=direct_check(W,held['V'])
            rec1=dict(fraction=amp,working=wr,independent=hr,direct_actual_position=direct,
                scalar_vs_actual_strain_difference=float(abs(hr['maximum_normalized_half_lie']-direct['maximum_normalized_half_lie'])),
                scalar_vs_actual_curvature_difference=float(abs(hr['maximum_absolute_principal_curvature']-direct['maximum_absolute_principal_curvature'])))
            rec1['finite_geometric_guards_pass']=(direct['minimum_support']>=cfg['tube_radius'] and
                direct['maximum_absolute_principal_curvature']<=cfg['curvature_budget'] and
                direct['maximum_origin_radius']<=cfg['bounding_radius'])
            rec1['improves_independent_actual_strain']=(direct['maximum_normalized_half_lie']<hr0['maximum_normalized_half_lie']-cfg['required_decrease'])
            f=out/('new-physical-radius-world-'+str(j)+'.npz')
            np.savez_compressed(f,x=held['x'],u=held['u'],coefficients=trial,six_physical_jets=W,
                normals=N,half_lie=eta,curvatures=curv,old_velocity_coefficients=oldco,
                original_world_velocity=held['V']['B'],physical_length=L,
                radial_basis=cfg['radial_basis'],angular_degree=cfg['angular_degree'],
                unchanged_collar=cfg['unchanged_collar'],parent_world_sha256=cfg['paid_world']['sha256'])
            rec1['definition']=info(f);doc['trials'].append(rec1);save()
            if rec1['finite_geometric_guards_pass'] and rec1['improves_independent_actual_strain']:
                selected=(j,W,N);break
        if selected is not None:
            j,W,N=selected;nr,nu=len(held['x']),len(held['u'])
            ids=np.arange(nr*nu).reshape(nr,nu)[::cfg['ball_radial_stride'],::cfg['ball_angular_stride']].ravel()
            X=W[0,ids];N=N[ids];ref=np.array([1.,1.,-1.])
            with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as a:
                XL=a['left_X'][::cfg['left_ball_stride']].copy();NL=a['left_N'][::cfg['left_ball_stride']].copy()
            with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
                CW=a['six_physical_jets'].copy();H=float(a['H'])
            CN=np.cross(CW[2],CW[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
            CX=CW[0].reshape(-1,3)[::cfg['core_ball_stride']];CN=CN.reshape(-1,3)[::cfg['core_ball_stride']]
            X=np.vstack((X,CX,XL,[0.,0.,H]));N=np.vstack((N,CN,NL,[0.,0.,1.]))
            doc['selected_trial']=j
            doc['selected_mixed_reflected_ball_tests']=balls(np.vstack((X,X*ref)),np.vstack((N,N*ref)),cfg['tube_radius'])
        else:doc['selected_trial']=None
        doc['status']='complete_one_true_radial_shape_program_on_a_paid_world_velocity'
        doc['scope']='The scalar reciprocal radius changes the actual spatial position while the parent world velocity is held fixed as a function of the same spherical direction. The shape is evaluated through its own six derivatives. Collars are literally unchanged from the parent finite support, so its old hard-jet errors are not repaired. No uncomputed whole-sphere, all-time, or fixed-target-metric certificate is inferred from these finite annular fields.'
    finally:
        save();print('RADIAL_SHAPE_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
