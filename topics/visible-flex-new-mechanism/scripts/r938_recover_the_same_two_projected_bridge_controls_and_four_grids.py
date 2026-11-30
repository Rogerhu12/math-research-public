"""Recover two registered meshes and the last written controls of the same two-bridge world."""
import json
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import aid


def member(archive,name):
    hits=[v for v in archive.namelist() if v.rsplit('/',1)[-1]==name]
    if len(hits)!=1:raise ValueError('missing unique '+name)
    return archive.read(hits[0])


def restore(path,receipt,z,c,x,patches,default_h,topology,world,material):
    expected=receipt['archive']
    data=path.read_bytes()
    if len(data)!=expected['size_in_bytes'] or 'sha256:'+sha256(data).hexdigest()!=expected['digest']:
        raise ValueError('different natural two-bridge artifact')
    with ZipFile(BytesIO(data)) as arc:
        state=json.loads(member(arc,'warped-projection-shell-state.json'))
        if (state['world']!=world or state['fixed_material']!=material or
            state['base_q']!=aid(z) or not np.array_equal(z,state['base_coefficients']) or
            not np.array_equal(c,state['correction']) or not np.array_equal(x,state['previous_polar'])
            or state['retained_patches']!=patches):
            raise ValueError('different physical source on the purported donor')
        h=np.asarray(state['warped_controls'],float)
        if h.shape!=default_h.shape or not np.isfinite(h).all():raise ValueError('invalid warped controls')
        last=state.get('retained_whole')
        info=dict(run=receipt['run'],archive=expected,source_world=world,
                  old_new_units=state.get('new_units'),old_exclusive_seconds=state.get('new_exclusive_seconds'),
                  old_working_updates=len(state['working_updates']),old_whole_comparison_steps=len(state['whole_accepted']),
                  stage=state.get('stage'),error=state.get('error'),control_identity=aid(h))
        if last is None:
            if state['working_updates'] or state['whole_accepted'] or not np.array_equal(h,default_h):
                raise ValueError('missing donor observations after a retained move')
            return h,None,topology,info
        old=dict(eta=np.array(last['eta'],float),rms=np.array(last['rms'],float),geometry=np.array(last['gates'],float),
                 rank=last['rank'],common_diameter=last['reference_diameter_bound'],k=last['spatial_mode'],sc=last['spatial_scale'])
        if (old['eta'].shape!=(4,) or old['rms'].shape!=(4,) or old['geometry'].size%4 or not all(
                np.isfinite(old[n]).all() for n in ('eta','rms','geometry'))):raise ValueError('missing four-grid source')
        grids=[]
        for i,b in enumerate(topology):
            with np.load(BytesIO(member(arc,'warped-projection-mesh-'+str(i)+'.npz')),allow_pickle=False) as m:
                for key,actual in [('base_q',z),('correction',c),('parent_polar',x),('warped_controls',h),
                                   ('faces',b['faces']),('labels',b['piece']),('t',b['t']),('phi',b['phi'])]:
                    if not np.array_equal(m[key],actual):raise ValueError('different '+key+' in donor grid '+str(i))
                P=m['vertices']
                if P.shape!=b['vertices'].shape or not np.isfinite(P).all():raise ValueError('invalid donor vertices')
                grids.append(dict(vertices=P,faces=m['faces'],piece=m['labels'],t=m['t'],phi=m['phi'],stats=state['retained_orbit'][i]))
        return h,old,grids,info


def prior_height(data,spec):
    if len(data)!=spec['bytes'] or sha256(data).hexdigest()!=spec['sha256']:
        raise ValueError('different cancelled vertical source')
    with ZipFile(BytesIO(data)) as arc:
        raw=member(arc,'vertical-section-shell-state.json')
        s=json.loads(raw);moves=s['working_updates']
        out=dict(archive=spec,member_sha256=sha256(raw).hexdigest(),retained_state_bytes=len(raw),
                 archive_files=[x.filename for x in arc.infolist() if not x.is_dir()],
                 last_persisted_stage=s['stage'],last_saved_units=s.get('new_units'),
                 last_saved_exclusive_seconds=s.get('new_exclusive_seconds'),
                 retained_working_steps=len(moves),original_comparison_steps=len(s['whole_accepted']),
                 retained_whole=s.get('retained_whole'),retained_height=aid(np.asarray(s['height'],float)),
                 retained_moves=[{k:v for k,v in m.items() if k!='whole'} for m in moves])
    print('R938_CANCELLED_VERTICAL_LAST_WRITTEN_STATE',json.dumps(out),flush=True)
    return out
