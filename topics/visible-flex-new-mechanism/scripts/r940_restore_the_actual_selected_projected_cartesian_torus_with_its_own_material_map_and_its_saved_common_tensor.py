"""Restore an actual changed world field. The witness chart, physical Fourier coefficients and target tensor are loaded together."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from coupled_quotient import Real
from new_coordinate import ModeWorld,Family,World,interp,Fourier,Anchors,increment
from projected_station import ProjectedStation
from wave_width import Improved


class RetainedFamily:
    def __init__(self, previous, selection):
        self.previous = Path(previous)
        p = self.previous
        self.fam = Family(p)
        raw = np.load(p/'geometry-reserved-canonical-conformal-controls.npz')
        self.cap = float(raw['diameter_cap']);self.time = raw['times'];self.coeff = raw['coeff']
        oc = np.load(p/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz')
        self.anchor = Anchors(oc['anchors']);self.layers = list(zip(oc['steps'],oc['coefficients']))
        self.b = Fourier(4);self.b5 = Fourier(5)
        self.p0 = np.load(p/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz')['coefficients']
        self.p1 = np.load(p/'quartic-world-step-against-the-three-physical-endpoint-obstructions.npz')['coefficients']
        lc = np.load(p/'positive-material-map-after-the-returned-three-mode-physical-step.npz')
        self.middle = list(zip(lc['steps'],lc['controls']))
        self.xyz = np.load(p/'coupled-real-cartesian-and-positive-material-torus-controls.npz')['coefficients']
        self.fixed = np.load(p/'retained-canonical-witness-labels.npz')['labels']
        self.record = json.loads((p/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
        self.projection = None
        if selection['source']=='retained-projected-step':
            self.step = float(selection['physical_step'])
            report = json.loads((p/'actual-projective-primal-material-and-world-cone-harmonic-trials.json').read_text())
            row = next(r for r in report['held'] if r['step']==self.step)
            if max(row['focus'],row['ball'])>=1 or min(row['signed'])<=.3:
                raise ValueError('requested field misses an independent geometric or motion threshold')
            self.projection = np.load(p/'actual-primal-cone-and-harmonic-character-world-direction.npz')['direction']
            prior = np.load(p/selection['member'])
            self.times,self.sites,self.tensor,self.freq,self.moments = (prior[k] for k in ('time','points','H','k','m'))
            self.reference_error = float(row['whole']['whole_table_primal_epsilon'])
        elif selection['source']=='changed-one-eighth':
            prior = np.load(p/'full-cartesian-and-material-step-3.npz')
            self.times,self.sites,self.tensor = (prior[k] for k in ('times','z','target'))
            bank = np.load(p/'short-harmonic-character-bank-of-the-returned-cartesian-images.npz')
            self.freq, self.moments = bank['k'],bank['m']
            if not np.array_equal(self.times,bank['times']):
                raise ValueError('the separately indexed harmonic measurements have different actual times')
            self.reference_error = .4707100715937964
        else:
            raise ValueError('unknown physical parent')
        self.reference=None;self.cache={};self.station(0.)

    def station(self,t):
        t=float(t)
        if t not in self.cache:
            q = World(self.fam,t,interp(t,self.time,self.coeff),*(self.reference if self.reference is not None else [None,None]))
            if self.reference is None:
                self.reference=(q.ref_H,q.ref_area)
            mid = Real(ModeWorld(q,t,self.b,self.anchor,self.layers,self.p0,self.p1),t,self.b5,self.anchor,self.middle)
            base = Improved(mid,t,self.xyz,self.b,self.anchor)
            if self.projection is None:
                o=base
            else:
                C=self.projection; step=self.step
                def base_chart(z,t): return base.chart(z)
                st=ProjectedStation(base,t,self.b,self.anchor,len(C),base_chart)
                at,_=st.returned(C,step)
                def chart(z):
                    x,J=base.chart(z)
                    return increment(x,J,t,C[:,3:],self.b,self.anchor,step)
                o=SimpleNamespace(w=base.w,actual=at,chart=chart)
            self.cache[t]=o
        return self.cache[t]

    def gram(self,t,z,physical=None):
        o=self.station(t);x,J=o.chart(z)
        W=o.actual(x) if physical is None else physical(x)
        T=J.swapaxes(1,2)@W[:,1:3]
        return T@T.swapaxes(1,2)

    def verify(self):
        Q=np.linalg.inv(np.linalg.cholesky(self.tensor))
        severity=np.zeros(len(Q)); severity_t=[]
        for t in self.times:
            g=self.gram(t,self.sites)
            e=np.linalg.eigvalsh(Q@g@Q.swapaxes(1,2))
            v=np.maximum(e[:,1]-1,1-e[:,0]);severity=np.maximum(severity,v);severity_t.append(v.max())
        error=float(severity.max())
        if abs(error-self.reference_error)>4e-8:
            raise ArithmeticError(('old SPD and exact material field mismatch',error,self.reference_error))
        return severity,np.asarray(severity_t)
