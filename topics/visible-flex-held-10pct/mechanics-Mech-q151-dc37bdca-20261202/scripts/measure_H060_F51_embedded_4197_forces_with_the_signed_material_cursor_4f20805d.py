"""Complete the existing F51 material work at the one signed, zero-extended 4197 field."""
import argparse
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import sys
from tempfile import TemporaryDirectory
import time
import traceback
from types import FunctionType
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H060-F51-embedded-4197-point-v1'
MARK = 'H060_F51_same_point_producer.json'
RESULT = 'H060_F51_same_point_measurement.json'
INVENTORY = 'H060_F51_same_point_saved_inputs_and_work.json'
PREFIX = 'point_inputs/'
RULES = ('g5t8192', 'g5t4096', 'g3t4096')
STAGE = ['scripts/contact_H060_fixed_free80_register_F51_geometry_and_natural_border_after_common_G5_failure_4f20805d.py',
         '642e676bbf3fc9a13886b62b7052dec7f7771001c28424345cc2226123976bd7']
DRIVER = ['scripts/contact_H060_fixed_free80_correct_the_F51_field_from_the_verified_common_G5_parent_4f20805d.py',
          '1b738e8e733c2d1d87adc8f6a0a045e7c567a93467c9c9a33de097c9e50981b7']
CORE = ['scripts/contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d.py',
        'b1cdb0aa6f95121a0f68495584ec9bb3c408b9a92555bb7f7e0135850113e8e1']


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    h = sha256()
    with Path(path).open('rb') as stream:
        for part in iter(lambda: stream.read(1048576), b''):
            h.update(part)
    return h.hexdigest()


def local(ref):
    p = (BASE/ref[0]).resolve()
    check(p.is_relative_to(BASE) and digest(p) == ref[1], 'Different input '+ref[0])
    return p


def signed(ref):
    return json.loads(local(ref).read_bytes())


def module(ref):
    path = local(ref)
    obj = import_module(path.stem)
    check(Path(obj.__file__).resolve() == path, 'Different imported file '+str(path))
    return obj


def ref(path):
    return [path.relative_to(BASE).as_posix(), digest(path)]


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.writing')
    temp.write_bytes(data)
    temp.replace(path)


