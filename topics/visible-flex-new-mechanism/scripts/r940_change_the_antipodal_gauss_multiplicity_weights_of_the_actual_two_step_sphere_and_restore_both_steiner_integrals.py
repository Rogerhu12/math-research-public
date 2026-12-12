"""Push the actual oriented normal distribution by a physical positive linear map at every time."""
from pathlib import Path
from types import SimpleNamespace
import json
import sys

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation

import r940_construct_an_arclength_registered_material_circle_through_all_actual_marks_of_the_certified_two_step_sphere as old


def tr(x):
    return np.swapaxes(x, -2, -1)


def apply(A, D):
    return np.einsum('ij,njk->nik', A, D)


def jets(model, t, p, raw=False):
    c, sec = model.get(float(t))
    if raw:
        b, n, j = model.model.rawB, p, np.eye(2)
    else:
        obj, n, j = model.model.site(float(t), p)
        b = obj.B
    x, N, dX, dN, _ = old.lat.prior.base.surface(SimpleNamespace(B=(b @ c)[:, :, None]), n, sec)
    return x, N, dX @ j, dN @ j


def cross(D):
    return np.cross(D[:, :, 0], D[:, :, 1])


def exponential(H):
    v, e = np.linalg.eigh((H+H.T)/2)
    return (e*np.exp(v)) @ e.T, (e*np.exp(-v)) @ e.T


def transform(data, A, L):
    x, N, D, B = data
    v = N @ A.T
    norm = np.linalg.norm(v, axis=1)
    n = v / norm[:,None]
    dp = apply(A, B)
    dn = (dp - n[:,:,None]*np.einsum('ni,nij->nj', n, dp)[:,None,:]) / norm[:,None,None]
    return x @ L.T, n, apply(L, D), dn


def curv(data):
    x,n,D,B=data
    G = tr(D) @ D
    b = tr(D) @ B
    J = np.linalg.norm(cross(D),axis=1)
    C = np.linalg.inv(np.linalg.cholesky(G))
    shape = C @ ((b+tr(b))/2) @ tr(C)
    return G, np.linalg.eigvalsh(shape), J


def data_moments(data, w):
    _, k, j = curv(data)
    a = float(w @ j)
    m = float((w*j) @ k.sum(axis=1) / 2)
    return a,m,m*m-4*np.pi*a


def normalized(data, scale, parallel):
    x,n,D,B=data
    return scale*x+parallel*n,n,scale*D+parallel*B,B


