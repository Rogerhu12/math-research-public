"""Test time-interpolated material fields on all seventeen actual immersions and a further set of between-anchor points."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_fit_one_temporally_interpolated_positive_material_map_to_all_seventeen_true_spindle_surfaces_with_one_free_intrinsic_tensor as joint
import r940_restore_the_complete_spindle_with_an_interior_time_physical_field_selected_from_seventeen_actual_metric_tensors as family

import r940_extract_and_exactly_balance_four_material_ray_stresses_from_the_full_seventeen_time_spindle_tensors as dual

core=family.core;rep=joint.rep
read=joint.read


def actual_fields(record,alpha=1.):
    fs=[rep.Label(C,e,v,r) for C,e,v,r in zip(record['centers'],record['axes'],record['directions'],record['radii'],strict=True)]
    co=record['coeff']*alpha;times=record['time_controls']
    groups=joint.overlap([f.center for f in fs],[f.r for f in fs])
    bound=max(sum((abs(Q(float(a[i]))) for i in ix),Q()) for ix in groups for a in co)
    if bound>=Q(1,2):raise ArithmeticError('Positive material differential fails its whole-cylinder norm certificate')
    return fs,co,times,bound


def parameter_jet(t,x,u,fields,co,grid):
    weights=joint.temporal(float(t),grid)
    return rep.label_jets(x,u,fields,weights@co)


def evaluated(movie,t,x,u):
    result=[]
    for i in range(0,len(x),512):
        sl=slice(i,i+512);result.append(core.pack(movie.eval(t,x[sl],u[sl],True)))
    return np.concatenate(result,axis=1)


def raw_acc(W):
    return np.stack([W[3:5],W[4:6]],axis=1).transpose(2,1,0,3)


def compose_values(W,J,H):
    T=joint.spatial.fit.tangent(W)
    acc=np.einsum('nia,njb,nabd->nijd',J,J,raw_acc(W))+np.einsum('nija,nad->nijd',H,T)
    V=J@T
    return np.stack((W[0],V[:,0],V[:,1],acc[:,0,0],acc[:,0,1],acc[:,1,1]))


def pull(movie,t,d,fields,co,grid):
    x,u=d['x'],d['u'];P,J,H=parameter_jet(t,x,u,fields,co,grid)
    active=(P[:,0]!=x)|(P[:,1]!=u)
    W=d['W'].copy()
    if np.any(active):W[:,active]=evaluated(movie,t,P[active,0],P[active,1]%(2*np.pi))
    V=compose_values(W,J,H);cr=np.cross(V[1],V[2]);cr0=np.cross(d['W'][1],d['W'][2])
    sign=np.sign(np.einsum('nj,nj->n',cr0,d['N']))
    if np.any(sign==0):raise ArithmeticError('Input material orientation is singular')
    normal=cr*(sign/np.linalg.norm(cr,axis=1))[:,None]
    f,_,_=core.area.forms(V,normal)
    return dict(x=x,u=u,W=V,N=normal,G=f['G'],K=f['K'],II=f['II'],source_x=P[:,0],source_u=P[:,1],
                material_J=J,material_H=H),int(active.sum())


class Movie:
    def __init__(self,parent,record):
        self.parent=parent;self.ts=parent.ts;self.initial=parent.initial;self.clearance=parent.clearance
        self.fields,self.co,self.time_controls,self.bound=actual_fields(record)

    def hard(self,t):return self.parent.hard(t)

    def eval(self,t,x,u,second=True):
        P,J,H=parameter_jet(t,x,u,self.fields,self.co,self.time_controls)
        F=self.parent.eval(t,P[:,0],P[:,1]%(2*np.pi),True)
        W=compose_values(core.pack(F),J,H)
        vals,_,_=core.area.forms(W,F['N']);F.update(vals,frame=vals['T'],I=vals['G'])
        if not second:F.pop('acc',None)
        return F


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(event,**kwargs):
        row=dict(event=event,seconds=time.perf_counter()-tic,**kwargs)
        events.append(row);(out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_REAL_JOINT_SEVENTEEN_MATERIAL_MAP',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=family.registered(pc,src);proposal=read(src/'proposed-continuous-time-material-family-on-the-intermediate-spindle.npz');inputs=[];shared=[]
    for k in (0,1):
        g=read(src/f'latest-intermediate-seventeen-frame-material-tensors-{k}.npz');shared.append(g)
        drafts=[read(src/joint.surface_name(j,k)) for j in range(17)]
        for j,d in enumerate(drafts):
            if not np.array_equal(d['x'],g['x']) or not np.array_equal(d['u'],g['u']):raise ArithmeticError('Material source grid mismatch')
        inputs.append(drafts)
    base=[float(g['actual_error'].max()) for g in shared]
    ts=shared[0]['times'];emit('baseline',reference_errors=base,points=[len(g['x']) for g in shared])
    for k,g in enumerate(shared):
        proof=dual.certificate(g)
        (out/f'exact-finite-four-ray-stress-before-seventeen-time-material-trial-{k}.json').write_text(json.dumps(proof))
        emit('exact_finite_input',layout=k,lower=proof['best_finite_lower_display'],upper=proof['upper_display'],checked=proof['time_tensors'])
    for idx,alpha in enumerate(cfg['trials']):
        fields,co,grid,bound=actual_fields(proposal,alpha);worlds=[];refs=[];cost=0
        for k in (0,1):
            frames=[]
            for j,(t,d) in enumerate(zip(ts,inputs[k],strict=True)):
                f,n=pull(M,float(t),d,fields,co,grid);cost+=n;frames.append(f)
            A=np.stack([d['G'] for d in frames],axis=1);g=joint.spatial.reference.common_metric(A,cfg['mu'])
            refs.append(dict(x=shared[k]['x'],u=shared[k]['u'],times=ts,all_material_tensors=A,**g));worlds.append(frames)
        peak=[float(g['actual_error'].max()) for g in refs];curv=[[float(abs(d['K']).max()) for d in fs] for fs in worlds]
        accepted=max(peak)<max(base)-.0001 and np.max(np.subtract(peak,base))<=.001
        emit('actual_trial',alpha=alpha,source_points=cost,global_material_derivative_bound=float(bound),
             reference_errors=peak,curvatures=curv,accepted=bool(accepted))
        # Retain every paid changed source value, including a rejected full trial.
        for k,fs in enumerate(worlds):
            for j,d in enumerate(fs):
                if j==0:continue
                np.savez_compressed(out/f'joint-seventeen-material-trial-{idx}-{j}-{k}.npz',**d)
        if not accepted:continue
        kept=dict(proposal,coeff=co)
        np.savez_compressed(out/'accepted-continuous-time-seventeen-spindle-material-family.npz',**kept)
        for k,g in enumerate(refs):np.savez_compressed(out/f'accepted-seventeen-spindle-common-tensors-and-material-reference-{k}.npz',**g)
        for k,(g,orig) in enumerate(zip(refs,shared,strict=True)):
            proof=dual.certificate(g)
            (out/f'exact-finite-four-ray-stress-after-seventeen-time-material-trial-{k}.json').write_text(json.dumps(proof))
            emit('exact_finite_accepted',layout=k,lower=proof['best_finite_lower_display'],upper=proof['upper_display'],checked=proof['time_tensors'])
            ids=np.unique(np.r_[np.arange(0,len(g['x']),max(1,len(g['x'])//27)),np.argsort(orig['actual_error'])[-19:],np.argsort(g['actual_error'])[-19:]])
            x,u=g['x'][ids],g['u'][ids]
            Li=np.linalg.inv(np.linalg.cholesky(g['metric'][ids]));old=np.linalg.inv(np.linalg.cholesky(orig['metric'][ids]))
            for j in (1,3,6,7,10,13,15):
                t=float((ts[j]+ts[j+1])/2);P,J,H=parameter_jet(t,x,u,fields,co,grid)
                W0=evaluated(M,t,x,u);W=compose_values(evaluated(M,t,P[:,0],P[:,1]%(2*np.pi)),J,H)
                a=joint.spatial.fit.tangent(W0);a0=a@a.transpose(0,2,1);a=joint.spatial.fit.tangent(W);a1=a@a.transpose(0,2,1)
                eb=abs(np.linalg.eigvalsh(old@a0@old.transpose(0,2,1))-1);en=abs(np.linalg.eigvalsh(Li@a1@Li.transpose(0,2,1))-1)
                np.savez_compressed(out/f'additional-between-time-joint-spindle-material-check-{j}-{k}.npz',x=x,u=u,W0=W0,W=W,old_reference=orig['metric'][ids],new_reference=g['metric'][ids],time=t)
                emit('additional_time',layout=k,time=t,points=len(x),frozen_old_error=float(eb.max()),frozen_new_error=float(en.max()))
        return


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
