"""Run the finite physical and material steps on one signed-reflection sphere, with a shared actual reference."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
import r939_change_the_entire_continuous_spindle_and_its_two_material_coordinates_using_complete_curvature_and_area_variations_at_eight_times as fit
import r939_transport_a_saved_complete_spindle_movie_to_a_new_rim_height_without_reevaluating_the_underlying_surface as height

core=fit.old.coupled


def raw_mesh(folder,n):
    with np.load(folder/f'actual-initial-entire-reference-{n}.npz') as z:
        x,u=z['x'],z['u']
        R={k:z['reference_'+k] for k in ('X','T','acc','N','K','I')}
    return x,u,R


def saved_frame(folder,n,j,t,old,new,window):
    with np.load(folder/f'marked-time-{j}-layout-{n}.npz') as z:
        if abs(float(z['time'])-t)>1e-13:raise ValueError('Different archived time')
        F={k:z[k] for k in ('X','T','acc','N','K','I')}
    return height.transport(F,t,old,new,window)


def audit(problem,C,A):
    f=problem.frames[-1];Y,terms,state=f.measure(C[-1],A[-1],problem.op['r'])
    F,W,mu,V,den,cl=state
    # Pick a genuinely active interior ray. The signed curvature check also requires a nonzero spatial gradient.
    for j in np.argsort(np.max(abs(np.log(mu)),axis=1))[::-1]:
        k=np.argmax(abs(np.log(mu[j])));lam=mu[j,k];v=V[j,:,k]
        dc,da=f.mat.row(j,v,lam,W,f.sub,A[-1]);vec=problem.sym.fold(dc)
        if min(np.linalg.norm(vec),np.linalg.norm(da))>1e-7:break
    else:raise RuntimeError('No common active physical and label derivative')
    dc=problem.sym.expand(vec/max(np.linalg.norm(vec),1e-12));da=da/np.linalg.norm(da)
    def metric(y):
        I=f.sub.read(C[-1]+y*dc)['I'][j]
        G=f.mat.target(A[-1]+y*da)[0][j]
        return float(np.log((v@I@v)/(v@G@v)))
    grad=f.mat.row(j,v,lam,W,f.sub,A[-1])
    md=(np.sum(dc*grad[0])+np.sum(da*grad[1]))/lam
    step=8e-7
    mfd=(metric(step)-metric(-step))/(2*step)
    for j in np.argsort(np.max(abs(F['K']),axis=1))[::-1]:
        k=int(np.argmax(abs(F['K'][j])))
        bc=f.full.bend_row(F,j,k);vec=problem.sym.fold(bc)
        if np.linalg.norm(vec)>1e-6:break
    else:raise RuntimeError('No active physical curvature derivative')
    b=problem.sym.expand(vec/np.linalg.norm(vec))
    bfd=(f.full.read(C[-1]+step*b)['K'][j,k]-f.full.read(C[-1]-step*b)['K'][j,k])/(2*step)
    bd=float(np.sum(bc*b))
    ad=next(val[2] for val in f.cuts(C[-1],A[-1],state,problem.op['r']) if val[0]==2)
    # The first area cut has sign -1. Retain that sign in its functional.
    def area(v):
        W=f.full.first(C[-1]+v*b)[1];return -(f.w@np.linalg.norm(np.cross(W[:,0],W[:,1]),axis=1))/f.area0
    afd=(area(step)-area(-step))/(2*step);a0=np.sum(ad*b)
    err=np.abs(np.array([md-mfd,bd-bfd,a0-afd]))/np.maximum(1,np.abs([md,bd,a0]))
    if err.max()>1e-4:raise ArithmeticError(f'Real finite derivative mismatch: {err}')
    return dict(metric=[md,mfd],signed_curvature=[bd,bfd],relative_area=[a0,afd],errors=err.tolist())


def record(out,name,space,layer,C,A,stations):
    np.savez_compressed(out/name,shape=C,labels=A,time_knots=stations,spatial_knots=space.knots,spatial_angular=space.na,
                        radial_cutoff=[space.ra,space.rb],label_knots=layer.k,label_angular=layer.na,label_entry=layer.entry_bound)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['whole_correction'];folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter();rows=[]
    def emit(k,v):
        rows.append(dict(kind=k,**v));s=json.dumps(dict(rows=rows),default=core.root.scalar,allow_nan=False)
        tmp=out/'summary.tmp';tmp.write_text(s);tmp.replace(out/'summary.json')
        print('WHOLE_COUPLED_MOVIE',k,json.dumps(v,default=core.root.scalar,allow_nan=False),flush=True)
    init=fit.old.restore(cfg,folder,'moving-reference',emit)[0]
    M=fit.old.Motion(init,cfg['single_movie'])
    with np.load(folder/'whole-interval-marked-definition.npz') as z:oldp={k:float(z[k]) for k in ('h','yaw','phase','lift')}
    with np.load(folder/'whole-interval-tangent-screened-polar-definition.npz') as z:params={k:float(z[k]) for k in oldp}
    if any(params[k]!=oldp[k] for k in ('h','yaw','phase')):raise ValueError('Cached physical frames have another cap shape or phase')
    space=fit.ambient.Ambient(op['bottom'],op['top'],op['spatial_knots'],op['angular'],op['radial'])
    if not (space.lo>cfg['single_movie']['lower_hard_ceiling'] and space.hi<M.open_floor+min(0.,params['lift'])):
        raise ArithmeticError('A new physical field would move an actual hard collar')
    layer=fit.root.Layer(op['label_knots'],op['label_angular'],op['label_entry'])
    pars=np.asarray(op['time_stations']);frames=[];n=len(pars)-1
    C=np.zeros((n,)+space.shape);A=np.zeros((n,)+layer.c.shape)
    x,u,R=raw_mesh(folder,0)
    weights=fit.mass(x,u)
    for j,t in enumerate(cfg['single_movie']['times']):
        if j==0:continue
        F=saved_frame(folder,0,j,t,oldp['lift'],params['lift'],cfg['single_movie']['world_window'])
        if j==op['check_frame']:
            ids=np.unique(np.r_[0,len(x)-1,np.linspace(10,len(x)-10,34,dtype=int)])
            fresh=M.eval(t,x[ids],u[ids],params)
            recovery={k:float(abs(fresh[k]-F[k][ids]).max()) for k in ('X','T','acc','N','K')}
            if max(recovery.values())>3e-7:raise ArithmeticError(f'Height transport differs from its physical world: {recovery}')
            emit('reheight_identity',dict(t=t,errors=recovery))
        frames.append(fit.Frame(space,layer,init,F,R,x,u,t,M.hard(t,params),weights,op))
    p=fit.Fit(frames,space,layer,op)
    before,_=p.read(C,A)
    emit('start',dict(parameters=params,controls=[C.size,A.size],actual_time_stations=pars.tolist(),**before))
    emit('true_direction_check',audit(p,C,A))
    stalls=0
    for j in range(op['steps']):
        C,A,data,dc,da=p.step(C,A,stalls)
        np.savez_compressed(out/f'coupled-physical-material-step-{j}.npz',C=C,A=A,dC=dc,dA=da,accepted=data['accepted'])
        emit('step',dict(iteration=j,**data))
        stalls=0 if data['accepted'] else stalls+1
        if stalls>=len(op['trust_stages']):break
    record(out,'complete-common-time-physical-and-material-controls.npz',space,layer,C,A,pars)
    cert=[]
    for c,a in zip(C,A):
        layer.c[:]=a;cert.append(dict(space=space.bound(c),material=layer.certificate()))
    emit('final',dict(certificates=cert,**p.read(C,A)[0]))
    for n in (0,1):
        x,u,R=raw_mesh(folder,n)
        weight=fit.mass(x,u);basearea=float(weight@np.sqrt(np.linalg.det(R['I'])))
        for j,t in enumerate(cfg['single_movie']['times']):
            if j==0:continue
            F=saved_frame(folder,n,j,t,oldp['lift'],params['lift'],cfg['single_movie']['world_window'])
            w=fit.clock(t,pars);c=np.tensordot(w,C,axes=1);a=np.tensordot(w,A,axes=1)
            field=space.make(F);Y=field.read(c);layer.c[:]=a
            q,b,J,H=layer.jet(x,u)
            Z=fit.old.stack_read(init,q,b,M.chunk);T0=J@Z['T'];G=T0@T0.transpose(0,2,1)
            white=np.linalg.inv(np.linalg.cholesky(G));vals=np.linalg.eigvalsh(white@Y['I']@white.transpose(0,2,1))
            # Express the actual surface at these forwarded common labels, including the inverse-map Hessian term.
            inv=np.linalg.inv(J);common_T=inv@Y['T'];rem=Y['acc']-np.einsum('nijk,nkd->nijd',H,common_T)
            common_acc=np.einsum('nia,njb,nabd->nijd',inv,inv,rem)
            cloud=fit.legacy.prior.phys.cloud(Y['X'],Y['N'],M.hard(t,params),op['r'])
            imax=int(np.argmax(np.max(abs(vals-1),axis=1)))
            emit('held',dict(layout=n,t=t,gram=float(abs(vals-1).max()),mu=[float(vals.min()),float(vals.max())],
                peak_curvature=float(abs(Y['K']).max()),ordered_depths=[v['depth'] for v in cloud['ordered']],
                area_error=float(weight@np.sqrt(np.linalg.det(Y['I']))/basearea-1),minimum_label_jac=float(np.linalg.det(J).min()),
                maximum_displacement=float(np.linalg.norm(Y['X']-F['X'],axis=1).max()),peak_common_label=[q[imax],b[imax]]))
            np.savez_compressed(out/f'coupled-time-{j}-layout-{n}.npz',x=x,u=u,common_x=q,common_u=b,forward_J=J,forward_H=H,
                X=Y['X'],T=Y['T'],acc=Y['acc'],N=Y['N'],K=Y['K'],I=Y['I'],common_T=common_T,common_acc=common_acc,
                reference_X=Z['X'],reference_T=Z['T'],reference_acc=Z['acc'],reference_N=Z['N'],reference_K=Z['K'],reference_I=Z['I'])
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=v.name,bytes=v.stat().st_size,
                 sha256=hashlib.sha256(v.read_bytes()).hexdigest()) for v in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
