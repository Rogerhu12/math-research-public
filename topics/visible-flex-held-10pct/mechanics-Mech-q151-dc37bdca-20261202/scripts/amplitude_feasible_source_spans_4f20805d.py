"""Resume positive-weight source-span readbacks of the signed H150 h=.6 F90 path."""
import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import tempfile
import time
import io
import re
import subprocess
import sys
import zipfile
from pathlib import PurePosixPath

import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
DEFAULT_PLAN = HERE.parent / 'parameters/F90_source_span_path_4f20805d.json'
COLUMNS = ('membrane_J', 'bending_J', 'd_membrane_dt_J', 'd_bending_dt_J')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def verify_file(path, digest):
    with path.open('rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != digest:
            raise ValueError(f'Input SHA-256 mismatch: {path}')


def fsync_dir(folder):
    fd = os.open(folder, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def immutable(path, packed):
    """Publish complete bytes once; simultaneous retries must agree exactly."""
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix='.publish-', delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(packed)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            tmp.unlink(missing_ok=True)
            raise
    try:
        try:
            os.link(tmp, path)
        except FileExistsError:
            if path.read_bytes() != packed:
                raise ValueError(f'Conflicting immutable receipt: {path}')
        fsync_dir(path.parent)
    finally:
        tmp.unlink(missing_ok=True)
    return sha(packed)


def publish(path, data):
    packed = canonical({'payload':data,'payload_sha256':sha(canonical(data))}) + b'\n'
    return immutable(path,packed)


def verified(raw, path):
    obj = json.loads(raw)
    if sha(canonical(obj['payload'])) != obj['payload_sha256']:
        raise ValueError(f'Payload digest mismatch: {path}')
    return obj['payload'], sha(raw)


def receipt(path):
    return verified(path.read_bytes(),path)


@contextmanager
def writer(folder):
    with (folder / 'writer.lock').open('a+b') as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RuntimeError(f'Another writer owns {folder}') from exc
        yield


def empty(n, nt):
    return {'sum': np.zeros((n,nt,4)), 'L': np.zeros(n),
            'area_min': np.full(n,np.inf), 'radial_min': np.full(n,np.inf),
            'jet_max': np.zeros(6), 'jet_scale': np.zeros(6)}


def combine(a, b):
    for k in ('sum','L'):
        a[k] += b[k]
    for k in ('area_min','radial_min'):
        np.minimum(a[k],b[k],out=a[k])
    for k in ('jet_max','jet_scale'):
        np.maximum(a[k],b[k],out=a[k])


def unpack(obj, shape):
    if set(obj) != set(shape):
        raise ValueError('Unexpected accumulator columns')
    a = {k:np.asarray(obj[k], dtype=float) for k in shape}
    if any(a[k].shape != shape[k].shape or not np.isfinite(a[k]).all() for k in a):
        raise ValueError('Malformed signed accumulator')
    if np.any(a['area_min'] <= 0) or np.any(a['L'] < 0):
        raise ValueError('Invalid area minimum or second-derivative bound')
    return a


def array_file(folder, end, a, kind='cumulative'):
    path = folder/f'{kind}-{end:06}.npz'
    if path.exists():
        with np.load(path,allow_pickle=False) as old:
            if set(old.files)!=set(a) or any(not np.array_equal(old[k],v) for k,v in a.items()):
                raise ValueError(f'Conflicting unsealed cumulative state: {path}')
        raw = path.read_bytes()
    else:
        stream = io.BytesIO()
        np.savez_compressed(stream,**a)
        raw = stream.getvalue()
        immutable(path,raw)
    hashes={k:sha(np.ascontiguousarray(v,dtype='<f8').tobytes()) for k,v in a.items()}
    return {'name':path.name,'bytes':len(raw),'sha256':sha(raw),'raw_float64_sha256':hashes}


def checkpoint_array(folder, file, end, shape, kind='cumulative'):
    if file['name']!=f'{kind}-{end:06}.npz':
        raise ValueError('Checkpoint numeric filename differs')
    path=folder/file['name']
    if path.stat().st_size!=file['bytes']:
        raise ValueError('Checkpoint numeric size differs')
    verify_file(path,file['sha256'])
    return checked_arrays(path,file,shape)


def checked_arrays(source,file,shape):
    with np.load(source,allow_pickle=False) as bank:
        if len(bank.files)!=len(shape) or any(bank[k].dtype.kind!='f' or bank[k].dtype.itemsize!=8 for k in bank.files):
            raise ValueError('Unexpected native array member type or count')
        values=unpack({k:bank[k] for k in bank.files},shape)
    hashes={k:sha(np.ascontiguousarray(v,dtype='<f8').tobytes()) for k,v in values.items()}
    if hashes!=file['raw_float64_sha256']:
        raise ValueError('Cumulative or pending member payload hash differs')
    return values


def restore_level(archive,folder,level,identity,shape):
    """Import only a matching numerical level; ZIP member names never become destination paths."""
    with zipfile.ZipFile(archive) as z:
        roots=[PurePosixPath(k).parent for k in z.namelist()
               if PurePosixPath(k).parts[-2:]==(level,'identity.json')]
        if not roots:
            return False
        if len(roots)!=1 or roots[0].is_absolute() or '..' in roots[0].parts:
            raise ValueError('Ambiguous or invalid level directory in resume archive')
        root=roots[0]
        _,archived_identity=verified(z.read(str(root/'identity.json')),level)
        if archived_identity!=identity:
            raise ValueError(f'Changed source, quadrature or code in archived {level}')
        entries={}
        for item in z.infolist():
            member=PurePosixPath(item.filename)
            if member.parent!=root or item.is_dir():
                continue
            name=member.name
            if not re.fullmatch(r'((?:cumulative|delta)-\d{6}\.npz|(?:block|prefix)-\d{6}\.json|complete\.json)',name):
                continue
            if name in entries:
                raise ValueError(f'Duplicate numerical entry: {name}')
            entries[name]=item
        # Bind each imported array to its small signed receipt before exposing any new prefix.
        signed_arrays=set()
        redundant=set()
        covered={}
        for name in sorted(k for k in entries if k.startswith('prefix-')):
            payload,_=verified(z.read(entries[name]),name)
            first,last=payload['first_block'],payload['last_block']
            chain=payload['block_receipt_sha256']
            if payload['identity']!=identity or len(chain)!=last-first+1:
                raise ValueError('Invalid archived group links')
            for number,h in enumerate(chain,first):
                if number in covered:
                    raise ValueError('Overlapping archived numerical groups')
                covered[number]=h
        for name,item in entries.items():
            if not name.endswith('.json'):
                continue
            payload,leaf=verified(z.read(item),name)
            if payload['identity']!=identity:
                raise ValueError(f'Archived {level}/{name} belongs to another identity')
            if name=='complete.json':
                continue
            number=int(name.split('-')[1].split('.')[0])
            is_prefix=name.startswith('prefix-')
            if not is_prefix and number in covered:
                if covered[number]!=leaf:
                    raise ValueError('Stale block contradicts the sealed group')
                redundant.add(name)
                continue
            tag='cumulative' if is_prefix else 'delta'
            field=payload[tag+'_npz']
            expected=f'{tag}-{number:06}.npz'
            if (field['name']!=expected or expected not in entries or
                    entries[expected].file_size!=field['bytes'] or sha(z.read(entries[expected]))!=field['sha256']):
                raise ValueError(f'Missing or altered signed numeric member {expected}')
            checked_arrays(io.BytesIO(z.read(entries[expected])),field,shape)
            signed_arrays.add(expected)
        priority={'cumulative':0,'delta':0,'block':1,'prefix':2,'complete.json':3}
        for name in sorted(entries,key=lambda k:(priority[k.split('-')[0]],k)):
            if name in redundant or (name.endswith('.npz') and name not in signed_arrays):
                # A hard stop may occur between the numeric write and its JSON commit marker.
                continue
            immutable(folder/name,z.read(entries[name]))
    return True


def resume_zip(args, scratch):
    source=args.resume_archive
    if source is None and args.resume_artifact_id is None:
        if args.resume_archive_sha256:
            raise ValueError('Archive digest was supplied without a resume artifact')
        return None
    if not args.resume_archive_sha256:
        raise ValueError('A resume artifact requires its official ZIP SHA-256')
    if source is None:
        source=scratch/(str(args.resume_artifact_id)+'.zip')
        fetch=args.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(fetch),'--out',str(scratch),str(args.resume_artifact_id)],check=True)
    verify_file(source,args.resume_archive_sha256)
    return source


