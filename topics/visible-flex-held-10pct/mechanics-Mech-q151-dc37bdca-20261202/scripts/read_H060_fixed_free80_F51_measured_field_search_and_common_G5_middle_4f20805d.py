"""Read the registered H060 F51 material search and same-field measurements from a completed physical ZIP."""
import argparse
from contextlib import contextmanager
from hashlib import sha256
import importlib
import json
from pathlib import Path, PurePosixPath
import re
from tempfile import SpooledTemporaryFile
from zipfile import ZipFile

import numpy as np
from contact_F15_30deg_fine_4f20805d import raw

BASE=Path(__file__).resolve().parents[1]
SCRIPT='contact_H060_fixed_free80_correct_the_F51_field_from_the_verified_common_G5_parent_4f20805d'
PHYSICAL=['scripts/'+SCRIPT+'.py','1b738e8e733c2d1d87adc8f6a0a045e7c567a93467c9c9a33de097c9e50981b7']
STAGE='642e676bbf3fc9a13886b62b7052dec7f7771001c28424345cc2226123976bd7'
GEOM='F51/geometry/'
MAT='F51/material/'
FIELD='F51/field/correct_8192/'
OUT='actual_H060_F51_field_search_and_common_middle.json'
RESTORE='restore_H060_F51_measured_search_and_field.json'
RULES=('g5t4096','g3t4096')
HEX=r'[0-9a-f]{64}'


def check(ok,why):
    if not ok:
        raise ValueError(why)


