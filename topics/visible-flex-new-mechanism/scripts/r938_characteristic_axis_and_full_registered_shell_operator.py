"""Solve the two integral Codazzi equations, actual poses and Cartesian Gram on the full marked shell."""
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
from r938_periodic_characteristic_generator_and_cartesian_shell import Model,propagate,closed_jets,radial,columns
from r938_complete_insertion_and_identical_physical_operands import same_input_observers
from r938_periodic_characteristic_generator_and_cartesian_shell import Atlas,Candidate,VERSION
from r938_periodic_darboux_whole_first_bridge_and_physical_six import measure
import io,os,urllib.request
from urllib.parse import urlsplit
from zipfile import ZipFile

from r938_characteristic_shear_and_six_endpoint_shooting_coordinates import corrected
from r938_resolved_angular_feature_marks_in_both_complete_shell_grids import include_layers,layers
DEST=Path('r938-characteristic-whole')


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
    data=dict(actual_q=aid(q),material_s=x.tolist(),material_angles=p.tolist(),checks=checks,world=at.info)
    save_json(DEST/'untruncated-cartesian-six-and-actual-shape-direction.json',data)
    if max(z for tag,c in enumerate(checks) if tag in (1,3) for name,x in c.items() if name!='h' for z in x)>.01:
        raise ArithmeticError('direct material angle, radial or shape derivative failed at registered off-grid points')
    print('R938_UNTRUNCATED_ANGLE_JETS',joint.plain(checks),flush=True)


def raw_rows(m,q):
    phi=m.phi;X,F,C,edge=propagate(m,q,phi)
    actual=closed_jets(m,phi,X,F,edge)
    D=radial(columns(m.edges))[0][:,None,None]
    T=actual[0,1];A=actual[1,0]/D
    gram=np.stack(((T*T).sum(axis=-1)-1,(T*A).sum(axis=-1),(A*A).sum(axis=-1)-1),axis=-1)
    mass=np.r_[m.ds[0]/2,(m.ds[1:]+m.ds[:-1])/2,m.ds[-1]/2]
    gaps=np.mod(np.roll(phi,-1)-phi,2*np.pi)
    angle_weight=.5/len(phi)+.5*(gaps+np.roll(gaps,1))/(4*np.pi)
    weight=np.sqrt(mass[:,None]*angle_weight[None,:]/joint.L)[:,:,None]
    return np.concatenate(((C[:,:,:2]*weight).ravel(),(.45*weight*gram).ravel(),
             ((X[0,-1]-m.p1)/np.sqrt(len(phi))).ravel(),
             (.38*(F[0,-1]-m.f1)/np.sqrt(len(phi))).ravel()))


def operator(q,dims,nr,na):
    m=Model(nr,na);r=raw_rows(m,q)
    if not dims:return r,None
    eps=2.**-65
    J=np.empty((len(r),len(dims)))
    for j,col in enumerate(dims):
        z=q.astype(complex);z[col]+=1j*eps;J[:,j]=raw_rows(m,z).imag/eps
    if not np.isfinite(J).all() or not np.isfinite(r).all():
        raise ArithmeticError('nonfinite complete-period Volterra or physical operator')
    return r,J


def fit(q,cfg,progress):
    q=np.array(q,copy=True);initial=q.copy();history=[]
    for dims in ([0,3,9,14,16,21,25,32],list(range(0,32,2)),list(range(36))):
        progress(['two true full-period Codazzi prefixes, corrected Cartesian Gram and endpoint operators',aid(q),dims])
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
                q=t;row['accepted_bridge']=True
                return dict(source=initial.tolist(),trial=q.tolist(),history=history,whole_shell_acceptance=False)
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
    repaired=corrected()
    save_json(DEST/'localized-true-angular-marks-on-both-complete-shell-grids.json',layers())
    save_json(DEST/'original-characteristics-local-shears-and-six-parameter-endpoint-shooting.json',repaired.record)
    print('R938_REPAIRED_CHARACTERISTICS',joint.plain(dict(roots=repaired.nodes,pending=repaired.unresolved,
          grazing=repaired.grazing,shooting=repaired.shooting,quotients=repaired.record['division'])),flush=True)
    check_field()
    diagnostics=Atlas(np.zeros(36))
    save_json(DEST/'fixed-world-lift-readout.json',diagnostics.info)
    print('R938_TRUE_GAUSS_AND_COMPLETE_CODAZZI_PREFIXES',joint.plain(diagnostics.info),flush=True)
    receipts=[];contacts=[]
    try:
        with patch.object(joint,'OUT',DEST),patch.object(joint,'VERSION',VERSION),patch.object(joint,'Candidate',Candidate), \
             patch.object(joint,'Atlas',Atlas),patch.object(joint,'measure',measure),patch.object(joint,'fit',fit),same_input_observers(receipts),signed_contacts(contacts),include_layers():
            joint.solve(req,joint.read(args.config))
    finally:
        save_json(DEST/'actual-identical-operands.json',receipts)
        save_json(DEST/'ordered-contact-addresses-and-both-raw-signed-gaps.json',contacts)
        print('R938_SHORT_CONTACTS',len(contacts),joint.plain([x for x in contacts if 'vertices' in x][:4]),flush=True)


if __name__=='__main__':main()
