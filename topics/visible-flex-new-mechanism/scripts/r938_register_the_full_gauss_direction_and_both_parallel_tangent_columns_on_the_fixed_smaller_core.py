"""Recover both original hard frames, build the full Gauss field, measure its torsion and register its centroid."""
import hashlib
import json
from pathlib import Path
from scipy.optimize import brentq
import sys
import time
import traceback
import numpy as np
from r938_move_and_refresh_the_complete_small_core_with_bounded_normal_moments import (verify,arrays,restore_seed,
    FixedReciprocalClock,FrozenLapseField,restore_paid_force,plain)
from r938_fit_positive_inverse_longitude_densities_to_both_registered_small_core_gauss_rims import TAU,norm,dot,measured_rim,bank
from r938_recover_the_complete_small_core_gauss_field_and_its_parallel_frame_in_the_original_material_chart import Frame


def direct_ends(posed,u,chunk):
    left=[];right=[]
    for a in np.array_split(u,max(1,int(np.ceil(len(u)/chunk)))):
        Q=posed.sh.left(a)
        left.append(np.stack([Q[i,j] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]))
        right.append(posed.complete_core(np.array([posed.r0]),a)[:,0])
    return [np.concatenate(w,axis=1) for w in (left,right)]


def inspect_ends(F,X,u):
    ans=[]
    for i,(Y,r,y) in enumerate(zip(X,(1.,F.C.r0),(0.,F.T),strict=True)):
        p,t,K=(v[0] for v in F.g.geometry(np.array([r])))
        hard=measured_rim(Y,u,p,t,K);v=F.evaluate(np.full(u.shape,y),u)
        q={a:float(np.max(norm(v[b]-hard[a]))) for a,b in [('N','N'),('Ny','N_y'),('Nu','N_u'),('e','e'),('T','T')]}
        q.update(physical_Xu=float(max(norm(v['Uu']-Y[2]))),physical_Xy=float(max(norm(v['Uy']-p*Y[1]))),
            raw_area_error=float(max(abs(dot(hard['N'],np.cross(hard['Nu'],hard['Ny']))-K*p*p))),
            sampled_longitude_derivative_min=float(min(1/hard['j'])),sampled_height=[float(min(hard['Z'])),float(max(hard['Z']))],
            signed_radial_curvature=float(K),target_t=float(t))
        ans.append(q)
    return ans


def radial_samples(F,n):
    # Resolve sign-changing crossings, including revisits to a narrow density layer.
    nodes=F.C.knots
    sampled=np.unique(np.concatenate([np.linspace(a,b,33) for a,b in zip(nodes[:-1],nodes[1:])]))
    t=F.g.geometry(sampled)[1];cuts=np.r_[-1,F.height.stop]
    levels=np.unique(np.r_[cuts,np.concatenate([a+(b-a)*np.array([.1,.5,.9]) for a,b in zip(cuts[:-1],cuts[1:])])])
    roots=[]
    for q in levels:
        for i in np.flatnonzero((t[:-1]-q)*(t[1:]-q)<0):
            roots.append(brentq(lambda r:F.g.geometry(np.array([r]))[1][0]-q,sampled[i],sampled[i+1],xtol=5e-15))
    radial=np.unique(np.r_[nodes,roots,.922])
    tail=2.**-np.arange(2,24)
    yy=np.sort(np.r_[np.linspace(0,F.T,n),F.C.coordinate(radial),F.T*tail,F.T*(1-tail)])
    return yy[np.r_[True,np.diff(yy)>1e-13]]