class Sections:
    def __init__(self,root,cfg,order):
        self.m=old.Actual(root,dict(cfg,order=order))
        self.p,self.w=old.lat.loop.joint.quad(order)
        j0=jets(self.m,0.,self.p,True)
        self.target=data_moments(j0,self.w)
        assert self.target[2]>0
        self.mass0=self.positive_weights(j0).sum()
        f=np.load(next(root.rglob('frozen-full-tensor-parallel-physical-and-material-movie.npz')))
        self.weights=f['weights'][:,self.m.mark_ids]
        self.init=jets(self.m,0.,self.m.marks)[0]

    def positive_weights(self,data):
        x,n,D,B=data
        orientation=np.sign(np.einsum('ni,ni->n',n,cross(D)))
        assert abs(orientation).min()==1
        return self.w*np.maximum(0.,orientation*np.einsum('ni,ni->n',n,cross(B)))

    def fit(self,t,cfg):
        data=jets(self.m,t,self.p,True); n=data[1]; w=self.positive_weights(data)
        tensor=(n.T*w)@n ; tensor-=np.eye(3)*np.trace(tensor)/3
        value=w.sum()-self.mass0
        if abs(value)<1e-11:
            return np.zeros((3,3)),value,True
        norm=np.linalg.norm(tensor)
        if norm<1e-12:
            return np.zeros((3,3)),value,False
        # The signed linearized direction strictly moves towards the common value.
        direction=np.sign(value)*tensor/norm
        def error(a):
            A,_=exponential(a*direction)
            return w @ np.linalg.norm(n@A.T,axis=1)**-3-self.mass0
        previous=0.; old_value=value; best=(abs(value),0.)
        for a in np.linspace(0,cfg['max_log_affine'],cfg['brackets']+1)[1:]:
            new_value=error(a)
            best=min(best,(abs(new_value),a))
            if new_value*old_value<=0:
                step=brentq(error,previous,a,xtol=2e-14)
                return step*direction,error(step),True
            previous=a; old_value=new_value
        return best[1]*direction,error(best[1]),False

    def evaluate(self,t,H,sites,wh):
        A,L=exponential(H); data=jets(self.m,t,self.p,True)
        x=transform(data,A,L); area,mean,excess=data_moments(x,self.w)
        if excess<=0:return None
        scale=np.sqrt(self.target[2]/excess)
        offset=(self.target[1]-scale*mean)/(4*np.pi)
        m=self.positive_weights(data)@np.linalg.norm(data[1]@A.T,axis=1)**-3
        _,k0,_=curv(x)
        if np.min(scale+offset*k0)<=0:return None
        norm=normalized(x,scale,offset); check=data_moments(norm,self.w)
        obj=normalized(transform(jets(self.m,t,sites),A,L),scale,offset)
        G,k,_=curv(obj); log=np.log(np.linalg.eigvalsh(wh@G@tr(wh)))
        signs=np.full(2,np.nan)
        if t==1:
            marks=normalized(transform(jets(self.m,t,self.m.marks),A,L),scale,offset)[0]
            signs=old.lat.old.signed_values(self.init,marks,self.weights)
        return [float(m-self.mass0),float(np.max(abs(log))),float(np.max(np.abs(k))),
            float(np.min(np.sum(obj[0]*obj[1],axis=1))),float(scale),float(offset),
            float(check[0]-self.target[0]),float(check[1]-self.target[1]),*signs]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=Path(sys.argv[2]),Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    R=cfg['existing_true_initial_diameter_upper']/10
    fit=Sections(root,cfg,cfg['order']);ts=np.linspace(0,1,cfg['times'])
    controls, error, solved=zip(*(fit.fit(float(t),cfg) for t in ts))
    print('ACTUAL NORMAL PUSHFORWARD ROOTS',sum(solved),len(ts),max(abs(np.asarray(error))),
          max(np.linalg.norm(h) for h in controls),flush=True)
    interp=PchipInterpolator(ts,np.asarray(controls),axis=0)
    audit=Sections(root,cfg,cfg['audit_order']); times=np.linspace(0,1,2*len(ts)-1)
    sites=old.lat.loop.joint.sphere(cfg['audit_level'])[0]@Rotation.from_rotvec([.191,-.115,.083]).as_matrix()
    g0=curv(jets(audit.m,0.,sites))[0];wh=np.linalg.inv(np.linalg.cholesky(g0))
    hist={}; rows={}; selected=0.
    for frac in cfg['fractions']:
        outrows=[audit.evaluate(float(t),frac*interp(t),sites,wh) for t in times]
        if any(x is None for x in outrows):
            print('PARALLEL ROOT OR IMMERSION EXIT',frac,flush=True);continue
        values=np.asarray(outrows);x=np.array([abs(values[:,0]).max(),values[:,1].max(),R*values[:,2].max(),
            values[:,3].min()-R,*(values[-1,-2:]-3*R),abs(values[:,6]).max(),abs(values[:,7]).max()])
        hist[str(frac)]=x.tolist();rows[str(frac)]=values
        print('TRUE NORMAL REDISTRIBUTION AND RETURNED SPATIAL SPECTRA',frac,x.tolist(),flush=True)
        if frac and x[0]<hist['0'][0] and x[2]<cfg['focal_limit'] and min(x[3:6])>0:
            if selected==0 or x[0]<hist[str(selected)][0]:selected=frac
    print('BEST FINITE GEOMETRICALLY ADMISSIBLE FRACTION',selected,flush=True)
    np.savez_compressed(out/'actual-symmetric-positive-normal-pushforwards-and-physical-positions.npz',
        times=ts,controls=controls,target=fit.target,work_mass=fit.mass0,
        roots=solved,work_error=error,audit_times=times,selected=selected,
        **{'audit_'+k:v for k,v in rows.items()})
    (out/'finite-positive-mass-and-full-geometry-comparison.json').write_text(json.dumps(hist))


if __name__=='__main__':
    main()
