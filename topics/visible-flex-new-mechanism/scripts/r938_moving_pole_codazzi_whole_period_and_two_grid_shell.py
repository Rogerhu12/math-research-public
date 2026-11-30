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
from r938_registered_short_chords_with_division_free_signed_ball_defects import signed_contacts
import r938_adaptive_positive_axis_and_complete_period_moment_correction as axis
from r938_complete_insertion_and_identical_physical_operands import same_input_observers
from r938_moving_angular_poles_and_direct_cartesian_material_jets import Atlas,Candidate,VERSION
from r938_lifted_ray_axis_and_correctly_oriented_material_arrays import full_sinc
from r938_integrated_polar_codazzi_with_two_endpoint_moments import measure
from r938_registered_darboux_shooting_and_true_enneper_frames import hat
import io,os,urllib.request
from urllib.parse import urlsplit
from zipfile import ZipFile

DEST=Path('r938-moving-pole-codazzi-whole')


def selected():
    run,aid=46335007763,15339796883
    sha='150cfa57ba46d88dfc8befd2e25a94c81b720e7665e74b44d9095d8a72204845'
    class Safe(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,url):
            r=super().redirect_request(req,fp,code,msg,headers,url)
            if urlsplit(req.full_url).netloc!=urlsplit(url).netloc:r.remove_header('Authorization')
            return r
    opener=urllib.request.build_opener(Safe())
    url='https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/'+str(aid)
    def fetch(tail):
        req=urllib.request.Request(url+tail,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'r938-true-resolved-ray'})
        with opener.open(req,timeout=60) as f:return f.read()
    info=json.loads(fetch(''))
    if info['workflow_run']['id']!=run or info['size_in_bytes']!=18152 or info['digest']!='sha256:'+sha:
        raise ValueError('different independent resolved-ray artifact')
    raw=fetch('/zip')
    if len(raw)!=18152 or hashlib.sha256(raw).hexdigest()!=sha:raise ValueError('corrupt resolved diagnostics')
    with ZipFile(io.BytesIO(raw)) as z:
        s=json.loads(z.read('diagnosis-and-selected-ray.json'))
    if s['best_q_sha']!='83b0e5561e372db8fccd579255cf70b3b9b4ecfdf464b4442b2c420a01dce699':
        raise ValueError('the published resolved ray is not present')
    archive=dict(run=run,artifact=aid,bytes=len(raw),sha256=sha)
    return dict(q=s['best_q'],q_sha=s['best_q_sha'],source=archive,independent_pose=s['independent_pose'],
            physical=dict(worst=s['ordered_radius_012']['worst'],bad=s['ordered_radius_012']['bad']),
            fixed_q_independent_checks=[{k:r[k] for k in ('stage','q_sha','position','frame','ode_evaluations')} for r in s['stage_candidates']],
            worst_old_mesh_local_transfer_step=[{str(n):z.get('local_errors',[])[:2] for n,z in r['legacy_by_uniform_cells'].items()}
                                          for r in s['stage_candidates']],located_K_zeros=s['located_K_zeros'])


def check_field():
    q=np.zeros(36);at=Atlas(q);p=np.array([.37,1.31,2.76,5.89])
    x=np.array([.012,.28,.461,.805,1.09]);v=at.six(x,p);checks=[]
    def err(a,b):
        return float(np.linalg.norm(a-b)/max(1.e-11,np.linalg.norm(a),np.linalg.norm(b)))
    for h in (8.e-6,2.e-6):
        am=(at.six(x,p+h)-at.six(x,p-h))/(2*h);sm=(at.six(x+h,p)-at.six(x-h,p))/(2*h)
        checks.append(dict(h=h,angle=[err(am[0],v[2]),err(am[1],v[4]),err(am[2],v[5])],
                              radius=[err(sm[0],v[1]),err(sm[1],v[3]),err(sm[2],v[4])]))
    d=np.sin(.31+np.arange(36));d/=np.linalg.norm(d);actual=at.derivative(d).six(x,p)
    for h in (2.e-5,6.e-6):
        diff=(Atlas(q+h*d).six(x,p)-Atlas(q-h*d).six(x,p))/(2*h)
        checks.append(dict(h=h,shape=[err(a,b) for a,b in zip(diff,actual,strict=True)]))
    width=axis.correction()[2]
    narrow=np.pi/2+width*np.array([-2.,-1.,-.5,0.,.5,1.,2.])
    data=dict(actual_q=aid(q),corrected_axis=axis.correction()[3],narrow_material_angles=narrow.tolist(),
              narrow_angular_resolution=len(np.unique(narrow))==len(narrow),
              narrow_cartesian_six_component_maxima=np.max(abs(at.six(x,narrow)),axis=(1,2,3)).tolist(),material_s=x.tolist(),material_angles=p.tolist(),checks=checks,world=at.info)
    save_json(DEST/'untruncated-cartesian-six-and-actual-shape-direction.json',data)
    if max(z for tag,c in enumerate(checks) if tag in (1,3) for name,x in c.items() if name!='h' for z in x)>.01:
        raise ArithmeticError('direct material angle, radial or shape derivative failed at registered off-grid points')
    print('R938_UNTRUNCATED_ANGLE_JETS',joint.plain(checks),flush=True)


def operator(q,dims,nr,na):
    at=Atlas(q,nr=nr,na=na);m=at.model;C=at.raw['curvature_equations'][:,:,2]
    h=m.ds[:,None];D=m.meta['center'][0][:,None]
    F=at.raw['raw_frame'];X=at.raw['raw_position']
    parts=[C*np.sqrt(h/(na*D*D)),(X[-1]-m.p1)/np.sqrt(na),.38*(F[-1]-m.f1)/np.sqrt(na)]
    rows=np.concatenate([v.ravel() for v in parts])
    if not dims:return rows,None
    dk,do,da=m.operators('center',m.phi)[:,:,:,np.asarray(dims)+1]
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
    DEST.mkdir(exist_ok=True);doc=selected()
    if hashlib.sha256(np.asarray(doc['q'],dtype='<f8').tobytes()).hexdigest()!=doc['q_sha']:raise ValueError('different real axis')
    save_json(Path('selected-actual-ray.json'),doc);save_json(DEST/'actual-axial-source.json',doc)
    print('R938_TRUE_AXIAL_INPUT',doc['q_sha'],doc['independent_pose'],flush=True)
    check_field()
    diagnostics=Atlas(np.zeros(36))
    save_json(DEST/'fixed-world-lift-readout.json',diagnostics.info)
    print('R938_FULL_CODAZZI_RAY_LIFT',joint.plain(diagnostics.info),flush=True)
    receipts=[];contacts=[]
    try:
        with patch.object(joint,'OUT',DEST),patch.object(joint,'VERSION',VERSION),patch.object(joint,'Candidate',Candidate), \
             patch.object(joint,'Atlas',Atlas),patch.object(joint,'measure',measure),patch.object(joint,'fit',fit),same_input_observers(receipts),signed_contacts(contacts):
            joint.solve(req,joint.read(args.config))
    finally:
        save_json(DEST/'actual-identical-operands.json',receipts)
        save_json(DEST/'ordered-contact-addresses-and-both-raw-signed-gaps.json',contacts)
        print('R938_SHORT_CONTACTS',len(contacts),joint.plain([x for x in contacts if 'vertices' in x][:4]),flush=True)


if __name__=='__main__':main()
