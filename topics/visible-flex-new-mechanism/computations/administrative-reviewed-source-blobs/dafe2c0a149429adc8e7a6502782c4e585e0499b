"""Repair the two returned nearly resonant octic positions and certify the saved rectangle's primary faces."""
import argparse
import json
import time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import solve
from r935_continue_the_two_returned_octic_states_by_free_positive_temporal_numerators import OcticWorld
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import read,Piece
from r935_whole_diameter_of_a_bounded_secondary_response_with_free_shape import Endpoint
from r935_the_two_regular_primary_face_connections_for_the_returned_octic_box import primary_faces
from r935_two_native_label_charts_and_saved_secondary_contacts_at_their_original_loads import retrieve,history


def run(cfg,src,other,out,job):
    start=time.monotonic_ns();io=0;cost={}
    doc=dict(identity=cfg['identity'],task=job,original=cfg['original'],status='reading actual parent',branches=[],qualified=False)
    out.mkdir(parents=True,exist_ok=True)
    def pay(k,fn):
        t=time.monotonic_ns()
        try:return fn()
        finally:
            a=cost.setdefault(k,[0,0]);a[0]+=1;a[1]+=time.monotonic_ns()-t
    def save():
        nonlocal io
        elapsed=time.monotonic_ns()-start-io
        doc.update(exclusive_science_ns=elapsed,costs={**cost,'remaining decisions':[1,elapsed-sum(y[1] for y in cost.values())]})
        now=time.monotonic_ns()
        try:
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        finally:io+=time.monotonic_ns()-now
    def read_json(path):
        nonlocal io
        st=time.monotonic_ns()
        try:return json.loads(path.read_text())
        finally:io+=time.monotonic_ns()-st
    save()
    try:
        old=read_json(src);ref=cfg['original']
        if (old['exclusive_science_ns']!=ref['fee'] or old['fixed_metric_sha256']!=ref['metric'] or
            [v['accepted'] for v in old['branches']]!=ref['updates']):raise ValueError('incorrect real regular-resolvent parent')
        doc.update(fixed_metric_sha256=old['fixed_metric_sha256'],original_cost=old['exclusive_science_ns'])
        if job=='primary':
            def checkpoint(v):
                doc.update(primary_faces=v);save()
            v=primary_faces(old,cfg['primary'],pay,checkpoint)
            doc.update(primary_faces=v,status='two full-face attempts returned');save()
            print('PRIMARY_ZERO_ENERGY_FACES',v['whole_primary_faces'],v['continuous_unique_primary_branch'],
                  [(len(s),s[-1]) for s in v['sides']],flush=True);return
        donor=read_json(other)
        if donor['exclusive_science_ns']!=cfg['donor']['fee'] or old['source']['artifact']!=cfg['donor']['artifact'] or old['source_cost_ns']!=donor['exclusive_science_ns']:
            raise ValueError('wrong full three-branch oblique donor')
        w=pay('restore original two six-update trajectories and all three donor displacements',lambda:OcticWorld(old,donor))
        gs=[pay('original fixed material and full physical modes on grid '+str(j),lambda gr=gr:w.chart(gr)) for j,gr in enumerate(cfg['grids'])]
        carried,requests=pay('recover all true old H92 material labels, partners and original loads',
                              lambda:retrieve(w,gs[2],old,cfg['historical_grid_stride']))
        doc.update(historical_native_labels=carried[0].labels,historical_requests=requests)
        doc.update(descriptor=w.descriptor,modes=w.modes,original_source_cost=donor['exclusive_science_ns'],seed_reads=[],
                   physical_legs='S5(1-2u),S5(2u-1), with the native half-turn on the second leg',
                   old_states=[dict(accepted=v['accepted'],baseline=v['endpoint'],status=v['status']) for v in old['branches']]);save()
        loss=lambda obs:max(o['score'] for o in obs)+.16*np.mean([o['score'] for o in obs])
        amp=lambda obs:min(o['metrics'][3] for o in obs)
        def measured(p,cor,spec):
            base=[pay('two original-order legs, three Gram components, curvature, both signed ball partners and O3',
                     lambda g=g:read(g,p,cor,spec,cfg['loads'],cfg)) for g in gs[:2]]
            base.append(pay('old Gram and both signed curvatures, and both signs in both fixed partner orders at their true loads',
                            lambda:history(carried,requests,p,cor,spec,cfg)))
            return base
        for parent in (0,1):
            p=w.powers(parent);zero=np.zeros_like(p);pool=[]
            for cut,d,lam in cfg['seeds']:
                spec=dict(cut=int(cut),d=d,lam=lam)
                try:
                    o=measured(p,zero,spec);pool.append((loss(o),amp(o),spec,o))
                    doc['seed_reads'].append(dict(parent=parent,spec=spec,metrics=[v['metrics'] for v in o]))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    doc['seed_reads'].append(dict(parent=parent,spec=spec,error=repr(ex)))
                save()
            if not pool:continue
            good=min(pool,key=lambda s:s[0])
            openers=[('free from first velocity',good)]
            alt=[s for s in pool if s[2]['lam']>0]
            if alt:
                # Keep one independent large-motion input, including the one whose old response diverged.
                openers.append(('keep original first velocity and bounded response',max(alt,key=lambda s:s[1]-.01*np.log1p(s[0]))))
            for title,(_,floor,spec,obs) in openers:
                power=p.copy();cor=np.zeros_like(power)
                state=dict(parent=parent,kind=title,origin=spec,high=spec,free=cor.tolist(),accepted=0,steps=[],
                           initial_metrics=[x['metrics'] for x in obs]);doc['branches'].append(state);save()
                locked=title.startswith('keep')
                def merit(o):return loss(o)+(cfg['retention']*max(0.,min(.3,floor)-amp(o)) if locked else 0)
                for step,order in enumerate(cfg['orders']):
                    if locked and order==1:continue
                    count=gs[0][0].P.shape[2];base=len(w.modes)
                    # True extracted polar and transferred columns are scalar Cartesian features, each has three XYZ coefficients.
                    idx=np.arange(count);start=(step*cfg['columns']//2)%count
                    rot=np.r_[idx[start:],idx[:start]]
                    tail=np.roll(np.arange(base,count),-3*step)
                    ix=np.asarray(list(dict.fromkeys([*tail[:6].tolist(),*rot.tolist()]))[:cfg['columns']],int)
                    target=np.asarray([0]+[1+3*i+j for i in ix for j in range(3)])
                    eq=[pay('same positioned two-jets and true differentiated O3, diameters and ordered contact rows',
                            lambda g=g:read(g,power,cor,spec,cfg['loads'],cfg,order,ix)) for g in gs[:2]]
                    eq.append(pay('actual Jacobians on the named historical material labels and ordered partner pairs',
                                  lambda:history(carried,requests,power,cor,spec,cfg,order,ix)))
                    H=sum(g[1] for g in eq);rhs=sum(g[2] for g in eq)
                    sc=np.maximum(.015,np.sqrt(np.maximum(0.,np.diag(H))))
                    dx=solve(H/sc[:,None]/sc[None,:]+cfg['ridge']**2*np.eye(len(sc)),rhs/sc,assume_a='pos')/sc
                    dx*=min(1.,cfg['trust']/max(1.e-14,np.max(abs(dx))))
                    best=None;rec=dict(order=order,trials=[])
                    def trial(z,sp,kind):
                        nonlocal best
                        try:
                            o=measured(power,z,sp);val=merit(o)
                            rec['trials'].append(dict(option=kind,spec=sp,loss=val,metrics=[v['metrics'] for v in o]))
                            if val<merit(obs)-1.e-9 and (best is None or val<best[0]):best=val,z,sp,o
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:rec['trials'].append(dict(option=kind,error=repr(ex)))
                    for scale in cfg['scales']:
                        y=cor.copy();y[order,target]+=scale*dx;trial(y,spec,'full physical increment '+str(scale))
                    _,d,lam=spec['cut'],spec['d'],spec['lam']
                    sp=dict(spec)
                    if step%2:sp['d']=(d*.62 if step%4==1 else 1.4*d+.12)
                    else:sp['lam']=(lam*.61 if step%4==0 else 1.55*lam+.4)
                    trial(cor,sp,'change of high-field saturation on both complete legs')
                    if best is not None:
                        _,cor,spec,obs=best;state.update(accepted=state['accepted']+1,high=spec,free=cor.tolist())
                    state['steps'].append(rec);save()
                held=pay('independent complete labelled shell and both native legs',lambda:read(gs[2],power,cor,spec,cfg['held_loads'],cfg))
                C,B,R=gs[2]
                endpoints=[Piece(c,power,cor,spec,1.,None,None).X[:,0] for c in (C,B)]
                reg=pay('both O3 endpoint components',lambda:registration(*endpoints,rounds=cfg['rounds']))
                cert=pay('directed bounded-field endpoint, both labelled witnesses and whole initial diameter',
                         lambda:endpoint(Endpoint(w,power,cor,spec),C,reg,cfg))
                D=Q(cert['diameter_upper'])
                whole=pay('full independent two-sided balls and principal curvatures at one tenth the whole diameter',
                          lambda:read(gs[2],power,cor,spec,cfg['held_loads'],cfg,whole=D))
                witness=bool(old['branches'][parent]['partial_image_change_certified'] and np.all(cor[1]==0))
                named=pay('original two branch partner pairs and twin curvature spectra after certification of the new radius',
                          lambda:history(carried,requests,power,cor,spec,cfg,whole=D))
                state.update(status='returned',held=held,directed=cert,at_whole_D=whole,historical_at_whole_D=named,
                             retained_original_image_witness=witness);save()
                print('ACTUAL_BOUNDED_SECONDARY_RESPONSE',parent,title,state['accepted'],spec,held['metrics'],
                      cert['diameter_upper'],cert['lower_ratio'],whole['metrics'],witness,'NAMED',named['metrics'],flush=True)
        doc['status']='returned all attempted physical branches';save()
    except Exception as ex:doc.update(status='interrupted with saved controls',error=repr(ex));save();raise
    finally:save();print('BOUNDED_SECONDARY_FINAL_FEE',job,doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','source','donor','output'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--job',required=True,choices=('primary','shape'))
    a=parser.parse_args();run(json.loads(a.config.read_text()),a.source,a.donor,a.output,a.job)
