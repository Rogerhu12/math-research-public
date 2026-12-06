"""Restore both accepted endpoint and middle source changes on one continuous spindle movie."""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path
import numpy as np
import r940_restore_the_terminal_tangent_stretches_and_normal_bending_fields_after_the_complete_spindle_graph_movie as endpoint
import r940_select_signed_changes_of_the_original_middle_spindle_primitives_with_both_actual_registered_curvature_and_metric_grids_inside_the_optimization as signed

core=endpoint.core
read=endpoint.read


class Movie(endpoint.Movie):
    def __init__(self,cfg,src,parent=None):
        super().__init__(cfg,src,parent)
        _,chain,k=signed.combined.repair.map_nodes(self.parent.parent,3)
        record=read(Path(src)/cfg['accepted_middle_source_coefficients'])
        if int(record['index'])!=3 or float(record['time'])!=self.ts[3] or float(record['extra_height'])!=0:
            raise ArithmeticError('The registered physical source or added height changed')
        co=record['multipliers']
        if len(co)!=40 or any(abs(Fraction(float(v)))>1 for v in co):
            raise ArithmeticError('An inherited source exceeds its previously verified absolute strength')
        self.middle_sources=signed.SignedControls(chain[k],3,record['fields'])
        self.middle_sources.set(co)
        self.source_count=int(np.count_nonzero(co!=1))


def main(cfg,src,out):
    tic=time.perf_counter()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src)
    same=read(src/'real-upstream-revised-bare-shells-3.npz')
    changed=read(src/'accepted-six-layout-middle-source-bare-surface.npz')
    Y=read(src/'accepted-spatial-metric-and-curvature-bare-shell-8.npz')
    if not np.array_equal(same['coordinate'],changed['coordinate']):raise ValueError('Different physical chart')
    d=(np.abs(same['W']-changed['W'])/(1+np.abs(same['W']))).max(axis=(0,2))
    result=[]
    for j,row,ids in ((3,changed,np.unique(np.r_[np.argsort(d)[-19:],np.argmax(abs(changed['K']).max(axis=1)),np.linspace(0,len(d)-1,17,dtype=int)])),
                       (8,Y,np.unique(np.r_[np.argmax(abs(Y['K']).max(axis=1)),np.linspace(0,len(Y['N'])-1,17,dtype=int)]))):
        q=row['coordinate'][ids]
        F=M.eval(M.ts[j],q[:,0],q[:,1],True)
        delta=np.max(abs(core.pack(F)-row['W'][:,ids])/(1+abs(row['W'][:,ids])),axis=(1,2))
        eig=np.max(abs(F['K']-row['K'][ids]))
        if np.max(delta)>2.e-7 or eig>2.e-7:raise ArithmeticError(('The restored true film lost a measured anchor',j,delta.tolist(),eig))
        result.append(dict(index=j,probes=len(ids),scaled_by_jet=delta.tolist(),curvature_error=float(eig)))
    q=changed['coordinate'][np.argsort(d)[-4:]]
    for j,t in enumerate((0.,M.ts[2],.4*M.ts[2]+.6*M.ts[3],.6*M.ts[3]+.4*M.ts[4],M.ts[4],M.ts[7])):
        F=M.eval(t,q[:,0],q[:,1],True)
        if not np.isfinite(core.pack(F)).all():raise ArithmeticError('Non-finite moving second jet')
    record=dict(actual_changed_coefficients=M.source_count,peak_change_in_common_middle_chart=float(d.max()),anchors=result,elapsed=time.perf_counter()-tic)
    (out/'summary.json').write_text(json.dumps(record,allow_nan=False));print('REGISTERED_MIDDLE_TERMINAL_COMPLETE_MOVIE',json.dumps(record),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
