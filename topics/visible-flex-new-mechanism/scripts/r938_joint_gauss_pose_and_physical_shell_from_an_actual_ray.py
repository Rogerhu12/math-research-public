"""Use the analytic Gauss and actual open-pose Jacobians, then exercise both remaining shoulders and the complete marked shell."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from unittest.mock import patch

import numpy as np
import r938_common_descent_for_both_complete_registered_meshes as joint
from r851_native_paid_book import aid,save_json
from r938_complete_insertion_and_identical_physical_operands import same_input_observers
from r938_full_circle_codazzi_lift_of_a_positive_registered_ray import Atlas,Candidate,VERSION,full_sinc
from r938_integrated_polar_codazzi_with_two_endpoint_moments import measure
from r938_registered_darboux_shooting_and_true_enneper_frames import hat
from r938_same_control_ray_across_resolved_metric_collars import source

DEST=Path('r938-codazzi-lift-whole')


def selected():
    history=source();best=min(history,key=lambda r:np.linalg.norm(r['independent_six']))
    return dict(best_q=best['controls'],best_q_sha=best['q_sha'],parent=best['stage'])


def operator(q,dims,nr,na):
    at=Atlas(q,nr=nr,na=na);m=at.model;C=at.raw['curvature_equations'][:,:,2]
    h=m.ds[:,None];D=m.meta['center'][0][:,None]
    F=at.raw['raw_frame'];X=at.raw['raw_position']
    parts=[C*np.sqrt(h/(na*D*D)),(X[-1]-m.p1)/np.sqrt(na),.38*(F[-1]-m.f1)/np.sqrt(na)]
    rows=np.concatenate([v.ravel() for v in parts])
    if not dims:return rows,None
    op=m.table.values[:,m.index['center']][:,:,:,np.asarray(dims)+1]
    dk,do,da=np.einsum('bsnc,np->bspc',op,m.vec,optimize=True).real
    hard_mask=(m.s<=joint.EPS)|(m.s>=joint.L-joint.EPS)
    dk[hard_mask]=0.;do[hard_mask]=0.;da[hard_mask]=0.
    k,o,a,*_=m.fields(q,'center');dg=-D[:,:,None]*(dk*a[:,:,None]+da*k[:,:,None]-2*do*o[:,:,None])
    n=len(dims);v=np.stack((h*o,-h*k,np.zeros_like(k)),axis=-1)
    dv=np.stack((h[:,:,None]*do,-h[:,:,None]*dk,np.zeros_like(dk)),axis=-1)
    S=hat(v);dS=hat(dv);ss=S@S;dss=dS@S[:,:,None]+S[:,:,None]@dS
    z=(v*v).sum(axis=-1);dz=2*np.einsum('spj,spcj->spc',v,dv)
    f,df=full_sinc(z,1);g,dg1=full_sinc(z,2);t,dt=full_sinc(z,3)
    R=np.eye(3)+f[:,:,None,None]*S+g[:,:,None,None]*ss
    dR=dz[:,:,:,None,None]*(df[:,:,None,None]*S+dg1[:,:,None,None]*ss)[:,:,None]
    dR+=f[:,:,None,None,None]*dS+g[:,:,None,None,None]*dss
    step=h[:,:,None]*(np.array([1.,0.,0.])+g[:,:,None]*S[:,:,:,0]+t[:,:,None]*ss[:,:,:,0])
    dstep=h[:,:,None,None]*(dz[:,:,:,None]*(dg1[:,:,None]*S[:,:,:,0]+dt[:,:,None]*ss[:,:,:,0])[:,:,None]
                    +g[:,:,None,None]*dS[:,:,:,:,0]+t[:,:,None,None]*dss[:,:,:,:,0])
    for i,(rot,r) in m.hard.items():R[i]=rot;step[i]=r;dR[i]=0.;dstep[i]=0.
    P=np.zeros((na,n,3));dF=np.zeros((na,n,3,3))
    for i in range(len(m.ds)):
        P+=np.einsum('acij,aj->aci',dF,step[i])+np.einsum('aij,acj->aci',F[i],dstep[i])
        dF=dF@R[i,:,None]+F[i,:,None]@dR[i]
    cols=[dg*np.sqrt(h/(na*D*D))[:,:,None],np.moveaxis(P,1,-1)/np.sqrt(na),.38*np.moveaxis(dF,1,-1)/np.sqrt(na)]
    J=np.concatenate([v.reshape(-1,n) for v in cols],axis=0)
    if J.shape!=(len(rows),n) or not np.isfinite(J).all():raise ArithmeticError('invalid uncorrected frame/Gauss operator')
    return rows,J


def fit(q,cfg,progress):
    q=np.array(q,copy=True);initial=q.copy();history=[]
    for dims in ([0,3,9,14,16,21,25,32],list(range(0,32,2)),list(range(36))):
        progress(['actual lifted Codazzi field, two full-circle raw Gauss and endpoint operators',aid(q),dims])
        nets=[(24,32),(38,48)]
        pairs=[operator(q,dims,*net) for net in nets];r=[v[0] for v in pairs];J=[v[1] for v in pairs]
        e=np.sin(np.arange(len(dims))+.37);e/=np.linalg.norm(e);d=np.zeros(36);d[dims]=2.e-5*e
        check=[]
        for j,net in enumerate(nets):
            v=(operator(q+d,[],*net)[0]-operator(q-d,[],*net)[0])/4.e-5
            pred=J[j]@e;check.append(float(np.linalg.norm(v-pred)/max(1.e-10,np.linalg.norm(v),np.linalg.norm(pred))))
        row=dict(dims=dims,signed_checks=check,source=aid(q),merits=[float(v@v) for v in r],trials=[])
        history.append(row)
        if max(check)>.015 or not np.isfinite(check).all():continue
        step,slopes,info=joint.common_step(J,r,q[dims],np.full(len(dims),-9.),np.full(len(dims),9.),min(.75,float(cfg['trust'])))
        row.update(slopes=slopes,solver=info)
        if max(slopes)>=0:continue
        a,b,g0,g1=joint.screen(q)
        for back in range(7):
            t=q.copy();scale=.5**back;t[dims]+=step*scale
            tr=[operator(t,[],*net)[0] for net in nets];merit=[float(v@v) for v in tr]
            record=dict(q=aid(t),scale=scale,merits=merit);row['trials'].append(record)
            if not all(x<y+2.e-4*scale*z for x,y,z in zip(merit,row['merits'],slopes,strict=True)):continue
            x,y,ga,gb=joint.screen(t)
            record.update(work=ga,independent=gb,base_work=g0,base_independent=g1)
            if joint.safe(ga) and joint.safe(gb) and x@x<a@a and y@y<b@b:
                q=t;row['accepted_bridge']=True;break
    return dict(source=initial.tolist(),trial=q.tolist(),history=history,whole_shell_acceptance=False)


def main():
    sys.set_int_max_str_digits(1000000);p=argparse.ArgumentParser()
    for key in ('request','config'):p.add_argument('--'+key,required=True,type=Path)
    args=p.parse_args();req=joint.read(args.request)
    if hashlib.sha256(args.config.read_bytes()).hexdigest()!=req['source_sha256'][str(args.config)]:raise ValueError('different fixed schedule')
    DEST.mkdir(exist_ok=True);s=selected()
    doc=dict(q=s['best_q'],q_sha=s['best_q_sha'],source=req['common_parameters'].get('verified_lift_ray',{}))
    if not doc['source']:doc['source']=dict(run=46333225643,artifact=15338149844,selected_stage=s.get('parent'))
    if hashlib.sha256(np.asarray(doc['q'],dtype='<f8').tobytes()).hexdigest()!=doc['q_sha']:raise ValueError('different real axis')
    save_json(Path('selected-actual-ray.json'),doc);save_json(DEST/'actual-axial-source.json',doc)
    diagnostics=Atlas(np.zeros(36))
    save_json(DEST/'fixed-world-lift-readout.json',diagnostics.info)
    print('R938_FULL_CODAZZI_RAY_LIFT',joint.plain(diagnostics.info),flush=True)
    receipts=[]
    try:
        with patch.object(joint,'OUT',DEST),patch.object(joint,'VERSION',VERSION),patch.object(joint,'Candidate',Candidate), \
             patch.object(joint,'Atlas',Atlas),patch.object(joint,'measure',measure),patch.object(joint,'fit',fit),same_input_observers(receipts):
            joint.solve(req,joint.read(args.config))
    finally:save_json(DEST/'actual-identical-operands.json',receipts)


if __name__=='__main__':main()
