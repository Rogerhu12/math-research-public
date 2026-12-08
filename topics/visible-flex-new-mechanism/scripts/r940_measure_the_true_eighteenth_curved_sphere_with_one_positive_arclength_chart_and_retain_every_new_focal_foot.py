"""One registered eighteenth physical sphere, two curved quadratic meshes, and a geometry-only comparison chart."""
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import CubicHermiteSpline

from complete_frozen_world import CompoundedCarrier, read
from curved_material_quadratic import (Atlas, ReciprocalDerivatives, angular_mesh, radial_mesh, make_rows, fields, parts)
from joined_material import member
from open_orbit_green import OrbitFields


class Windows:
    """Accumulate pointwise radius/diameter inequalities and keep their actual limiting stations."""
    def __init__(self):
        self.low = [0., None]
        self.high_k = [float('inf'), None]
        self.high_n = [float('inf'), None]
        self.count = 0
        self.hits = []

    def add(self, name, q, t, W, original=None):
        X = W[:, 0]
        normal = -np.cross(W[:, 1], W[:, 2])
        area = np.linalg.norm(normal, axis=1)
        if np.min(area) <= 0 or not np.all(np.isfinite(W)):
            raise ArithmeticError(('singular material frame', name))
        normal /= area[:, None]
        g = W[:, 1:3] @ W[:, 1:3].transpose(0, 2, 1)
        l,m,n = np.einsum('nki,ni->nk', W[:,3:], normal).T
        mean = (l*g[:,1,1] + n*g[:,0,0] - 2*m*g[:,0,1]) / (2*area**2)
        k = abs(mean) + np.sqrt(np.maximum(0., mean**2 - (l*n-m*m)/area**2))
        An = normal * np.array([1.,.116,4.])
        d_sm = 10*(np.einsum('ni,ni->n', X, An)-.005) / np.einsum('ni,ni->n', normal, An)
        limits = (2*np.linalg.norm(X, axis=1), 10/np.maximum(1e-30,k), d_sm)
        for keep, vv, sign in zip((self.low,self.high_k,self.high_n), limits, (1,-1,-1)):
            ix = int(np.argmax(sign*vv))
            if sign*(vv[ix]-keep[0])>0:
                location = dict(block=name, u_or_index=float(q[ix]), second_parameter=float(t),
                                raw_angular_argument=float(original[ix]) if original is not None else None,
                                world=X[ix].tolist())
                keep[:] = [float(vv[ix]), location]
        self.count += len(X)
        # Candidate geometrically limiting feet can go straight into the next physical exchange.
        ix = np.argsort(-k)[:min(3, len(k))]
        self.hits.extend((float(k[i]), name, float(q[i]), float(t), W[i].copy()) for i in ix)

    def report(self, d):
        return dict(stations=int(self.count), d_min=self.low, d_max_focal=self.high_k,
                    d_max_support=self.high_n, width=float(min(self.high_k[0],self.high_n[0])-self.low[0]),
                    existing_d=float(d), curvature_margin=10/d-10/self.high_k[0])


class ArcAtlas(Atlas):
    """Positive periodic cubic speed, frozen to the nominal side. All physical maps keep these labels."""
    def __init__(self, model, ns, window):
        super().__init__(model)
        self.ns = ns
        self.window = window
        self.sgrid = np.linspace(0.,self.P,ns+1)
        self.metric_cache = {}
        self.adapt = True
        self.orig = None

    def speed_data(self, t):
        if t in self.metric_cache:
            return self.metric_cache[t]
        s = self.sgrid[:-1]
        W = self.model.base.side_patch(s,np.full_like(s,t))
        h = np.linalg.norm(W[:,1],axis=1)
        ht = np.einsum('ni,ni->n',W[:,1],W[:,4])/h
        z = np.clip(t/.17,0.,1.)
        a = z**3*(10-15*z+6*z*z)
        at = (30*z*z*(1-z)**2/.17) if 0<t<.17 else 0.
        def spline(f):
            left,right = np.roll(f,1),np.roll(f,-1)
            val = (left+4*f+right)/6
            slope = (right-left)/(2*(self.P/self.ns))
            return CubicHermiteSpline(self.sgrid,np.r_[val,val[0]],np.r_[slope,slope[0]])
        hs = spline(1+a*(h-1))
        dhs = spline(at*(h-1)+a*ht)
        I=hs.antiderivative(); It=dhs.antiderivative()
        table=I(self.sgrid); norm=float(table[-1]); norm_t=float(It(self.P))
        if np.min(np.diff(table))<=0:
            raise ArithmeticError('nonpositive periodic arclength density')
        row=(hs,I,It,table,norm,norm_t)
        self.metric_cache[t]=row
        return row

    def labels(self,x,t):
        h,I,It,table,C,Ct=self.speed_data(t)
        theta=x/(2*np.pi)
        target=C*theta
        j=np.clip(np.searchsorted(table,target,side='right')-1,0,len(table)-2)
        lo=self.sgrid[j].copy();hi=self.sgrid[j+1].copy()
        for _ in range(38):
            mid=(lo+hi)/2
            right=I(mid)<target
            lo=np.where(right,mid,lo);hi=np.where(right,hi,mid)
        s=(lo+hi)/2
        v=h(s)
        if np.min(v)<=0 or np.max(abs(I(s)-target))>3e-10:
            raise ArithmeticError('inverse of fixed periodic speed')
        return s/self.scale,C/(2*np.pi*v*self.scale),(theta*Ct-It(s))/(v*self.scale)

    def rim(self,x):
        if not self.adapt:
            return super().rim(x)
        y,yx,_=self.labels(x,1.)
        radius,phi,rs,ps=super().rim(y)
        phi=x+np.angle(np.exp(1j*(phi-x)))
        if np.min(ps*yx)<=0 or np.max(abs(phi-x))>=np.pi/2:
            raise ArithmeticError('registered side and polar charts disagree on winding')
        return radius,phi,rs*yx,ps*yx

    def tensors(self, kind, x, t):
        if kind=='side' and self.adapt:
            y,yx,yt=self.labels(x,t)
        else:
            y=x;yx=1.;yt=0.
        keep=[]
        self.observer=lambda kk,q,z,W,Es,Et:keep.append((W,Es,Et))
        super().tensors(kind,y,t)
        self.observer=None
        W,Es,Et=keep[0]
        if kind=='side' and self.adapt:
            Et=Et+Es*yt[:,None];Es=Es*yx[:,None]
        area=np.linalg.norm(np.cross(Es,Et),axis=1)
        B=np.empty((len(x),2,2))
        B[:,0,0]=np.einsum('ni,ni->n',Et,Et)/area
        B[:,1,1]=np.einsum('ni,ni->n',Es,Es)/area
        B[:,0,1]=B[:,1,0]=-np.einsum('ni,ni->n',Es,Et)/area
        self.window.add(kind,x,t,W,y)
        return B,area,[0.,0.,0.]


