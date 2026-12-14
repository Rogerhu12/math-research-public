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
    return _formula_common.shared_terminal(Path, Replay, common, extremes, np, prev, w, folder, settings, progress)