def report(F,y,u):
    V=F.evaluate(y[:,None],u[None,:]);p=F.radial(y)[1]
    dN=np.stack((V['N_u'],V['N_y']),axis=-1)/p[:,None,None,None]
    ds=np.linalg.svd(dN,compute_uv=False)[...,0];C=norm(V['curl'])
    frame=np.stack((V['e'],V['T'],V['N']),axis=-1);i,j=np.unravel_index(np.argmax(C),C.shape)
    deltay=np.gradient(y);deltay[[0,-1]]*=.5;weights=p*p*deltay;area=TAU*sum(weights)
    return V,dict(shape=list(C.shape),maximum_curl=float(C[i,j]),curl_rms=float(np.sqrt(np.average(np.mean(C**2,axis=1),weights=weights))),
        intrinsic_torsion_peak=float(max(np.max(C/p[:,None]**2,axis=1))),largest_curl_site=[float(y[i]),float(u[j])],
        angular_density_range=[float(V['j'].min()),float(V['j'].max())],height_range=[float(V['height'].min()),float(V['height'].max())],
        operator_normal_gradient=float(ds.max()),oriented_frame_determinant_min=float(np.linalg.det(frame).min()),
        area_difference=float(np.max(abs(V['gauss_area']-V['target_area']))),
        frame_gram=float(np.max(abs(frame.swapaxes(-2,-1)@frame-np.eye(3)))),
        period_defect=float(TAU*np.max(norm(V['Uu'].mean(axis=1)))),surface_area_quadrature=float(area))


def differential(F,y,u,h):
    v=F.evaluate(y,u);out={}
    for axis in ('y','u'):
        a=F.evaluate(y+h*(axis=='y'),u+h*(axis=='u'));b=F.evaluate(y-h*(axis=='y'),u-h*(axis=='u'))
        for k in ('N','e','T','Uu','Uy'):
            out[k+'_'+axis]=float(np.max(norm((a[k]-b[k])/(2*h)-v[k+'_'+axis])))
    return out


