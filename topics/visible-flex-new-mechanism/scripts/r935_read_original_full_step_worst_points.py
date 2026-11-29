"""Read the published result of the first Cartesian solve. The surface and Jacobian are not evaluated."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
from zipfile import ZipFile

ZIP_SHA='74a7fe182365d6ed35add3b98119faeb59479687456a1e6ec638f034a795b244'
SUMMARY_SHA='c4b5a3a3a4109eaeddb24d070fd106d21df53a52e909f1209d41f6c2d0fa5216'
SOURCE=dict(run=46323929284,job=141538220253,artifact=15334903950,archive_bytes=64128569,
            archive_sha256=ZIP_SHA,summary_sha256=SUMMARY_SHA)


def digest(path):
    h=sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()


def only(d,keys):return {k:d[k] for k in keys if k in d}


def metric(z):
    return only(z,['eta','signed_peak','minimum','location','physical_at_worst','linewidth','relative_area_range',
                   'measured_area_ratio','samples','phase_maxima'])


def small_geometry(g):
    if isinstance(g,dict):return g
    return [dict(**only(o,['grid','max_violation','max_seam']),per_phase=[only(p,['radius','curvature_radius_product',
                 'welded_six_peak','maximum_physical_violation','antipodal_actual_PL_distance','diameter',
                 'both_ordered_balls']) for p in o['phases']]) for o in g]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('archive',type=Path);ap.add_argument('output',type=Path)
    args=ap.parse_args();out=args.output;out.mkdir(exist_ok=True,parents=True)
    if args.archive.stat().st_size!=SOURCE['archive_bytes'] or digest(args.archive)!=ZIP_SHA:
        raise ValueError('official reference archive differs from its recorded identity')
    with ZipFile(args.archive) as z:
        names=[k for k in z.namelist() if PurePosixPath(k).name=='summary.json']
        if len(names)!=1:raise ValueError('ambiguous original result')
        data=z.read(names[0])
        if sha256(data).hexdigest()!=SUMMARY_SHA:raise ValueError('original summary bytes differ')
        st=json.loads(data)
        jacfiles=[k for k in z.namelist() if PurePosixPath(k).name.startswith('jacobian-')]
        gramfiles=[k for k in z.namelist() if PurePosixPath(k).name.startswith('complete-Gram-')]
    operators=[]
    for e in st['operators']:
        h=e.get('convex_cut_history',[])
        operators.append(dict(**only(e,['level','iteration','shape','valid','checks','signed','origins',
                                         'normal_candidates']),nspectrum=len(e.get('spectrum',[])),
                              sigma_first=e['spectrum'][0] if e.get('spectrum') else None,
                              sigma_last=e['spectrum'][-1] if e.get('spectrum') else None,
                              convex_history=h))
    trials=[]
    for e in st['trials']:
        trials.append(dict(**only(e,['level','iteration','method','fraction','accepted']),
                    predicted=[metric(x) for x in e['predicted']],actual=[metric(x) for x in e['actual']],
                    geometry=small_geometry(e['whole_geometry'])))
    levels=[]
    for l in st['stages']:
        levels.append(dict(**only(l,['level','goal','validation_grid','target','holdout_used_in_cutting_plane']),
             grids=[metric(x) for x in l['true_all_Gram']],geometry=small_geometry(l['geometry'])))
    data=dict(parent=SOURCE,status=st.get('status'),accepted=len(st['accepted']),target=st['frozen_sha256'],
              levels=levels,operators=operators,trials=trials,archive_fields=dict(jacobian_files=jacfiles,
              gram_files=gramfiles),last=only(st['last'],['level','iteration']),
              initial_kind=st.get('input_kind'),work_ns=st.get('work_ns'),calls=st.get('calls'))
    for lvl in levels:
        print('level',lvl['level'],'frozen',lvl.get('target'))
        for i,item in enumerate(lvl['grids']):
            print('grid',i,json.dumps(only(item,['location','eta','signed_peak','minimum','physical_at_worst','linewidth',
                                                'relative_area_range','measured_area_ratio']),separators=(',',':')))
        print('geometry',[(g['max_violation'],g['max_seam']) for g in lvl['geometry']])
    for o in operators:
        print('operator',json.dumps(only(o,['level','iteration','shape','valid','checks','signed','sigma_first','sigma_last']),
                                   separators=(',',':')))
        print('cut_termination',json.dumps(o['convex_history'][-1:] if o['convex_history'] else [],separators=(',',':')))
    for tr in trials:
        g=tr['geometry']
        geo=g if isinstance(g,dict) else [(a['max_violation'],a['max_seam']) for a in g]
        print('trial',tr['level'],tr['iteration'],tr['method'],tr['fraction'],tr['accepted'],
              'pred',[a['eta'] for a in tr['predicted']],'actual',[a['eta'] for a in tr['actual']],'physical',geo)
    print('stored_counts',len(operators),len(trials),dict(Counter(e['method'] for e in trials)),
          'accepted',data['accepted'],'status',data['status'])
    # emit portable scientific input and raw previous checks, without archiving a new copy of the parent archive
    compact=dict(base=st['base'],frozen=st['frozen'],frozen_sha256=st['frozen_sha256'],
                 last=only(st['last'],['labels','coeff','level']))
    for name,obj in [('diagnostic.json',data),('compact_state.json',compact)]:
        b=(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
        (out/name).write_bytes(b);print(name,len(b),sha256(b).hexdigest())


if __name__=='__main__':main()
