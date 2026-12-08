"""Cartesian position, both tangents and all three second derivatives of the represented inverse harmonic chart."""
from pathlib import Path
from types import SimpleNamespace
import json
import numpy as np
import geometry as E
from harmonic_world import grid,wrapcoef,pull
from normal_density import Samples
from signed_repair import normal,Family,interp,coeff


class CanonicalWorld:
    def __init__(self,previous,source):
        self.root=Path(previous);self.source=source;self.family=Family(self.root)
        self.base=np.load(self.root/'geometry-reserved-canonical-conformal-controls.npz')
        self.labels=np.load(self.root/'actual-endpoint-labels-for-the-two-rotation-components.npz')['canonical']
        self.rec=json.loads((self.root/'frozen-two-signed-dense-endpoint-measures.json').read_text())
        self.extra=None
        if source=='three-corrections-and-time-windows':
            a=np.load(self.root/'compact-window-physical-curvature-correction.npz')
            self.knots,self.controls=a['parent_times'],a['parent'];self.lam,self.cap=float(a['lam']),float(a['cap'])
            self.extra=(a['centers'],a['width'],a['coefficients'],a['reference_times'],a['reference'])
            summary=json.loads((self.root/'compact-physical-late-time-correction-and-all-unchanged-stations.json').read_text())
            self.motions=summary['unchanged_signed'];self.focal=summary['curvature'];self.ball=summary['ball']
        elif source=='four-restoration-steps':
            a=np.load(self.root/'signed-measure-curvature-restored-physical-controls.npz')
            self.knots,self.controls=a['times'],a['coefficients'];self.lam,self.cap=float(a['diameter_scale']),float(a['reference_cap'])
            summary=json.loads((self.root/'actual-frozen-endpoint-witness-and-curvature-repair-with-full-real-metric.json').read_text())
            self.motions=summary['frozen_signed'];self.focal=summary['focal'];self.ball=summary['ball']
        else:raise ValueError('unknown canonical torus')
        if max(self.focal,self.ball)>=1 or min(self.motions)<=.3:
            raise ValueError('selected canonical world lacks a recorded finite geometry or motion margin')
        self.cache={};self.ref=None;self.get(0.)

    def at(self,t):
        value=coeff(self.knots,self.controls,t).copy()
        if self.extra is not None:
            c,w,P,S,B=self.extra
            a=np.maximum(0.,1-((t-c)/w)**2)**3;a/=max(1.,a.sum())
            value[:-2]+=a@P[:,:-1]+(a@P[:,-1])*(coeff(S,B,t)[:-2]-value[:-2])
        return value

    def get(self,t):
        t=float(t)
        if t not in self.cache:
            sh=(95,107)
            ph,self.ref=normal.inputs(self.family,interp(t,self.base['times'],self.base['coeff']),t,sh,(9,11),
                                      np.array([[.171,.419]]),self.cap,self.ref)
            v=self.at(t);o,T,L,dL,res=ph.linear(v[:-2])
            raw=grid(*sh).reshape(-1,2);chart=wrapcoef(o.U.reshape(-1,2)-raw,*sh)
            self.cache[t]=SimpleNamespace(chart=chart,shift=ph.shift+v[-2:],sh=sh,c=ph.c,n=ph.n,b=ph.b,
                       h=v[:-2],matrix=L.T*np.sqrt(self.ref.A/o.density.mean()),reference_response=res)
        return self.cache[t]

    def jets(self,t,z):
        p=self.get(t);x,DU=pull(p.chart,z-p.shift);J=np.linalg.inv(DU)
        raw=Samples(p.c,x,p.n,p.b).field(p.h)@p.matrix
        chartjet=E.Basis(x,*p.sh,2).jets(p.chart)
        Hc=chartjet[:,[3,4,4,5]].reshape(-1,2,2,2)
        HF=raw[:,[3,4,4,5]].reshape(-1,2,2,3)
        tangent=J.swapaxes(1,2)@raw[:,1:3]
        covariant=HF-np.einsum('pabi,pij->pabj',Hc,tangent)
        second=np.einsum('pia,pjb,pijc->pabc',J,J,covariant)
        return np.stack([raw[:,0],tangent[:,0],tangent[:,1],second[:,0,0],second[:,0,1],second[:,1,1]],axis=1)

    def check(self,t,z):
        W=self.jets(t,z);worst=[]
        for h in [3e-5,8e-6]:
            errors=[]
            for j in (0,1):
                d=np.eye(2)[j]*h
                plus=self.jets(t,(z+d)%1);minus=self.jets(t,(z-d)%1)
                diff=(plus[:,:3]-minus[:,:3])/(2*h)
                expected=W[:,[1+j,3+j,4+j]]
                errors.append(np.max(abs(diff-expected))/max(1.,np.max(abs(expected))))
            worst.append(max(errors))
        return min(worst)