def encoded(v):
    return (json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def sig(v):
    return sha256(encoded(v)).hexdigest()


def ref(name,data):
    return dict(member=name,bytes=len(data),sha256=sha256(data).hexdigest())


def allowed(f):
    return bool(f['proper_pose'] and f['constraint_residual']<1e-7 and f['projected_inf']<=2e-5)


def field(f,x,d,op,tag):
    check((f['x_sha256'],f['d_sha256'],f['operator_identity'],f['source_rule'])==(x,d,op,tag)
          and f['projected_inf']>=0 and np.isfinite([f['projected_inf'],f['constraint_residual'],
                  f['total_potential_J']]).all(),'Different observed material field')
    return allowed(f)


class Archive:
    def __init__(self,z):
        self.z=z
        self.work={}
        names=z.namelist()
        check(len(names)==len(set(names)),'Duplicate physical archive member')
        self.names={n for n in names if not n.endswith('/')}
        for n in self.names:
            p=PurePosixPath(n)
            check(not p.is_absolute() and '..' not in p.parts and str(p)==n,'Invalid physical member name')
            if n.startswith('F51/'):
                check(p.suffix in ('.json','.npz') and (p.suffix!='.json' or z.getinfo(n).file_size<100000),
                      'Member cannot be restored by the signed F51 producer')



    def remember(self,n,r,m=None):
        if not n.startswith('F51/'):return
        item=dict(r)
        if m is not None and 'done' in m:
            owner=m.get('identity',m.get('owner'))
            check(type(m['done']) is int and m['done']>=0 and owner is not None and 'payload' in m,
                  'Different saved-work cursor registration')
            item['cursor']=dict(done=m['done'],owner=sig(owner),payload=sig(m['payload']))
        self.work[n]=item

    def catalog(self):
        for n in sorted(self.names):
            if not n.startswith('F51/') or n in self.work:continue
            if (n.endswith(('_F51_added_work.npz','_supplement_to_old_prefix.npz',
                            '/current_source_partial.npz')) or n in {FIELD+t+'_tiles.npz' for t in RULES}):
                with self.arrays(n):
                    pass
            else:
                h=sha256()
                with self.z.open(n) as src:
                    for blob in iter(lambda:src.read(1<<20),b''):h.update(blob)
                self.remember(n,dict(member=n,bytes=self.z.getinfo(n).file_size,sha256=h.hexdigest()))
        return self.work

    def doc(self,n):
        check(0<self.z.getinfo(n).file_size<100000,'Invalid registered JSON size')
        data=self.z.read(n)
        r=ref(n,data)
        self.remember(n,r)
        return json.loads(data),r

    @contextmanager
    def arrays(self,n):
        size=self.z.getinfo(n).file_size
        h=sha256()
        with SpooledTemporaryFile(max_size=2<<20) as tmp:
            with self.z.open(n) as src:
                for b in iter(lambda:src.read(1<<20),b''):
                    h.update(b)
                    tmp.write(b)
            check(tmp.tell()==size,'Different ZIP member size')
            tmp.seek(0)
            with np.load(tmp,allow_pickle=False) as f:
                m=json.loads(f['metadata'].item())
                r=dict(member=n,bytes=size,sha256=h.hexdigest())
                self.remember(n,r,m)
                yield f,m,r

    def packed(self,n):
        with self.arrays(n) as (f,m,r):
            v={k:f[k] for k in m['payload']}
            check(set(f.files)=={'metadata',*v} and m['payload']=={k:raw(a) for k,a in v.items()},
                  'Different saved array payload '+n)
        return v,m,r


class Pages:
    def __init__(self,folder,prefix='H060_F51_archive_records_'):
        self.folder=folder
        self.prefix=prefix
        self.rows=[]
        self.pages=[]
        self.bytes=0

    def add(self,value):
        size=len(encoded(value))
        if self.rows and self.bytes+size>75000:
            self.flush()
        self.rows.append(value)
        self.bytes+=size

    def flush(self):
        if not self.rows:
            return
        name=self.prefix+'%03d.json'%len(self.pages)
        b=encoded(self.rows)
        check(len(b)<100000,'Archive record page exceeds size limit')
        (self.folder/name).write_bytes(b)
        self.pages.append(ref(name,b))
        self.rows=[]
        self.bytes=0


def evidence(w,p,stage):
    registration=w.doc(p['registration_request'])
    before=w.doc(p['completed_4197_receipt'])
    reader=w.doc(p['completed_reader_request'])
    prev=w.module(p['verified_parent_worker'])
    rec=before['producer']
    arc=p['archive']
    check(before['verified_archive_read'] is True and before['archive']==reader['archive']==arc and
          [rec['entry'],rec['request'],rec['job']]==[reader['producer'],reader['producer_request'],reader['producer_job']]
          and rec['entry']==p['verified_parent_worker'] and
          prev.origin(rec['request'],arc['run_id'],arc['source_commit'],rec['run_attempt'])==rec,
          'Different verified original 4197 source')
    orig=w.doc(registration['accepted_447'])['current']
    check(before['accepted']==orig and orig['step']==1 and before['signed_447']==registration['accepted_447'],
          'Different committed 434 state')
    proof=before['verified_primary']
    primary=proof['receipt']
    identity=primary['identity']
    baseline=w.doc(registration['comparison_4185'])
    check(primary['original_primary_check_passed'] is True and primary['current']==[orig[k] for k in ('x','d','g')]
          and primary['raw_projected']==orig['projected_total'] and primary['origin']==rec and
          primary['primary_source']=='g5t8192' and primary['new_8192_material_tiles']==0 and
          primary['orthogonal_residual']==orig['field']['projected_inf'] and
          field(orig['field'],orig['x'],orig['d'],identity['operator'],'g5t8192') and
          identity['operator']==baseline['physical_owner'] and all(identity[k]==baseline['physical_frame'][k]
          for k in ('A','W','H0')),'Different original field or measured matrix signatures')
    c=before['cursors'][RULES[0]]
    measured=before['current_sources'][RULES[0]]
    ob=measured['observed']
    check(c['done']==c['total']==4436 and c['identity']['group']==dict(root=identity,accepted=orig['x'],check=RULES[0])
          and measured['stationary']==field(ob,orig['x'],orig['d'],identity['operator'],RULES[0]),
          'Different original complete common G5')
    peaks=ob['quadrature_strain_extrema']
    a=baseline['common_source_4185_to_4197']['middle_max_abs_strain']['retained']
    b=max(abs(peaks['middle_min']),abs(peaks['middle_max']))
    check(a==.0031234546695618997 and b>0 and abs(b-a)/b>.02,'Different original expansion trigger')
    gate=dict(archive=arc,readback=p['completed_4197_receipt'],cursor=c['member'],actual=ob['projected_inf'],
              current_g5_stationary=measured['stationary'],original_primary=proof['source'],
              accepted=[orig['x'],orig['d']],accepted_g=orig['g'],coarse_4185=a,current_4197=b,
              relative_to_4197=abs(b-a)/b,common_source=RULES[0],quantity='middle_max_abs_strain')
    stamp=dict(schema=stage.SCHEMA,plan=p['registration_request'],source=gate,old_frame=registration['native_frame'],
               native_capture=registration['native_capture'],phase_degrees=list(stage.ANGLES),old_raw=baseline['physical_frame'],
               patches=w.doc(registration['native_frame'])['owner']['patches'],old_4197_material_owner=c['member'])
    return before,gate,stamp


def registered_geometry(z,stage,stamp,pages):
    prefix=sig(stamp)
    geometry=[]
    actions=[]
    def piece(leaf,owner,shapes):
        arrays,m,r=z.packed(GEOM+leaf)
        check(m['owner']==owner and set(arrays)==set(shapes) and all(shape is None or arrays[k].shape==shape
              for k,shape in shapes.items()),'Different signed geometry checkpoint '+leaf)
        rec=dict(file=leaf,bytes=r['bytes'],sha256=r['sha256'],payload=m['payload'])
        pages.add(dict(kind='registered geometry',source=r,owner=owner,payload=m['payload']))
        return rec
    for i,deg in enumerate(stage.ANGLES):
        name='geometry_%02d.npz'%i
        if GEOM+name in z.names:
            check(len(geometry)==i,'Nonconsecutive measured phases')
            owner=dict(parent=prefix,kind='native_direct_phase',label='phase_'+format(deg,'g'))
            row=piece(name,owner,dict(extra=None,triangle=(28+i,),source_norm=(1,)))
            geometry.append(row)
            prefix=row['sha256']
    rows=None
    if GEOM+'geometric_rows.npz' in z.names:
        check(len(geometry)==24,'Geometric rows before all phases')
        rows=piece('geometric_rows.npz',dict(last=prefix,kind='appended_gauge_and_observables'),
                   dict(gauge=(6,24),observables=(2,24)))
    border=sig([sig(stamp),prefix,rows['sha256']]) if rows else None
    for i,j in enumerate(stage.J):
        leaf='natural_%02d.npz'%i
        if GEOM+leaf in z.names:
            check(border and len(actions)==i,'Nonconsecutive natural columns')
            actions.append(piece(leaf,dict(parent=border,kind='natural_H0_unit',row=int(j)),dict(column=(4227,))))
    nm=GEOM+'new_allowed_modes.npz'
    mode=None
    if nm in z.names:
        check(len(actions)==24,'Allowed modes before complete border')
        values,m,r=z.packed(nm)
        key=m['owner']
        check(key==dict(parent=border,borders=[v['sha256'] for v in actions],A=key['A']) and
              re.fullmatch(HEX,key['A']) and set(values)=={'modes','eigenvalues'} and
              values['modes'].shape==(4227,24) and values['eigenvalues'].shape==(24,),'Different allowed modes')
        mode=dict(file=nm[len(GEOM):],bytes=r['bytes'],sha256=r['sha256'],payload=m['payload'])
        pages.add(dict(kind='registered modes',source=r,owner=key,payload=m['payload']))
    result=dict(phase_count=len(geometry),natural_column_count=len(actions),mode_member=mode,record=None)
    name=GEOM+'H060_F51_geometry_and_natural_border.json'
    if name in z.names:
        g,r=z.doc(name)
        f=g['frame']
        check(mode and g['owner']==stamp and g['geometry']==geometry and g['geometric_rows']==rows and
              f['natural_actions']==actions and f['new_allowed_modes']==mode and key['A']==f['A'] and
              f['retained_indices']==raw(stage.I) and f['added_indices']==stage.J.tolist() and
              all(re.fullmatch(HEX,f[k]) for k in ('A','W','H0')) and g['travel']==stamp['source']['accepted'][1],
              'Different assembled F51 frame record')
        result.update(record=r,embedded_x=g['embedded_x'],travel=g['travel'],last_geometry=prefix,
                      parent_A_W_H0={k:stamp['old_raw'][k] for k in ('A','W','H0')},
                      new_A_W_H0={k:f[k] for k in ('A','W','H0')},full_matrices_stored=False)
    return result


def work_tables(z,p,prior,stage,g,pages):
    table={}
    for tag in ('g5t8192',*RULES):
        name=MAT+tag+'_F51_added_work.npz'
        if name not in z.names:
            check(name[:-4]+'.json' not in z.names,'Measured work without its accumulator')
            continue
        check(g['record'],'Source work before F51 geometry')
        v,m,r=z.packed(name)
        o=m['owner']
        old=prior['accepted']
        expected=dict(member='source434/accepted.npz',**old['member']) if tag=='g5t8192' else prior['cursors'][tag]['member']
        sr=prior['verified_primary']['receipt']['identity']['source'] if tag=='g5t8192' else prior['cursors'][tag]['identity']['source']
        check(o['kind']=='new_24_material_components_at_embedded_parent' and o['geometry']==g['last_geometry']
              and o['frame']==g['new_A_W_H0']['W'] and o['field']==old['x'] and o['embedded']==g['embedded_x']
              and o['readback']==p['completed_4197_receipt'] and o['retained_source']==expected and
              o['rule']==sr and o['travel']==old['d'] and set(v)=={'totals'} and v['totals'].shape==(26,)
              and type(m['done']) is int and 0<=m['done']<=o['schedule'] and o['rows_per_tile']>0,
              'Different embedded source work')
        if tag=='g5t8192':
            check(o['old_gradient']==old['g'],'Different retained primary shell force')
        else:
            check(prior['cursors'][tag]['done']==prior['cursors'][tag]['total']==o['schedule'],
                  'Different completed old source schedule')
        row=dict(member=r,done=m['done'],total=o['schedule'],raw=m['payload'],old_gradient=o['old_gradient'],
                 added_work=raw(v['totals'][:24]),complete_record=None)
        if name[:-4]+'.json' in z.names:
            rec,source=z.doc(name[:-4]+'.json')
            check(rec['owner']==o and rec['rule']==tag and rec['done']==m['done']==o['schedule'] and
                  (rec['source'],rec['source_bytes'],rec['sha256'])==(r['member'][len(MAT):],r['bytes'],r['sha256'])
                  and rec['retained_material_gradient']==o['old_gradient'] and rec['added_work']==row['added_work']
                  and rec['full_adjoint_audit_tiles']==m['audits'],'Different completed incremental work')
            row.update(complete_record=source,embedded_gradient=rec['embedded_gradient'])
        table[tag]=row
        pages.add(dict(kind='embedded directional work',rule=tag,**row))
    return table


def verify_identity(stage,p,prior,g,work,identity):
    m=identity['model']
    old=prior['verified_primary']['receipt']['identity']
    f=g['new_A_W_H0']
    obs=prior['accepted']
    op=dict(signed_model=sig(m),theta_radians=float(np.deg2rad(80.)).hex(),W=f['W'],A=f['A'],
            gap='fixed',end='free',penalty=256.,finger_stiffness=None)
    token=sha256(json.dumps(op,separators=(',',':'),sort_keys=True).encode()).hexdigest()
    check(m['schema']==p['schema'] and m['old_operator']==old['operator'] and m['angle_index']==16 and
          m['physical']==[4203,4227] and m['allowed']==[4197,4221] and
          m['geometry']==g['last_geometry'] and m['retained']==raw(stage.I) and m['added']==raw(stage.J)
          and m['registration']==identity['registration']==p['registration_request']
          and all(m[k]==identity[k]==f[k] for k in ('A','W','H0')) and identity['operator']==token!=old['operator']
          and identity['parent']==old['operator'] and identity['original_x']==g['embedded_x'] and
          identity['source']==old['source'] and identity['retained_source_kernel']==old['source_kernel'] and
          identity['source_kernel']==dict(p['implementations'])['scripts/contact_parent_stream_rule_4f20805d.py']
          and identity['embedded_source_member']==work['g5t8192']['member'] and
          identity['original_gradient']==work['g5t8192']['embedded_gradient'] and obs['d']==g['travel'],
          'Different expanded operator, embedded force or matrix signatures')
    return token


def accepted(z,name,expected,I,J,parent,work,identity=None):
    with z.arrays(name) as (f,m,r):
        check(set(f.files)=={'metadata','x','d','gradient'},'Different accepted array members')
        x,d,g=(f[k] for k in ('x','d','gradient'))
        ids=[raw(a) for a in (x,d,g)]
        check(x.shape==g.shape==(4227,) and d.shape==(2,) and not np.any(d) and
              ids==[m[k] for k in ('x','d','g')] and m['step']==expected and re.fullmatch(HEX,m['projected'])
              and np.isfinite([m['shell_Nmm']]).all() and (identity is None or m['identity']==identity),
              'Different saved accepted state')
        if expected==0:
            check(raw(x[I])==parent['x'] and not np.any(x[J]) and raw(d)==parent['d'] and
                  raw(g[I])==parent['g'] and raw(g[J])==work['g5t8192']['added_work'] and
                  raw(g)==work['g5t8192']['embedded_gradient'],'Different embedded 4197 field or actual 24 works')
    stationary=field(m['field'],m['x'],m['d'],m['identity']['operator'],'g5t8192')
    record=dict(step=expected,x=m['x'],d=m['d'],g=m['g'],field=m['field'],member=r['sha256'])
    return dict(pointer=record,source=r,projected=m['projected'],shell_Nmm=m['shell_Nmm'],stationary=stationary),m['identity']


def state_history(z,w,p,stage,prior,g,works,summary,pages):
    parents={}
    ident=None
    available={}
    for name in sorted(z.names):
        match=re.fullmatch(re.escape(FIELD)+r'history/accepted_(\d{4,})/(accepted\.(?:npz|json))',name)
        if match:
            available.setdefault(int(match[1]),{})[match[2]]=name
    orphan=None
    for i,names in sorted(available.items()):
        check(i==len(parents) and 'accepted.npz' in names,'Discontinuous retained F51 history')
        item,owner=accepted(z,names['accepted.npz'],i,stage.I,stage.J,prior['accepted'],works,ident)
        ident=owner
        if 'accepted.json' not in names:
            check(i==max(available),'Uncommitted state before a later committed node')
            orphan=item['source']
            break
        pointer,j=z.doc(names['accepted.json'])
        check(pointer==item['pointer'],'Different history commit pointer')
        item['commit']=j
        parents[i]=item
        pages.add(dict(kind='accepted',**item))
    if summary:
        if ident is None:
            ident=summary['identity']
        check(ident==summary['identity'],'Different summary and history frame')
    top={}
    if FIELD+'accepted.npz' in z.names:
        with z.arrays(FIELD+'accepted.npz') as (_,m,r):
            i=m['step']
        check(i in parents and r['sha256']==parents[i]['source']['sha256'],'Unmatched top-level accepted arrays')
        top.update(arrays=r,arrays_step=i)
    if FIELD+'accepted.json' in z.names:
        ptr,r=z.doc(FIELD+'accepted.json')
        i=ptr['step']
        check(i in parents and parents[i]['pointer']==ptr,'Unmatched top-level committed pointer')
        top.update(pointer=r,pointer_step=i)
    if ident:
        verify_identity(stage,p,prior,g,works,ident)
    current=parents[max(parents)] if parents else None
    top['matches_latest_commit']=bool(current and top.get('arrays_step')==top.get('pointer_step')==max(parents))
    return parents,ident,top,orphan




def shell_values(energy,area,lo,hi):
    return dict(membrane_J=float(energy[0]/1000),bending_J=float(energy[1]/1000),
                shell_J=float((energy[0]+energy[1])/1000),min_area_ratio=float(area),
                quadrature_strain_extrema={name+suffix:float(arr[k]) for k,name in enumerate(
                    ('middle','exterior','interior')) for suffix,arr in (('_min',lo),('_max',hi))})


def file_cursors(z,p,prior,ident,g,works,pages):
    """Validate stored totals and their owners; no tile is evaluated."""
    active={}
    independent={}
    lifted={}
    tag0='g5t8192'
    for name in sorted(z.names):
        match=re.fullmatch(re.escape(FIELD)+r'trial_(\d+)_(\d+)/independent/g5t8192/current_source_partial\.npz',name)
        if match:
            check(ident is not None and 0<=int(match[2])<13,'Unexpected full source cursor')
            a,m,r=z.packed(name)
            k=m['identity'];s=k['origin']
            check(k['model']==s['model']==ident['operator'] and s['index']==16 and s['x']==g['embedded_x']
                  and s['d']==g['travel'] and s['parent']==prior['accepted']['x'] and
                  s['donor']==prior['accepted']['member']['sha256'] and
                  s['old_pressure_origin']==prior['verified_primary']['receipt']['identity']['origin'] and
                  k['rule']==ident['source'] and k['kernel']==ident['source_kernel'] and k['physical']==4227
                  and re.fullmatch(HEX,k['x']) and k['d']==g['travel'] and type(m['done']) is int and
                  0<=m['done']<=k['tiles'] and k['rows']>0 and
                  {n:v.shape for n,v in a.items()}==dict(energy=(2,),gradient=(4227,),area=(1,),peaks=(3,2)),
                  'Different actual F51 trial source')
            row=dict(i=int(match[1]),j=int(match[2]),point=[k['x'],k['d']],alpha=2.**-int(match[2]),
                     done=m['done'],total=k['tiles'],remaining=k['tiles']-m['done'],member=r,payload=m['payload'])
            if row['remaining']==0 and np.isfinite(a['energy']).all() and np.isfinite(a['area']).all() and np.isfinite(a['peaks']).all():
                row['shell']=shell_values(a['energy'],a['area'][0],a['peaks'][:,0],a['peaks'][:,1])
            active[name]=row
            pages.add(dict(kind='trial material',**row))
            continue
        tag=next((t for t in RULES if name==FIELD+t+'_tiles.npz'),None)
        if tag:
            a,m,r=z.packed(name)
            k=m['identity'];grp=k['group']
            check(ident is not None and grp==dict(root=ident,accepted=grp['accepted'],check=tag) and
                  k['state_sha256']==[grp['accepted']] and k['scalar']==ident['source_kernel'] and
                  (k['source']['kind'],k['source']['order'],k['source']['nt'])==('source',int(tag[1]),4096)
                  and k['material_rows_per_tile']>0 and type(m['done']) is int and
                  0<=m['done']<=k['schedule_length'] and {n:v.shape for n,v in a.items()}==
                  dict(U=(1,2),G=(1,4227),area=(1,),lo=(1,3),hi=(1,3),valid=(1,)),
                  'Different independent material cursor')
            independent[tag]=dict(point=grp['accepted'],done=m['done'],total=k['schedule_length'],member=r,
                                  valid=bool(a['valid'][0]),payload=m['payload'],rule=k['source'])
            if m['done']==k['schedule_length'] and a['valid'][0]:
                independent[tag]['shell']=shell_values(a['U'][0],a['area'][0],a['lo'][0],a['hi'][0])
            pages.add(dict(kind='independent material',rule_name=tag,**independent[tag]))
            continue
        tag=next((t for t in RULES if name==MAT+t+'_supplement_to_old_prefix.npz'),None)
        if tag:
            a,m,r=z.packed(name)
            k=m['identity'];c=prior['cursors'][tag]
            nxt=dict(c['identity'],group=dict(root=ident,accepted=g['embedded_x'],check=tag),
                     state_sha256=[g['embedded_x']])
            check(k==dict(kind='F51 new work on measured 4197 prefix',old=c['member'],next=nxt) and
                  type(m['done']) is int and 0<=m['done']<=c['done'] and
                  set(a)=={'added_work_probe_and_energy'} and a['added_work_probe_and_energy'].shape==(26,),
                  'Different new directional work on previously measured prefix')
            lifted[tag]=dict(member=r,done=m['done'],old_prefix_total=c['done'],source=c['member'],
                             added_work=raw(a['added_work_probe_and_energy'][:24]))
            pages.add(dict(kind='lifted prefix work',rule_name=tag,**lifted[tag]))
    for tag in RULES:
        name=MAT+tag+'_lifted_prefix.json'
        if name not in z.names:
            continue
        rec,r=z.doc(name)
        l=lifted[tag]; c=independent[tag]; old=prior['cursors'][tag]
        expected=dict(kind='F51 new work on measured 4197 prefix',old=old['member'],
                      next=dict(old['identity'],group=dict(root=ident,accepted=g['embedded_x'],check=tag),
                                state_sha256=[g['embedded_x']]))
        check(rec['previous']==old['member'] and rec['tiles']==l['done']==l['old_prefix_total']<=c['done']
              and rec['new']==expected and rec['added_work']==l['added_work'] and re.fullmatch(HEX,rec['old_gradient'])
              and re.fullmatch(HEX,rec['new_checkpoint']) and
              (c['done']!=l['done'] or c['member']['sha256']==rec['new_checkpoint']),
              'Different lifted-prefix receipt or later check point')
        l['completion_record']=r
    return active,independent,lifted


def measured_search(z,ident,parents,works,cursors,pages):
    if not ident:
        check(not parents and not cursors,'Search work without a registered field')
    proposals={}
    accepted_trials={}
    decisions={}
    secants={}
    def observed_material(cache,x,f):
        check(cache['x']==x,'Different trial material owner')
        kind=cache['kind']
        if kind=='registered embedded source':
            check(x==ident['original_x'] and cache['gradient']==ident['original_gradient'] and
                  cache['material_work']==ident['embedded_source_member']==works['g5t8192']['member'],
                  'Different embedded material receipt')
            if f:
                check(all(f[k]==parents[0]['pointer']['field'][k] for k in
                          ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')),
                      'Different material observations at the repeated embedded point')
        elif kind=='full scalar source' or (kind=='rejected scalar field' and 'relative_path' in cache):
            c=cursors[FIELD+cache['relative_path']]
            check(c['point'][0]==x and [cache['bytes'],cache['sha256']]==[c['member']['bytes'],c['member']['sha256']],
                  'Different measured trial material file')
            if kind=='full scalar source':
                check(c['remaining']==0 and cache['rule']=='g5t8192' and cache['gradient']==c['payload']['gradient']
                      and 'shell' in c and f and all(f[k]==v for k,v in c['shell'].items()),
                      'Incomplete or inconsistent full trial measurement')
        else:
            check(kind=='rejected scalar field' and set(cache)=={'kind','x'},'Different failed-trial source')
    for name in sorted(z.names):
        m=re.fullmatch(re.escape(FIELD)+r'proposal_(\d+)\.npz',name)
        if not m:
            continue
        i=int(m[1]);p=parents[i];v,meta,r=z.packed(name);k=meta['identity']
        check(k==dict(root=ident,parent_x=p['pointer']['x'],parent_d=p['pointer']['d'],projected=p['projected'],
              energy_Nmm=k['energy_Nmm'],iteration=i) and k['energy_Nmm']/1000==p['pointer']['field']['total_potential_J']
              and set(v)=={'step'} and v['step'].shape==(4221,) and np.isfinite(v['step']).all()
              and re.fullmatch(HEX,meta['active_set']) and np.isfinite(meta['shift']),'Different measured search direction')
        proposals[i]=dict(i=i,parent=[k['parent_x'],k['parent_d']],projected=k['projected'],energy_Nmm=k['energy_Nmm'],
                          delta=meta['payload']['step'],shift=meta['shift'],active_set=meta['active_set'],member=r)
        pages.add(dict(kind='proposal',**proposals[i]))
    for name in sorted(z.names):
        m=re.fullmatch(re.escape(FIELD)+r'trial_(\d+)_(\d+)\.json',name)
        if not m:
            continue
        i,j=map(int,m.groups())
        check(i in proposals and 0<=j<13,'Trial without its actual proposal')
        v,r=z.doc(name)
        x,d=v['x'],v['d']
        check(v['alpha']==2.**-j and d==parents[i]['pointer']['d'] and re.fullmatch(HEX,x)
              and isinstance(v['accepted'],bool),'Different signed material trial')
        f=v['field']
        observed_material(v['source_cache'],x,f)
        if f:
            field(f,x,d,ident['operator'],'g5t8192')
            check(v['source_cache']['kind']!='rejected scalar field','Failed source has a measured trial field')
        else:
            check(v['source_cache']['kind']=='rejected scalar field' and v['accepted'] is False,'Unmeasured accepted trial')
        if v['accepted']:
            check(i not in accepted_trials and f and f['proper_pose'] and f['constraint_residual']<1e-7 and
                  v['slope_Nmm']<0,'Inconsistent signed Armijo acceptance')
            accepted_trials[i]=(j,v)
        row=dict(i=i,j=j,point=[x,d],alpha=v['alpha'],slope_Nmm=v['slope_Nmm'],accepted=v['accepted'],
                 observed_projected_inf=f['projected_inf'] if f else None,
                 potential_J=f['total_potential_J'] if f else None,source_cache=v['source_cache'],member=r)
        decisions[i,j]=row
        pages.add(dict(kind='measured trial decision',**row))
    for name in sorted(z.names):
        match=re.fullmatch(re.escape(FIELD)+r'accepted_secant_(\d+)\.npz',name)
        if not match:
            continue
        i=int(match[1]);j,decision=accepted_trials[i]
        v,m,r=z.packed(name)
        with z.arrays(proposals[i]['member']['member']) as (pf,_,__):
            scaled=raw(decision['alpha']*pf['step'])
        check(m['identity']==dict(root=ident,index=i) and m['old_x']==parents[i]['pointer']['x']
              and m['new_x']==decision['x'] and set(v)=={'v','shell_gradient_difference'}
              and v['v'].shape==v['shell_gradient_difference'].shape==(4221,) and m['payload']['v']==scaled
              and np.isfinite(v['shell_gradient_difference']).all(),'Different accepted F51 s/y pair')
        secants[i]=dict(i=i,j=j,old_x=m['old_x'],new_x=m['new_x'],s=m['payload']['v'],
                        shell_y=m['payload']['shell_gradient_difference'],member=r)
        pages.add(dict(kind='accepted shell secant',**secants[i]))
    for i in range(1,len(parents)):
        check(i-1 in secants and accepted_trials[i-1][1]['field']==parents[i]['pointer']['field']
              and secants[i-1]['new_x']==parents[i]['pointer']['x'] and
              parents[i]['pointer']['g']==accepted_trials[i-1][1]['source_cache']['gradient'],
              'Missing signed source for accepted F51 update')
        parents[i]['step_secant']=secants[i-1]
    for i in proposals:
        js=sorted(j for it,j in decisions if it==i)
        check(js==list(range(len(js))) and (i not in accepted_trials or js[-1]==accepted_trials[i][0]),
              'Discontinuous original candidate decisions')
    for c in cursors.values():
        i,j=c['i'],c['j']
        check(i in proposals,'Trial cursor without its measured direction')
        if (i,j) in decisions:
            check(c['point']==decisions[i,j]['point'],'Trial checkpoint and decision disagree')
    if not parents:
        return None
    i=max(parents)
    if i not in proposals:
        return dict(i=i,direction=None,trials=[],pending_material=[],accepted_pair_count=len(secants))
    return dict(i=i,direction=proposals[i],trials=[decisions[k] for k in sorted(decisions) if k[0]==i],
                pending_material=[c for c in cursors.values() if c['i']==i and (i,c['j']) not in decisions],
                accepted_pair_count=len(secants),accepted_decision_without_next_commit=i in accepted_trials)


def actual_results(z,w,prior,gate,ident,parents,works,independent,summary,geom):
    result=dict(current_sources={},face=None,face_source=None,response=None,
                primary_stationary=None,all_three_source_residuals_within_gate=None,
                same_field_sources_and_grid_present=False,adjacent_common_middle=None)
    current=parents[max(parents)] if parents else None
    if summary:
        initial=summary['initial']
        check(summary['schema']==w.SCHEMA and summary['old_4197']==gate and summary['controller']==ident['model']
              and summary['original_4197_projected']==prior['accepted']['projected_total']
              and summary['retained_source']==prior['accepted']['g'] and summary['inherited_4197_secant_count']==0
              and summary['expanded_allowed']==field(initial,geom['embedded_x'],geom['travel'],ident['operator'],'g5t8192')
              and len(summary['added_projected_Nmm'])==24 and summary['added_work']==works['g5t8192']['added_work']
              and summary['initial_new_material_work']==works['g5t8192']['member']['sha256'],'Different measured expanded parent')
        if 0 in parents:
            check(initial==parents[0]['pointer']['field'] and summary['expanded_projected']==parents[0]['projected'],
                  'Different step-zero projected source')
    report=None
    if FIELD+'response.json' in z.names:
        report,r=z.doc(FIELD+'response.json')
        match=[v for v in parents.values() if v['source']['sha256']==report['iterate_sha256']]
        check(len(match)==1 and report['field']==match[0]['pointer']['field'] and
              (report['x'],report['d'],report['source'],report['stationary'])==
              (match[0]['pointer']['x'],match[0]['pointer']['d'],'g5t8192',match[0]['stationary']),
              'Different primary response or accepted array')
        result['response']=r
        result['response_matches_current']=(match[0] is current)
    if not current:
        check(report is None,'Response without a committed history')
        return result
    ptr=current['pointer']
    x,d,op=ptr['x'],ptr['d'],ident['operator']
    result['primary_stationary']=current['stationary']
    result['current_sources']['g5t8192']=dict(observed=ptr['field'],stationary=current['stationary'],source=current['source'])
    if report is not None and result['response_matches_current']:
        for tag in RULES:
            if tag not in report:
                continue
            value=report[tag]
            observed=value['observed']
            check(value['stationary']==field(observed,x,d,op,tag),'Different independent residual decision')
            c=independent.get(tag)
            if c and c['point']==x:
                check(c['done']==c['total'] and c['valid'],'Incomplete independent source for observed field')
                check(all(observed[k]==v for k,v in c['shell'].items()),'Different independent material totals')
                source=c['member']
            else:
                rec=works[tag]
                check(x==geom['embedded_x'] and rec['complete_record'] and rec['done']==rec['total'],
                      'Missing old-plus-24 source measurement')
                old=prior['current_sources'][tag]['observed']
                check(all(observed[k]==old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio',
                                                        'quadrature_strain_extrema')),
                      'Different retained independent material values')
                source=rec['member']
            result['current_sources'][tag]=dict(observed=observed,stationary=value['stationary'],source=source,
                                               reported_in=result['response'])
    # The face checkpoint can be committed just before the final response update.
    name=FIELD+'face_'+x+'_'+d+'.json'
    if name in z.names:
        v,r=z.doc(name)
        face=v['face']
        check(v['owner']==dict(operator=op,x=x,d=d,step=ptr['member'],index=16,grid=[96,512])
              and face['grid']==[96,512] and set(face)=={'grid','extrema','envelope'} and
              sha256(json.dumps(face,separators=(',',':'),sort_keys=True,allow_nan=False).encode()).hexdigest()==v['face_sha256'],
              'Different current face or checkpoint owner')
        result['face']=face
        result['face_source']=r
    if report is not None and result['response_matches_current'] and 'face' in report:
        rr=result['face_source']
        check(rr and report['face']==result['face'] and report['face_source']==
              dict(file=Path(name).name,bytes=rr['bytes'],sha256=rr['sha256']),'Different reported face')
    src=result['current_sources']
    if RULES[0] in src:
        v=src[RULES[0]]['observed']['quadrature_strain_extrema']
        fine=max(abs(v['middle_min']),abs(v['middle_max']))
        coarse=gate['current_4197']
        rel=abs(fine-coarse)/fine if fine else None
        result['adjacent_common_middle']=dict(rule=RULES[0],quantity='middle_max_abs_strain',coarse_4197=coarse,
            fine_4221=fine,relative_to_4221=rel,limit=.02,threshold_satisfied=rel is not None and rel<=.02,
            old_source_stationary=gate['current_g5_stationary'],new_source_stationary=src[RULES[0]]['stationary'])
    if len(src)==3:
        result['all_three_source_residuals_within_gate']=all(v['stationary'] for v in src.values())
    result['same_field_sources_and_grid_present']=len(src)==3 and result['face'] is not None
    if summary and 'primary' in summary:
        check(report and result['response_matches_current'] and summary['primary']==ptr['field'] and
              summary['accepted_sha256']==ptr['member'] and summary['primary_stationary']==current['stationary'] and
              summary['source_results']=={tag:report[tag] for tag in RULES if tag in report} and
              summary['face']==report.get('face') and summary['adjacent_common_middle']==result['adjacent_common_middle']
              and summary['all_three_source_residuals_within_gate']==bool(len(src)==3 and all(v['stationary'] for v in src.values()))
              and summary['same_field_sources_and_grid_present']==result['same_field_sources_and_grid_present'],
              'Different final wrapper summary')
    return result


def chain_at(parents,count):
    value='0'*64
    for i in range(count):
        item=parents[i]
        value=sig([value,i,item['source'],item['commit'],item['projected'],
                   item['step_secant']['member'] if i else None])
    return value




def previous_receipt(w,p,q):
    prev=q.get('previous_readback')
    if not prev:
        check(p['continued'] is None,'A continued run requires a verified previous F51 readback')
        return None
    r=w.doc(prev)
    link=p['continued']
    check(link and r['verified_archive_read'] is True and r['continued']==link and r['archive']==link['archive'] and
          r['producer']['entry']==PHYSICAL and r['physical_job']==link['job'] and r['physical_request']==link['request'],
          'Different previous F51 restoration receipt')
    return r


def old_catalog(w,prior,previous_ref,folder):
    cat=prior.get('saved_work_catalog')
    if cat:
        source=Path(previous_ref[0]).parent
        rows={}
        for part in cat['pages']:
            leaf=part['member']
            check(PurePosixPath(leaf).name==leaf and re.fullmatch(r'H060_F51_saved_work_\d+\.json',leaf),
                  'Invalid previous saved-work page')
            path=BASE/source/leaf
            if not path.is_file():break
            data=path.read_bytes()
            check(ref(leaf,data)==part,'Different previously registered saved-work page')
            for item in json.loads(data):
                n=item['member']
                check(n.startswith('F51/') and n not in rows,'Duplicate previous saved-work member')
                rows[n]=item
        else:
            check(len(rows)==cat['count'] and sig([rows[n] for n in sorted(rows)])==cat['sha256'],
                  'Different previous saved-work catalog')
            return rows
    # Older readers and compact publications may lack pages. Use the exact previous
    # physical archive; hashed source files only, with no call into a physical routine.
    arc=prior['archive']
    path=folder/'previous_F51_physical.zip'
    w.checked_archive(arc,path)
    with ZipFile(path) as physical:
        z=Archive(physical)
        declaration,_=z.doc(w.ORIGIN)
        check(declaration==prior['producer'],'Different previous F51 physical marker')
        rows=z.catalog()
    if cat:
        check(len(rows)==cat['count'] and sig([rows[n] for n in sorted(rows)])==cat['sha256'],
              'Different fallback physical catalog')
    return rows


def preserve_previous(before,current,prior,pages):
    losses={}
    for name,was in before.items():
        now=current.get(name)
        why=None
        if now is None:
            why='missing member'
        elif 'cursor' in was:
            a,b=was['cursor'],now.get('cursor')
            if not b or a['owner']!=b['owner']:
                why='changed cursor owner'
            elif b['done']<a['done']:
                why='regressed cursor'
            elif a['done']==b['done'] and a['payload']!=b['payload']:
                why='changed payload at the same cursor'
        elif was!=now:
            # These existing names can be rewritten by V2. Their current
            # owner, state or source is verified in the ordinary archive parser.
            mutable={FIELD+k for k in ('accepted.npz','accepted.json','response.json','search_source.json')}
            mutable|={MAT+t+'_F51_added_work.json' for t in ('g5t8192',*RULES)}
            orphan=prior.get('uncommitted_history_npz')
            if orphan:mutable.add(orphan['member'])
            if name not in mutable:
                why='changed retained member'
        if why:
            losses[why]=losses.get(why,0)+1
            pages.add(dict(kind='previous work coverage difference',reason=why,previous=was,current=now))
    return dict(previous_members=len(before),current_members=len(current),differences=losses,preserved=not losses)


def read_physical(z,w,stage,q,p,rec,prior,gate,stamp,pages,out,prior_f51,folder):
    actual_mark=None
    if w.ORIGIN in z.names:
        actual_mark,j=z.doc(w.ORIGIN)
        check(actual_mark==rec,'Different actual F51 producer marker')
        out['producer_marker']=j
    name='H060_F51_search_stop.json'
    if name in z.names:
        stop,j=z.doc(name)
        check(all(isinstance(stop[k],str) for k in ('type','error','trace')),'Different F51 stop record')
        out['stop']=dict(receipt=stop,source=j)
    if actual_mark is None:
        check(not any(n.startswith('F51/') or n==w.SUMMARY for n in z.names),'F51 numerical work without an outer marker')
        out.update(stage='physical archive before the F51 producer marker',current=None,continued=None)
        return
    geom=registered_geometry(z,stage,stamp,pages)
    works=work_tables(z,p,prior,stage,geom,pages)
    summary=None
    if w.SUMMARY in z.names:
        summary,out['producer_summary']=z.doc(w.SUMMARY)
    parents,ident,top,orphan=state_history(z,w,p,stage,prior,geom,works,summary,pages)
    if ident:
        check(ident['model']['patches']==stamp['patches'],'Different retained contact footprints')
    cursors,independent,lifted=file_cursors(z,p,prior,ident,geom,works,pages)
    active=measured_search(z,ident,parents,works,cursors,pages)
    measured=actual_results(z,w,prior,gate,ident,parents,works,independent,summary,geom)
    out.update(measured)
    current=parents[max(parents)] if parents else None
    count=len(parents)
    out.update(stage=(summary['stage'] if summary else 'received saved F51 work'),
               trigger=gate,geometry=geom,expanded_identity=ident,current=current,
               initial_projected_source=summary['expanded_projected'] if summary else None,
               accepted_nodes=count,accepted_updates=max(0,count-1),accepted_chain_sha256=chain_at(parents,count),
               pointer=top,uncommitted_history_npz=orphan,current_search=active,incremental_work=works,
               independent_cursors=independent,lifted_prefix_cursors=lifted,previous_prefix_verified=None,
               projected_vector_stored=False,secant_y_verification='stored shell-gradient difference payload and signed endpoints')
    catalog=z.catalog()
    catalog_rows=[catalog[n] for n in sorted(catalog)]
    parts=Pages(pages.folder,'H060_F51_saved_work_')
    for row in catalog_rows:parts.add(row)
    parts.flush()
    out['saved_work_catalog']=dict(count=len(catalog),sha256=sig(catalog_rows),pages=parts.pages)
    out['previous_work_coverage']=None
    if prior_f51 is not None:
        before=old_catalog(w,prior_f51,q['previous_readback'],folder)
        out['previous_work_coverage']=preserve_previous(before,catalog,prior_f51,pages)
        n=prior_f51['accepted_nodes']
        if n<=count:
            check(chain_at(parents,n)==prior_f51['accepted_chain_sha256'],'Changed committed F51 history prefix')
            out['previous_prefix_verified']=True
        else:
            out['previous_prefix_verified']=False
    work_present=bool(geom['phase_count'] or works or parents or cursors or independent or lifted)
    covered=out['previous_work_coverage'] is None or out['previous_work_coverage']['preserved']
    out['continued']=dict(archive=q['archive'],request=q['producer_request'],job=q['producer_job']) \
        if work_present and covered and out['previous_prefix_verified'] is not False else None
    if out['continued'] is not None:
        out.pop('previous_archive_to_retain',None)
        out.pop('previous_readback_to_retain',None)


def run(a):
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as files
    q=json.loads(a.plan.read_bytes())
    check(sha256(a.plan.read_bytes()).hexdigest()==a.plan_sha256 and q['producer']==PHYSICAL and
          q['schema']=='q151-H060-F51-archive-reader-v1' and q['archive'] and q['producer_request'] and
          q['producer_job'],'A real F51 archive, job and request are required')
    check(sha256((BASE/PHYSICAL[0]).read_bytes()).hexdigest()==PHYSICAL[1],'Different F51 source')
    w=importlib.import_module(SCRIPT)
    check(Path(w.__file__).resolve()==(BASE/PHYSICAL[0]).resolve(),'Different loaded F51 source')
    p=w.request(q['producer_request'])
    check(p['continued'] is None or q.get('previous_readback'),
          'A continued physical run requires its previous verified F51 readback')
    check(p['registration_worker']==q['registration_worker'] and p['registration_worker'][1]==STAGE
          and p['registration_template']==q['registration_template'] and
          q['registration_template'][1]=='34e6c393686f0288dc09b3d30cc221d02dad1be01f9327a84b7a893b5a05c937',
          'Different bound geometry/source request')
    stage=w.module(p['registration_worker'])
    arc=q['archive']
    job=files.recover.metadata('/actions/jobs/'+str(arc['job_id']))
    steps=[step for step in job['steps'] if step['name']=='Run the requested shell calculation']
    check(job['id']==arc['job_id'] and job['run_id']==arc['run_id'] and job['head_sha']==arc['source_commit']
          and len(steps)==1 and steps[0]['status']=='completed','Different real physical job or solver step')
    name=re.fullmatch('q151-extension-'+str(arc['run_id'])+r'-(\d+)-'+re.escape(job['name']),arc['archive_name'])
    check(name,'Different physical archive name')
    attempt=int(name[1])
    check(job.get('run_attempt',attempt)==attempt,'Different physical run attempt')
    rec=w.producer(q['producer_request'],arc['run_id'],arc['source_commit'],attempt)
    check(rec['job']==q['producer_job'] and rec['case']==job['name'] and rec['entry']==PHYSICAL,
          'Different physical request, job or complete arguments')
    prior,gate,stamp=evidence(w,p,stage)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    archive=a.grid_dir/'actual_F51_physical.zip'
    w.checked_archive(arc,archive)
    pages=Pages(a.out)
    out=dict(schema=q['schema'],archive=arc,producer=rec,reader_request=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256],
             physical_request=q['producer_request'],physical_job=q['producer_job'],stage1_request=p['registration_request'],
             prior_4197_readback=p['completed_4197_receipt'],physical_solver_step=steps[0]['conclusion'],
             producer_marker=None,stop=None,verified_archive_read=False,continued=None,new_integrations=0,new_equilibria=0)
    prior_f51=previous_receipt(w,p,q)
    if prior_f51 is not None:
        out.update(previous_archive_to_retain=p['continued'],previous_readback_to_retain=q['previous_readback'])
    try:
        with ZipFile(archive) as physical:
            read_physical(Archive(physical),w,stage,q,p,rec,prior,gate,stamp,pages,out,prior_f51,a.grid_dir)
        pages.flush()
        out.update(verified_archive_read=True,record_pages=pages.pages)
        if out['continued'] is not None:
            # These are precisely the three fields consumed by the V2 restore_work().
            w.save(a.out/RESTORE,out['continued'])
            out['restore_record']=ref(RESTORE,(a.out/RESTORE).read_bytes())
        w.save(a.out/OUT,out)
    except Exception as err:
        (a.out/RESTORE).unlink(missing_ok=True)
        if prior_f51 is not None:
            out.update(previous_archive_to_retain=p['continued'],previous_readback_to_retain=q['previous_readback'])
        pages.flush()
        out.update(verified_archive_read=False,continued=None,read_error=type(err).__name__+': '+str(err),
                   record_pages=pages.pages)
        w.save(a.out/OUT,out)
        raise


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
