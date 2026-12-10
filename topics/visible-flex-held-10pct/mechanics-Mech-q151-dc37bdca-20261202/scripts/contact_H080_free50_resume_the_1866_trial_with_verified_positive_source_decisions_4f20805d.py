"""Continue the retained 1866-dimensional free-yaw correction at alpha 1/8.

Six measured fields and the pending scalar sums come from the same archive.
The original worker owns the directions, search history and material model.
"""
import argparse
from copy import copy
import inspect
import json
import os
from pathlib import Path
import traceback

import numpy as np
import contact_H080_free50_original_1866_space_on_the_four_positive_integration_windows_4f20805d as original

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
check, raw = original.check, original.raw
RUN = 48559669367
SOURCE = 'ee052a06fbf27c9f17595566e99c54f2280314a3'
ARCHIVE = '4cab829c89bd3b140fe8bb1113250dc523fb21bc276d78e2bbb6f643fdd44454'
INVENTORY = '24e450a1f651472b21b4b5c6a4cd7d339fcca62e74c5d0f735919928e12fa76d'
DEFINITION = 'H080_free50_1866_common_rule_definition.json'
INITIAL = 'H080_free50_initial_physical_coordinates.npz'
CHOICE = 'H080_free50_two_actual_starting_fields.json'
RESULT = 'positive_material_rules_and_measured_held_field.json'
ACCEPTED = 'accepted_material_field.npz'
TRIALS = 'positive_source_trials.jsonl'
TRIAL_ARRAY = 'positive_source_trials.json'
# The original publication inventoried the JSONL, but the artifact include
# patterns retained only the JSON and array inputs used to write its rows.
OLD_DECISION_BYTES = 1091
OLD_DECISION_SHA256 = '544d1a7dbc2aec0883076afee4ca53261c24932ebabb359b7d6de26d3ca0c125'
PARTIAL = 'original_uniform_tiles/current_source_partial.npz'
CONTINUATION = 'H080_free50_1866_retained_material_cursor.json'


