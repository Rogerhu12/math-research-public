"""Read only Run128's returned reports and original intact whole-mesh files."""
import hashlib
import json
from pathlib import Path

KINDS=('ports','transfer','stage','images','meshes')


def identity(path):
    h=hashlib.sha256()
    n=0
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<18),b''):
            n+=len(chunk)
            h.update(chunk)
    return dict(bytes=n,sha256=h.hexdigest())


def select(rows,path,minimum=False,where=None):
    vals=[]
    for row in rows:
        value=row
        for key in path.split('.'):
            value=value.get(key) if isinstance(value,dict) else None
        if not isinstance(value,(int,float)) or isinstance(value,bool):
            continue
        vals.append((value,row['phase'],row.get(where) if where else None))
    if not vals:
        return None
    z=(min if minimum else max)(vals,key=lambda v:v[0])
    result={'value':z[0],'phase':z[1],'count':len(vals)}
    if where:
        result['address']=z[2]
    return result


def reduce_kind(kind,section):
    rows=section['rows']
    phases=[r['phase'] for r in rows]
    res=dict(returned=len(rows),phase_range=[min(phases),max(phases)] if phases else [],
             angular_nodes=section['angular_nodes'],whole_vertices=section['whole_vertices'])
    if kind=='stage':
        for path,mn,at in (('relative_gram',False,'gram_address'),
                  ('max_abs_principal',False,'curvature_address'),('finite_radius_ratio',True,None),
                  ('min_area_ratio',True,None),('true_normal_chord.maximum',False,None)):
            res[path]=select(rows,path,mn,at)
        if rows:
            r=max(rows,key=lambda q:q['true_normal_chord']['maximum'])
            res['worst_ordered_vertices']=r['true_normal_chord']['ordered_vertices']
            res['max_contacts_by_shared_vertices']=[max(q['finite_contacts'][
                      'possible_contacts_by_shared_vertex_count'][k] for q in rows) for k in range(3)]
    elif kind=='ports':
        for p in ('grip_position','grip_jet','maximum_seam_jet','maximum_period_jet'):
            res[p]=select(rows,p)
        for name,key in (('seams','maximum_seam_jet'),('period','maximum_period_jet')):
            if rows:
                q=max(rows,key=lambda r:r[key])
                r=max(q[name],key=lambda v:v['max'])
                res[name+'_worst']=[q['phase'],r['first'],r['second'],r['jet'],r['first_address']]
        if rows:
            res['end_support']=max(rows,key=lambda q:q['phase'])['nose_minus_y_held']
    elif kind=='transfer':
        by={}
        for r in rows:
            for v in r['chart_extrema']:
                bb=by.setdefault(v['chart'],[None]*3)
                for j,err in enumerate(v['rows']):
                    if bb[j] is None or err>bb[j][0]:
                        bb[j]=[err,r['phase']]
        res['three_gram_rows_by_chart']=by
        if rows:
            q=max(rows,key=lambda w:max(v['gram'] for v in w['chart_extrema']))
            res['global_gram_chart']=max(q['chart_extrema'],key=lambda v:v['gram'])['gram_address']
            res['end_normal_pair_addresses']=max(rows,key=lambda w:w['phase'])['normal_pair_addresses']
    elif kind=='images':
        for p in ('held_ratio','supporting_mark_lower','e3_mesh_lower','diameter.value',
                  'e3_rigid_alignment.finite_mesh_upper'):
            res[p]=select(rows,p)
        if rows:
            q=max(rows,key=lambda w:w['phase'])
            res['terminal']={k:q[k] for k in ('phase','supporting_mark_lower','e3_mesh_lower',
                              'held_ratio','hand_diameter')}
    elif kind=='meshes':
        if rows:
            res['end_whole_position_sha256']=max(rows,key=lambda w:w['phase'])['whole_position_sha256']
    return res


def summarize(out_dir,terminal=False):
    """Read one family's directory, including already written layers on failure."""
    root=Path(out_dir).resolve()
    result={'family':None,'terminal_observation':bool(terminal),'reports':{},
            'whole_meshes':[],'missing_originals':[],'read_errors':[]}
    for lev in range(3):
        for kind in KINDS:
            name=f'{kind}-{lev}.json'
            path=root/name
            if not path.is_file():
                result['missing_originals'].append(name)
                continue
            ident=identity(path)
            result['reports'][name]=ident
            try:
                doc=json.loads(path.read_text(encoding='utf-8'))
                if doc['level']!=lev or doc['kind']!=kind:
                    raise ValueError('original kind/level identity differs')
                if result['family'] not in (None,doc['family']):
                    raise ValueError('mixed family in a single worker directory')
                result['family']=doc['family']
                for mode in ('native','doubled'):
                    ident[mode]=reduce_kind(kind,doc[mode])
                if kind=='meshes':
                    for row in doc['rows']:
                        rel=row['path']
                        p=(root/rel).resolve()
                        if not p.is_relative_to(root) or p==root:
                            raise ValueError('mesh path outside the worker directory')
                        entry=dict(level=lev,phase=row['phase'],path=rel,
                              reported_bytes=row['bytes'],reported_sha256=row['sha256'],
                              uncompressed_ply_sha256=row['ply_sha256'])
                        if p.is_file():
                            actual=identity(p)
                            entry.update(actual)
                            entry['matches_original']=(actual['bytes']==row['bytes'] and
                                                       actual['sha256']==row['sha256'])
                        else:
                            entry['matches_original']=False
                        result['whole_meshes'].append(entry)
            except (ValueError,KeyError,OSError,TypeError) as e:
                result['read_errors'].append({'path':name,'type':type(e).__name__,'message':str(e)})
    result['returned_reports']=len(result['reports'])
    result['verified_whole_meshes']=sum(bool(v['matches_original']) for v in result['whole_meshes'])
    return result
