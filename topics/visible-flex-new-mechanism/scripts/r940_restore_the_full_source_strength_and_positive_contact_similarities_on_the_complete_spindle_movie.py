"""Restore the accepted independent source strengths and compact similarities on all material times."""
from pathlib import Path
import json
import sys
import tempfile
import time
import numpy as np
import r940_apply_a_positive_ellipsoidal_local_similarity_to_both_ends_of_a_measured_spindle_ball_and_its_true_focal_patch as local
import r940_restore_each_independent_positive_source_mixture_and_its_separate_height_correction_in_the_complete_spindle_movie as source

full = source.full


class Movie:
    def __init__(self, cfg, src, parent=None):
        src = Path(src)
        self.maps = {}
        changes = cfg['compact_contact_similarities']
        underlying = dict(cfg)
        names = dict(cfg['independent_positive_source_mixtures'])
        with tempfile.TemporaryDirectory() as tmp:
            for jstr, name in changes.items():
                j = int(jstr)
                with np.load(src / name) as d:
                    if int(d['index']) != j or j not in (3, 8):
                        raise ValueError("Unexpected similarity anchor")
                    F = local.Similarity(d['anchor'], d['center'], d['widths'],
                                         d['core'], d['scale'])
                    if str(F.margin) != str(d['positive_speed']) or F.lower <= local.Q(52,1000) or F.upper >= local.Q(65,100):
                        raise ValueError("The compact support or certified radial speed changed")
                    t = float(d['time'])
                    h = float(d['final_height'])
                    if abs(h) >= .02:
                        raise ValueError("The final vertical speed is outside its positive budget")
                    self.maps[j] = (F, h, t)
                    with np.load(src / names[jstr]) as old:
                        values = {key: old[key].copy() for key in old.files}
                    values['mix'] = values['mix'] * float(d['relative_source_strength'])
                    values['additional_height'] = float(d['inherited_height'])
                    dest = Path(tmp) / ('actual-source-' + jstr + '.npz')
                    np.savez(dest, **values)
                    names[jstr] = str(dest)
            underlying['independent_positive_source_mixtures'] = names
            self.parent = source.Movie(underlying, src, parent)
        self.ts = self.parent.ts
        self.initial = self.parent.initial
        self._cache = None
        if any(t != self.ts[j] for j, (_, _, t) in self.maps.items()):
            raise ValueError("A material time differs from the accepted anchor")

    def active(self, t):
        if self._cache is not None and self._cache[0] == t:
            return self._cache[1]
        if not self.ts[0] <= t <= self.ts[-1]:
            raise ValueError("Time outside the spindle movie")
        k = int(np.clip(np.searchsorted(self.ts, t, side='right') - 1, 0, len(self.ts)-2))
        v = full.base.smooth((t-self.ts[k])/(self.ts[k+1]-self.ts[k]))
        fields = []
        h = 0.
        H = self.parent.hard(t)
        weights = [(j, w) for j, w in ((k, 1.-v), (k+1, v)) if w and j in self.maps]
        if weights:
            cap, cover = self.parent.clearance(H[:2], 1.49, .723, 192, 29)
            floor = float(np.min(cap[:,2]))-cover
            for j, w in weights:
                F, height, _ = self.maps[j]
                # The entire support is below .65. The axial profile is constant above .67.
                frac = w*full.base.smooth((floor-.65)/.004)
                if frac:
                    fields.append(F if frac == 1. else local.Similarity(F.A, F.C, F.r, F.core, frac*F.scale))
                h += w*height*full.base.smooth((floor-.67)/.0005)
        if h:
            X,N,*extra = H
            speed,second,delta = full.base.old.initial.axial.profile(X[:,2],.25,.67)
            if np.any(speed) or np.any(second):
                raise ArithmeticError("A registered hard point meets the axial transition")
            X = X.copy()
            X[:,2] += h*delta
            H = (X,N,*extra)
        self._cache = t,(fields,h,H)
        return self._cache[1]

    def hard(self,t):
        return self.active(t)[2]

    def eval(self,t,x,u,second=True):
        F = self.parent.eval(t,x,u,True)
        maps,h,_ = self.active(t)
        if maps or h:
            W = full.base.core.pack(F)
            for op in maps:
                W = op.apply(W)
            result,_,_ = full.base.core.area.forms(full.height(W,h), F['N'])
            F.update(result, frame=result['T'], I=result['G'])
        if not second:
            F.pop('acc',None)
        return F


def main(cfg,src,out):
    tic = time.perf_counter()
    base = json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M = Movie(base,src)
    reports=[]
    for j in sorted(M.maps):
        with np.load(src/f'actual-similarity-source-patch-{j}.npz') as data:
            uv = data['coordinate']
            W,K = data['W'],data['K']
            ids = np.unique(np.r_[np.argmax(np.max(abs(K),axis=1)), np.linspace(0,len(K)-1,57,dtype=int)])
            o = M.eval(M.ts[j], uv[ids,0], uv[ids,1], True)
            werr = float(abs(full.base.core.pack(o)-W[:,ids]).max())
            kerr = float(abs(o['K']-K[ids]).max())
            if max(werr,kerr) > 4e-8:
                raise ArithmeticError(("Observed and reconstructed six-jets differ",j,werr,kerr))
            for s in (.35,.8):
                t = M.ts[j-1]+s*(M.ts[j]-M.ts[j-1])
                q = M.eval(t,uv[ids[:5],0],uv[ids[:5],1],True)
                if not np.isfinite(full.base.core.pack(q)).all():
                    raise ArithmeticError("Intermediate six-jet failure")
            reports.append(dict(index=j,anchor_count=len(ids),intermediate_count=10,maximum_six_jet_error=werr,maximum_K_error=kerr,source_lipschitz=max(M.parent.bounds[j])))
    r=dict(seconds=time.perf_counter()-tic,checks=reports)
    (out/'summary.json').write_text(json.dumps(r,allow_nan=False))
    print('REGISTERED_SOURCE_AND_SIMILARITY_REPLAY',json.dumps(r),flush=True)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
