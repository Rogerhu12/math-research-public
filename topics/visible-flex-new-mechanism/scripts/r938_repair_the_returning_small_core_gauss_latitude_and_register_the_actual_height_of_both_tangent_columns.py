"""Fit a new finite angular transport without repeating the shoulder labels at a later meridian time."""
import hashlib
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from scipy.optimize import brentq
from r938_recover_the_complete_small_core_gauss_field_and_its_parallel_frame_in_the_original_material_chart import Frame
from r938_transport_the_registered_longitude_along_the_actual_meridian_without_repeating_a_hard_latitude import Transport,TAU,norm
from r938_register_the_full_gauss_direction_and_both_parallel_tangent_columns_on_the_fixed_smaller_core import differential,report,inspect_ends,radial_samples


def file_info(path):
    with path.open('rb') as f:
        return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def positions(T,y,phase_u,nu):
    """All area, centroid and curvature entries at fixed spherical longitude."""
    theta=TAU*(np.arange(nu)+phase_u)/nu
    f=T.h.f(theta);df=T.h.f(theta,nu=1);a=T.h.integrate(theta);rows=[]
    for co in T.coefficients(y):
        P,t,K,H,jc,jyc,c,cp,psi,w,wy,phase=co
        z=f@H;zt=df@H;j=f@jc
        if min(j)<=0 or max(abs(z))>=1:raise ArithmeticError('Angular chart exceeds its range')
        b=np.sqrt(1-z*z);clock=t*(a@jc)-a@H+psi
        rows.append((P,K*P**2,phase,wy,b,zt,j,clock,a@jyc+cp))
    P,ty,phase,wy,b,zt,j,phi,flow=[np.array(q) for q in zip(*rows)]
    C=P*np.mean(j*b*np.cos(phi),axis=1);D=-P*np.mean(j*b*np.sin(phi),axis=1)
    return dict(P=P[:,None],ty=ty[:,None],phase=phase[:,None],wy=wy[:,None],b=b,zt=zt,j=j,phi=phi,flow=flow,C=C,D=D)


def projected_metrics(grid,amplitude):
    P,ty,phase,wy,b,zt,j,phi,flow=[grid[k] for k in ('P','ty','phase','wy','b','zt','j','phi','flow')]
    ang=phi+amplitude*phase;flow=flow+amplitude*wy
    cs=np.cos(ang);sn=np.sin(ang);z=zt/b
    nu0=b/j;nu1=z/j
    ny0=-flow*nu0;ny1=ty*j/b-flow*nu1
    curl=P*((-nu0*sn+nu1*cs)-(ny0*cs+ny1*sn))
    aa=nu0**2+nu1**2;bb=nu0*ny0+nu1*ny1;dd=ny0**2+ny1**2
    operator=np.sqrt(np.maximum(0.,(aa+dd+np.hypot(aa-dd,2*bb))/2))/P
    return dict(curl=float(np.max(abs(curl))),normal_derivative=float(np.max(operator)),
        maximum_angular_normal_derivative=float(np.max(np.sqrt(aa)/P)))


def quad(T,order,extra):
    x=np.unique(np.r_[T.breaks,extra]);x=x[(x>=0)&(x<=T.T)]
    z,w=np.polynomial.legendre.leggauss(order)
    return ((x[1:]+x[:-1])[:,None]/2+np.diff(x)[:,None]*z/2).ravel(),(np.diff(x)[:,None]*w/2).ravel()


def centroid(T,off,order,nu):
    y,dy=quad(T,order,[]);u=TAU*(np.arange(nu)+.3671)/nu;total=np.zeros(3)
    for i in range(0,len(y),22):
        a=slice(i,i+22);v=T.evaluate(y[a,None],u[None,:])
        total+=dy[a]@v['Uy'].mean(axis=1)
    return total+off


