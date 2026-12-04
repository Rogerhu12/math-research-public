"""Complete the physical measurements of the saved scalar without repeating its fitted directions."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,BPoly
import r938_fit_the_registered_squared_distance_and_the_physical_rotational_metric_on_the_whole_polar_annulus as s
from r938_develop_the_scalar_polar_annulus_from_both_complete_hard_frames_and_measure_its_single_world_position import position
TAU=s.TAU
def develop(F,c,nr,nu,shift,cap_cloud,rim_cloud):
    u=TAU*(np.arange(nu)+shift)/nu
    x,X,T,A,d,rims,q,w,V,theta,weight=position(F,c,nr,u)
    dx=np.diff(x)
    du=F.opt['angular_difference_step']
    neighbors=[]
    for factor in (-2.,-1.,1.,2.):
        block=position(F,c,nr,(u+factor*du)%TAU);neighbors.append((block[1],block[2]))
    def d1(v1,v2,v3,v4):return (v1-8*v2+8*v3-v4)/(12*du)
    a,b,e,f=[v[0] for v in neighbors]
    Xu=d1(a,b,e,f);Xuu=(-a+16*b-30*X+16*e-f)/(12*du**2);Xsu=d1(*(v[1] for v in neighbors))
    W=np.stack((X,T,Xu,A,Xsu,Xuu));coarse=(e-b)/(2*du);coarse2=(e-2*X+b)/du**2
    result,N=s.spatial.metric_report(W,d['p'][:,0])
    idx=np.linspace(0,len(x)-1,19).round().astype(int);ju=np.linspace(0,nu-1,52).round().astype(int)
    ax=X[idx][:,ju].reshape(-1,3);an=N[idx][:,ju].reshape(-1,3)
    ax=np.vstack((ax,rim_cloud[0],cap_cloud[0],[[0.,0.,F.par['H']]]))
    an=np.vstack((an,rim_cloud[1],cap_cloud[1],[[0.,0.,1.]]));flip=np.array([1.,1.,-1.])
    ball=s.spatial.balls(np.vstack((ax,ax*flip)),np.vstack((an,an*flip)),.25,48)
    seam=[]
    for i,k in enumerate([0,-1]):
        ref=np.array([rims[i][a,b] for a,b in s.ORD]);seam.append(np.max(s.norm(W[:,k]-ref),axis=1).tolist())
    unc=V[-1]+F.O-rims[1][0,0]
    scalar_error=np.max(abs(.5*s.dot(X-F.O,X-F.O)-d['f']))
    # Bound in the registered starting gauge, before the explicitly measured terminal rotation.
    E=d['h']**2*(d['ell']*d['n']-d['m']**2-d['K']);ferr=d['p']*abs(E)*s.norm(d['body'])/d['h']**3
    integ=np.vstack((np.zeros(nu),np.cumsum((ferr[:-1]+ferr[1:])*dx[:,None]/2,axis=0)))
    twice=np.vstack((np.zeros(nu),np.cumsum((integ[:-1]+integ[1:])*dx[:,None]/2,axis=0)))
    delta=np.minimum(s.norm(d['body'])*integ,twice)/d['p']
    rep=dict(physical=result,ordered_balls=ball,seams=seam,radial_count=len(x),angular_count=nu,shift=shift,derivative_step=du,
        angular_stencil_discrepancy=[float(np.max(s.norm(Xu-coarse))),float(np.max(s.norm(Xuu-coarse2)))],
        minimum_squared_support=float(d['h2'].min()),regularized_fraction=float(np.mean(d['h2']<F.opt['support_floor']**2)),
        preclosure_right_position=float(np.max(s.norm(unc))),maximum_frame_rotation=float(theta.max()),minimum_frame_rotation=float(theta.min()),
        affine_fallback_fraction=float(np.mean(weight<1)),squared_distance_identity_error=float(scalar_error),
        unrotated_numerical_gram_bound=float(np.max(2*delta+delta**2)) if np.all(d['h2']>=F.opt['support_floor']**2) else None,
        maximum_absolute_origin_radius=float(s.norm(X).max()))
    return rep,dict(s=x,u=u,six=W,normalized_radius=d['p'][:,0],positive_normal=N,registered_rotations=q,
        end_alignment_vectors=w,angular_log_weight=weight[0,:,0],origin=F.O)


def info(path):
    with path.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=h)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_poisson=0,old_joint_lp=0,old_fitted_amplitudes=0,
        old_failed_physical_layouts=0,new_developments=[],paid_run=47329785471)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(s.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        save();paths={k:tmp/v['name'] for k,v in cfg['input_objects'].items()}
        for k,path in paths.items():
            if info(path)!=cfg['input_objects'][k]:raise ValueError('Different previously saved object '+k)
        def load(k):
            with np.load(paths[k],allow_pickle=False) as q:return {a:q[a] for a in q.files}
        core=load('cap');native=load('native');pr=load('selected');summary=json.loads(paths['oldsummary'].read_bytes())
        if summary['accepted']!=7 or summary['new_finite_steps']!=35 or summary['selected']!=cfg['input_objects']['selected']:
            raise ValueError('The restored parameter vector is not the seven-step winner')
        par={k:float(core[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        F=s.Trial.__new__(s.Trial);F.opt=cfg['scalar'];F.L=float(pr['length']);F.O=pr['origin'];F.ends=pr['ends'];F.par=par
        F.modes=pr['free_modes'];F.knots=pr['knots'];F.B=BSpline(F.knots,np.eye(len(F.knots)-6)[:,3:-3],5)
        F.nr=F.B.c.shape[1];F.nf=F.nr*len(F.modes);F.nc=F.nf+F.nr
        F.co=[pr['left_scalar_fourier'],pr['right_scalar_fourier']];F.k=[np.arange(q.shape[-1]) for q in F.co]
        F.width=[pr['left_frequency_width'],pr['right_frequency_width']];F.pref=BPoly.from_derivatives([0.,F.L],F.ends)
        F.ports=s.spatial.Ports(paths['state'],par,F.L,float(pr['source_distance']));c=pr['parameters']
        if len(c)!=F.nc:raise ValueError('The saved scalar basis changed')
        W=core['six_physical_jets'];cc=(W[0,::2,::8].reshape(-1,3),s.unit(np.cross(W[2,::2,::8],W[1,::2,::8]).reshape(-1,3)))
        lc=(native['X'][::96],native['N'][::96])
        doc.update(original_error=summary.get('error'),selected=summary['selected'],restored_coefficients=len(c),
            scalar_held=summary['scalar_held'],clock_enclosures=summary['floating_bernstein_lower_bounds_radius_negative_Pss_Bsquared_P_plus_Pss'],
            derivative_discrepancies=summary['directional_derivative_discrepancy'],
            original_evaluations=[summary['new_poisson'],summary['new_linear_programs'],summary['new_finite_steps'],summary['accepted']]);save()
        print('REGISTERED_SCALAR_RECOVERY_INPUT',json.dumps(s.spatial.plain({k:doc[k] for k in ('selected','clock_enclosures','derivative_discrepancies','restored_coefficients','original_evaluations')})),flush=True)
        for i,layout in enumerate(cfg['new_world_grids']):
            result,fields=develop(F,c,*layout,cc,lc);p=out/('registered-scalar-whole-world-'+str(i)+'.npz')
            np.savez_compressed(p,**fields);result['field']=info(p);doc['new_developments'].append(result);save()
            print('REGISTERED_SCALAR_RECOVERED_WORLD',json.dumps(s.spatial.plain(result)),flush=True)
        doc.update(status='complete',scope='Both physical fields use exactly the restored scalar, metric and registered hard poses of the seven accepted updates. The first failed grid was skipped. The two finite radial quadratures and local angular stencils are independently evaluated. The clamp retains a possible fallback near a half turn, measured for each field. Actual normal-ball reports use only the saved finite sets.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('REGISTERED_SCALAR_RECOVERY_FINAL',json.dumps(dict(status=doc['status'],saved=len(doc['new_developments']),inner_ns=doc['inner_ns'])),flush=True)
if __name__=='__main__':main()
