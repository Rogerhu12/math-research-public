"""Test a finite simultaneous metric and curvature prescription on the actual fourth-label spindle frames."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r939_prescribe_a_tangent_metric_and_two_signed_principal_curvatures_at_separated_physical_centers_by_finite_ambient_two_jets as jets
import r939_repair_overlapping_clusters_of_both_signed_normal_curvatures_on_the_actual_middle_spindles_and_their_eight_registered_layouts as base
area,old=base.area,base.old


def read_state(W,N,G0):
    return base.physical(W,N,G0)


def mesh_steps(M,layers):
    x=M['X'];n=M['N'];sg=np.where(x[:,2]<0,-1.,1.);reflect=np.stack((np.ones_like(sg),np.ones_like(sg),sg),axis=1)
    W=np.zeros((6,len(x),3));W[0]=x*reflect;n=n*reflect
    for row in layers:W,n=jets.apply(W,n,row)
    return W[0]*reflect,n*reflect,M['F']


def select(frames,D,H,op,radius,policy):
    cap,cover=old.field.lower_cap_clearance(H,1.49,.723,192,29);tree=cKDTree(cap)
    target=1/op['r'];peak_g=max(np.abs(p[3]).max() for p in frames[4:]);peak_k=max(np.abs(p[0]['K']).max() for p in frames)
    records=[];blocked=[];ranks=[]
    for k,st in enumerate(frames):
        f=st[0];g=np.max(abs(st[3]),axis=1);cur=np.max(abs(f['K']),axis=1)
        cg=np.maximum(0,(cur-target)/max(.005,peak_k-target))
        mg=g/max(.0001,peak_g) if k>=4 else 0*g
        score=np.maximum(mg,policy*cg)
        for i in np.flatnonzero(score>.60):ranks.append((float(score[i]),k,int(i)))
    for score,k,i in sorted(ranks,reverse=True):
        f=frames[k][0];C=f['X'][i];rr=min(radius,.79*(C[2]-.05),tree.query(C)[0]-cover-.028)
        if rr<op['smallest_radius']:
            if len(blocked)<24:blocked.append((score,k,i,rr))
            continue
        if any(np.linalg.norm(C-d['center'])<=max(rr,d['radius'])+.0001 for d in records):continue
        target_metric=D[k]['reference_G'][i] if k>=4 else f['G'][i]
        d=jets.prescribe(C,f['T'][i],f['N'][i],f['II'][i],target_metric,target-op['center_margin'],rr)
        d.update(layout=k,node=i,score=score,metric=target_metric)
        records.append(d)
        if len(records)>=op['centers']:break
    return records,blocked


def node_audit(records,frames,layers,alpha):
    worst=np.zeros(3)
    for d in records:
        k,i=d['layout'],d['node'];f=frames[k][0];W=np.stack((f['X'][i],f['T'][i,0],f['T'][i,1],f['acc'][i,0,0],f['acc'][i,0,1],f['acc'][i,1,1]))[:,None,:];n=f['N'][i:i+1].copy()
        for layer in layers:W,n=jets.apply(W,n,layer)
        F,_,_=area.forms(W,n)
        T=jets.spectral_power(d['stretch'],alpha);P=d['basis'].T@f['T'][i].T
        G=P.T@T.T@T@P;K=d['old_K']+alpha*(d['new_K']-d['old_K'])
        target_II=P.T@T.T@K@T@P
        worst=np.maximum(worst,[np.max(abs(F['G'][0]-G)),np.max(abs(F['II'][0]-target_II)),np.max(abs(n[0]-d['normal']))])
    if np.max(worst)>5e-9:raise ArithmeticError(('Center two-jet compensation disagrees',worst))
    return worst.tolist()


def main(cfg,src,out):
    st=time.perf_counter();log=[];op=cfg['finite_center_jets']
    def emit(action,**data):
        d=dict(action=action,seconds=time.perf_counter()-st,**data);log.append(d);(out/'summary.json').write_text(json.dumps(log,allow_nan=False))
        print('REGISTERED_ACTUAL_CENTER_JETS',action,json.dumps(d,allow_nan=False),flush=True)
    for j in op['times']:
        hard=area.read(src,f'closed-shape-hard-{j}.npz');H=hard['X'],hard['N']
        if max(H[0][:192*29,2])>.05:raise ValueError('Lower collar cannot be protected by the chosen halfspace')
        D=[];meshes=[];frames=[];refs=[]
        for k in range(6):
            ref=area.read(src,f'facewise-new-reference-closed-0-{k%2}.npz');refs.append(dict(upper=ref['P1'],lower=ref['CR']))
            if k<4:
                d=area.read(src,f'whole-area-physical-world-{j}-{k}.npz');M=area.read(src,f'whole-area-physical-mesh-{j}-{k}.npz')
            else:
                d=area.read(src,f'current-fourth-{j}-{k%2}.npz')
                if any(not np.array_equal(d[key],D[k%2][key]) for key in ('x','u')) or np.max(abs(d['reference_G']-D[k%2]['reference_G']))>2e-12:raise ArithmeticError('Different material nodes or reference')
            p=read_state(d['W'],d['N'],d['reference_G'])
            if max(np.max(abs(p[0][key]-d[key])) for key in ('G','II'))>3e-8:raise ArithmeticError('Incorrect retained signed fundamental forms')
            if k>=4:
                if old.orientation(frames[k%2][0])*old.orientation(p[0])<0:p=read_state(d['W'],-d['N'],d['reference_G'])
                d.update(N=p[0]['N'],K=p[0]['K'],II=p[0]['II'])
                waist=int(np.sum(abs(meshes[k%2]['X'][:,2])<1e-13))
                if not waist or 192%waist:raise ValueError('Unknown closed waist sample count')
                x,n,tri,meta=old.middle.spectra.surface.build(d,hard,192,29,192//waist);M=old.middle.shape_mesh(x,n,tri,refs[k],op['loads'])
            d['pl_reference']=area.pl(ref['X'],ref['F']);D.append(d);frames.append(p);meshes.append(M)
        for step in range(op['max_steps']):
            kp=np.array([abs(p[0]['K']).max() for p in frames]);gp=np.array([abs(p[3]).max() for p in frames])
            Ap=np.array([base.measured(d,m,p[4]) for d,m,p in zip(D,meshes,frames)])
            sp=np.array([m['ratios'].max() for m in meshes]);bp=base.contacts([p[0] for p in frames],H,op['r'])
            emit('source',index=j,step=step,metric=gp.tolist(),focal=kp.tolist(),area=Ap.tolist(),ordered=bp.tolist(),spectral=sp.tolist())
            accepted=False
            for mode,(rad,policy) in enumerate(op['groups']):
                sites,blocked=select(frames,D,H,op,rad,policy)
                emit('sites',index=j,step=step,group=mode,blocked=blocked,centers=[(d['layout'],d['node'],d['radius'],d['score']) for d in sites])
                if not sites:continue
                for alpha in op['amplitudes']:
                    for count in (1,2,4,8,16):
                        layers=jets.physical_layers(sites,alpha,count);lower=min(jets.speed(v) for v in layers)
                        if lower>0:break
                    if lower<=0:continue
                    err=node_audit(sites,frames,layers,alpha);changed=[];states=[]
                    for d,p in zip(D,frames):
                        W,N=d['W'],p[0]['N']
                        for row in layers:W,N=jets.apply(W,N,row)
                        changed.append((W,N));states.append(read_state(W,N,d['reference_G']))
                    K=np.array([abs(p[0]['K']).max() for p in states]);G=np.array([abs(p[3]).max() for p in states])
                    ok=(G[4:].max()<gp[4:].max()-op['metric_improvement'] and np.all(G[4:]<=gp[4:]+.00005)
                        and np.all(G[:4]<=gp[:4]+.004) and K.max()<=kp.max()+.0001 and np.all(K<=np.maximum(kp,1/op['r'])+.002))
                    A,B,S=None,None,None
                    if ok:
                        transformed=[mesh_steps(m,layers) for m in meshes]
                        A=np.array([base.measured(d,dict(X=m[0],F=m[2]),p[4]) for p,d,m in zip(states,D,transformed)])
                        ok=np.all(abs(A)<=abs(Ap)+.000025)
                    if ok:
                        B=base.contacts([p[0] for p in states],H,op['r']);ok=np.all(B<=np.maximum(0,bp+.00000015))
                    if ok:
                        new=old.middle.systems(transformed,refs,op['loads']);S=np.array([m['ratios'].max() for m in new])
                        ok=np.all(S<=sp+.00018) and S.max()<=sp.max()+.00009
                    def vector(v):return None if v is None else v.tolist()
                    emit('trial',index=j,step=step,group=mode,alpha=alpha,substeps=count,degree_one_margin=str(lower),
                         center_accuracy=err,metric=G.tolist(),focal=K.tolist(),area=vector(A),ordered=vector(B),spectral=vector(S),accepted=bool(ok))
                    if not ok:continue
                    jets.store_steps(out/f'accepted-compensated-spatial-jet-{j}-{step}.npz',layers,j,cfg['times'][str(j)])
                    for k,(d,(W,N),p,M) in enumerate(zip(D,changed,states,new)):
                        d.update(W=W,**{key:p[0][key] for key in ('G','II','K','N')})
                        np.savez_compressed(out/f'actual-finite-jet-field-{j}-{step}-{k}.npz',**{a:b for a,b in d.items() if a!='pl_reference'})
                        np.savez_compressed(out/f'actual-finite-jet-mesh-{j}-{step}-{k}.npz',**M)
                    meshes=new;frames=states;accepted=True;break
                if accepted:break
            if not accepted:break
    emit('complete',accepted=[v.name for v in sorted(out.glob('accepted-compensated-*.npz'))])


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