def registration(a):
    ref = [a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p = original.doc(ref)
    job_path = a.plan.with_name(a.plan.stem+'_job.json')
    job = json.loads(job_path.read_bytes())
    expected = dict(name=p['case'],script=HERE.name,args=[
        '--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
        '--grid-dir','{grid}','--out','{out}','--tile-rings','4','--minutes','270'])
    check(p['schema']=='q151-H080-free50-resume-1866-on-matched-windows-v1' and
          original.path(p['entry'])==HERE and job==expected and
          os.environ['CASE']==p['case'] and (a.minutes,a.tile_rings,a.kernel_cache_mib)==(270.,4,0.) and
          (Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve()==BASE,
          'Different actual continuation')
    name=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    check(Path(name).name==name and name.endswith('.json'),'Different workflow request')
    tasks=json.loads((BASE/'parameters'/name).read_bytes())['jobs']
    check([item for item in tasks if item['name']==job['name']]==[job],'Unregistered continuation')
    numeric = original.doc(p['physical_plan'])
    inner = original.doc(p['physical_job'])
    check(original.path(p['physical_entry'])==Path(original.__file__).resolve()
          and p['physical_entry']==numeric['entry'] and numeric['case']==inner['name']
          and p['physical_entry'][1]=='5ba0b04174537a5405300f1ce7d786be3152041a073ef18794c46576a9f7803b'
          and p['physical_plan'][1]=='7b843a35e6f0610b463ad9c0a27a199762628e6a61f6aad77f9ecd9146d0b505'
          and p['physical_job'][1]=='679d3467cbc58e14f51d554a0c192b2089cc810ed57023e68fc15b58be021347'
          and p['archive']==dict(run_id=RUN,job_id=149198383735,source_commit=SOURCE,
              archive_id=16438803417,archive_name='q151-extension-%d-1-%s'%(RUN,inner['name']),
              archive_bytes=1010609,archive_sha256=ARCHIVE), 'Different original field or archive')
    return p,job,inner,dict(entry=p['entry'],request=ref,
         job=[job_path.resolve().relative_to(BASE).as_posix(),original.digest(job_path.read_bytes())],
         run_id=os.environ['GITHUB_RUN_ID'],source_commit=os.environ['GITHUB_SHA'],
         attempt=os.environ['GITHUB_RUN_ATTEMPT'],case=job['name'])


def root(x,d):
    return 'material_fields/'+x+'_'+d+'/g5t1024'


def filenames(r):
    points=[r['old'],r['truncated'],r['accepted'],*r['trials']]
    check(len(points)==len(set(points))==7 and all(len(bytes.fromhex(s))==32 and
          bytes.fromhex(s).hex()==s for s in points+[r['travel']]),'Different physical coordinates')
    names=[DEFINITION,INITIAL,CHOICE,RESULT,ACCEPTED,TRIALS]
    for i,count in ((0,1),(1,4)):
        base='1866_search/%04d/'%i
        names.append(base+'direction.npz')
        names.extend(base+'trial_%02d.npz'%j for j in range(count))
    for x in points:
        name=root(x,r['travel'])
        names.append(name+'/'+PARTIAL)
        if x!=points[-1]:
            names.extend([name+'_measured.json',name+'/material_rectangles.npz'])
            for order in (4,8):
                for key in ('shell_gradient','projected_total'):
                    names.append(name+'/order_%d/reference_arrays/%s.npz'%(order,key))
    check(len(set(names))==len(names)==r['files']==56 and r['completed_at_index_1']==3,
          'Different material inventory')
    return sorted(names)


def read_previous(a,p):
    r=p['resume']
    bodies={}
    original.path(original.DOWNLOAD)
    with original.download(a.grid_dir/'saved_1866',p['archive']) as pack:
        ordered=filenames(r)
        for name in ordered:
            if name==TRIALS and name not in pack.namelist():
                continue
            check(0<pack.getinfo(name).file_size<(5000000 if name.endswith('.npz') else 100000),
                  'Invalid retained member size')
            bodies[name]=pack.read(name)
    # Authenticate all 55 available members against the original 56-entry
    # transcript. Only the missing JSONL is supplied by its signed identity,
    # and its exact bytes are independently recovered below before the solve.
    vector=[]
    for name in ordered:
        if name==TRIALS and name not in bodies:
            vector.append([name,OLD_DECISION_BYTES,OLD_DECISION_SHA256])
        else:
            vector.append([name,len(bodies[name]),original.digest(bodies[name])])
    check(original.digest(json.dumps(vector,separators=(',',':')).encode())==
          r['sorted_file_size_sha256']==INVENTORY,'Changed retained material or search')
    for name,body in bodies.items():
        dest=a.out/name
        check(not dest.exists() and dest.resolve().is_relative_to(a.out.resolve()),
              'Conflicting archived field')
    for name,body in bodies.items():
        # These three summaries will be regenerated by the original measured-field reader.
        if name not in (DEFINITION,CHOICE,RESULT):
            original.write(a.out/name,body)
    return (json.loads(bodies[DEFINITION]),json.loads(bodies[CHOICE]),
            json.loads(bodies[RESULT]),vector)


def coordinates(folder,r,definition,choice,result):
    x,d=r['accepted'],r['travel']
    check(choice['selected']=='truncated_1869' and choice['selected_x']==r['truncated'] and
          choice['x_original']==definition['lower_x']==r['old'] and choice['x_restricted']==
          definition['higher_candidate']==r['truncated'] and choice['branch']['all_observed_proper'] and
          choice['d']==result['original_d']==d and choice['restricted_minus_old_Nmm']<0 and
          definition['material_sites'][:3]==definition['lower_displacement_sites'] and
          len(definition['material_sites'])==4 and result['stage']=='accepted positive material correction' and
          definition['physical']['operator']==result['operator'] and
          result['current']['x_sha256']==x and result['current']['d_sha256']==d,
          'Different retained reference or cold start')
    inp=original.recover(folder/INITIAL,dict(original=r['old'],truncated=r['truncated'],
                                             selected=choice['selected'],travel=d))
    check([raw(inp[k]) for k in ('original','truncated','d')]==[r['old'],r['truncated'],d],
          'Different measured cold starts')
    with np.load(folder/ACCEPTED,allow_pickle=False) as f:
        m=json.loads(f['metadata'].item())
        state=[f[k].copy() for k in ('x','d','secant_s','secant_y')]
    check([v.shape for v in state]==[(1872,),(2,),(1,1866),(1,1866)] and
          all(v.dtype==np.float64 and np.isfinite(v).all() for v in state) and
          not state[1].any() and m['payload']==[raw(v) for v in state] and m['payload'][:2]==[x,d] and
          m['origin']==definition['held_endpoint'] and m['history']==result['accepted_updates'] and
          len(m['history'])==1 and m['history'][0]['x']==x and m['history'][0]['d']==d and
          m['history'][0]['i']==0 and m['history'][0]['alpha']==1.,
          'Different accepted correction or secants')
    return m


def measured(folder,r,definition,result):
    rows={}
    points=[r['old'],r['truncated'],r['accepted'],*r['trials']]
    d=r['travel']
    pattern=None
    physical=original.module(original.POSITIVE)
    for x in points:
        base=folder/root(x,d)
        with np.load(base/PARTIAL,allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            arrays=[f[k].copy() for k in ('sums','gradient','peaks')]
        ident=json.loads(m['identity'])
        check(ident['x']==ident['endpoint']==x and ident['travel']==d and
              ident['W']==definition['basis'] and ident['A']==definition['constraint_rows'] and
              ident['operator']==result['operator'] and ident['size']==1872 and
              ident['execution']==original.POSITIVE[1] and ident['origin']==result['origin'] and
              0<m['next_tile']<=ident['tiles'] and [raw(v) for v in arrays]==m['payload'] and
              [v.shape for v in arrays]==[(3,),(1872,),(3,2)] and
              all(np.isfinite(v).all() for v in arrays), 'Different uniform material cursor')
        common={k:v for k,v in ident.items() if k not in ('x','endpoint')}
        if pattern is None:
            pattern=common
        check(pattern==common, 'Different schedule, physical operator or frame')
        if x==points[-1]:
            pending=dict(x=x,d=d,next_tile=m['next_tile'],total=ident['tiles'],payload=m['payload'],
                         identity=ident,container_sha256=original.digest((base/PARTIAL).read_bytes()))
            continue
        data=json.loads(base.with_name('g5t1024_measured.json').read_bytes())
        check(m['next_tile']==ident['tiles'],'Incomplete source for an existing material measurement')
        for n in ('4','8'):
            rec=data['orders'][n]
            value=rec['actual']
            check(value['source_rule']=='g5t1024_rect'+n and value['x_sha256']==x and
                  value['d_sha256']==d and value['operator_identity']==result['operator'],
                  'Different measured field')
            for name,size in (('projected_total',1866),('shell_gradient',1872)):
                physical.array(base/('order_'+n),rec['arrays'][name],size)
        rows[x]=data['orders']['8']
        if x==r['accepted']:
            check(data==result['primary'] and rows[x]['actual']==result['current'],'Different parent')
    return rows,pending


def directions(folder,p,state,rows,definition,vector):
    r=p['resume']
    d=r['travel']
    check(state['plan']==p['physical_plan'][1],'Different original update log')
    events=[]
    for i,x,proposals in ((0,r['truncated'],[r['accepted']]),(1,r['accepted'],r['trials'])):
        step=folder/'1866_search'/('%04d'%i)
        direction=step/'direction.npz'
        owner=dict(plan=p['physical_plan'][1],operator=definition['physical']['operator'],
                   W=definition['basis'],x=x,d=d,i=i,
                   g=rows[x]['arrays']['projected_total']['raw_sha256'],
                   radius=2. if i==0 else state['radius'],source=original.DIRECTION,rule='g5t1024_rect8')
        saved=original.recover(direction,owner)
        slope=saved['slope'].item()
        check(raw(saved['gradient'])==owner['g'] and saved['gradient'].shape==saved['delta'].shape==(1866,)
              and slope<0 and saved['matrix_sha256'].shape==(32,), 'Different saved direction')
        for j,y in enumerate(proposals):
            alpha=2.**(-j)
            data=original.recover(step/('trial_%02d.npz'%j),
                    dict(direction=original.digest(direction.read_bytes()),alpha=alpha,j=j,i=i,x=x,d=d))
            check(data['x'].shape==(1872,) and data['d'].shape==(2,) and
                  [raw(data[k]) for k in ('x','d')]==[y,d], 'Different original trial')
            if i==1 and j==3:
                break
            # Recheck the actual arithmetic with the original slope, stored potential
            # and both physical eligibility tests. Finite forces were checked above.
            parent=rows[x]['actual']
            v=rows[y]['actual']
            energy=v['total_potential_J']*1000
            accept=bool(v['proper_pose'] and v['constraint_residual']<1.e-7 and
                        energy<=parent['total_potential_J']*1000+1.e-4*alpha*slope)
            check(accept==(i==0),'Different accepted step or rejected trial')
            # Use the literal key order, operation order and separators of the
            # original positive-rule writer. Use the stored slope, never a new dot.
            events.append(dict(i=i,alpha=alpha,slope=slope,x=y,d=d,energy_J=energy/1000,
                               residual=v['projected_inf'],accepted=accept))
    transcript=b''.join(original.encode(event) for event in events)
    check(len(events)==4 and len(transcript)==OLD_DECISION_BYTES and
          original.digest(transcript)==OLD_DECISION_SHA256,'Different original four decisions')
    log=folder/TRIALS
    check(not log.exists() or log.read_bytes()==transcript,'Conflicting trial log')
    if not log.exists():
        original.write(log,transcript)
    actual=log.read_bytes()
    vector[filenames(r).index(TRIALS)]=[TRIALS,len(actual),original.digest(actual)]
    check(original.digest(json.dumps(vector,separators=(',',':')).encode())==INVENTORY,
          'Incomplete reconstructed 56-member inventory')
    trial_array(folder)
    return events,dict(index=1,j=3,alpha=alpha,slope=slope,gradient=owner['g'],
                delta=raw(saved['delta']),direction_sha256=original.digest(direction.read_bytes()))


def trial_array(folder):
    """Mirror complete decisions after the original append, including the four inherited rows."""
    raw_log=(folder/TRIALS).read_bytes()
    rows=[json.loads(line) for line in raw_log.splitlines()]
    check(b''.join(original.encode(row) for row in rows)==raw_log and len(rows)>=4,
          'Noncanonical or incomplete trial log')
    original.write(folder/TRIAL_ARRAY,original.encode(rows))


def linked(fn, replacements, **inject):
    body=inspect.getsource(fn)
    for anchor, replacement in replacements:
        check(body.count(anchor)==1, 'Different original continuation interface')
        body=body.replace(anchor,replacement)
    scope=dict(fn.__globals__,**inject)
    exec(compile(body,str(HERE)+'::'+fn.__name__,'exec'),scope)
    return scope[fn.__name__]


def run(a):
    p,job,inner,actual=registration(a)
    a.out.mkdir(parents=True,exist_ok=True)
    definition,choice,result,vector=read_previous(a,p)
    state=coordinates(a.out,p['resume'],definition,choice,result)
    rows,pending=measured(a.out,p['resume'],definition,result)
    events,direction=directions(a.out,p,state,rows,definition,vector)
    original.save(a.out/CONTINUATION,dict(physical_execution=actual,archive=p['archive'],
        numerical_plan=p['physical_plan'],retained=p['resume'],field=state,
        measured_g5_fields=list(rows),retained_decisions=events,
        pending_direction=direction,uniform_source_at_entry=pending))
    # The original corrector starts the retained outer iteration at index 1.
    # Its first three reductions are present in the retained log and verified
    # above. Begin at the same trial file for alpha=1/8. Subsequent iterations
    # start at j=0. The direction, scalar loop and Armijo condition are unchanged.
    line="        (original_bind,'                radial(folder,ctrl,x,d,rule,origin)'),"
    insertion="        ('            for j in range(13):','            for j in range(3 if it==1 else 0,13):'),"
    # The original JSONL is complete once its context manager has exited.
    # Mirror it even on rejection, before the next material traversal.
    mark='                if not ok:continue'
    pair=(mark,'                trial_array(a.out)\n'+mark)
    insertion+='\n        '+repr(pair)+','
    inject='radial=uniform_operator(physical,module(COEFFICIENTS)),save=save)'
    correct=linked(original.correct,[(line,line+'\n'+insertion),
                                   (inject,inject[:-1]+',trial_array=trial_array)')],
                   trial_array=trial_array)
    def continuation(args,*fields):
        value=correct(args,*fields)
        current=json.loads((args.out/CHOICE).read_bytes())
        check(current['selected_x']==choice['selected_x'] and current['selected']==choice['selected'] and
              value['accepted_updates'][:1]==state['history'],'Changed cold start or retained correction')
        return value
    # The actual workflow runs this outer file. The numerical plan, job and
    # ownership of all accepted fields and scalar cursors stay with the delegate.
    worker=linked(original.run,[
        ("os.environ['CASE']==job['name']", "os.environ['CASE']==outer['name'] and job==prior_job"),
        ("[task for task in tasks if task['name']==job['name']]==[job]",
         "[task for task in tasks if task['name']==outer['name']]==[outer]")],
        outer=job,prior_job=inner,correct=continuation)
    child=copy(a)
    child.plan=original.path(p['physical_plan'])
    child.plan_sha256=p['physical_plan'][1]
    return worker(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--tile-rings',type=int,required=True)
    parser.add_argument('--minutes',type=float,required=True)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        original.save(args.out/'H080_free50_1866_continuation_stop.json',
                       dict(type=type(error).__name__,message=str(error),traceback=traceback.format_exc()[-4000:]))
        raise
