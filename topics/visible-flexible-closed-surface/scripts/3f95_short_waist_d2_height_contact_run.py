"""Continue the realized post-graph height field, with per-stage physical identities visible to the following CI step."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
from types import SimpleNamespace

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

R=load('3f95_short_waist_d2_prefix_closed_run')
Prev=load('3f95_short_waist_d2_finite_cooriented_run')
Mesh=load('3f95_short_waist_d2_r448_meshes')
FROZEN_THIRD='fb1bba80dd27c668bad96d59d4ce2bdbd656a9efa2e314c1fc9578a660cc2c20'
def emit(stage,**values):
    print(json.dumps(dict(stage=stage,**values)),flush=True)

def events(path):
    for line in path.read_text(errors='replace').splitlines():
        _,sep,row=line.partition('{')
        if sep:
            try:yield json.loads('{'+row)
            except json.JSONDecodeError:pass

def metadata(directory):
    graph=directory/'graph.json';m=json.loads(graph.read_text())
    identity=dict(entity=R.B.digest(graph),bare=R.B.digest(directory/'pva.f64le'),delta=R.B.digest(directory/'delta.f64le'))
    if m['retained']!=R.BAND or m['underlying_table']!=identity['bare'] or m['position_increment']!=identity['delta']:
        raise ValueError('invalid physical field contents')
    if 'released_height' in m and m['released_height']!=R.B.digest(directory/'post_height.f64le'):
        raise ValueError('incorrect physical vertical field')
    return identity

def replay(o,out):
    band=out/'band';out.mkdir(parents=True,exist_ok=True);orig=out/'third-field'
    node=lambda name,*args:subprocess.run(['node','--max-old-space-size=6000',str(o.source/(name+'.cjs')),*map(str,args)],check=True)
    node('3f95_r262_d2_portable_margin_prefix',band)
    node('3f95_short_waist_d2_r450_geometry_replay',band,out,o.control_history)
    node('3f95_short_waist_d2_third_closed_replay',band,out/'R450',orig)
    if metadata(orig)['entity']!=FROZEN_THIRD:raise ValueError('different original third field')
    old=load('3f95_short_waist_d2_frozen_compact_wall')
    F=old.Waist(orig,band,6,8);A=old.Grid(F,44,84,.383,.271)
    c=old.np.zeros((F.nb,F.nc));step=.006*A.step(c,A.gram(c)['gram'],30,3e-5)
    fourth=out/'fourth-field';old.write_field(F,step,fourth)
    parent=metadata(fourth);del F,A,c,step
    log=list(events(o.height_history));bound=[r for r in log if r.get('stage')=='actual-fourth-waist-binding']
    if len(bound)!=1 or bound[0]['parent']!=FROZEN_THIRD:raise ValueError('height history lacks its actual parent')
    chosen=[r for r in log if r.get('stage')=='actual-compact-position-step']
    for i,q in enumerate(chosen,1):
        if q['accepted']!=i:raise ValueError('incomplete recorded height steps')
    h=load('3f95_short_waist_d2_frozen_first_height')
    h.OLD=parent['entity'];h.BARE=parent['bare']
    body=fourth;exact_parent=all(parent[k]==bound[0][k] for k in parent)
    if chosen:
        F=h.Waist(fourth,band,4,10);F.release=True
        A=h.Grid(F,44,84,.383,.271);B=h.Grid(F,57,110,.651,.317);H=h.Grid(F,90,162,.197,.713)
        c=h.np.zeros((F.nb,F.nc));grids=[A,B,H];before=[z.gram(c) for z in grids]
        for rec in chosen:
            (weight,reg),gain=rec['parameters'];d=A.step(c,before[0]['gram'],weight,reg)
            candidate=c+gain*d;now=[z.gram(candidate) for z in grids]
            if any(q['gram']>=p['gram'] or q['K']>=1/.3833 or q['D']>=3.833 or q['positive_flat_branch']<=0 for q,p in zip(now,before)):
                if exact_parent:raise ValueError('recorded exact parent no longer gives the recorded physical step')
                emit('independent-parent-replay-stopped',index=rec['accepted'],three_grids=now);break
            c=candidate;before=now;body=out/('replayed-height-'+str(rec['accepted']))
            result=h.write_field(F,c,body)
            emit('selected-height-step-reconstructed',accepted=rec['accepted'],same_as_original=all(result[k]==rec[k] for k in result),**result)
    identity=metadata(body);forest=out/'contact-field';forest.mkdir()
    (forest/'step-0').symlink_to(body,target_is_directory=True)
    history=[dict(accepted=0,**identity)]
    (forest/'records.json').write_text(json.dumps(history)+'\n')
    emit('new-contact-parent-bound',same_fourth=exact_parent,known_origin=bound[0]['entity'],**identity)
    return history

def fit1(o,out,history):
    forest=out/'contact-field';cur=history[-1];i=len(history)-1
    result=out/f'physical-pass-{o.index}';result.mkdir()
    args=[sys.executable,'-u',str(o.source/'3f95_short_waist_d2_compact_wall_positions.py'),str(forest/f'step-{i}'),
          str(out/'band'),str(result),'--steps','1','--group','4','--mode','10','--release-height','--contact-exchange',
          '--polar-trials','--free-inner-rim','--expected-entity',cur['entity'],'--expected-bare',cur['bare']]
    subprocess.run(args,check=True)
    rows=json.loads((result/'actual-position-records.json').read_text())
    if rows[0]['entity']!=cur['entity'] or rows[0]['bare']!=cur['bare']:raise ValueError('fit parent differs')
    if len(rows)>1:
        child=result/'step-1';rec=metadata(child)
        if rec['entity']!=rows[1]['entity'] or json.loads((child/'graph.json').read_text())['parent']!=cur['entity']:
            raise ValueError('selected child differs')
        (forest/f'step-{i+1}').symlink_to(child,target_is_directory=True)
        history.append(dict(accepted=i+1,**rec))
    else:
        (out/'physical-stop').write_text(str(o.index)+'\n')
    (forest/'records.json').write_text(json.dumps(history)+'\n')
    return history

def inner_rim_point(out,directory,rec):
    # The complete graph window is identically zero at the J3 inner equator.
    C=Mesh.C;Q=C.Q
    opts=SimpleNamespace(patch=directory,band=out/'band',expected_entity=rec['entity'],expected=rec['bare'],expected_band=R.BAND)
    _,rows,_,_=C.read_graph(opts);edge=rows[0][0]
    nu=256;bank=C.G.Nodes(nu,40)
    v=bank.eval(edge[1],0);u=bank.eval(edge[0],1)
    V=[v[i] for i in range(3)];U=[u[i] for i in range(3)]
    if len(v.l)==4:V[2]=V[2]+v[3];U[2]=U[2]+u[3]
    e,g,*_=C.C.metric(C.C.S.F.Bound(),3,Q(0),Q(0))
    e=C.I(e.l,e.h);g=C.I(g.l,g.h)
    A=C.old.norm(V)/e-1;B=C.old.dots(V,U)/(e*g).sqrt();D=C.old.norm(U)/g-1
    op=((A+D).square().sqrt()+((A-D).square()+4*B.square()).sqrt())/2
    i=int(C.np.argmax(op.l))
    emit('true-inner-equator-point',entity=rec['entity'],j=3,radial=0,angle_numerator=i,angle_denominator=nu,
         lower=float(op.l[i]),axis_zero_lower=float(op.l[0]))

def actual_frames(out,field,rec,scope):
    C,M=Mesh.C,Mesh.M
    opts=SimpleNamespace(patch=field,band=out/'band',expected_entity=rec['entity'],expected=rec['bare'],expected_band=R.BAND)
    xs,ys,_,_=C.read_graph(opts);ys=[[M.I(x.l,x.h) for x in rows] for rows in ys]
    original=C.old.P.packet(out/'band',R.BAND)
    loc=out/('frames-'+scope);name=scope+'-'+rec['entity'][:10]
    for frame in M.meshes(xs,ys,original,loc,Mesh.projected,name,name):
        check=Mesh.I.verify(loc/frame['file'])
        if frame['sha256']!=check['sha256']:raise ValueError('emitted frame changed')
        emit('released-height-actual-integer-mesh',scope=scope,entity=rec['entity'],frame=frame,integer=check)

def science(o):
    out=o.out/'outputs';forest=out/'contact-field'
    if o.mode=='recover':history=replay(o,out)
    else:
        history=json.loads((forest/'records.json').read_text())
        if o.mode=='fit' and not (out/'physical-stop').exists():history=fit1(o,out,history)
        if o.mode=='proof':
            if len(history)>1:
                end=history[-1];field=forest/f"step-{end['accepted']}"
                ok=Prev.certify(o.source,out,forest,history)
                emit('physical-contact-terminal',whole=ok,**end)
                if ok:actual_frames(out,field,end,'contact-child')
                cmd=[sys.executable,'-u',str(o.source/'3f95_short_waist_d2_released_flat_second_form.py'),str(field),
                     str(out/'band'),'--expected-entity',end['entity'],'--expected',end['bare'],'--expected-band',R.BAND]
                b=subprocess.run(cmd)
                if b.returncode not in (0,1):raise ValueError('failed to evaluate the actual planar branch')
            else:emit('physical-contact-terminal',whole=False,**history[0])
    inner_rim_point(out,forest/f"step-{history[-1]['accepted']}",history[-1])
    if o.mode=='recover':actual_frames(out,forest/'step-0',history[0],'height-parent')
    rec=history[-1];emit('physical-contact-current',**rec)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=['recover','fit','proof'],required=True)
    p.add_argument('--science',action='store_true');p.add_argument('--source',type=Path,required=True)
    p.add_argument('--control-history',type=Path,required=True);p.add_argument('--height-history',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--index',type=int,default=0);o=p.parse_args()
    if o.science:science(o)
    else:
        job=R.Run(o.source,o.out)
        try:
            if not (job.pub/'.git').exists():job.clone(job.pub,'https://github.com/Rogerhu12/math-research-public.git')
            if not (job.priv/'.git').exists():job.clone(job.priv,'https://github.com/Rogerhu12/math-research.git')
            job.refresh();threading.Thread(target=job.watch,daemon=True).start()
            job.execute('real-contact-'+o.mode,[sys.executable,'-u',str(o.source/Path(__file__).name),*sys.argv[1:],'--science'],report=False)
            hist=json.loads((o.out/'outputs'/'contact-field'/'records.json').read_text())[-1]
            if os.environ.get('GITHUB_OUTPUT'):
                with open(os.environ['GITHUB_OUTPUT'],'a') as f:
                    print('entity='+hist['entity'],file=f);print('accepted='+str(hist['accepted']),file=f)
        finally:job.stop.set()
