"""Verify moving F51 states, original-coordinate force bounds, and authentic material-work checkpoints."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from math import fsum
import os
from pathlib import Path
import re
import traceback
from zipfile import ZipFile

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

BASE=io.BASE
HERE=Path(__file__).resolve()
ACTUAL='actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json'
RESTORE='restore_H060_mobile_F51_accepted_fields_and_compensated_material_work.json'


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


class Archive:
    def __init__(self,z):
        self.z=z
        self.names=set(z.namelist())
        io.require(len(self.names)==len(z.namelist()),'Duplicate physical ZIP member')
        self.read={}
        for n in self.names:
            io.safe(n.rstrip('/'))

    def data(self,n):
        item=self.z.getinfo(n)
        cap=100000 if n.endswith('.json') else 5000000
        io.require(item.file_size<cap,'Oversized generated work '+n)
        data=self.z.read(item)
        self.read[n]=[n,len(data),sha256(data).hexdigest()]
        return data

    def doc(self,n):
        return json.loads(self.data(n))

    def npz(self,n):
        with np.load(BytesIO(self.data(n)),allow_pickle=False) as arr:
            return {k:arr[k].copy() for k in arr.files}

    def checked(self,root,row):
        name,n,h,rx,shape=row
        values=self.npz(root+name)['values']
        io.require(self.read[root+name][1:]==[n,h] and raw(values)==rx and list(values.shape)==shape,
                   'Different coordinate payload '+name)
        return values


def retained_archives(b,p):
    out={}
    for label,reg in p['archives'].items():
        root='physical_inputs/'+str(reg['archive_id'])+'/'
        index=root+'index.json'
        if index not in b.names:
            out[label]=dict(complete=False,source=reg)
            continue
        item=b.doc(index)
        io.require(item['source']==reg,'Different original ZIP source')
        h=sha256()
        total=0
        for i,row in enumerate(item['parts']):
            name,n,file_sha,offset,payload_sha=row
            io.require(name=='%04d.npz'%i and offset==total,'Nonconsecutive archive bytes')
            v=b.npz(root+name)['archive_bytes']
            io.require(b.read[root+name][1:]==[n,file_sha] and v.dtype==np.uint8 and
                       v.shape==(min(io.CHUNK,reg['archive_bytes']-total),) and raw(v)==payload_sha,
                       'Different ZIP-byte container')
            h.update(v.tobytes())
            total+=len(v)
        io.require(total==reg['archive_bytes'] and h.hexdigest()==reg['archive_sha256'],
                   'Different complete preserved archive')
        acquisition=item['actual_acquisition']
        io.require(acquisition['original_zip_bytes_verified'] is True,'Missing full ZIP verification')
        if acquisition['delivery']=='reconstructed_from_signed_backup_chunks':
            bind=p['preserved'][label]
            io.require(acquisition['actual_container_verified'] is True and acquisition['backup']==bind['backup'] and
                       acquisition['backup_receipt']==bind['receipt'],'Different backup/receipt delivery')
        out[label]=dict(complete=True,source=reg,index=b.read[index],parts=len(item['parts']),
                        delivery=acquisition['delivery'])
    return out


def read_anchor_record(b,tag):
    seen=getattr(b,'anchor_records',set())
    if tag in seen:
        return
    root='search/contact_anchors/'
    name=root+'bands_'+tag+'.json'
    bands=b.doc(name)
    io.require(b.read[name][2]==tag and len(bands)>0,'Different physical contact history')
    checked=getattr(b,'anchor_columns',set())
    for pair in bands:
        io.require(len(pair)==2,'Different stored band shape')
        for ix,h in pair:
            path=root+io.safe(ix).as_posix()
            if (path,h) in checked:
                continue
            m=b.doc(path)
            io.require(b.read[path][2]==h and ix==m['raw']+'.json','Different saved contact array')
            digest=sha256()
            c=0
            for n,size,d,rs,start,count in m['parts']:
                leaf=root+io.safe(n).as_posix()
                arr=b.npz(leaf)['values']
                io.require(b.read[leaf][1:]==[size,d] and arr.shape==(count,) and arr.dtype.str==m['dtype']
                           and raw(arr)==rs and c==start,'Different original contact rows')
                digest.update(np.ascontiguousarray(arr).tobytes())
                c+=count
            io.require(c==int(np.prod(m['shape'])) and digest.hexdigest()==m['raw'],'Incomplete contact coordinates')
            checked.add((path,h))
    seen.add(tag)
    b.anchor_records,b.anchor_columns=seen,checked


def matrix(b,name,keep=True):
    root='coordinates/'
    m=b.doc(root+name+'.json')
    digest=sha256()
    parts=[]
    offset=0
    for i,(n,start,size,h,rs,shape) in enumerate(m['parts']):
        path=root+io.safe(n).as_posix()
        v=b.npz(path)['values']
        io.require(n=='%s_%03d.npz'%(name,i) and start==offset and list(v.shape)==shape and v.dtype.str=='<f8'
                   and b.read[path][1:]==[size,h] and raw(v)==rs,'Different committed frame rows')
        digest.update(np.ascontiguousarray(v).tobytes())
        offset+=len(v)
        if keep:parts.append(v)
    io.require(offset==m['shape'][0] and digest.hexdigest()==m['raw'],'Incomplete physical matrix')
    return (np.concatenate(parts) if keep else None),m


def coordinates(b,primary,plan):
    root=b.doc('coordinates/coordinate_registration.json')
    Z,z=matrix(b,'base_allowed')
    known,km=matrix(b,'original_allowed_108')
    A,am=matrix(b,'pose_rows')
    _,hm=matrix(b,'target_M28_H0',False)
    compared=b.doc('coordinates/M28_natural_matrix_comparison.json')
    target=io.doc(plan['M28_summary'])
    original=target['terminal_arrays']['files']
    io.require(len(hm['parts'])==len(compared['blocks'])==33 and compared['raw']==hm['raw'] and
               compared['matched']==(hm['raw']==target['target_frame_identity']['H0_sha256']) and
               root['H0_comparison_sha256']==b.read['coordinates/M28_natural_matrix_comparison.json'][2],
               'Different natural-matrix registration')
    for i,(part,row) in enumerate(zip(hm['parts'],compared['blocks'])):
        spec=original['H0_rows_'+str(128*i)]
        io.require(row==dict(offset=128*i,shape=part[5],actual=part[4],original=spec['raw_sha256'],
                             matched=(part[4]==spec['raw_sha256'])) and part[5]==spec['shape'],
                   'Different historical natural block comparison')
    io.require(compared['matching_blocks']==sum(v['matched'] for v in compared['blocks']) and
               root['H0_matched_original']==compared['matched'] and root['H0_matching_original_blocks']==compared['matching_blocks'],
               'Different number of original natural blocks')
    ev=b.doc('coordinates/angular_pose_evidence.json')
    expected=io.doc(plan['copied_M20'])['A']
    m20=b.npz('coordinates/original_M20_control.npz')
    io.require(b.read['coordinates/original_M20_control.npz'][1:]==expected['output'][1:] and
               len([v for v in m20.values() if list(v.shape)==expected['shape'] and raw(v)==expected['actual_raw_sha256']])==1 and
               ev['source_558']==plan['comparison_558'] and ev['M20']==plan['copied_M20'] and (len(ev['rows'])==6 or (ev.get('unsupported_reason') and not ev['rows'])) and
               root['pose_evidence_sha256']==b.read['coordinates/angular_pose_evidence.json'][2],
               'Different original M20 or pose-row evidence')
    b.pose_matrix=A
    I=np.r_[np.arange(4131),np.arange(4155,4227)]
    io.require(Z.shape==(4119,4113) and known.shape==(4227,108) and A.shape==(6,4227)
               and hm['shape']==[4119,4119] and root['Z']==z['raw'] and root['known108']==km['raw']
               and root['A']==am['raw'] and root['H0']==hm['raw']
               and raw(known[:4119,:72])==root['source']['top']=='365dc5a42337ec2e3c730bc2e5c6786ebc2392dc0da1f0d7905808aee72d366b'
               and raw(known[4155:,:72])==root['source']['B']=='4509fc7c49589b6e261baa21cf3686ca63404aa579a6c6143dd10810c890c380'
               and not np.any(known[4119:4155,:72]) and not np.any(known[4131:4155,72:84]) and
               raw(known[I,72:84])==root['source']['phase']=='460180ac4b4cec607a0e7281e77e73a1e2467a86763c861a747a8d150f00d518'
               and raw(known[:,84:])==root['source']['V24']==primary['raw_V24'],
               'Different original 108 allowed directions or new bulk coordinates')
    io.require(root['full_pose_rows_match']==(root['A']==root['original_A']) and
               root['original_A']=='500443fc7da40277be99e8420607d072df51c5658b623e72c88cabb91cb85c59',
               'Different original full pose observation')
    Q=np.zeros((4227,4221))
    Q[:4119,:4113]=Z
    tail,tail_meta=matrix(b,'search_allowed_108')
    io.require(tail.shape==known.shape and raw(tail)==root['optimizer_tail']==tail_meta['raw'] and
               np.array_equal(tail[4119:],known[4119:]) and root['optimizer_tail_equals_original']==(raw(tail)==raw(known)),
               'Different new tangent chart or saved original 108 response directions')
    b.known108=known
    Q[:,4113:]=tail
    io.require(raw(Q)==root['Q'],'Different actual search coordinates')
    return root,Q


def check_pose(ob, endpoint, A=None, x=None):
    saved=ob['direct_physical_pose']
    val=np.asarray(saved['moments'])
    norm=np.asarray(saved['row_norm'])
    normalized=np.asarray(saved['normalized'])
    io.require(saved['x']==endpoint and val.shape==norm.shape==normalized.shape==(6,) and
               np.isfinite(val).all() and np.isfinite(norm).all() and np.all(norm>0) and
               np.array_equal(val/norm,normalized) and np.max(abs(normalized))==saved['max_abs'] and
               ob['constraint_residual']==max(ob['chart_constraint_residual'],saved['max_abs']),
               'Different six directly measured pose integrals')
    if x is not None:
        check=(A/norm[:,None])@x
        io.require(raw(x)==endpoint and np.max(np.abs(normalized-check))<=2.e-10*(1.+np.linalg.norm(x)),
                   'Different direct pose and position-adjoint action at a retained field')


def stationarity(ob,physical,known,frame):
    r=ob['original_scale']
    details=r['details']
    value=np.asarray(details['known_actual_projection'])
    dot=known.T@physical
    eps=np.finfo(float).eps
    allowance=4*len(physical)*eps*(np.abs(known).T@np.abs(physical))+np.finfo(float).tiny
    upper=np.asarray(details['known_component_upper'])
    io.require(value.shape==dot.shape==upper.shape==(108,) and np.all(np.isfinite(upper)) and
               np.all(np.abs(dot-value)<=allowance) and np.all(upper>=np.abs(value)) and
               all(r['groups'][k]==np.max(upper[v]) for k,v in (
                   ('pressure',slice(0,72)),('phase',slice(72,84)),('F51_added',slice(84,108)))) and
               ob['original_pose_rows_exact']==frame['full_pose_rows_match'],'Different original 108-mode force')
    if r['supported']:
        io.require(frame['source_bounds_supported'] and r['original_scale_bound']==max(r['groups'].values())
                   and r['original_scale_bound']>=0,'Different available bulk residual bound')
    else:
        io.require(r['original_scale_bound'] is None,'Unsupported original-scale result')
    check_pose(ob,ob['x_sha256'])
    actual=bool(r['supported'] and frame['H0_matched_original'] and ob['proper_pose']
                and ob['constraint_residual']<1e-7 and r['original_scale_bound']<=2e-5)
    io.require(ob['original_scale_stationary']==actual,'Different F51 stationarity status')
    return actual

def close_states(b,case,frame,Q,first):
    ptr=b.doc('search/current.json')
    history=[]
    seen=set()
    state=ptr['sha256']
    idx=ptr['index']
    current=None
    while True:
        io.require(idx>=0 and state not in seen,'Invalid accepted-state ancestry')
        name='search/states/'+state+'.npz'
        data=b.npz(name)
        m=json.loads(data['metadata'].item())
        x,d,gs,gc,gd,physical,travel=(data[k] for k in ('x','d','gs','gc','gd','physical','travel'))
        ob=m['observed']
        io.require(b.read[name][2]==state and m['index']==idx and x.shape==(4227,) and d.shape==(2,)
                   and gs.shape==gc.shape==physical.shape==(4227,) and gd.shape==travel.shape==(2,)
                   and np.isfinite(physical).all() and np.isfinite(travel).all() and
                   [raw(x),raw(d),raw(gs)]==[m['x'],m['d'],m['gs']]==
                   [ob['x_sha256'],ob['d_sha256'],ob['shell_gradient']] and
                   ob['operator_identity']==frame['operator'] and raw(gc)==ob['contact_gradient'] and
                   raw(gs+gc)==raw(physical)==ob['physical_total'] and not np.any(d) and raw(gd)==raw(travel)==ob['travel_total'],
                   'Different accepted physical field or same-point total force')
        check_pose(ob,m['x'],b.pose_matrix,x)
        passed=stationarity(ob,physical,b.known108,frame)
        read_anchor_record(b,m['decision']['contact_before'])
        if current is None:
            io.require(ptr['member']=='states/'+state+'.npz' and ptr['parent']==m['parent']
                       and ptr['bytes']==b.read[name][1],'Different current pointer')
            current=dict(source=b.read[name],x=m['x'],d=m['d'],shell_gradient=m['gs'],actual=ob,
                         original_scale_stationary=passed,accepted_new_steps=idx)
        if idx==0:
            io.require(m['parent'] is None and [m['x'],m['d']]==[case['point'],case['travel']] and
                       m['gs']==case['raw_full_shell'] and ob['physical_total']==case['raw_total'] and
                       ob['contact_gradient']==case['raw_full_contact'] and m['decision']['source']==first and
                       m['decision']['source_member']==case['forces'] and
                       m['decision']['original_complete_material']==case['material']['sha256'] and
                       case['material']['done']==4436,'Different verified initial 545 field')
            break
        choice=m['decision']
        parent=m['parent']
        pfile='search/states/'+parent+'.npz'
        prev=b.npz(pfile)
        pm=json.loads(prev['metadata'].item())
        io.require(b.read[pfile][2]==parent and choice['parent']==parent and pm['index']==idx-1,'Different accepted parent')
        dv=b.npz('search/'+io.safe(choice['direction_member']).as_posix())
        dm=json.loads(dv['metadata'].item())
        delta=dv['delta']
        disp=dv['displacement']
        # The original physical work is measured using the saved displacement. A readback does not
        # require a new BLAS invocation to reproduce its last-bit summation across machines.
        io.require(delta.shape==(4221,) and disp.shape==(4227,) and raw(disp)==dm['physical_displacement'] and
                   raw(delta)==dm['delta']==choice['direction_sha256'] and dm['owner']['state']==parent and
                   dm['owner']['operator']==frame['operator'] and dm['owner']['physical']==raw(prev['physical'])
                   and dm['owner']['fingers']==raw(prev['travel']),'Different signed descent origin')
        dn='search/'+io.safe(choice['decision_member']).as_posix()
        r=b.doc(dn)
        t=choice['alpha']
        selected=choice['selected']
        measure=r['responses'][selected]
        io.require(b.read[dn][2]==choice['decision_sha256'] and r['selected']==selected and
                   r['owner']['parent']==parent and r['owner']['operator']==frame['operator'] and
                   r['owner']['direction']==dm['delta'] and measure['endpoint']==[m['x'],m['d']]
                   and measure['alpha']==t and measure['eligible'] is True and
                   measure['contact_before']==choice['contact_before'] and measure['work_components_Nmm'][-1]==0. and
                   measure['proper_pose']==ob['proper_pose'] and ob['proper_pose'] and
                   measure['constraint_residual']==ob['constraint_residual']<1e-7 and
                   measure['physical_total']==ob['physical_total'] and measure['travel_total']==ob['travel_total']
                   and dm['slope_Nmm']==choice['slope_Nmm']<0 and measure['armijo_Nmm']==1e-4*t*dm['slope_Nmm']
                   and measure['energy_Nmm']/1000==ob['total_potential_J'] and measure['work_Nmm']<0 and
                   len(measure['work_components_Nmm'])==4 and fsum(measure['work_components_Nmm'])==measure['work_Nmm'] and
                   measure['work_Nmm']<=measure['armijo_Nmm']<0,
                   'Different recorded physical decision or selected point')
        # Independently bind the two scalar material differences to the actual paired-tile archive.
        work=b.npz(dn.rsplit('/',1)[0]+'/work.npz')
        md=json.loads(work['metadata'].item())
        io.require(md['identity']['paired']['parent']==parent and md['identity']['group']==r['owner']
                   and md['done']==md['identity']['schedule_length'] and raw(work['work'])==md['payload']['work']
                   and list(map(fsum,work['work'][selected].T))==measure['work_components_Nmm'][:2]
                   and raw(work['G'][selected])==m['gs'],'Different accepted paired material work/derivative')
        # Cross-run summation order can differ. Bound these audit roundoffs component by component.
        eps=np.finfo(float).eps
        dcheck=Q@delta
        allowance=4*eps*Q.shape[1]*(np.abs(Q)@np.abs(delta))+np.finfo(float).tiny
        sc=float(prev['physical']@disp)
        se=4*eps*len(disp)*(np.abs(prev['physical'])@np.abs(disp))
        parent_x=prev['x']
        predicted_x=parent_x+Q@(t*delta)
        xallow=4*eps*(np.abs(parent_x)+Q.shape[1]*(np.abs(Q)@np.abs(t*delta)))+np.finfo(float).tiny
        io.require(np.all(np.abs(x-predicted_x)<=xallow) and np.array_equal(d,prev['d'])
                   and np.all(np.abs(dcheck-disp)<=allowance) and abs(sc-dm['slope_Nmm'])<=se+np.finfo(float).tiny,
                   'Different saved physical displacement or its work')
        history.append(dict(index=idx,source=b.read[name],parent=parent,decision=b.read[dn],
                            alpha=t,physical_work_Nmm=measure['work_Nmm'],slope_Nmm=dm['slope_Nmm'],
                            old_scale_bound=ob['original_scale']['original_scale_bound']))
        seen.add(state)
        idx-=1
        state=parent
    return current,list(reversed(history))


def tile_records(b,frame):
    result=[]
    for name in sorted(b.names):
        if not ((name.startswith('search/step_')) and name.endswith(('/tiles.npz','/work.npz'))):
            continue
        data=b.npz(name)
        m=json.loads(data['metadata'].item())
        owner=m['identity']
        group=owner['group']
        states=owner['state_sha256']
        done=m['done']
        total=owner['schedule_length']
        n=len(states)
        io.require(group['operator']==frame['operator'] and 0<=done<=total and type(done) is int and
                   data['G'].shape==(n,4227) and data['U'].shape==(n,2) and
                   data['area'].shape==data['valid'].shape==(n,) and data['lo'].shape==data['hi'].shape==(n,3) and
                   set(m['payload'])==({'G','U','area','valid','lo','hi','work'} if name.endswith('/work.npz') else
                                        {'G','U','area','valid','lo','hi'}) and
                   all(raw(data[k])==h for k,h in m['payload'].items()),'Different scalar material cursor')
        if name.endswith('/work.npz'):
            io.require(owner['paired']['group']==group and data['work'].shape==(n,2,2),
                       'Different signed compensated material work')
        if name.startswith('search/'):
            io.require(states==[v[0] for v in group['points']] and len(group['alphas'])==n,
                       'Different working material trial coordinates')
        else:
            io.require(n==1 and states==[group['x']],'Different independent-field source')
        result.append(dict(member=b.read[name],owner=group,done=done,total=total,payload=m['payload']))
    return result


def pages(path,prefix,rows):
    path.mkdir(parents=True,exist_ok=True)
    groups=[]
    part=[]
    for r in rows:
        if part and len(json.dumps(part+[r],separators=(',',':')).encode())>65000:
            groups.append(part)
            part=[]
        part.append(r)
    if part:
        groups.append(part)
    refs=[]
    for i,group in enumerate(groups):
        name=prefix+'_%04d.json'%i
        io.save(path/name,dict(records=group))
        refs.append([name,(path/name).stat().st_size,io.digest(path/name)])
    return refs


def decisions(b,frame,Q):
    records=[]
    for name in sorted(b.names):
        if not (name.startswith('search/step_') and name.endswith('/decision.json')):
            continue
        row=b.doc(name)
        owner=row['owner']
        root=name.rsplit('/',1)[0]+'/'
        work=b.npz(root+'work.npz')
        meta=json.loads(work['metadata'].item())
        io.require(meta['done']==meta['identity']['schedule_length']==4436 and meta['identity']['group']==owner
                   and meta['identity']['paired']['group']==owner and owner['operator']==frame['operator'],
                   'Different completed 8192 paired decision owner')
        parent=b.npz('search/states/'+owner['parent']+'.npz')
        direction=b.npz('search/directions/'+str(owner['index'])+'.npz')
        dm=json.loads(direction['metadata'].item())
        io.require(dm['owner']['state']==owner['parent'] and dm['delta']==owner['direction'] and
                   b.read['search/states/'+owner['parent']+'.npz'][2]==owner['parent'],'Different decision parent')
        valid=[]
        for i,r in enumerate(row['responses']):
            io.require(r['alpha']==owner['alphas'][i],'Different step length')
            if not work['valid'][i]:
                io.require(r['eligible'] is False,'Invalid trial accepted')
                continue
            leaf,n,digest=r['forces']
            f=b.npz(leaf)
            pieces=list(map(fsum,work['work'][i].T))
            io.require(b.read[leaf][1:]==[n,digest] and raw(f['shell'])==raw(work['G'][i]) and
                       raw(f['shell']+f['contact'])==raw(f['physical'])==r['physical_total'] and
                       raw(f['hand_derivative'])==r['travel_total'] and f['physical'].shape==(4227,) and
                       f['projected'].shape==(4221,) and owner['points'][i]==r['endpoint'] and
                       pieces==r['work_components_Nmm'][:2] and r['work_components_Nmm'][-1]==0. and
                       fsum(r['work_components_Nmm'])==r['work_Nmm'] and
                       r['armijo_Nmm']==1.e-4*r['alpha']*dm['slope_Nmm'],
                       'Different nonstationary or accepted trial forces and paired work')
            read_anchor_record(b,r['contact_before'])
            check_pose(r,r['endpoint'][0])
            goal=bool(r['proper_pose'] and r['constraint_residual']<1e-7 and np.isfinite(f['projected']).all() and
                      r['armijo_Nmm']<0 and r['work_Nmm']<=r['armijo_Nmm'])
            io.require(r['eligible']==goal,'Different actual pose or compensated Armijo choice')
            if r['eligible']:
                io.require(r['work_Nmm']<=r['armijo_Nmm']<0,'Non-descent trial accepted')
                valid.append(i)
        expected=min(valid,key=lambda i:row['responses'][i]['work_Nmm']) if valid else None
        io.require(expected==row['selected'],'Different actual paired-work choice')
        read_anchor_record(b,row['contact_after'])
        records.append(dict(member=b.read[name],group=owner,selected=row['selected'],
                            response_count=len(row['responses']),next_alpha=row['next_alpha']))
    return records


def independent(b,cur,frame,Q,point):
    folder='verification/'
    if folder+'response.json' not in b.names:
        return None
    rec=b.doc(folder+'response.json')
    io.require(cur and cur['original_scale_stationary'] and rec['owner']['x']==cur['x'] and
               rec['owner']['d']==cur['d'] and rec['owner']['operator']==frame['operator'],
               'Different terminal physical field')
    for tag,s in rec['sources'].items():
        leaf,n,digest=s['forces']
        f=b.npz(leaf)
        ob=s['observed']
        io.require(tag in ('g3t4096','g5t4096') and b.read[leaf][1:]==[n,digest] and
                   s['owner']==rec['owner'] and ob['x_sha256']==cur['x'] and ob['d_sha256']==cur['d'] and
                   raw(f['gs'])==ob['shell_gradient'] and raw(f['gc'])==ob['contact_gradient'] and
                   raw(f['gs']+f['gc'])==raw(f['total'])==ob['physical_total'],'Different independent source')
        stationarity(ob,f['total'],b.known108,frame)
        leaf,n,digest=s['accumulator']
        acc=b.npz(leaf)
        md=json.loads(acc['metadata'].item())
        io.require(b.read[leaf][1:]==[n,digest] and md['done']==s['tiles']==md['identity']['tiles'] and
                   all(raw(acc[k])==v for k,v in md['payload'].items()) and raw(acc['gradient'])==raw(f['gs']),
                   'Different independent material cursor and full derivative')
    if rec['sources'].get('g5t4096'):
        actual=rec['sources']['g5t4096']['observed']
        peaks=actual['quadrature_strain_extrema']
        fine=max(abs(peaks['middle_min']),abs(peaks['middle_max']))
        cmp=rec['adjacent_common_middle']
        relative=abs(fine-cmp['coarse_4197'])/fine if fine else None
        io.require(cmp['rule']=='g5t4096' and cmp['fine_4221']==fine and cmp['coarse_4197']==point and
                   cmp['relative_to_4221']==relative and cmp['threshold_satisfied']==(relative is not None and relative<=.02),
                   'Different adjacent common-G5 comparison')
    if rec['face']:
        io.require(rec['face']['owner']==rec['owner'] and rec['face']['grid']==[96,512],'Different F51 face point')
    if rec['same_field_sources_and_grid_present']:
        io.require(bool(rec['face']) and set(rec['sources'])=={'g5t4096','g3t4096'},'Incomplete terminal sources')
    return rec
def run(a):
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=io.doc(request)
    io.require(q['entry']==[HERE.relative_to(BASE).as_posix(),io.digest(HERE)] and q['reader_case']==os.environ['CASE']
               and q['physical_job'] and q['expected_execution'] and q['archive'],'Missing actual execution')
    p=io.doc(q['physical_plan'])
    io.FIXED={r['path']:r for r in p['fixed_sources']}
    io.CACHE=a.grid_dir/'registered_git'
    arc=q['archive']
    w=io.module(p['entry'])
    io.require(q['physical_entry']==p['entry'] and q['expected_execution']==[arc['run_id'],arc['job_id'],arc['source_commit']]
               and q['solver_step'] in ('success','failure'),'Different F51 physical binding')
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as files
    job=files.recover.metadata('/actions/jobs/'+str(arc['job_id']))
    solver=[v for v in job['steps'] if v['name']=='Run the requested shell calculation']
    io.require(job['id']==arc['job_id'] and job['run_id']==arc['run_id'] and job['head_sha']==arc['source_commit']
               and len(solver)==1 and solver[0]['conclusion']==q['solver_step'],'Different completed physical case')
    transport=io.module(p['transport'])
    path,_,_=transport.backup_file(io.spec(arc),a.grid_dir/'physical')
    previous=io.doc(p['current'])
    measured=previous['report']
    primary=measured['sources']['g5t8192']
    old=io.doc(io.doc(p['original_request'])['saved_519'])
    io.require(primary['material']['done']==4436 and previous['verified_archive_read'],'Different complete primary origin')
    a.out.mkdir(parents=True,exist_ok=True)
    report=dict(schema='q151-H060-mobile-F51-readback-v1',reader=request,physical=q['physical_plan'],
        physical_job=q['physical_job'],execution=q['expected_execution'],solver_step=q['solver_step'],old_field=p['current'],
        original_archive=arc,original_545_primary=primary['forces'],archive_read_complete=False,current=None,terminal=None)
    try:
        with ZipFile(path) as z:
            b=Archive(z)
            m=b.doc(w.ORIGIN)
            expected=w.mark(q['physical_plan'],arc['run_id'],arc['source_commit'],m['run_attempt'])
            io.require(m==expected and m['job']==q['physical_job'] and job['name']==m['case'] and
                       arc['archive_name']=='q151-extension-%d-%d-%s'%(m['run_id'],m['run_attempt'],m['case']),
                       'Different F51 producer')
            report['physical_inputs']=retained_archives(b,p)
            if 'coordinates/original_sequential_pose_rows.json' in b.names:
                report['pose_row_recovery']=b.doc('coordinates/original_sequential_pose_rows.json')
            report['stop']=b.doc('H060_mobile_F51_stop.json') if 'H060_mobile_F51_stop.json' in b.names else None
            if 'coordinates/coordinate_registration.json' in b.names:
                f,Q=coordinates(b,primary,p)
                report['coordinate_registration']=dict(source=b.read['coordinates/coordinate_registration.json'],
                      operator=f['operator'],full_pose_rows_match=f['full_pose_rows_match'],
                      source_bounds_supported=f['source_bounds_supported'],support=f['support'])
                if 'search/current.json' in b.names:
                    io.require(all(r['complete'] for r in report['physical_inputs'].values()),'Missing a F51 input')
                    current,history=close_states(b,primary,f,Q,p['current'])
                    report['current']=current
                    report['accepted']=pages(a.out,'H060_F51_moving_accepted',history)
                    report['material']=pages(a.out,'H060_F51_moving_material',tile_records(b,f))
                    report['decisions']=pages(a.out,'H060_F51_moving_decisions',decisions(b,f,Q))
                    terminal=independent(b,current,f,Q,old['trigger']['current_4197'])
                    if terminal:
                        # Preserve each true independent result as its own bounded-size page.
                        sources=terminal.pop('sources')
                        terminal['source_pages']=pages(a.out,'H060_F51_terminal_sources',[
                            dict(rule=tag,**row) for tag,row in sorted(sources.items())])
                        report['terminal']=terminal
            for field,name in (('angular_pose_evidence','angular_pose_evidence.json'),
                               ('natural_matrix_comparison','M28_natural_matrix_comparison.json'),
                               ('restored_auxiliary_rows','restored_F51_auxiliary_rows.json')):
                if 'coordinates/'+name in b.names:
                    item=b.doc('coordinates/'+name)
                    report[field]=dict(source=b.read['coordinates/'+name],observed=item)
            if 'coordinate_registration' not in report and 'natural_matrix_comparison' in report:
                _,index=matrix(b,'target_M28_H0',False)
                reference=io.doc(p['M28_summary'])['terminal_arrays']['files']
                rows=report['natural_matrix_comparison']['observed']
                io.require(rows['raw']==index['raw'] and len(index['parts'])==len(rows['blocks'])==33 and
                           all(part[1]==128*i and row['actual']==part[4] and row['shape']==part[5] and
                               row['original']==reference['H0_rows_'+str(128*i)]['raw_sha256'] and
                               row['matched']==(row['actual']==row['original'])
                               for i,(row,part) in enumerate(zip(rows['blocks'],index['parts']))),
                           'Incomplete natural matrix before the search coordinate registration')
                report['verified_partial_natural_matrix']=True
            report['archive_read_complete']=True
    finally:
        io.save(a.out/ACTUAL,report)
    if report['archive_read_complete'] and (report['current'] is not None or report.get('verified_partial_natural_matrix')):
        prefix='results/runs/%s/extension-%s-%s/output/'%(
            os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT'],os.environ['CASE'])
        io.save(a.out/RESTORE,dict(physical_plan=q['physical_plan'],physical_job=q['physical_job'],
                 continued=dict(plan=q['physical_plan'],job=q['physical_job'],archive=arc,
                                readback=[prefix+ACTUAL,io.digest(a.out/ACTUAL)])))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):
        cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
