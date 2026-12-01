"""Run one angular refinement on a named, immutable metric and re-evaluate the freely changed material heights."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

import numpy as np

HERE=Path(__file__).resolve().parent
TAIL=HERE.parent/'tail'
SHOULDER=HERE.parent/'twofold'
BASE='e4591df0fd113d235ea9f5f8cefab4a5aed3b6e2ebdc5048b73f3e230963ca6e'
BASE_FIELD='5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf'
CASES={
 'macro04': ('7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c',
             'f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975',
             '0180993252f0a8396e87223cfee0d8b79d1d5435e2876ab83467b14b3970f06e',
             'de5ba9a3b537445861d7da4b81b1c5d69142d81ac3056efabf055cf4012d4dd0'),
 'e459': (BASE,BASE_FIELD,'4a2b54b844148a8f2b1874b4d67726d493e3ee02bd10929598464565416a6525',
          '1801bf622d6f1415d66aab5606f0dea289be49147f267ef178eb34e5d44eb6a6')}

def read(p):return json.loads(p.read_text())
def digest(p):
    with p.open('rb') as handle:return hashlib.file_digest(handle,'sha256').hexdigest()
def write(p,o):p.write_text(json.dumps(o,indent=2,allow_nan=False)+'\n')
def unique(paths):
    hits=list(paths)
    if len(hits)!=1:raise ValueError(('Expected precisely one bound input',hits))
    return hits[0]

_last_rules=None
_RULE_INTERVAL=2100

def rules(r):
    global _last_rules
    folder=r/'rules'
    subprocess.run(['git','-C',str(folder),'pull','--rebase','origin','main'],check=True)
    subprocess.run(['git','-C',str(folder),'diff','--exit-code',os.environ['RULES_READ'],'HEAD','--','README.md',os.environ['TOPIC']+'/README.md'],check=True)
    with (r/'rules-read-heads.txt').open('a') as f:subprocess.run(['git','-C',str(folder),'rev-parse','HEAD'],stdout=f,check=True)
    _last_rules=time.monotonic()

def refresh_if_due(r):
    if _last_rules is None or time.monotonic()-_last_rules>=_RULE_INTERVAL:rules(r)

def stop_group(proc):
    # The child starts its own process group, shared with its ordinary descendants.
    # Kill the remaining group even if the direct process exits before its children.
    try:os.killpg(proc.pid,signal.SIGTERM)
    except ProcessLookupError:pass
    try:proc.wait(timeout=8)
    except subprocess.TimeoutExpired:pass
    try:os.killpg(proc.pid,signal.SIGKILL)
    except ProcessLookupError:pass
    proc.wait()

def run(cmd,r):
    refresh_if_due(r)
    cmd=list(map(str,cmd));print('EXEC',cmd,flush=True)
    with subprocess.Popen(cmd,start_new_session=True) as proc:
        try:
            while True:
                try:code=proc.wait(timeout=60)
                except subprocess.TimeoutExpired:code=None
                refresh_if_due(r)
                if code is not None:return code
        except BaseException:
            stop_group(proc);raise

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--branch',choices=CASES,required=True);p.add_argument('--modes',type=int,choices=[40,42,48],required=True)
    p.add_argument('--root',type=Path,required=True)
    p.add_argument('--resume-initial-archive',type=Path,help='Immutable complete first macro04 M40 ring and all-column response already returned by run 46688488681')
    a=p.parse_args();r=a.root.resolve();m=a.modes;metric,fieldsha,rawsha,physha=CASES[a.branch]
    out=r/('angular-'+a.branch);out.mkdir(exist_ok=True);stage=out/f'm{m}';stage.mkdir()
    design=r/'design';original=design/'replay/field-021.npz';assert digest(original)==BASE_FIELD
    if a.branch=='macro04':
        rows=read(r/'joint/coupled-steps.json')
        row=unique(x for x in rows if x['complete_metric']==metric and x['annular_field']==fieldsha and x['new_shoulder']==rawsha and x['new_physical']==physha)
        ring0=r/'joint'/row['ring'];rec=read(ring0/'final.json');field0=ring0/rec['field'];geom0=ring0/rec['geometry']
        assert digest(geom0)==row['annular_geometry_file']=='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
        home=r/'joint'/row['shoulder']
    else:
        field0=original;geom0=design/'replay/geometry-021.json';home=r/'returned-shoulder'
    seed0=unique(x.parent for x in home.rglob('state.npz') if digest(x)==rawsha)
    assert digest(seed0/'physical.npz')==physha and read(seed0/'summary.json')['annular_metric']==metric
    with np.load(field0) as z:
        assert digest(field0)==fieldsha and z['geometry'].item()==metric
        b=np.asarray(read(seed0/'summary.json')['imposed_height'],dtype='<f8')
        assert b.tobytes()==np.asarray(z['Hphysical'],dtype='<f8').tobytes()
    field,seed=field0,seed0
    for other in (40,42):
        if other>=m:break
        prev=out/f'm{other}'/'selected.json'
        if prev.exists():
            selected=read(prev);assert selected['metric']==metric
            field=out/selected['field'];seed=out/selected['packet']
            assert digest(field)==selected['field_sha256'] and digest(seed/'state.npz')==selected['raw_sha256']
    baseport=r/'graphs'/f'm{m}'/'linear-port.json'
    assert read(baseport)['modes']==m and read(baseport)['stages']==1152
    anchor=r/'complete-deep/jets09341/boundary.npz'
    assert digest(anchor)=='1eda4b0d35a054d232d28453d27a06b66d63a6be708ab6b0f96d03c13519cf96'
    src=r/'native-shoulder/bundle/topics/visible-flexible-closed-surface'
    cmd=[sys.executable,'-u']
    scores=[];attempts=[]
    def solve_pair(label,field_in,seed_in,target=None,tangent=False):
        ring=stage/('ring-'+label);sh=stage/('shoulder-'+label)
        rim=['--rim-vector',target,'--shoulder-anchor',seed_in] if target else ['--rim-shoulder',seed_in]
        argv=[*cmd,HERE/'annulus_angular_response.py','--field',field_in,'--geometry',geom0,'--port',baseport,
              '--boundary',anchor,'--native-anchor-field',original,'--modes',m,'--angles',max(400,8*m+8),
              '--tol',2e-9,'--step',.25,'--min-step',1/4096,'--max-attempts',55,'--full-dn','--dn-batch',8,'--out',ring,*rim]
        resumed=False
        if a.resume_initial_archive and label=='initial':
            assert a.branch=='macro04' and m==40 and digest(field_in)==fieldsha
            old=a.resume_initial_archive/'m40/ring-initial';manifest=read(a.resume_initial_archive/'m40-sha256.json')
            for z in old.iterdir():
                if z.is_file():assert digest(z)==manifest[str(z.relative_to(a.resume_initial_archive))]
            last=read(old/'final.json');z=old/last['field'];j=read(old/'outer-dn.json');orig=read(old/'history.json')
            assert last in orig and last['accepted'] and last['field_sha256']==digest(z)==j['source_field']
            assert last['metric']==j['metric']==metric and last['source_field_sha256']==fieldsha and last['modes']==40
            assert last['port_sha256']==digest(baseport) and last['target_sha256']==digest(seed_in/'summary.json')
            assert last['native_boundary_sha256']==digest(anchor) and last['anchor_field_sha256']==BASE_FIELD
            assert j['J_shape']==[122,40] and j['packet']==digest(old/'outer-dn.npz') and j['relative_backward_error']<1e-8
            from annulus_lobatto import Annulus,Q,fl,assemble
            from affine_macro_model import specification,install_background
            spec=read(geom0);cs=spec['log_bernstein'];fl.RO=Q(1,100000)
            mesh=fl.numerical([(Q(l),Q(u),list(map(Q,co))) for l,u,co in cs])
            with np.load(z) as accepted_field,np.load(anchor) as anchor_data:
                H=accepted_field['Hphysical'];expected=np.r_[read(seed_in/'summary.json')['imposed_height'],np.zeros(8)]
                assert H.shape==(40,) and H.tobytes()==np.asarray(expected,dtype=H.dtype).tobytes()
                coeff=accepted_field['coefficients'];assert spec==specification(cs,coeff)
                model=Annulus(mesh,H.copy(),np.array(read(baseport)['D']),last['angles']);install_background(model,coeff)
                model.U0[:32]=anchor_data['U'];model.P0[:33]=anchor_data['P'];model.J0[:33,:32]=anchor_data['J']
                xx=np.column_stack((accepted_field['y'].T,accepted_field['dy'].T))
                Fval,domain=assemble(model,accepted_field['x'],xx,1.);assert np.max(abs(Fval))<3e-9 and domain>0
            shutil.copytree(old,ring);code=0;resumed=True
            print('REUSED_ACTUAL_RING',digest(z),j['packet'],float(np.max(abs(Fval))),flush=True)
        else:code=run(argv,r)
        attempt=dict(label=label,annular_exit=code,previously_bound_initial_ring=resumed,from_field=digest(field_in),from_shoulder=digest(seed_in/'state.npz'))
        if target:attempt['target_sha256']=digest(target)
        attempts.append(attempt);write(stage/'attempts.json',attempts)
        if code:return None
        final=read(ring/'final.json');newfield=ring/final['field'];assert final['metric']==metric and final['modes']==m and final['accepted']
        assert run([*cmd,HERE/'annulus_angular_spectrum.py','--field',newfield,'--geometry',geom0,'--out',ring/'spectrum.json'],r)==0
        factors=r/'angular-factors';paged=r/'angular-paged'
        for folder in (factors,paged):
            if folder.exists():shutil.rmtree(folder)
        argv=[*cmd,SHOULDER/'e459_angular_shoulder.py','--source',src,'--seed',seed_in,'--annulus',ring,
              '--tail',ring/'outer-dn.npz','--out',sh,'--allow-affine-end','--tol',5e-8,'--max-nodes',4000,
              '--warm-stride',3,'--paged-storage',paged]
        if tangent:argv+=['--factor-work',factors,'--fractions','.25,.0625,.015625']
        code=run(argv,r);attempt['shoulder_exit']=code;write(stage/'attempts.json',attempts)
        # Preserve a genuine shoulder and seam even if a later tangent factorization failed.
        if not (sh/'angular-joint.json').exists():return None
        joint=read(sh/'angular-joint.json');packet=sh/'dirichlet-001';sm=read(packet/'summary.json')
        assert joint['metric']==metric and joint['field']==digest(newfield) and joint['raw']==digest(packet/'state.npz')
        assert sm['peak']==read(seed0/'summary.json')['peak'] and sm['turn_caps']==read(seed0/'summary.json')['turn_caps']
        score=max(map(abs,joint['actual_slope_coefficients'][1:]))
        row=dict(metric=metric,order=m,label=label,field=str(newfield.relative_to(out)),packet=str(packet.relative_to(out)),
                 field_sha256=digest(newfield),raw_sha256=digest(packet/'state.npz'),physical_sha256=digest(packet/'physical.npz'),
                 nonconstant_slope_max=score,slope_gap=joint['slope_gap'],second_gap=joint['second_gap'],G=joint['G'],
                 annulus_spectrum=digest(ring/'spectrum.json'),annulus_angular_DN=digest(ring/'outer-dn.npz'),
                 deep_at_this_field=False,near_endpoint='named M32 nonlinear anchor plus native zero-height diagonal at the new angular modes')
        scores.append(row);write(stage/'pairs.json',scores);print('ACTUAL_HIGH_PAIR',json.dumps(row),flush=True)
        return ring,sh
    initial=solve_pair('initial',field,seed,tangent=True)
    if initial:
        ring,sh=initial
        for i,target in enumerate(sorted(sh.glob('target-*.json'))):
            result=solve_pair(f'free-{i:03d}',ring/read(ring/'final.json')['field'],sh/'dirichlet-001',target)
            if result and scores[-1]['nonconstant_slope_max']<scores[0]['nonconstant_slope_max']:break
    if scores:
        # Every candidate used in selecting the passed-on trace has actual roots on both sides.
        best=min(scores,key=lambda row:row['nonconstant_slope_max'])
        write(stage/'selected.json',best)
    write(stage/'status.json',dict(metric=metric,order=m,actual_pairs=len(scores),free_height_pairs=sum(row['label']!='initial' for row in scores),
                                  originating_ring=fieldsha,originating_shoulder=rawsha,physical_deep_at_selected_U_verified=False))
    rules(r)

if __name__=='__main__':main()
