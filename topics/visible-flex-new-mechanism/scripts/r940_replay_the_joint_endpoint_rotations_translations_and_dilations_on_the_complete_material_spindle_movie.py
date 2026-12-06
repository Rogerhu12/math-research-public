"""Replay the accepted open-neighborhood maps in their actual order, with the correct shared time guards."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_restore_every_accepted_compact_oriented_depth_strain_on_the_complete_spindle_with_its_actual_polar_cell_guard as parent_movie
import r940_apply_compact_rigid_rotations_translations_and_homotheties_on_the_two_actual_end_neighborhoods_of_an_ordered_spindle_contact as motion

full = parent_movie.full


class Movie:
    def __init__(self, cfg, src, parent=None):
        self.parent = parent_movie.Movie(cfg,src) if parent is None else parent
        self.ts = self.parent.ts
        self.initial = self.parent.initial
        self.clearance = self.parent.clearance
        self.groups = []
        self.speeds = []
        for name in cfg['accepted_joint_contact_plateaus']:
            with np.load(Path(src)/name) as d:
                j = int(d['index'])
                if j <= 0 or d['time'] != self.ts[j]:
                    raise ValueError("A restored contact group has a different material time")
                fields = []
                for C,k,e,R,width,f,c in zip(d['center'],d['kind'],d['axis'],d['rotation'],d['widths'],d['flat'],d['coefficient'],strict=True):
                    F = motion.Plateau(C,k,e,R,width,float(f))
                    if c == 0:
                        continue
                    extent = sum(Q(float(h))*abs(Q(float(a))) for h,a in zip(F.widths,F.rotation[:,2]))
                    if Q(float(C[2])) - extent <= Q(52,1000)+Q(1,10**10):
                        raise ArithmeticError("A restored spheroidal support meets the protected waist")
                    speed = F.bound(c)
                    if speed <= .60:
                        raise ArithmeticError("A translation or dilation reverses its line or ray")
                    fields.append((F,float(c)))
                    self.speeds.append(float(speed))
                if not fields:
                    raise ValueError("A restored contact step is empty")
                b = float(d['extra_height'])
                if abs(b) >= .02:
                    raise ArithmeticError("A terminal height correction exceeds its positive-speed range")
                self.groups.append((j,fields,b))
        self.cache = None

    def layers(self,t):
        if self.cache is not None and self.cache[0]==t:
            return self.cache[1]
        if not self.ts[0] <= t <= self.ts[-1]:
            raise ValueError("Time outside the physical family")
        ix = int(np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2))
        v = full.base.smooth((t-self.ts[ix])/(self.ts[ix+1]-self.ts[ix]))
        weights = {ix:1-v,ix+1:v}
        H = self.parent.hard(t)
        operations = []
        for j,fields,b in self.groups:
            w = weights.get(j,0.)
            if w == 0:
                continue
            cover = full.base.Cover(H[:2])
            args = []
            for F,c in fields:
                gate = full.base.smooth((motion.guard.clearance(F,cover)-.00030)/.00070)
                if gate:
                    args.append((F,float(w*gate*c)))
            cap,err = self.clearance(H[:2],1.49,.723,192,29)
            dz = float(w*b*full.base.smooth((float(np.min(cap[:,2]))-err-.67)/.0005))
            operations.append((args,dz))
            if dz:
                X,N,*aux=H
                B,dB,F=full.base.old.initial.axial.profile(X[:,2],.25,.67)
                if np.any(B) or np.any(dB):
                    raise ArithmeticError("A true marked point entered the vertical transition")
                X=X.copy()
                X[:,2]+=dz*F
                H=(X,N,*aux)
        self.cache = t,(operations,H)
        return self.cache[1]

    def hard(self,t):
        return self.layers(t)[1]

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        operations,_=self.layers(t)
        if operations:
            W=full.base.core.pack(F)
            for fields,dz in operations:
                for field,c in fields:
                    W=field.apply(W,c)
                W=full.height(W,dz)
            values,_,_=full.base.core.area.forms(W,F['N'])
            F.update(values,frame=values['T'],I=values['G'])
        if not second:
            F.pop('acc',None)
        return F


def main(cfg,src,out):
    tic=time.perf_counter()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src)
    rows=[]
    for j in (3,8):
        with np.load(src/f'actual-contact-plateau-patch-{j}.npz') as a:
            uv,K,W=a['coordinate'],a['K'],a['W']
            ids=np.unique(np.r_[np.argmax(abs(K).max(axis=1)),np.linspace(0,len(K)-1,53,dtype=int)])
            f=M.eval(M.ts[j],uv[ids,0],uv[ids,1],True)
            we=float(abs(full.base.core.pack(f)-W[:,ids]).max());ke=float(abs(f['K']-K[ids]).max())
            if max(we,ke)>4e-8:raise ArithmeticError(("Changed graph six-jet",j,we,ke))
            for a0 in (.27,.79):
                t=M.ts[j-1]+a0*(M.ts[j]-M.ts[j-1])
                F=M.eval(t,uv[ids[:7],0],uv[ids[:7],1],True)
                if not np.isfinite(full.base.core.pack(F)).all():raise ArithmeticError("Intermediate graph failed")
            with np.load(src/f'actual-contact-plateau-independent-{j}.npz') as raw:
                uv2,W2,K2=raw['coordinate'],raw['W'],raw['K']
                ii=np.unique(np.r_[np.argmax(abs(K2).max(axis=1)),np.linspace(0,len(uv2)-1,17,dtype=int)])
                g=M.eval(M.ts[j],uv2[ii,0],uv2[ii,1],True)
                w2=float(abs(full.base.core.pack(g)-W2[:,ii]).max())
                k2=float(abs(g['K']-K2[ii]).max())
                if max(w2,k2)>4e-8:raise ArithmeticError(('Independent bare points changed',j,w2,k2))
            rows.append(dict(index=j,points=len(ids),independent_points=len(ii),intermediate_points=14,maximum_six_jet_error=we,maximum_K_error=ke,independent_six_jet_error=w2,independent_curvature_error=k2))
    report=dict(seconds=time.perf_counter()-tic,anchors=rows,minimum_global_line_speed=float(min(M.speeds)),groups=len(M.groups),nonzero_maps=len(M.speeds))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_ENTIRE_TWO_ENDED_MOVIE',json.dumps(report),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
