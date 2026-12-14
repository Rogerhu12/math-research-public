# Run147: retain the original complete physical measurements and terminal budget;
# every current position and jet now comes from the explicit R1155 world module.
"""Independent unchanged-word replays and complete finite five-chart closed-sphere terminal."""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'resume_20261129'))
import r1036_wide_whole_sphere_terminal as prev
from r1155_constrained_world import Mesh,Tiled,joins,base,support_lip_mark
import r1152_moving_parallel_thick_sphere as _formula_common
common,geom=prev.common,prev.geom


def metric(mesh,j,ref):
    return _formula_common.shared_metric(common, np, prev, mesh, j, ref)


def extremes(rows):
    return _formula_common.shared_extremes(np, rows)


def marks(w,t):
    return _formula_common.shared_marks(np, support_lip_mark, w, t)


class Replay:
    def __init__(self,w,nr,nq):
        return _formula_common.shared_init(ConvexHull, Mesh, Tiled, cKDTree, common, geom, metric, np, self, w, nr, nq)
    def forms(self,t):
        return _formula_common.shared_forms(metric, self, t)
    def body(self,t,j,n,contacts,join_jets):
        return _formula_common.shared_body(cKDTree, common, geom, joins, marks, prev, self, t, j, n, contacts, join_jets)


def measure(w,cfg,phases,progress=None):
    return _formula_common.shared_measure(Mesh, Replay, Tiled, extremes, metric, w, cfg, phases, progress)


def terminal(w,folder,settings,progress):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    ph=np.unique(np.r_[np.linspace(0,1,settings['regular_phase_count']),settings['additional_phase_fractions']])
    save=np.asarray(settings['mesh_phase_fractions'])
    modes=[('native',Replay(w,settings['radial']//2,settings['angular']//2)),
           ('doubled',Replay(w,settings['radial'],settings['angular']))]
    idx=dict(terminal_word=w.identity(),requested_phases=len(ph),requested_meshes=len(save),
             topologies={a:b.mesh.facts for a,b in modes},initial_mesh_D=modes[-1][1].d0['value'],
             phases=[],meshes=[],detail_files=[],errors=[])
    histories={k:[] for k,_ in modes}
    for i,t in enumerate(ph):
        detail=dict(phase=float(t));errs=[]
        for name,rp in modes:
            try:
                j,n,f,row=rp.forms(float(t))
                if name=='doubled' and np.min(abs(save-t))<1e-13:
                    rec=common.write_mesh(folder/('phase-%03d.ply.gz'%i),j[:,0],rp.mesh.faces,w.identity()['sha256'],float(t))
                    idx['meshes'].append(dict(phase=float(t),**rec))
                geo,joined=rp.body(float(t),j,n,True,True);row.update(joined)
                detail[name]=dict(forms=f,geometry=geo,whole=row);histories[name].append(row)
            except Exception as error:
                errs.append(dict(mode=name,type=type(error).__name__,message=str(error)))
        detail['errors']=errs
        problems=[];clean=prev.json_ready(detail,problems)
        if problems:errs.append(dict(where='nonfinite',fields=problems))
        if errs:idx['errors'].append(dict(phase=float(t),errors=errs))
        rec=common.put_json(folder/('phase-%03d-geometry.json'%i),clean)
        idx['detail_files'].append(dict(phase=float(t),**rec))
        if 'native' in detail and 'doubled' in detail:idx['phases'].append(float(t))
        progress(dict(terminal_phase=float(t),completed_phases=len(idx['phases']),completed_meshes=len(idx['meshes']),
            native=detail.get('native',{}).get('whole'),doubled=detail.get('doubled',{}).get('whole'),errors=errs))
    idx['completed_phases']=len(idx['phases']);idx['extrema']={n:extremes(rows) for n,rows in histories.items()}
    idx['index_file']=common.put_json(folder/'closed-geometry-index.json',idx)
    return idx