def save(path, value):
    data = (json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode()
    check(len(data) < 100000, 'Oversize evidence '+path.name)
    atomic(path, data)


def signature(root, path):
    return dict(member=path.relative_to(root).as_posix(),bytes=path.stat().st_size,sha256=digest(path))


def member(z, name, h, size=None):
    pp = PurePosixPath(name)
    check(not pp.is_absolute() and '..' not in pp.parts and str(pp) == name and z.namelist().count(name) == 1,
          'Different archive path '+name)
    info = z.getinfo(name)
    check(size is None or info.file_size == size, 'Different member length '+name)
    body = z.read(info)
    check(sha256(body).hexdigest() == h, 'Different original member '+name)
    return body


def request(pair):
    p = signed(pair)
    check(p['schema'] == SCHEMA and p['entry'] == ref(HERE) and p['stage'] == STAGE and p['driver'] == DRIVER and
          p['core'] == CORE and signed(p['stage_request'])['entry'] == STAGE and
          p['saved_519'][1] == 'af97b04fd30d11a1ca98e2688a5466ade9a3f1009fb01f0e0480bfca52d3d35d' and
          p['replay'][1] == '2d580bda839dfdd1a32328be33c5dbf3429deba6474ef5600de9fb05dc4714b8',
          'Different signed field, replay or source method')
    for item in p['sources']:
        local(item)
    return p


def producer(pair, run_id, source, attempt):
    p = request(pair)
    path = local(pair).with_name(Path(pair[0]).stem+'_job.json')
    j = json.loads(path.read_bytes())
    args = ['--plan','{task}/'+pair[0],'--plan-sha256',pair[1],
            '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--minutes','270']
    check(j['script'] == HERE.name and j['args'] == args, 'Different same-point job')
    return dict(schema=SCHEMA,entry=p['entry'],request=pair,job=ref(path),case=j['name'],
                run_id=int(run_id),source_commit=source,attempt=int(attempt),
                old_frame_request=p['stage_request'],old_work=p['saved_519'],displacement_updates=0)


def registered_zip(driver, arc, folder):
    p = folder/(str(arc['archive_id'])+'.zip')
    if not p.exists():
        driver.checked_archive(arc,p)
    check(p.stat().st_size == arc['archive_bytes'] and digest(p) == arc['archive_sha256'],
          'Different official archive '+str(arc['archive_id']))
    return p


def inventory(out):
    rows = []
    for sub in ('point_inputs','F51','point_measurements'):
        for p in sorted((out/sub).rglob('*')):
            if p.is_file() and p.suffix in ('.json','.npz'):
                rows.append(signature(out,p))
    return rows


def restore_previous(p,a,driver):
    later = p['continued']
    if later is None:
        return
    previous = request(later['request'])
    check({k:v for k,v in previous.items() if k!='continued'} == {k:v for k,v in p.items() if k!='continued'},
          'Different continuation point or inputs')
    r = signed(later['readback'])
    arc = later['archive']
    check(r['verified_archive_read'] and r['archive']==arc and r['producer']['request']==later['request'] and
          r['saved_inventory']==later['inventory'], 'Different signed same-point receipt')
    with ZipFile(registered_zip(driver,arc,a.grid_dir)) as z:
        mark = json.loads(z.read(MARK))
        check(mark==producer(later['request'],arc['run_id'],arc['source_commit'],mark['attempt']) and
              mark==r['producer'] and arc['archive_name']=='q151-extension-%s-%s-%s'%(mark['run_id'],mark['attempt'],mark['case']),
              'Different preceding same-point producer')
        index = json.loads(member(z, INVENTORY, later['inventory']['sha256'],later['inventory']['bytes']))
        for row in index:
            name = row['member']
            check(PurePosixPath(name).parts[0] in ('point_inputs','F51','point_measurements') and
                  PurePosixPath(name).suffix in ('.npz','.json'), 'Different inventory scope')
            atomic(a.out/name, member(z,name,row['sha256'],row['bytes']))


CHART_PART_SIZE = 4000000
SPECTRUM_NPZ_BYTES = 8963635
SPECTRUM_NPZ_SHA256 = '69e8a4931d60e5d6ce6adaa565fe200169abab4b867aa35a7dc79af174349498'


def chart_specs(cap):
    specs={k:v for k,v in cap['arrays'].items() if not k.startswith(('basis_B_','basis_H_'))}
    check(len(specs)==78 and specs['grid_spec']['npz_sha256']==SPECTRUM_NPZ_SHA256,
          'Different signed F27 chart inventory')
    return specs


def chart_names(key):
    if key!='grid_spec':
        return [key+'.npz']
    return ['grid_spec_original_part_%d.npz'%i for i in range(3)]


def chart_array(key, spec, parts):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    check(len(parts)==len(chart_names(key)) and all(len(b)<5000000 for b in parts),
          'Different F27 archive part count or size '+key)
    if key=='grid_spec':
        original=bytearray()
        for i,part in enumerate(parts):
            size=min(CHART_PART_SIZE,SPECTRUM_NPZ_BYTES-i*CHART_PART_SIZE)
            with np.load(BytesIO(part),allow_pickle=False) as z:
                check(z.files==['data'],'Different F27 original byte carrier')
                value=z['data']
                check(value.dtype==np.uint8 and value.shape==(size,),'Different F27 original byte segment')
                original.extend(value.tobytes())
        check(len(original)==SPECTRUM_NPZ_BYTES,'Different original spectrum file size')
    else:
        original=parts[0]
    check(sha256(original).hexdigest()==spec['npz_sha256'],'Different original F27 member '+key)
    with np.load(BytesIO(original),allow_pickle=False) as z:
        arr=z['values'].copy()
    check(list(arr.shape)==spec['shape'] and arr.dtype.str==spec['dtype'] and raw(arr)==spec['raw_sha256'],
          'Changed captured chart array '+key)
    return arr


def obtain_inputs(p,a,driver):
    import numpy as np
    s = signed(p['stage_request'])
    r = signed(p['saved_519'])
    old = signed(s['completed_4197_receipt'])
    geom = signed(s['old_geometry_plan'])['geometry_capture']
    cap = signed(s['native_capture'])
    zreg = signed(s['registered_4197_frame'])
    x0reg = signed(s['comparison_4185'])
    arcs = p['input_archives']
    def earlier(x):
        return dict(archive_id=x['artifact_id'],archive_bytes=x['zip_bytes'],archive_sha256=x['zip_sha256'],
                    run_id=int(x['run']),source_commit=x['source_sha'],
                    archive_name='q151-extension-'+str(x['run'])+'-1-'+x['case'])
    check(arcs['capture']==earlier(geom) and arcs['z']==earlier(zreg) and
          {k:arcs['x0'][k] for k in ('archive_id','archive_bytes','archive_sha256','archive_name','run_id')} ==
          dict(archive_id=x0reg['archive']['id'],archive_bytes=x0reg['archive']['bytes'],
               archive_sha256=x0reg['archive']['sha256'],archive_name=x0reg['archive']['name'],run_id=x0reg['archive']['run']) and
          r['verified_archive_read'] and r['current'] is None and r['geometry']['phase_count']==24 and
          r['geometry']['natural_column_count']==24 and r['incremental_work']['g5t8192']['done']==4192 and
          s['archive']==old['archive'], 'Different original working state or sources')
    inputs = a.out/'point_inputs'
    inputs.mkdir(exist_ok=True)
    # The small complete 4197 ZIP remains retrievable inside an ordinary NPZ after the source expires.
    capsule = inputs/'completed_4197_original_zip.npz'
    actual = a.grid_dir/'completed_4197_original.zip'
    if capsule.exists():
        with np.load(capsule,allow_pickle=False) as f:
            enc=f['data']
            check(set(f.files)=={'data'} and enc.dtype==np.uint8 and enc.shape==(s['archive']['archive_bytes'],),
                  'Different stored 4197 ZIP container')
            atomic(actual,enc.tobytes())
    else:
        actual=registered_zip(driver,s['archive'],a.grid_dir)
        with capsule.open('wb') as stream:
            np.savez_compressed(stream,data=np.frombuffer(actual.read_bytes(),dtype=np.uint8))
    check(actual.stat().st_size==s['archive']['archive_bytes'] and digest(actual)==s['archive']['archive_sha256'],
          'Different saved 4197 ZIP bytes')
    # Deliver exactly the required original constrained points. Signatures identify the real container
    # for each signed state without assuming its archive has a particular leading directory.
    anchors=[]
    for name,spec,sign in [('z',arcs['z'],zreg['endpoint_sha256']),('x0',arcs['x0'],x0reg['endpoint'])]:
        dest=inputs/(name+'.npz')
        if not dest.exists():
            with ZipFile(registered_zip(driver,spec,a.grid_dir)) as pack:
                names=[i for i in pack.namelist() if i=='field/states/'+sign+'.npz']
                check(len(names)==1,'Missing or ambiguous original point '+name)
                atomic(dest,member(pack,names[0],sign))
        check(digest(dest)==sign,'Different preserved point '+name)
        with np.load(dest,allow_pickle=False) as f:
            anchors.append((f['x'].copy(),f['d'].copy()))
    rows=signed(p['saved_519_catalog'])
    prevpage=r['saved_work_catalog']['pages']
    check(len(rows)==r['saved_work_catalog']['count']==52 and len(prevpage)==1 and
          prevpage[0]['sha256']==p['saved_519_catalog'][1] and prevpage[0]['bytes']==local(p['saved_519_catalog']).stat().st_size,
          'Different original F51 scientific inventory')
    missing=[row for row in rows if not (a.out/row['member']).exists()]
    if missing:
        with ZipFile(registered_zip(driver,r['archive'],a.grid_dir)) as pack:
            for row in missing:
                atomic(a.out/row['member'],member(pack,row['member'],row['sha256'],row['bytes']))
    protected=r['incremental_work']['g5t8192']['member']
    for row in rows:
        if row['member']==protected['member']:
            cursor=dict(done=4192,
                        owner='3d1beb99135ae6ef69896d6afab9127076cdcd61963939dfa423c8f9e9f2c433',
                        payload='eade5a4bd6220c64b6a252b3a53a1fea7913224932e06e02607f4059d7b32442')
            check(row==dict(protected,cursor=cursor),'Different signed original 4192 catalog entry')
            if p['continued'] is not None:
                continue
            row=protected
        check(signature(a.out,a.out/row['member'])==row,'Changed saved F51 work '+row['member'])
    original=inputs/'original_4192_checkpoint.npz'
    if not original.exists():
        check(signature(a.out,a.out/protected['member'])==protected,'Missing original 4192 checkpoint')
        atomic(original,(a.out/protected['member']).read_bytes())
    check(digest(original)==protected['sha256'],'Original 4192 checkpoint signature changed')
    folder=inputs/'capture'
    specs=chart_specs(cap)
    absent=[k for k in specs if any(not (folder/n).is_file() for n in chart_names(k))]
    if absent:
        with ZipFile(registered_zip(driver,arcs['capture'],a.grid_dir)) as pack:
            for k in absent:
                spec=specs[k]
                body=member(pack,spec['path'],spec['npz_sha256'],
                            SPECTRUM_NPZ_BYTES if k=='grid_spec' else None)
                for i,n in enumerate(chart_names(k)):
                    if k=='grid_spec':
                        offset=i*CHART_PART_SIZE
                        stream=BytesIO()
                        np.savez(stream,data=np.frombuffer(body[offset:offset+CHART_PART_SIZE],dtype=np.uint8))
                        payload=stream.getvalue()
                    else:
                        payload=body
                    check(len(payload)<5000000,'Oversize F27 delivery '+n)
                    if not (folder/n).exists():
                        atomic(folder/n,payload)
    arrays={k:chart_array(k,spec,[(folder/n).read_bytes() for n in chart_names(k)])
            for k,spec in specs.items()}
    return actual, arrays, anchors, r, old



def chart(a,p,stage,actual,arrays,prior,old):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_common_phase_carrier_fields_4f20805d import TiledGeometry, shared_shell
    from contact_cycle_4f20805d import FreeShell
    from contact_footprint_shell_embedding_4f20805d import augmented_shell
    from contact_H060_two_radii_12_phase_geometry_4f20805d import install_material_columns
    from contact_material_footprint_ritz_4f20805d import Footprints
    from q151_geometry import Q151Geometry
    s=signed(p['stage_request'])
    gate,native,frame_sha,frame=stage.common_source(p['stage_request'],actual)
    cap_path,frame_path=local(s['native_capture']),local(s['native_frame'])
    cap=json.loads(cap_path.read_bytes())
    foot=Footprints(json.loads(frame_path.read_bytes())['owner']['patches'])
    grid={k[5:]:v for k,v in arrays.items() if k.startswith('grid_')}
    gridfile=a.grid_dir/'ritzgrid6_16_128_0.05000_2.npz'
    check(len(grid)==15 and grid['y0'].shape==(6,168,128,3),'Different original grid')
    if gridfile.exists():
        with np.load(gridfile,allow_pickle=False) as f:
            check(set(f.files)==set(grid) and all(raw(f[k])==raw(v) for k,v in grid.items()),'Different grid')
    else:
        with gridfile.open('wb') as f:
            np.savez(f,**grid)
    base=FreeShell(a.cache,16,128,24,28,.6,grid_dir=a.grid_dir)
    tiled=TiledGeometry(Q151Geometry.from_cache(a.cache))
    base._geom=tiled
    retained=shared_shell(base)
    install_material_columns(base,retained,tiled,cap['enrichment_order'],arrays)
    geom,_=stage.signed_old_geometry(retained,foot,a.cache,native,cap_path,frame_path,frame_sha,frame)
    folder=a.out/'F51'/'geometry'
    rec=json.loads((folder/'H060_F51_geometry_and_natural_border.json').read_bytes())
    stamp=dict(schema=stage.SCHEMA,plan=p['stage_request'],source=gate,old_frame=s['native_frame'],
               native_capture=s['native_capture'],phase_degrees=list(stage.ANGLES),old_raw=frame,
               patches=foot.patches,old_4197_material_owner=gate['cursor'])
    check(stamp==rec['owner'] and rec['frame']['W']==prior['geometry']['new_A_W_H0']['W'] and
          len(rec['geometry'])==len(rec['frame']['natural_actions'])==24 and
          rec['frame']['retained_indices']==raw(stage.I) and rec['frame']['added_indices']==stage.J.tolist(),
          'Different registered F51 source or retained columns')
    fine,rows=stage.append_geometry(retained,geom,sha256(stage.encoded(stamp)).hexdigest(),folder,lambda:None)
    check(rows==rec['geometry'] and fine.size==4155 and fine.enrichment[:27]==cap['enrichment_order'] and
          np.array_equal(fine.gauge[:,:4131],retained.gauge) and np.array_equal(fine.observables[:,:4131],retained.observables),
          'Different restored phase columns or linear observables')
    def checked_npz(spec):
        path=folder/spec['file']
        check(path.stat().st_size==spec['bytes'] and digest(path)==spec['sha256'],'Different F51 array')
        with np.load(path,allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            data={k:f[k].copy() for k in spec['payload']}
        check({k:raw(v) for k,v in data.items()}==meta['payload']==spec['payload'],'Different F51 payload')
        return data
    newrows=checked_npz(rec['geometric_rows'])
    check(np.array_equal(newrows['gauge'],fine.gauge[:,4131:]) and
          np.array_equal(newrows['observables'],fine.observables[:,4131:]),'Different recorded F51 geometric rows')
    modes_spec=rec['frame']['new_allowed_modes']
    check(modes_spec==prior['geometry']['mode_member'],'Different 519 added-mode source')
    modes=checked_npz(modes_spec)['modes']
    check(modes.shape==(4227,24) and np.isfinite(modes).all(),'Invalid actual added modes')
    with ZipFile(actual) as z:
        body=stage.zip_member(z,dict(member='source434/accepted.npz',**old['accepted']['member']))
        with np.load(BytesIO(body),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
    check(x.shape==(4203,) and d.shape==(2,) and not np.any(d) and [raw(x),raw(d)]==gate['accepted'],
          'Different signed fixed-gap state')
    embedded=np.zeros(4227,dtype=x.dtype)
    embedded[stage.I]=x
    check(raw(embedded)==rec['embedded_x']==prior['geometry']['embedded_x'] and
          raw(d)==rec['travel'] and not np.any(embedded[stage.J]),'Different embedded point')
    shell=augmented_shell(fine,foot)
    reg=dict(bulk=fine,shell=shell,x=embedded,d=d,registration=rec)
    return gate,reg,base,retained,foot,modes


def contact(stage,reg,base,retained,foot,anchors,proof):
    import numpy as np
    from contact_cycle_4f20805d import Contact
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    from contact_F15_30deg_fine_4f20805d import raw
    fine,shell=reg['bulk'],reg['shell']
    previous=base._geom
    try:
        base._geom=previous.source
        plain=Contact(fine,96,3072,10.)
    finally:
        base._geom=previous
    cp=augmented_contact(plain,shell,foot)
    expected=proof['sequences']['z_x0_x1']
    check(proof['original_check']=='passed' and proof['original_check_on']=='z_x0_x1' and
          expected['traced_and_native_exact'] and expected['uninstrumented']['matches_434'] and
          expected['uninstrumented']['allowed'] and proof['traversals']==0 and
          expected['traced']['projected']==proof['target'],'Different signed original contact replay')
    series=anchors+[(reg['x'][stage.I],reg['d'])]
    history=[]
    for label,(x,d) in zip(('z','x0','x1'),series,strict=True):
        check(x.shape==(4203,) and raw(x)==proof[label] and np.array_equal(d,reg['d']),'Different contact point '+label)
        y=np.zeros(4227,dtype=x.dtype)
        y[stage.I]=x
        e,gc,gd,torque,hand=cp.value(y,np.deg2rad(80.),d,256.)
        history.append(dict(point=label,retained_x=raw(x),expanded_x=raw(y),retained_contact_raw=raw(gc[stage.I]),
                            original_contact_raw=expected['traces'][label]['contact_gradient']))
    check(gc.shape==(4227,) and np.isfinite(gc).all(),'Invalid full physical contact derivative')
    check(raw(series[-1][0])==proof['x1'] and raw(y)==raw(reg['x']),'Different final contact point')
    return gc,history,e,torque,hand


def measured_middle(stage,reg,tag,folder,calc):
    """Measure actual common-G5 middle extrema while the original 24 new derivatives run."""
    if tag!='g5t4096':
        g,rec=calc()
        return g,rec,None
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    import contact_multiple_source_tiles_4f20805d as tiles
    from unittest.mock import patch
    dest=folder/(tag+'_F51_added_work.npz')
    slots=[folder/('embedded_g5_middle_'+str(j)+'.json') for j in range(2)]
    lo,hi=float('inf'),float('-inf')
    slot=-1
    done=0
    if dest.exists():
        with np.load(dest,allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            done=m['done']
            key=m['payload']['totals']
        if done:
            match=[(j,json.loads(path.read_bytes())) for j,path in enumerate(slots) if path.exists()]
            match=[(j,v) for j,v in match if v['done']==done and v['totals']==key and v['x']==raw(reg['x'])]
            check(len(match)==1,'Different saved common-G5 extrema and material cursor')
            slot,v=match[0]
            lo,hi=v['minimum'],v['maximum']
    tile=stage._tile_work
    write=tiles._atomic_state
    count=done
    def sampled(block,x,direction,full_audit):
        nonlocal lo,hi,count
        work=tile(block,x,direction,full_audit)
        y=block.jets(reg['x'])
        _,_,e,_=block.forms_at(y)
        u,v,z=e
        ai=block.s.ai
        center=(ai[0]*u+2*ai[1]*v+ai[2]*z)/2
        radius=np.sqrt(np.maximum(center**2-block.s.detai*(u*z-v**2),0.))
        lo=min(lo,float(np.min(center-radius)))
        hi=max(hi,float(np.max(center+radius)))
        count+=1
        return work
    def checkpoint(path,m,arrays):
        nonlocal slot
        check(Path(path)==dest and count==m['done'] and m['payload']['totals']==raw(arrays['totals']),
              'Different common-G5 extrema checkpoint')
        slot=0 if slot!=0 else 1
        save(slots[slot],dict(x=raw(reg['x']),totals=m['payload']['totals'],done=count,minimum=lo,maximum=hi))
        return write(path,m,arrays)
    with patch.object(stage,'_tile_work',sampled),patch.object(tiles,'_atomic_state',checkpoint):
        g,rec=calc()
    check(slot>=0 and rec['done']==count and np.isfinite([lo,hi]).all() and lo<=hi,'Incomplete actual G5 middle extrema')
    return g,rec,dict(minimum=lo,maximum=hi,done=count,checkpoint=slots[slot].name)


def projection_record(stage,reg,tag,actual,old,full,source,mode,gc,history,e,torque,proof,folder):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    with ZipFile(actual) as z:
        previous,observed,rule,ref_old,_,_=stage._rule_input(z,old,tag)
    check(raw(full[stage.I])==raw(previous)==source['retained_material_gradient'] and
          raw(full[stage.J])==source['added_work'] and raw(full)==source['embedded_gradient'] and
          source['owner']['rule']==rule and observed['proper_pose'] and observed['constraint_residual']<1.e-7 and
          observed['operator_identity']==old['verified_primary']['receipt']['identity']['operator'],
          'Different original mechanical load or pose')
    total=full+gc
    added=mode.T@total
    retained=raw(total[stage.I])
    proof_ok=history[-1]['retained_contact_raw']==proof['sequences']['z_x0_x1']['traces']['x1']['contact_gradient']
    matched=proof_ok and (tag!='g5t8192' or retained==proof['sequences']['z_x0_x1']['total_physical_force'])
    check(added.shape==(24,) and np.isfinite(added).all(),'Invalid projected added force')
    scalar=float(max(abs(added)))
    # A separate 24-column dot product can use a different reduction order than a full GEMV.
    # Bound the difference between two binary64 dot products before classifying a borderline field.
    eps=np.finfo(np.float64).eps
    rounding=4*len(total)*eps*np.sum(np.abs(mode)*np.abs(total[:,None]),axis=0)
    upper=float(np.max(np.abs(added)+rounding))
    lower=float(np.max(np.maximum(0.,np.abs(added)-rounding)))
    parent_inf=observed['projected_inf']
    passed=(True if max(parent_inf,upper)<=2e-5 else False if max(parent_inf,lower)>2e-5 else None)
    path=folder/(tag+'_actual_total_and_added_projection.npz')
    if path.exists():
        with np.load(path,allow_pickle=False) as f:
            check(raw(f['full_shell'])==raw(full) and raw(f['full_contact'])==raw(gc),
                  'Different previously measured stationary-point forces')
            stored=f['added_projected'].copy()
            check(stored.shape==(24,) and np.all(np.abs(stored-added)<=rounding),
                  'Different retained 24-component projection')
        added=stored
        scalar=float(max(abs(added)))
        upper=float(np.max(np.abs(added)+rounding))
        lower=float(np.max(np.maximum(0.,np.abs(added)-rounding)))
        passed=(True if max(parent_inf,upper)<=2e-5 else False if max(parent_inf,lower)>2e-5 else None)
    else:
        with path.with_suffix('.tmp').open('wb') as f:
            np.savez_compressed(f,full_shell=full,full_contact=gc,added_projected=added)
        path.with_suffix('.tmp').replace(path)
    return dict(rule=tag,point=raw(reg['x']),retained_x=raw(reg['x'][stage.I]),travel=raw(reg['d']),
                parent_member=ref_old,material=source,forces=signature(folder.parent,path),raw_full_shell=raw(full),
                raw_full_contact=raw(gc),raw_total=raw(total),raw_retained_total=retained,raw_added=raw(added),
                raw_V24=raw(mode),contact_history=history,retained_total_action_verified=matched,
                original_parent_projected_inf=parent_inf,added_projected_inf=scalar,
                added_lower_inf=lower,added_upper_inf=upper,
                projected_inf=max(observed['projected_inf'],scalar) if matched else None,
                stationary=passed if matched else None,
                original_pose=observed['proper_pose'],original_constraint_residual=observed['constraint_residual'],
                signed_field_observables=observed,actual_contact_J=float(e/1000),actual_drive_torque_Nm=float(torque/1000))



def pose_at_point(stage,reg,old):
    import numpy as np
    from types import SimpleNamespace
    from contact_cycle_4f20805d import Experiment
    from q151_ritz import D
    shell,x=reg['shell'],reg['x']
    patch=shell.grid.d<=.1*D
    weights=[]
    for side in (1,-1):
        w=shell.weights*(patch & (shell.grid.side==side))[:,None]
        w=w/w.sum()
        y0=shell.grid.y0[0]
        weights.append((w,y0-(w[...,None]*y0).sum(axis=(0,1))))
    pose=Experiment.pose_branch(SimpleNamespace(shell=shell,pose_weights=weights),x,False)
    rows=shell.frame((patch & (shell.grid.side==1))[:,None])
    measured=float(np.max(np.abs((rows/np.linalg.norm(rows,axis=1)[:,None])@x)))
    allowed=old['accepted']['field']
    check(rows.shape==(6,4227) and not np.any(x[stage.J]) and measured<1e-7 and
          allowed['constraint_residual']<1e-7 and pose['proper_pose']==allowed['proper_pose']==True,
          'Different physical pose at the signed embedded point')
    return dict(actual_pose=pose,measured_six_row_residual=measured,
                original_six_row_residual=allowed['constraint_residual'],
                retained_rows_source=reg['registration']['owner']['old_frame'],
                expanded_rows_raw=reg['registration']['frame']['A'])


def run(a):
    pair=ref(a.plan.resolve())
    check(pair[1]==a.plan_sha256,'Different request bytes')
    p=request(pair)
    core=module(CORE)
    FunctionType(core.profile.__code__,dict(core.profile.__globals__,HERE=HERE))()
    driver=module(DRIVER)
    mark=producer(pair,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
    check(mark['case']==os.environ['CASE'],'Different actual same-point command')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    save(a.out/MARK,mark)
    restore_previous(p,a,driver)
    deadline=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=deadline:
            raise TimeoutError('Same-point original F51 work retained at its last committed tile')
    record=dict(schema=SCHEMA,producer=mark,stage='restoring original material work',
                geometry=None,contact=None,sources={},face=None,adjacent_common_middle=None,
                stationary_all_rules=False,same_field_sources_and_grid_present=False,
                new_equilibria=0,accepted_displacement_updates=0)
    save(a.out/RESULT,record)
    with TemporaryDirectory(dir=a.grid_dir) as td:
        freezer=module(p['freezer'])
        manifest=signed(p['frozen_model'])
        frozen,_=freezer.freeze(Path(td),manifest)
        sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        for cls in (FreeShell,Contact,Experiment,Q151Geometry):
            file=Path(sys.modules[cls.__module__].__file__).resolve()
            check(file.parent==frozen and digest(file)==manifest['source_files_sha256']['scripts/'+file.name],
                  'Different frozen numerical source '+file.name)
        stage=module(STAGE)
        from contact_F15_30deg_fine_4f20805d import raw
        actual,arrays,anchors,prior,old=obtain_inputs(p,a,driver)
        gate,reg,base,retained,foot,modes=chart(a,p,stage,actual,arrays,prior,old)
        del arrays
        point=a.out/'point_measurements'
        point.mkdir(exist_ok=True)
        proof=signed(p['replay'])
        original=old['verified_primary']['receipt']
        check(proof['identity']==original['identity'] and proof['target']==original['raw_projected'] and
              proof['sequences']['z_x0_x1']['uninstrumented']['projected']==original['raw_projected'] and
              proof['sequences']['z_x0_x1']['uninstrumented']['projected_inf']==original['orthogonal_residual'] and
              [proof['x1'],raw(reg['d'])]==gate['accepted'],'Different verified original force')
        record['geometry']=dict(current=prior['geometry'],point=raw(reg['x']),retained=gate['accepted'],
                                modes=prior['geometry']['mode_member'],signed_material_owner=gate['cursor'])
        record['stage']='finishing original added-direction material work'
        save(a.out/RESULT,record)
        material=a.out/'F51'/'material'
        first=prior['incremental_work']['g5t8192']
        import numpy as np
        with np.load(material/'g5t8192_F51_added_work.npz',allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            check(4192<=m['done']<=4436 and m['owner']['frame']==reg['registration']['frame']['W'] and
                  (m['done']>4192 or raw(f['totals'])==first['raw']['totals']),'Different initial 4192 tile checkpoint')
        contact_data=None
        for tag in RULES:
            def calc():
                return stage.register_material_work(p['stage_request'],actual,reg,foot,tag,material,guard)
            g,rec,peaks=measured_middle(stage,reg,tag,material,calc)
            # The primary accumulator is committed before constructing the contact object.
            # Even a later contact-identity failure cannot discard these completed material components.
            record['latest_completed_material']=dict(rule=tag,source=rec)
            save(a.out/RESULT,record)
            if contact_data is None:
                guard()
                record['pose']=pose_at_point(stage,reg,old)
                contact_data=contact(stage,reg,base,retained,foot,anchors,proof)
            gc,history,e,torque,hand=contact_data
            result=projection_record(stage,reg,tag,actual,old,g,rec,modes,gc,history,e,torque,proof,point)
            result['observable_agreement']=dict(contact_energy=abs(e/1000-result['signed_field_observables']['contact_J']),
                                              upper_torque=abs(torque/1000-result['signed_field_observables']['drive_torque_Nm']))
            result['physical_response_verified']=(result['observable_agreement']['contact_energy']<2e-10 and
                                                  result['observable_agreement']['upper_torque']<2e-8)
            if not result['physical_response_verified']:
                result['stationary']=None
            record['sources'][tag]=result
            record['contact']=dict(original_replay=p['replay'],sequence=history,
                                   retained_contact_verified=(history[-1]['retained_contact_raw']==history[-1]['original_contact_raw']))
            if peaks is not None:
                fine=max(abs(peaks['minimum']),abs(peaks['maximum']))
                coarse=gate['current_4197']
                rel=abs(fine-coarse)/fine if fine else None
                record['adjacent_common_middle']=dict(rule=tag,quantity='middle_max_abs_strain',
                    coarse_4197=coarse,fine_4221=fine,relative_to_4221=rel,limit=.02,
                    threshold_satisfied=rel is not None and rel<=.02,
                    old_source_stationary=gate['current_g5_stationary'],new_source_stationary=result['stationary'],
                    observed_extrema=peaks)
            record['stage']='measured original same-point projection'
            save(a.out/RESULT,record)
            if result['stationary'] is not True:
                return 2
        guard()
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        grid=old['face']['receipt']['owner']['grid']
        check(grid==[96,512],'Different original face grid')
        v=read_level(reg['shell'],[('loaded',16,{'fingers':hand['fingers']},reg['x'],reg['d'])],*grid)[0]
        record['face']=dict(grid=grid,extrema=v['extrema'],envelope=envelope(v))
        record['stage']='all three original rules and original 96x512 face measured at the embedded point'
        record['stationary_all_rules']=True
        record['same_field_sources_and_grid_present']=True
        save(a.out/RESULT,record)
        return 0 if record['adjacent_common_middle']['threshold_satisfied'] else 2


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,required=True)
    args=cli.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'H060_same_point_stop.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4000:]))
        raise
    finally:
        if (args.out/MARK).is_file():
            save(args.out/INVENTORY,inventory(args.out))