def blocks(rule, points):
    result = []
    for chart in ('shoulder','cap'):
        for side in (1,-1):
            q,_,u,_ = rule.integration(chart,side)
            step = max(1,points//len(u))
            for i in range(0,len(q),step):
                result.append([chart,side,i,min(i+step,len(q))])
    return result


def compute(shell, geom, xs, rule, desc, ts):
    from amplitude_feasible_path_4f20805d import Frame
    from contact_readback_4f20805d import Sample
    chart,side,i,j = desc
    q,w,u,wu = rule.integration(chart,side)
    view = Sample(shell,chart,side,q[i:j],u)
    true = np.asarray(geom.jets(chart,q[i:j],u,alpha=np.pi/2,side=side))*shell.scale*150/geom.height
    fitted = view.field.jets(shell.phase_seed(90.))
    ans = empty(len(xs),len(ts))
    ans['jet_max'] = np.max(abs(true-fitted),axis=(1,2,3))
    ans['jet_scale'] = np.max(abs(true),axis=(1,2,3))
    frame = Frame(view,shell,w[i:j,None]*wu[None,:])
    left = frame.field(true)
    for m,x in enumerate(xs):
        right = frame.field(view.field.jets(x))
        val,bound,amin,rad = frame.segment(left,right,ts,-side if chart=='shoulder' else side)
        ans['sum'][m] = val
        ans['L'][m] = bound
        ans['area_min'][m] = np.sqrt(amin.min())
        ans['radial_min'][m] = rad.min()
        left = right
    return ans


def boundaries(n, size):
    return list(range(size,n,size)) + [n]


def sealed(folder, identity, n, size, shape):
    a, last, parent = shape, 0, None
    remaining = set(folder.glob('prefix-*.json'))
    for end in boundaries(n,size):
        path = folder/f'prefix-{end:06}.json'
        if not path.exists():
            break
        data,digest = receipt(path)
        if (data['identity'] != identity or data['parent'] != parent or data['first_block'] != last+1
                or data['last_block'] != end or len(data['block_receipt_sha256']) != end-last):
            raise ValueError('Broken cumulative checkpoint chain')
        a = checkpoint_array(folder,data['cumulative_npz'],end,shape)
        last,parent = end,digest
        remaining.remove(path)
    if remaining:
        raise ValueError('Out-of-order or invalid checkpoint')
    return a,last,parent


def journal(folder, identity, descriptions, shape, size, evaluate, max_groups=0, minutes=0):
    began = time.monotonic()
    n = len(descriptions)
    a, last, parent = sealed(folder,identity,n,size,shape)
    # A crash between prefix publication and unlink can leave signed, redundant tail files.
    for path in folder.glob('block-*.json'):
        number = int(path.stem.split('-')[-1])
        if not 1 <= number <= n:
            raise ValueError('Unexpected block file')
        if number <= last:
            path.unlink()
    for path in folder.glob('delta-*.npz'):
        number=int(path.stem.split('-')[-1])
        if number<=last:
            path.unlink()
    start = last+1
    pending = []
    groups = 0
    for number in range(start,n+1):
        desc = descriptions[number-1]
        path = folder/f'block-{number:06}.json'
        if path.exists():
            saved,h = receipt(path)
            if (saved['identity'],saved['block'],saved['location']) != (identity,number,desc):
                raise ValueError('Stale pending block')
            part = checkpoint_array(folder,saved['delta_npz'],number,shape,'delta')
        else:
            part = evaluate(desc)
            # Reject nonfinite or wrong-shape output before signing any progress.
            unpack(part,shape)
            field = array_file(folder,number,part,'delta')
            h = publish(path,dict(identity=identity,block=number,location=desc,delta_npz=field))
        combine(a,part)
        pending.append((path,h))
        if number % size == 0 or number == n:
            row = dict(identity=identity,first_block=last+1,last_block=number,parent=parent,
                       block_receipt_sha256=[h for _,h in pending],cumulative_npz=array_file(folder,number,a))
            parent = publish(folder/f'prefix-{number:06}.json',row)
            for old,_ in pending:
                old.unlink(missing_ok=True)
                (folder/(old.stem.replace('block-','delta-')+'.npz')).unlink(missing_ok=True)
            pending.clear()
            groups += 1
            last = number
            print(f'sealed {last}/{n} blocks {parent}',flush=True)
            if (max_groups and groups>=max_groups) or (minutes and time.monotonic()-began>=60*minutes):
                break
    return a,last,parent,groups


def source_identity(args, plan, detail, xs, geom, rule, blocks_, ts, label):
    records = []
    if len(xs)!=25 or len(detail['states'])!=25:
        raise ValueError('Incomplete prescribed F90 ray')
    for i,(s,x) in enumerate(zip(detail['states'],xs,strict=True)):
        expected_parent = plan['state_x_sha256'][i-1] if i else 'initial-from-full-90'
        if (s['parent']!=expected_parent or s['index']!=i or s['ordinal']!=200+i or s['x_sha256']!=plan['state_x_sha256'][i]
                or sha(np.ascontiguousarray(x).tobytes())!=s['x_sha256'] or x.shape!=(576,)):
            raise ValueError(f'Frozen path field identity differs at segment {i}')
        records.append({k:s[k] for k in ('ordinal','index','parent','npz_sha256','x_sha256')})
    keys = [('source_archive','source_archive'),('source_revision','parent_commit'),
            ('source_signature','parent_signature'),('source_run_receipt_sha256','parent_receipt_sha256'),
            ('source_document_sha256','parent_path_sha256')]
    if any(detail[k]!=plan[p] for k,p in keys):
        raise ValueError('Signed field source changed')
    if detail['reference_sha256']!=plan['prescribed_reference']['sha256']:
        raise ValueError('Prescribed F90 reference changed')
    if detail['source_F90_total_J']!=plan['prescribed_reference']['F90_total_J']:
        raise ValueError('Prescribed F90 total differs')
    physics = dict(source_archive=detail['source_archive'],native_signature=detail['source_signature'],
                   signed_parent_receipt=detail['source_run_receipt_sha256'],states=records,
                   material=plan['material_files'],runtime=dict(numpy=np.__version__,scipy=scipy.__version__),
                   signed_native_readback=detail['independent_endpoint_readback_sha256'],
                   F90_reference_sha256=detail['reference_sha256'],F90_J=detail['source_F90_total_J'],
                   t=ts.tolist(),code=plan['pinned_files'],wrapper_sha256=sha(Path(__file__).read_bytes()),
                   plan_sha256=sha(args.plan.read_bytes()))
    return dict(schema='q151-frozen-F90-span-level-v1', common=physics,common_sha256=sha(canonical(physics)),
                level=label,rule=rule.meta,rule_sha256=sha(canonical(rule.meta)),
                original_shoulder_spans=len(geom.data['knots'])-1,all_blocks=len(blocks_),
                order_sha256=sha(canonical(blocks_)),seal_each=plan['blocks_per_seal'])


def summarize(a, ts, reference):
    from amplitude_feasible_path_4f20805d import reduced
    values,L = a['sum'],a['L']
    n = len(ts)-1
    d = values[:,:,2:].sum(axis=2)
    if np.any(abs(np.diff(d,axis=1))>L[:,None]/n+1e-12):
        raise ValueError('Integrated derivatives violate the temporal Lipschitz bound')
    jump = float(np.max(abs(values[:-1,-1,:2]-values[1:,0,:2])))
    if jump > 1e-10:
        raise ValueError('Adjacent saved segments disagree at a shared field')
    low,high = [reduced(values,L,m) for m in (n//2,n)]
    first = high['segment_summary'][0]
    own = high['starting_F90_J']
    bound = high['upper_max_on_quadrature_J']
    roundoff = 128*np.finfo(float).eps*max(abs(reference),abs(bound))
    derivative_defect = []
    for item,curve in zip(high['segment_summary'],d,strict=True):
        scale=max(float(np.max(abs(curve))),abs(item['E_end_J']-item['E_start_J']))
        error=item['derivative_integral_defect_J']
        derivative_defect.append(dict(abs_J=error,scale_J=scale,relative=error/scale if scale else None))
    return dict(temporal=[low,high],component_endpoint_join_max_J=jump,
                min_area_ratio=a['area_min'].tolist(),min_outward_radial_mm=a['radial_min'].tolist(),
                F90_jet_abs=a['jet_max'].tolist(),F90_jet_scale=a['jet_scale'].tolist(),
                component_order=list(COLUMNS),accepted_F90_J=reference,F90_read_minus_reference_J=own-reference,
                finite_t_upper_minus_accepted_F90_J=bound-reference,finite_t_upper_minus_same_rule_F90_J=bound-own,
                reference_roundoff_allowance_J=float(roundoff),finite_rule_under_accepted_reference=bool(bound<=reference+roundoff),
                normalized_integrated_derivative_defects=derivative_defect,
                first_link_start_components=values[0,0].tolist(),first_link_end_components=values[0,-1].tolist(),
                first_link_d_total_sample_J=d[0].tolist(),first_link_d_total_upper_J=first['dE_dt_upper_J'],
                first_link_all_intervals_nonincreasing=first['dE_dt_upper_J']<=0,
                positive_area_all_sampled_chart_points=bool(min(a['area_min'])>0),
                positive_radial_projection_all_sampled_chart_points=bool(min(a['radial_min'])>0),
                physical_Emin_C_established=False)


def integrate(args,plan,levels,old):
    from amplitude_feasible_path_4f20805d import source_fields
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    ts=np.linspace(0,1,plan['t_intervals']+1)
    groups_left=args.max_groups
    with tempfile.TemporaryDirectory(prefix='q151-f90-fields-') as tmp:
        temp=Path(tmp)
        archive=resume_zip(args,temp)
        found=set()
        if archive:
            with zipfile.ZipFile(archive) as z:
                found={PurePosixPath(k).parts[-2] for k in z.namelist()
                       if len(PurePosixPath(k).parts)>=2 and PurePosixPath(k).name=='identity.json'}
            found.intersection_update(plan['levels'])
            if not found:
                raise ValueError('The previous artifact contains no recognized source-span level')
        shell,geom,xs,detail=source_fields(args,temp)
        began=time.monotonic()
        # Import another verified rule from the earlier job for angular/radial comparisons.
        # A carried partial rule is never integrated unless explicitly requested.
        order_labels=[k for k in plan['levels'] if k in found and k not in levels]+levels
        for label in order_labels:
            folder=args.work/label
            folder.mkdir(parents=True,exist_ok=True)
            with writer(folder):
                order,nt,cap=plan['levels'][label]
                rule=RadialRule(geom,order,nt,cap)
                desc=blocks(rule,plan['max_points_per_block'])
                identity=source_identity(args,plan,detail,xs,geom,rule,desc,ts,label)
                h=publish(folder/'identity.json',identity)
                if archive and label in found:
                    restore_level(archive,folder,label,h,empty(25,len(ts)))
                if label not in levels:
                    sealed(folder,h,len(desc),identity['seal_each'],empty(25,len(ts)))
                    if (folder/'complete.json').exists():
                        complete(folder,plan['t_intervals'])
                    continue
                minutes_left=args.minutes-(time.monotonic()-began)/60 if args.minutes else 0
                if args.minutes and minutes_left<=0:
                    return
                a,last,parent,used=journal(folder,h,desc,empty(25,len(ts)),identity['seal_each'],
                               lambda d:compute(shell,geom,xs,rule,d,ts),groups_left,minutes_left)
                if last!=len(desc):
                    return
                summary=summarize(a,ts,identity['common']['F90_J'])
                publish(folder/'complete.json',dict(identity=h,terminal_prefix=parent,summary=summary))
                print(f'{label}: complete, {last} signed blocks',flush=True)
                if args.max_groups:
                    groups_left-=used
                    if not groups_left and label!=levels[-1]:
                        return
        for pair in plan['comparison_pairs']:
            if all((args.work/k/'complete.json').is_file() for k in pair):
                compare(args,plan,old,pair)


def complete(folder,n):
    ident,identity = receipt(folder/'identity.json')
    a,last,parent = sealed(folder,identity,ident['all_blocks'],ident['seal_each'],empty(25,n+1))
    doc,_ = receipt(folder/'complete.json')
    if last!=ident['all_blocks'] or doc['identity']!=identity or doc['terminal_prefix']!=parent:
        raise ValueError(f'Incomplete level: {folder}')
    if sha(canonical(ident['common']))!=ident['common_sha256'] or sha(canonical(ident['rule']))!=ident['rule_sha256']:
        raise ValueError('Source or quadrature identity differs')
    ts=np.asarray(ident['common']['t'],dtype=float)
    verified=summarize(a,ts,ident['common']['F90_J'])
    if canonical(verified)!=canonical(doc['summary']):
        raise ValueError('Terminal summary differs from its complete cumulative source')
    return ident,a,verified,parent


def differences(x,y):
    x,y = np.asarray(x,dtype=float),np.asarray(y,dtype=float)
    if x.shape!=y.shape or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('Incompatible comparison vectors')
    delta = abs(x-y)
    zero = y==0
    peak = float(np.max(abs(y)))
    frac = np.zeros_like(y)
    np.divide(delta,abs(y),out=frac,where=~zero)
    def worst():
        if zero.all():
            return None
        i=np.unravel_index(int(np.argmax(np.where(zero,-1.,frac))),y.shape)
        return dict(index=[int(j) for j in i],coarse=float(x[i]),fine=float(y[i]),
                    abs_difference=float(delta[i]),relative_to_abs_fine=float(frac[i]))
    nzfail = int(np.sum((frac>.02)&~zero))
    zd = float(np.max(delta[zero])) if zero.any() else None
    return dict(points=int(y.size),nonzero_fine_failed=nzfail,worst_nonzero=worst(),
                zero_fine_count=int(zero.sum()),zero_fine_max_abs=zd,
                zero_fine_max_abs_over_fine_peak=zd/peak if zd is not None and peak else None,
                max_absolute=float(delta.max()),absolute_fine_peak=peak,
                max_difference_over_fine_peak=float(delta.max()/peak) if peak else None,
                all_point_relative_2pct=False if nzfail else None if zero.any() else True)


def compare(args,plan,old,levels):
    coarse,fine = levels
    if [coarse,fine] not in plan['comparison_pairs']:
        raise ValueError('A comparison must change one designated radial or angular rule')
    n=plan['t_intervals']
    x,a,sa,px=complete(args.work/coarse,n)
    y,b,sb,py=complete(args.work/fine,n)
    if x['level']!=coarse or y['level']!=fine or x['common_sha256']!=y['common_sha256']:
        raise ValueError('Cannot compare different physical fields, code or shared controls')
    if y['common']['plan_sha256']!=sha(args.plan.read_bytes()) or y['common']['wrapper_sha256']!=sha(Path(__file__).read_bytes()):
        raise ValueError('Comparison executable or plan changed')
    pairs=[(key,a['sum'][:,:,i],b['sum'][:,:,i]) for i,key in enumerate(COLUMNS)]
    for key,sl in [('total_J',slice(0,2)),('d_total_dt_J',slice(2,4))]:
        pairs.append((key,a['sum'][:,:,sl].sum(axis=2),b['sum'][:,:,sl].sum(axis=2)))
    for key in ('L','area_min','radial_min'):
        pairs.append((key,a[key],b[key]))
    for key in ('max_upper_J','dE_dt_upper_J','derivative_integral_defect_J'):
        v=[[s[key] for s in z['temporal'][-1]['segment_summary']] for z in (sa,sb)]
        pairs.append((key,*v))
    fields = ('F90_read_minus_reference_J','finite_t_upper_minus_accepted_F90_J','finite_t_upper_minus_same_rule_F90_J',
              'finite_rule_under_accepted_reference','first_link_end_components',
              'first_link_d_total_upper_J','first_link_d_total_sample_J','first_link_all_intervals_nonincreasing')
    source = plan['prior_summary']
    summary=dict(coarse=coarse,fine=fine,sealed_prefix_sha256=[px,py],
                 relative_denominator='abs(fine); fine=0 has absolute and fine-curve-peak values only',
                 pointwise={k:differences(u,v) for k,u,v in pairs},
                 first_link={k:[sa[k],sb[k]] for k in fields},
                 t8_to_t16={name:{key:differences(
                    [s[key] for s in z['temporal'][0]['segment_summary']],
                    [s[key] for s in z['temporal'][1]['segment_summary']])
                    for key in ('max_upper_J','dE_dt_upper_J','dE_dt_min_sample_J','dE_dt_max_sample_J')}
                    for name,z in ((coarse,sa),(fine,sb))},
                 original_uniform_sha256=source['sha256'],
                 original_uniform_pointwise_failures=old['pointwise_spatial_failures'],
                 original_uniform_fine_F90_excess_J=old['levels'][-1]['whole_upper_minus_accepted_F90_J'],
                 physical_Emin_C_established=False)
    publish(args.work/f'compare-{coarse}-{fine}.json',summary)


def self_test():
    from types import SimpleNamespace
    from amplitude_feasible_path_4f20805d import self_test as frame_test
    frame_test()
    with tempfile.TemporaryDirectory() as t:
        folder=Path(t)
        first=folder/'original'/'A'
        moved=folder/'recovered'/'A'
        first.mkdir(parents=True)
        moved.mkdir(parents=True)
        identity=publish(first/'identity.json',{'test':'manufactured'})
        publish(moved/'identity.json',{'test':'manufactured'})
        desc=[[j] for j in range(1,11)]
        calls=[]
        def block(d):
            calls.append(d[0])
            a=empty(2,3)
            for v in a.values():
                v.fill(d[0])
            return a
        a,stop,_,_=journal(first,identity,desc,empty(2,3),4,block,max_groups=1)
        assert stop==4 and calls==[1,2,3,4]
        pending=block([5])
        field=array_file(first,5,pending,'delta')
        publish(first/'block-000005.json',dict(identity=identity,block=5,location=[5],delta_npz=field))
        archive=folder/'prior-artifact.zip'
        with zipfile.ZipFile(archive,'w') as z:
            for path in first.iterdir():
                z.write(path,'artifact/A/'+path.name)
        valid=SimpleNamespace(resume_archive=archive,resume_artifact_id=None,resume_archive_sha256=sha(archive.read_bytes()))
        assert resume_zip(valid,folder)==archive
        bad=SimpleNamespace(resume_archive=archive,resume_artifact_id=None,resume_archive_sha256='0'*64)
        try:
            resume_zip(bad,folder)
        except ValueError:
            pass
        else:
            raise AssertionError('Altered external ZIP identity was accepted')
        corrupt=folder/'corrupt.zip'
        with zipfile.ZipFile(archive) as good,zipfile.ZipFile(corrupt,'w') as broken:
            for name in good.namelist():
                raw=good.read(name)
                broken.writestr(name,raw+b'x' if name.endswith('cumulative-000004.npz') else raw)
        try:
            restore_level(corrupt,moved,'A',identity,empty(2,3))
        except ValueError:
            pass
        else:
            raise AssertionError('Altered numerical archive member was accepted')
        assert restore_level(archive,moved,'A',identity,empty(2,3))
        a,stop,_,_=journal(moved,identity,desc,empty(2,3),4,block)
        assert stop==10 and calls==list(range(1,11)) and np.all(a['sum']==55) and min(a['area_min'])==1
        before=list(calls)
        assert restore_level(archive,moved,'A',identity,empty(2,3))
        journal(moved,identity,desc,empty(2,3),4,block)
        assert calls==before
        v=differences([0,1.02,1.0],[0,1.,0.])
        assert v['zero_fine_count']==2 and v['zero_fine_max_abs']==1.
    print('Manufactured energy bounds, restart, partial tail, final short group and zero-scale checks passed.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--level','--levels',help='One level or an ordered comma-separated pair on one runner')
    mode.add_argument('--compare',nargs=2)
    mode.add_argument('--self-test',action='store_true')
    p.add_argument('--base',type=Path,default=HERE.parent)
    p.add_argument('--plan',type=Path,default=DEFAULT_PLAN)
    p.add_argument('--cache',type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--archive',type=Path,help='Original signed 25-state source ZIP')
    resume=p.add_mutually_exclusive_group()
    resume.add_argument('--resume-archive',type=Path,help='Previous numerical readback progress ZIP')
    resume.add_argument('--resume-artifact-id',type=int,help='Download the earlier readback progress ZIP by artifact ID')
    p.add_argument('--resume-archive-sha256')
    p.add_argument('--work',type=Path)
    p.add_argument('--max-groups',type=int,default=0)
    p.add_argument('--minutes',type=float,default=0.)
    args=p.parse_args()
    if args.max_groups<0 or not math.isfinite(args.minutes) or args.minutes<0:
        p.error('Interruption limits must be finite and nonnegative')
    if args.self_test:
        self_test()
        return
    if args.work is None:
        p.error('Provide a persistent --work directory')
    plan=json.loads(args.plan.read_bytes())
    if plan['schema']!='q151-prescribed-F90-frozen-source-span-path-plan-v1':
        p.error('Unknown plan schema')
    for name,h in plan['pinned_files'].items():
        verify_file(args.base/name,h)
    old_path=args.base/plan['prior_summary']['path']
    verify_file(old_path,plan['prior_summary']['sha256'])
    old=json.loads(old_path.read_bytes())
    if args.compare:
        compare(args,plan,old,args.compare)
        return
    labels=args.level.split(',')
    if (len(labels)>2 or len(set(labels))!=len(labels) or set(labels)-set(plan['levels']) or args.cache is None
            or (len(labels)==2 and labels not in plan['comparison_pairs'])):
        p.error('Choose a plan level and provide the original natural-data --cache')
    for name,h in plan['material_files'].items():
        verify_file(args.cache/name,h)
    integrate(args,plan,labels,old)


if __name__=='__main__':
    main()
