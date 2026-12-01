"""Fit two conjugate legs of the returned H88 path using the integrated frame and independent XYZ corrections."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import time
import numpy as np
from scipy.linalg import solve
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r935_real_metric_curvature_and_contact_rows_of_the_integrated_projective_centerline import read,State
from r935_directed_projective_diameter_after_a_piecewise_bishop_center_motion import FoldedEndpoint
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,source,out):
    started=time.monotonic_ns();io_ns=0;cost={}
    def io(fn):
        nonlocal io_ns
        begin=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-begin
    def paid(name,fn):
        begin=time.monotonic_ns()
        try:return fn()
        finally:
            row=cost.setdefault(name,[0,0]);row[0]+=1;row[1]+=time.monotonic_ns()-begin
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],source=cfg['source'],grids=cfg['grids'],attempts=[],branches=[],
             physical_clock='compose both entire legs with S5(t) and reverse the first',status='restoring',qualification=False)
    def save():
        total=time.monotonic_ns()-started-io_ns
        doc.update(exclusive_science_ns=total,costs={**cost,'other numerical work':[1,total-sum(v[1] for v in cost.values())]})
        def write():
            z=out/'summary.tmp';z.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n');z.replace(out/'summary.json')
        io(write)
    save()
    try:
        original=io(lambda:json.loads(source.read_text()))
        w=paid('reconstruct the actual selected projective tensor and true pole fields',lambda:ProjectiveWorld(original))
        selected=int(cfg['parent_branch'])
        if (w.digest!=cfg['source']['metric'] or original['exclusive_science_ns']<cfg['source']['last_return_cost_ns']
            or original['branches'][selected]['accepted']!=cfg['source']['accepted']):
            raise ValueError('incorrect archived H88 material, branch or charged cost')
        p0=w.powers(selected);N=p0.shape[1];height=w.axis[2]
        billed=sum(row[1] for row in original['costs'].values())
        actual=original['exclusive_science_ns']
        if any(count<0 or dt<0 for count,dt in original['costs'].values()) or billed>actual:
            raise ValueError('the restored H88 charge table is inconsistent')
        doc['inherited_H88_accounting']=dict(exclusive_science_ns=actual,itemized_ns=billed,closing_clock_ns=actual-billed)
        print('ARCHIVED_H88_FINAL_SCIENCE_NS',actual,'ITEMIZED',billed,'CLOSING_CLOCK',actual-billed,flush=True)
        grids=[paid('both pole-regular charts of the same returned ellipse',lambda a=a:w.chart(a)) for a in cfg['grids']]
        original_branch=original['branches'][selected]
        doc.update(fixed_metric_sha256=w.digest,descriptor=w.descriptor,original_updates=original_branch['accepted'],
                   original_power=p0.tolist(),mode_labels=w.modes,source_fee=original['exclusive_science_ns']);save()
        def evaluate(p,pose,which=(0,1)):
            return [paid('all true two-leg positions, physical rows and material discrepancies',
                    lambda k=k:read(grids[k],height,p,pose,cfg['loads'],cfg)) for k in which]
        def score(rows):return max(r['score'] for r in rows)+.23*np.mean([r['score'] for r in rows])
        def brief(rows):return [r['metrics'] for r in rows]
        zero=np.zeros((4,3));start=evaluate(p0,zero)
        doc['baseline']=brief(start);save()
        pool=[]
        for j,spec in enumerate(cfg['seed_pose']):
            pose=np.asarray(spec,float)
            for weight in cfg['parent_mixture']:
                p=p0*weight
                try:
                    o=evaluate(p,pose)
                    rec=dict(id=j,weight=weight,metrics=brief(o),score=score(o))
                    pool.append((rec,p.copy(),pose.copy(),o))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:rec=dict(id=j,weight=weight,exception=repr(exc))
                doc['attempts'].append(rec);save()
        starts=[('archived H88 shape',p0.copy(),zero.copy(),start)]
        if pool:
            entries=[min(pool,key=lambda v:v[0]['score']),
                     max(pool,key=lambda v:min(h[3] for h in v[0]['metrics']))]
            for j,x in enumerate(entries):
                if j and x[0] is entries[0][0]:continue
                starts.append(('joint frame and free shape' if j==0 else 'large marked frame and free shape',x[1],x[2],x[3]))
        for name,p,pose,o in starts:
            state=dict(name=name,power=p.tolist(),pose=pose.tolist(),accepted=0,steps=[],initial=brief(o))
            doc['branches'].append(state);save()
            for index in cfg['powers']:
                z=[];v=[];rec=dict(power=index,trials=[])
                for j in range(2):
                    _,H,r=paid('exact XYZ and complete center-pose physical derivative on one work grid',
                          lambda j=j:read(grids[j],height,p,pose,cfg['loads'],cfg,index))
                    z.append(H);v.append(r)
                old=score(o)
                def direction():
                    H=sum(z);r=sum(v)
                    d=np.maximum(np.sqrt(np.maximum(np.diag(H),0)),.015)
                    dq=solve(H/d[:,None]/d[None,:]+cfg['ridge']**2*np.eye(len(d)),r/d,assume_a='pos')/d
                    return dq*min(1.,cfg['trust']/max(1e-14,np.max(abs(dq))))
                dq=paid('shared whole-position and noncommuting frame direction',direction)
                best=None
                for a in cfg['scales']:
                    pp=p.copy();pp[index]+=a*dq[:N]
                    new=pose+a*dq[N:].reshape(4,3)
                    if max(abs(new[:,0]))>1.25 or max(abs(new[:,1]))>1.5 or max(abs(new[:,2]))>.9:
                        rec['trials'].append(dict(scale=a,outside_chosen_positive_speed_chart=True));continue
                    try:
                        oo=evaluate(pp,new);val=score(oo)
                        rec['trials'].append(dict(scale=a,score=val,metrics=brief(oo)))
                        if val<old-1e-9 and (best is None or val<best[0]):best=(val,pp,new,oo,a)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        rec['trials'].append(dict(scale=a,exception=repr(exc)))
                if best:
                    _,p,pose,o,rec['scale']=best
                    state.update(accepted=state['accepted']+1,power=p.tolist(),pose=pose.tolist(),design=brief(o))
                state['steps'].append(rec);save()
            held=paid('independent held material labels, both legs and all ordered partners',
                      lambda:read(grids[2],height,p,pose,cfg['held_loads'],cfg))
            C,B,R=grids[2];end=[State(c,height,p,pose,1).X[:,0] for c in (C,B)]
            reg=paid('terminal both-handed physical support weights',lambda:registration(*end,rounds=cfg['rounds']))
            directed=paid('whole initial surface diameter and both endpoint material configurations',
                        lambda:endpoint(FoldedEndpoint(w,p,pose),C,reg,cfg))
            D=Q(directed['diameter_upper'])
            full=paid('curvature and both ordered ball gaps at the whole-D radius',
                      lambda:read(grids[2],height,p,pose,cfg['held_loads'],cfg,whole_D=D))
            state.update(held=held,directed=directed,at_whole_D=full,status='returned');save()
            print('TRUE_PROJECTIVE_CENTERLINE',name,state['accepted'],held['metrics'],str(D),directed['lower_ratio'],
                  full['metrics'],doc['exclusive_science_ns'],flush=True)
        doc.update(status='returned all selected physical states',whole_reach_certified=False,continuous_Gram_certified=False);save()
    except Exception as exc:
        doc.update(status='interrupted with saved state',exception=repr(exc));save();raise
    finally:
        save();print('PROJECTIVE_CENTERLINE_NEW_FEE',doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('config','source','output'):parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();run(json.loads(a.config.read_text()),a.source,a.output)