def run():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());folder,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    S=dict(status='enter',cases=[],old_rim_fits=0,old_shoulder_solves=0,old_Green_positions=0)
    start=time.perf_counter_ns()
    def save():
        S['inner_ns']=time.perf_counter_ns()-start
        q=out/'partial.tmp';q.write_text(json.dumps(S,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        save();files={}
        for k,z in cfg['input_objects'].items():
            f=folder/z['name']
            if file_info(f)!=z:raise ValueError('Different original '+k)
            files[k]=f
        F=Frame.load(files['frame']);D=json.loads(files['summary'].read_bytes());op=cfg['transport']
        with np.load(files['rims'],allow_pickle=False) as raw:
            ends=[raw['independent_left'],raw['independent_right']];au=raw['independent_u']
            off=raw['left'][0].mean(axis=0)-raw['right'][0].mean(axis=0)+np.array(D['pose']['pole'])
        S.update(original_frame=cfg['input_objects']['frame'],hard=cfg['input_objects']['rims'],centroid_offset=off.tolist(),material_T=F.T)
        yold=radial_samples(F,op['read_rows'])
        candidates=[];failed=[]
        for k,obj in enumerate(op['cases']):
            left,right,A,B=obj
            row=dict(case=k,radial_widths=[left,right],phase_windows=[A,B])
            S['cases'].append(row)
            try:
                T=Transport(F,left,right,[A,B],op['transport_order'],op['end_recovery_width'])
                centers=T.T*np.unique(np.r_[np.linspace(0,1,op['design_rows']),[.8438125323603339/T.T]])
                ds=np.unique(np.r_[centers,T.breaks,yold])
                G=positions(T,ds,.2341,op['design_angles'])
                y,w=quad(T,op['height_order'],[]);height=positions(T,y,.2841,op['height_angles'])
                def pole(a):
                    phase=a*height['phase'][:,0]
                    return float(off[2]+w@(height['C']*np.cos(phase)+height['D']*np.sin(phase)))
                row.update(minimum_central_density=T.center_min,phase_moments=T.prefix[-1,9:].tolist(),
                    zero_phase_pole=pole(0),zero_phase=projected_metrics(G,0.),candidates=[])
                paths=[('free_height',0.)]
                clip=op['desired_height'];test=np.linspace(-op['phase_limit'],op['phase_limit'],49)
                f=np.array([pole(a)-clip for a in test]);row['explored_height']=[float(f.min()+clip),float(f.max()+clip)]
                for i in np.flatnonzero(f[:-1]*f[1:]<0):
                    root=brentq(lambda a:pole(a)-clip,test[i],test[i+1],xtol=2e-13)
                    paths.append(('registered_height',float(root)))
                for kind,amp in paths:
                    g=projected_metrics(G,amp);score=g['curl']+op['normal_penalty']*g['normal_derivative']
                    v=dict(kind=kind,amplitude=amp,centroid_height=pole(amp),predicted= g,score=score)
                    row['candidates'].append(v);candidates.append((kind,score,k,amp,T))
                row['state']='registered_transport';save()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                row.update(state='invalid_candidate',reason=str(ex));failed.append(k);save()
        S['selected']=[]
        for kind in ('free_height','registered_height'):
            matches=sorted([a for a in candidates if a[0]==kind],key=lambda q:q[1])
            if not matches:continue
            _,_,k,amp,T=matches[0];T.amplitude=amp
            path=out/('complete-changed-small-core-gauss-transport-'+kind+'.npz')
            T.archive(path,cfg['input_objects']['frame']['sha256'])
            pick=dict(kind=kind,case=k,amplitude=amp,definition=file_info(path));S['selected'].append(pick);save()
            layers=[T.breaks,T.T*np.array([T.inner*.5,T.inner*.75,1-T.inner*.5,1-T.inner*.75])]
            y=np.unique(np.r_[yold,np.linspace(0,T.T,op['read_rows']+8),*layers]);u=TAU*(np.arange(op['independent_angles'])+.4193)/op['independent_angles']
            V,rd=report(T,y,u)
            pick.update(whole=rd,both_registered_ends=inspect_ends(T,ends,au),
                centroid_material=centroid(T,off,op['independent_height_order'],op['independent_height_angles']).tolist(),
                derivative_checks=differential(T,T.T*(np.arange(1,18)+.313)/19,TAU*(np.arange(17)*.129+.314),op['difference_step']))
            restored=Transport.load(files['frame'],path);rr=restored.evaluate(y[::19,None],u[None,::11])
            pick['archive_replay_sup']=max(float(np.max(abs(rr[l]-V[l][::19,::11]))) for l in rr)
            field=out/('sampled-small-core-gauss-transport-'+kind+'.npz')
            np.savez_compressed(field,y=y,u=u,**{l:V[l] for l in ('N','e','T','N_y','N_u','Uu','Uy','curl','div')})
            pick['sampled']=file_info(field);save()
        S.update(status='complete_new_registered_transports',scope='Same finite 59903 and same registered hard boundary approximants. Physical fields are exact expressions with deterministic quadrature for the finite angular and radial coefficients. Centroid, curl, normal derivative and full bounds are independent numerical samples. No spatial Poisson reconstruction or thickness acceptance is included.');save()
    except BaseException as e:S.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('SMALL_CORE_TRANSPORT_RESULT',json.dumps(S,allow_nan=False),flush=True)


if __name__=='__main__':run()
