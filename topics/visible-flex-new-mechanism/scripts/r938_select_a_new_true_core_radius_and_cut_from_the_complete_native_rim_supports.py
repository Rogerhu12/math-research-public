"""Choose a genuinely new cap from complete contracted supports of the restored native ruled shoulder."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.optimize import minimize_scalar
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling
from r938_use_an_exact_noncircular_core_and_read_all_remaining_registered_meridian_frames import Core
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra

TAU=2*np.pi
def norm(v):return np.linalg.norm(v,axis=-1)
def plain(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,dict):return {k:plain(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [plain(x) for x in v]
    return v
def info(path):
    with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=sha)
def verify(path,rec):
    if info(path)!=rec:raise ValueError('Saved native input changed '+str(path))
def derivative(a):
    n=len(a);k=np.arange(n//2+1,dtype=float);k[-1]=0
    return np.fft.irfft(np.fft.rfft(a,axis=0)*(1j*k).reshape((-1,)+(1,)*(a.ndim-1)),n=n,axis=0)
def native_rim(path,distance):
    with np.load(path,allow_pickle=False) as z:D=NativeRuling.restore(z)
    Q=D.Q;b=Q[:,1]/(D.p0*Q[:,0]);db=derivative(b)
    x,T,e=Q[:,2:5],Q[:,5:8],Q[:,8:11]
    p=D.p0+D.v*distance;a=D.p0/p;delta=(1-a)*(1+a)
    R=np.sqrt(1+delta*b*b);B=delta/(R+a);sigma=p*B/D.v
    V=T-b[:,None]*e;dV=derivative(T)-db[:,None]*e-b[:,None]*derivative(e)
    X=x+sigma[:,None]*V
    cross=np.cross(derivative(x)+sigma[:,None]*dV,V);N=cross/norm(cross)[:,None]
    u=D.ugrid+np.arctan2(-b*B,a+B)/D.v
    jac=1+derivative(D.tr.sample_offset())-B*db/(D.v*R)
    if np.min(jac)<=0:raise ValueError('The full native material map folds')
    # These are new sites on the same saved finite function, no shoulder evolution.
    ids=np.unique(np.linspace(17,len(u)-19,37,dtype=int))
    W,res=D.rectangle(distance,u[ids]);newN=np.cross(W[0,1],W[1,0]);newN/=norm(newN)[:,None]
    checks=dict(position_difference=float(np.max(norm(W[0,0]-X[ids]))),
                actual_normal_difference=float(np.max(norm(newN-N[ids]))),implicit_rectangle_residual=res,
                minimum_material_derivative=float(jac.min()),minimum_normal_orientation=float(np.min(np.sum(N*Q[:,11:14],axis=1))))
    if checks['position_difference']>2e-9 or checks['actual_normal_difference']>2e-7:
        raise ValueError('Native direct map differs from the restored registered function '+str(checks))
    return dict(X=X,N=N,u=u,theta=D.theta,P=p,checks=checks)

def spherical_support(v,alpha):
    h=norm(v[...,:2]);z=v[...,2];length=np.hypot(h,z)
    boundary=h*np.sin(alpha)+z*np.cos(alpha)
    return np.where(z>=length*np.cos(alpha),length,boundary)

def round_cap(X,N,S,alpha,H,r):
    C=X-r*N;c=np.array([0.,0.,H-S])
    first=N@c-np.sum(N*C,axis=1)+(S-r)*spherical_support(N,alpha)
    second=spherical_support(C-c,alpha)-(S-r)
    k=int(np.argmax(first));j=int(np.argmax(second))
    return dict(cap_in_left=float(first[k]),left_in_cap=float(second[j]),first_index=k,second_index=j,
        S=float(S),alpha=float(alpha),H=float(H),radius=float(r),P=float(S*np.sin(alpha)),t=float(np.cos(alpha)),
        first_values=first,second_values=second)

def round_search(X,N,cfg):
    H=cfg['height'];r=cfg['tube_radius'];margin=cfg['support_margin']
    n=len(X);dots=np.sum(N*X,axis=1);z=N[:,2]
    if np.max(z)>=0:raise ValueError('The shrinking-cap shortcut requires strictly downward left normals')
    reads=[];cache={}
    def best_at(alpha):
        key=float(alpha)
        if key in cache:return cache[key]
        f=spherical_support(N,alpha);den=f-z
        upper=(dots-H*z-r*(1-f)-margin)/den
        idx=int(np.argmin(upper));S=min(cfg['maximum_cap_radius'],float(upper[idx]))
        if S<cfg['minimum_cap_radius']:
            row=dict(S=S,alpha=key,P=None,feasible=False,limiting_index=idx,reason='radius')
        else:
            row=round_cap(X,N,S,alpha,H,r)
            row.pop('first_values');row.pop('second_values')
            row.update(feasible=row['left_in_cap']<=-margin+2e-12,limiting_index=idx)
        reads.append(row);cache[key]=row;return row
    grid=np.linspace(*cfg['cut_angle_interval'],cfg['new_angle_brackets'])
    coarse=[best_at(a) for a in grid]
    feasible=[i for i,q in enumerate(coarse) if q['feasible']]
    if not feasible:raise ValueError('No new round receiving cap clears all sampled hard supports')
    index=max(feasible,key=lambda i:coarse[i]['P'])
    lo=grid[max(index-1,0)];hi=grid[min(index+1,len(grid)-1)]
    def target(alpha):
        q=best_at(alpha)
        return -q['P'] if q['feasible'] else 10.+abs(q.get('left_in_cap',1.))
    fitted=minimize_scalar(target,bounds=(lo,hi),method='bounded',options={'xatol':2e-12,'maxiter':100})
    candidates=[q for q in reads if q['feasible']]
    selected=max(candidates,key=lambda q:q['P']).copy()
    # Back off the cut while retaining the actual chosen sphere radius. Smaller caps preserve every support.
    selected['alpha']*=cfg['cut_angle_retention']
    backed=round_cap(X,N,selected['S'],selected['alpha'],H,r)
    for key in ('first_values','second_values'):backed.pop(key)
    backed.update(label='selected_maximum_port',source_trials=len(reads),scope='Numerical finite-rim optimization, no certified global optimum.')
    return reads,backed

def ordered(X,N,Y,M,r,batch):
    best=-np.inf;record=None
    for first in range(0,len(Y),batch):
        q=Y[first:first+batch];m=M[first:first+batch]
        val=X@m.T-np.sum(q*m,axis=1)[None,:]+r*(1-N@m.T)
        i,j=np.unravel_index(np.argmax(val),val.shape)
        if val[i,j]>best:
            best=float(val[i,j]);j+=first
            record=dict(value=best,inside_index=int(i),support_index=int(j),
                inside_position=X[i],support_position=Y[j],inside_normal=N[i],support_normal=M[j])
    return dict(maximum=best,worst=record,ordered_pairs=len(X)*len(Y))

def actual_core(case,rim,cfg,out):
    S=case['S'];alpha=case['alpha'];a=cfg['core_coordinate_a'];b=1/(4*S*S*a)
    rcut=np.sqrt(a/b)*np.tan(alpha/2);cut=rcut*rcut;H=cfg['height'];h=cfg['noncircular_h']
    g=SimpleNamespace(a=a,b=b,cut=cut,jet=lambda x:(a+b*x,np.zeros_like(x)+b,np.zeros_like(x)))
    core=Core(g,H,h,0.,0.)
    rr=rcut*np.asarray(cfg['new_core_radius_fractions'])
    uu=np.unique(np.r_[TAU*(np.arange(cfg['new_core_angles'])+cfg['new_core_angle_shift'])/cfg['new_core_angles'],0.,np.pi/2,np.pi,3*np.pi/2])
    W=core.physical(rr,uu);P=rr/(a+b*rr*rr)
    report=positive_spectra(W,P)
    X=W[0].reshape(-1,3);N=report['N'].reshape(-1,3)
    # The analytic north pole is included explicitly; its limiting curvature is read separately from h/S and 1/(hS).
    X=np.vstack((X,[0.,0.,H]));N=np.vstack((N,[0.,0.,1.]))
    lab=np.vstack((np.column_stack((np.repeat(rr,len(uu)),np.tile(uu,len(rr)))),[0.,0.]))
    rec=dict(label=case['label'],S=S,alpha=alpha,a=a,b=b,cut=cut,rcut=rcut,H=H,h=h,
        P=float(rcut/(a+b*cut)),t=float(np.cos(alpha)),points=len(X),
        complete_core_metric=float(np.max(abs(report['eig']-1))),
        core_curvature_peak=float(max(np.max(abs(report['k'])),h/S,1/(h*S))),
        core_minimum_positive_curvature=float(min(np.min(abs(report['k'])),h/S,1/(h*S))),
        enclosing_radius=float(np.max(norm(X))),
        cap_in_left=ordered(X,N,rim['X'],rim['N'],cfg['tube_radius'],cfg['support_batch']),
        left_in_cap=ordered(rim['X'],rim['N'],X,N,cfg['tube_radius'],cfg['support_batch']))
    # A distinct material angle layout at the same boundary is saved for subsequent full physical gluing.
    iu=TAU*(np.arange(cfg['independent_core_angles'])+cfg['independent_core_shift'])/cfg['independent_core_angles']
    I=core.physical(np.array([rcut]),iu)
    file=out/('genuine-new-core-'+case['label']+'.npz')
    np.savez_compressed(file,r=rr,u=uu,six_physical_jets=W,independent_u=iu,
        independent_boundary=I[:,0],a=a,b=b,cut=cut,h=h,H=H,S=S,alpha=alpha,P=rec['P'],t=rec['t'])
    rec['object']=info(file)
    C=X-cfg['tube_radius']*N;rec['contracted_center_radius']=float(np.max(norm(C)))
    rec['minimum_gauss_height']=float(np.min(N[:,2]));rec['curvature_radius_lower_diagnostic']=1/rec['core_curvature_peak']
    return rec

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_shoulder_developments=0,old_radial_fits=0,
        old_hard_support_pairs=0,old_spatial_optimizations=0,actual_cores=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        path=tmp/'native'/cfg['paid_native_state']['name'];verify(path,cfg['paid_native_state'])
        rim=native_rim(path,cfg['flat_distance']);doc['native_rim']={k:v for k,v in rim.items() if k not in ('X','N','u','theta')}
        doc['native_rim'].update(angles=len(rim['X']),normal_height_range=[float(rim['N'][:,2].min()),float(rim['N'][:,2].max())],
            contracted_center_radius=float(np.max(norm(rim['X']-cfg['tube_radius']*rim['N']))))
        file=out/'complete-native-ruling-position-and-normal.npz'
        np.savez_compressed(file,**{k:rim[k] for k in ('X','N','u','theta','P')});doc['native_rim']['object']=info(file);save()
        rows,choice=round_search(rim['X'],rim['N'],cfg)
        doc['round_search']=rows;doc['selected_round_port']=choice;save()
        cases=[dict(label='safe_baseline',S=cfg['baseline'][0],alpha=cfg['baseline'][1]),choice]
        for case in cases:
            q=round_cap(rim['X'],rim['N'],case['S'],case['alpha'],cfg['height'],cfg['tube_radius'])
            for key in ('first_values','second_values'):q.pop(key)
            case['round_support']=q
            doc['actual_cores'].append(actual_core(case,rim,cfg,out));save()
        doc['status']='complete_new_spherical_radius_and_cut_selection_with_actual_noncircular_caps'
        doc['scope']='The round formula maximizes over every cap normal exactly, but only the restored finite native shoulder samples are used. '
        doc['scope']+='The h<1 caps use their actual complete spatial formulas and six jets. These are new genuinely different hard inputs. '
        doc['scope']+='Positive support samples, curvature and center bounds are diagnostics until enclosed continuously. No full isometric annulus or reach certificate is asserted.'
    finally:
        save();print('NEW_SCALED_CORE_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