def centroid(F,posed,nr,nu):
    z,w=np.polynomial.legendre.leggauss(nr)
    # Split at all material knots and recover the high-angular-density ends separately.
    cuts=np.unique(np.r_[0,F.T,F.C.coordinate(F.g.knots),np.linspace(0,F.T,17)])
    y=((cuts[1:]+cuts[:-1])[:,None]/2+np.diff(cuts)[:,None]*z/2).ravel()
    dy=(np.diff(cuts)[:,None]*w/2).ravel()
    u=TAU*(np.arange(nu)+.3681)/nu
    total=np.zeros(3)
    for ids in np.array_split(np.arange(len(y)),max(1,len(y)//24)):
        vals=F.evaluate(y[ids,None],u[None,:]);total+=np.einsum('i,ij->j',dy[ids],vals['Uy'].mean(axis=1))
    left,right=direct_ends(posed,u,64);leftmean=left[0].mean(axis=0);rel=(right[0]-posed.pole).mean(axis=0)
    pole=leftmean+total-rel
    return dict(pole=pole.tolist(),old_pole=posed.pole.tolist(),mean_velocity_integral=total.tolist(),
        displacement_from_selected=(pole-posed.pole).tolist(),fits_hard_range=bool(1.14<=pole[2]<=1.17 and np.linalg.norm(pole[:2])<=.005))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());shoulder,old,released,core,selected,paid,out=map(Path,sys.argv[2:9]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();op=cfg['full_gauss_frame'];doc=dict(status='restore',levels=[],old_pose_solves=0,old_normal_moment_fits=0,old_shoulder_PDE=0,old_rim_FFT=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        save();verify(selected/cfg['selected_state']['name'],cfg['selected_state'])
        for f in (cfg['paid_force_profile'],cfg['paid_force_control']):verify(paid/f['name'],f)
        orig,metadata=restore_seed(cfg,shoulder,old,released,core,doc)
        state=arrays(selected/cfg['selected_state']['name']);row=metadata['new_metric_windows'][cfg['take_profile']]
        g=FixedReciprocalClock(row,state,cfg)
        current=restore_paid_force(FrozenLapseField(orig,g),state['position_control'],
            arrays(paid/cfg['paid_force_profile']['name']),arrays(paid/cfg['paid_force_control']['name']),cfg)
        posed=current.posed
        oldF=None;bestF=None;doc.update(fixed_metric=cfg['selected_state'],pose=dict(pole=posed.pole.tolist(),O=posed.O.tolist(),omega=posed.omega),
            frame_basis='N=X_u cross X_y, e=X_u/P, T=X_y/P, Uu=P e, Uy=P T, curl=partial_y Uu-partial_u Uy')
        max_angles=op['levels'][-1][0];angles=TAU*np.arange(max_angles)/max_angles
        boundary=direct_ends(posed,angles,op['rim_chunk']);probes=TAU*(np.arange(op['off_angles'])+.3921)/op['off_angles']
        other=direct_ends(posed,probes,op['rim_chunk'])
        data=out/'original-small-core-and-shoulder-rim-six-jets.npz'
        np.savez_compressed(data,u=angles,independent_u=probes,left=boundary[0],right=boundary[1],independent_left=other[0],independent_right=other[1])
        with data.open('rb') as fd:
            doc['sampled_donors']=dict(name=data.name,bytes=data.stat().st_size,sha256=hashlib.file_digest(fd,'sha256').hexdigest())
        save()
        for level,(n,count,order) in enumerate(op['levels']):
            if max_angles%n:raise ValueError('Nested rim resolutions required')
            ids=np.arange(0,max_angles,max_angles//n)
            ends=[]
            for Y,r0 in zip(boundary,(1.,posed.r0),strict=True):
                p,t,K=(v[0] for v in g.geometry(np.array([r0])))
                ends.append(measured_rim(Y[:,ids],angles[ids],p,t,K))
            x,coef,poses=bank(ends,count);F=Frame(g,x,coef,poses,order)
            path=out/('whole-registered-small-core-gauss-and-parallel-frame-%d.npz'%level)
            F.archive(path,row,state,cfg)
            with path.open('rb') as fd:digest=hashlib.file_digest(fd,'sha256').hexdigest()
            item=dict(level=level,definition=dict(name=path.name,bytes=path.stat().st_size,sha256=digest),angular_breaks=len(x),phase=F.phase_report,
                radial_density_breaks=F.height.stop.tolist(),positive_density_control_estimate=F.height.minimum_bound,
                hard_frame_differences=inspect_ends(F,other,probes),new_rim_samples=n)
            doc['levels'].append(item);save()
            y=radial_samples(F,op['radial_read'])
            V,rinfo=report(F,y,probes);item['whole']=rinfo
            J=Frame.load(path);q=J.evaluate(y[::12,None],probes[None,::8])
            item['archive_replay']=max(float(np.max(abs(v-V[k][::12,::8]))) for k,v in q.items())
            fp=out/('sampled-complete-small-core-normal-and-frame-%d.npz'%level)
            np.savez_compressed(fp,y=y,u=probes,**{k:V[k] for k in ('N','N_u','N_y','e','T','Uu','Uy','curl','div')})
            with fp.open('rb') as fd:h=hashlib.file_digest(fd,'sha256').hexdigest()
            item['sampled_field']=dict(name=fp.name,bytes=fp.stat().st_size,sha256=h)
            ytest=F.T*(np.arange(1,18)+.291)/19;utest=TAU*(np.arange(17)*.127+.233)
            item['finite_difference']=differential(F,ytest,utest,op['difference_step'])
            if oldF is not None:
                V0=oldF.evaluate(y[:,None],probes[None,:])
                item['previous_level_changes']={k:float(np.max(norm(V[k]-V0[k]))) for k in ('N','N_u','N_y','e','T','curl','div')}
            oldF=F;bestF=F;save()
        doc['centroid']=centroid(bestF,posed,*op['centroid_nodes'])
        doc.update(status='complete_registered_gauss_field_and_parallel_frame',scope=
            'Finite 59903 reciprocal lapse with the registered 32768-angle shoulder and posed analytic small cap. The two reconstructed boundary graphs are normalized to exact means in their angular polynomial definition; both registered six-jet discrepancies and original area discrepancies are measured independently. The restorable analytic formulas provide a full direction and a parallel tangent frame, not an integrated position. Curl, diameter, marked displacement and reach are independent tests. The true-q replacement is separate.');save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise
    finally:
        print('SMALL_CORE_GAUSS_FRAME_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k!='paid_seed_selected_without_rescanning'}),allow_nan=False),flush=True)


if __name__=='__main__':main()