def geometry_only(atlas,angles,radial,order):
    q=(leggauss(order)[0]+1)/2
    x=(angles[:-1,None]+np.diff(angles)[:,None]*q).ravel()
    for kind,ts in radial:
        for t0,t1 in zip(ts,ts[1:]):
            for qt in q:
                atlas.tensors(kind,x,t0+(t1-t0)*qt)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text()); root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f: base={k:f[k] for k in f.files}
    mod=CompoundedCarrier(base,base)
    mod.base.waist.inverse_k=ReciprocalDerivatives(mod.base.waist)
    art=cfg['end_archive']
    for j in range(1,5):
        p=read(root,art,f'accepted-single-model-three-screen-step-{j:02d}.npz')
        mod.orbits.append((OrbitFields(p['centers'],p['radii'],p['components']),p['c']))
    d=float(p['d'])
    windows=[]
    for i in range(3):
        name=f'single-frozen-sphere-most-recent-closed-state-{i}.npz' if i<2 else 'last-shifted-physical-guard-and-contact-stations.npz'
        W=read(root,art,name,['W6'])['W6']; win=Windows()
        for l in range(0,len(W),16000):
            v=W[l:l+16000];win.add('stored-'+str(i),np.arange(len(v))+l,0.,v)
        windows.append(win)
        print('RECOVERED_EIGHTEENTH_SAVED_WINDOW',i,json.dumps(win.report(d)),flush=True)
    checks={}
    def checkpoint(tag,j,win):
        windows.append(win); checks[tag+'-'+str(j)]=win.report(d)
        low=max(w.low[0] for w in windows);hi=min(min(w.high_k[0],w.high_n[0]) for w in windows)
        summary=dict(windows=checks,combined_sampled_d=[float(low),float(hi)],actual_d=d)
        (out/'eighteenth-curved-geometry-and-diameter-window.json').write_text(json.dumps(summary,indent=2))
        print('TRUE_EIGHTEENTH_WINDOW',tag,j,json.dumps(win.report(d)),'COMBINED',low,hi,flush=True)
        worst=sorted(win.hits,key=lambda item:-item[0])[:220]
        np.savez_compressed(out/f'eighteenth-limiting-world-and-material-feet-{tag}-{j}.npz',
                            curvature=[p[0] for p in worst],chart=[p[1] for p in worst],
                            u=[p[2] for p in worst],t=[p[3] for p in worst],W6=[p[4] for p in worst],
                            combined_d=[low,hi],d=d)
    for j,nx in enumerate(cfg['angular_intervals']):
        orig=Windows();atlas=ArcAtlas(mod,cfg['speed_coefficients'],orig)
        atlas.adapt=False;angles=angular_mesh(atlas.P,nx);radial=radial_mesh(j>0)
        geometry_only(atlas,angles,radial,3)
        checkpoint('old-material',j,orig)
        if j==1:
            hold=Windows();atlas.window=hold;geometry_only(atlas,angles,radial,4)
            checkpoint('old-material-hold',j,hold)
        arc=Windows();atlas.window=arc;atlas.adapt=True
        # The waist and negative-shoulder pieces keep their exact old material. Per-row side speed near them is 1.
        rows,n,waist,tail,summary=make_rows(atlas,angles,radial,3)
        checkpoint('arclength',j,arc)
        U=fields(rows,n,waist,tail)
        report=parts(rows,*U)
        print('TRUE_EIGHTEENTH_REGISTERED_FIELDS',j,int(n),json.dumps(report),flush=True)
        np.savez_compressed(out/f'eighteenth-arclength-complete-curved-sphere-fields-{j}.npz',
                            angles=angles,green=U[0],theta=U[1],stream=U[2],test=U[3],**dict(radial))
        del rows
        checks['price-'+str(j)]=report
        if j in cfg['verify']:
            hold=Windows();atlas.window=hold;rows,nn,_,tt,meta=make_rows(atlas,angles,radial,4)
            if nn!=n or tt!=tail:raise ArithmeticError('candidate test changed on verification')
            checks['price-blind-'+str(j)]=parts(rows,*U);checkpoint('arclength-hold',j,hold)
            print('TRUE_EIGHTEENTH_REGISTERED_INDEPENDENT',j,json.dumps(checks['price-blind-'+str(j)]),flush=True)
            del rows
        (out/'eighteenth-material-chart-prices.json').write_text(json.dumps(checks,indent=2))


if __name__=='__main__':
    main()
