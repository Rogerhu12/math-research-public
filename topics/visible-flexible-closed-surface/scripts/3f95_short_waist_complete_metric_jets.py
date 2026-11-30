"""Numeric six spatial jets and the separately frozen metric on the entire six-chart R395 waist."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def module(name):
    path = Path(__file__).with_name('3f95_short_waist_' + name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


A = module('outer_rotating_solve')
Eq = module('equator_c2')
Ref = module('reference_mean')
H = A.O.H
JET = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def tensor(model, path):
    if path is None:
        return None
    with np.load(path, allow_pickle=False) as raw:
        c = raw['c']
        modes = raw['ks']
        mult = int(raw['equator_multiplicity']) if 'equator_multiplicity' in raw else 1
        if (c.dtype != np.float64 or not np.isfinite(c).all() or float(raw['eps']) != .0025
                or not -.3883029695 <= raw['roots'][0] <= -.3883029692
                or raw['roots'][1] != .2 or not np.array_equal(modes, np.arange(1, len(modes) + 1))):
            raise ValueError('foreign waist coefficient basis or root')
        s = Eq.space(A, model, int(raw['spans']), modes, mult)
        return s, c.reshape(s.nr, s.nu, 3), hashlib.sha256(c.tobytes()).hexdigest()


def marker(j, pva):
    if j not in (1, 4):
        return
    p, v, u, a, b, d = [v[..., :2] for v in pva]
    dot = lambda x, y: np.sum(x * y, axis=-1)
    for side, k, n in ((1, 0, 1), (1, 1, 2), (1, 2, 3), (4, 0, 4)):
        if j != side:
            continue
        ang = 2 * np.pi * k / 3
        dx = p - 1.01 * np.array([np.cos(ang), np.sin(ang)])
        h2 = .003 ** 2
        q = dot(dx, dx) / h2
        use = q < 1
        if not use.any():
            continue
        z = q[use]
        w = 1-z
        e = 1 + n / 12
        f = 1e-7 * z ** e * w ** 6
        fp = 1e-7 * (e * z ** (e-1) * w ** 6 - 6*z**e*w**5)
        fpp = np.zeros_like(z)
        nz = z > 0
        y = z[nz]
        fpp[nz] = 1e-7 * (e*(e-1)*y**(e-2)*(1-y)**6
                            - 12*e*y**(e-1)*(1-y)**5 + 30*y**e*(1-y)**4)
        dx = dx[use]
        vv, uu = v[use], u[use]
        qt, qu = 2*dot(dx, vv)/h2, 2*dot(dx, uu)/h2
        vals = [f, fp*qt, fp*qu]
        for l, r, ll, rr, acc in ((vv, vv, qt, qt, a), (vv, uu, qt, qu, b), (uu, uu, qu, qu, d)):
            vals.append(fpp*ll*rr + fp*(2/h2)*(dot(l, r)+dot(dx, acc[use])))
        for jet, val in zip(pva, vals, strict=True):
            jet[..., 2][use] += val


class Waist:
    """j=0..5 follows the published chart order. x is the original chart parameter, h is in radians."""
    def __init__(self, field=None, reference=None):
        self.m = A.O.Outer()
        self.field = tensor(self.m, field)
        self.reference = tensor(self.m, reference)
        if reference is not None:
            Ref.parity(reference)
        self.field_id = self.field[2] if self.field is not None else 'R395-zero'
        self.metric_id = self.reference[2] if self.reference is not None else 'R395-original-angular-mean'

    def _data(self, j, x):
        m = self.m
        r, z, _, B, C, rt, zt, _, Bt, Ct = m.base(j, x)
        zero = np.zeros_like(r)
        if j in (1, 4):
            signz = 1 if j == 1 else -1
            Ctt = np.where(r >= m.ri, signz*m.sheet(r, 2)*m.flat**2, 0.)
            return r,z,B,C,rt,zt,Bt,Ct,zero,zero,zero,Ctt
        upper = j in (0, 2)
        outer = j in (0, 5)
        v = x if j in (2, 5) else 1-x
        _, rv, rtt, f, fp, fpp = H.terms(v,m.bs[int(not outer)],1 if outer else -1,
                                          m.rf if outer else 1.,m.width)
        ztt = (-1 if upper else 1)*H.C*fpp
        if not outer:
            return r,z,B,C,rt,zt,Bt,Ct,rtt,ztt,zero,zero
        w=v/m.width
        early=v<=m.width
        safe=np.where(early,1.,fp)
        den=np.where(early,5-6*w+2*w*w,1.)
        alpha=np.where(early,(1-w+2*w*w/7)*(20-30*w+12*w*w)/den**2, f*fpp/safe**2)
        beta=np.where(early,v*(1-w+2*w*w/7)/den,f/safe)
        p,pbar=m.sol.sol(v)
        pv=8*(rv*alpha-rtt*beta)*pbar/r
        Btt=-H.C*m.pout*(fpp*p+fp*pv)
        Ctt=(1 if upper else -1)*3*m.pout*(rtt*p+rv*pv)
        return r,z,B,C,rt,zt,Bt,Ct,rtt,ztt,Btt,Ctt

    def _jets(self, j, x, u, h, tensor_field, marks):
        x=np.atleast_1d(np.asarray(x,float))
        u=np.atleast_1d(np.asarray(u,float))
        if j not in range(6) or np.any((x<0)|(x>1)) or x.ndim!=1 or u.ndim!=1:
            raise ValueError('invalid six-chart radial/angle axes')
        data=self._data(j,x)
        r,z,B,C,rt,zt,Bt,Ct,rtt,ztt,Btt,Ctt=[a[:,None] for a in data]
        ep=self.m.eps
        co=np.cos(3*(u-h));si=np.sin(3*(u-h));er=np.cos(u);et=np.sin(u)
        def xyz(R,T,Z):
            return np.stack(np.broadcast_arrays(R*er-T*et,R*et+T*er,Z),axis=-1)
        out=[xyz(r-3*ep*B*co,ep*B*si,z+ep*C*co),
             xyz(rt-3*ep*Bt*co,ep*Bt*si,zt+ep*Ct*co),
             xyz(8*ep*B*si,r,-3*ep*C*si),
             xyz(rtt-3*ep*Btt*co,ep*Btt*si,ztt+ep*Ctt*co),
             xyz(8*ep*Bt*si,rt,-3*ep*Ct*si),
             xyz(24*ep*B*co-r,8*ep*B*si,-9*ep*C*co)]
        if marks:
            marker(j,out)
        if tensor_field is not None and j not in (2,3):
            s,c,_=tensor_field
            if j==5: length=s.arc.length(j,x)-s.arc.edges[5]+s.core
            if j==0: length=s.arc.length(j,x)+s.L/2
            if j==4: length=self.m.flat*x-(self.m.ri-1)
            if j==1: length=s.L-s.core+self.m.flat*x
            active=(length>=0)&(length<=s.L)
            q=np.clip(length/s.L,0,1)
            speed=np.hypot(rt[:,0],zt[:,0])
            ap=(rt[:,0]*rtt[:,0]+zt[:,0]*ztt[:,0])/speed
            b0,b1,b2=[s.bs(q,order) for order in range(3)]
            rb=[b0,b1*(speed/s.L)[:,None],b2*(speed/s.L)[:,None]**2+b1*(ap/s.L)[:,None]]
            ang=[A.J.fs(u-h,s.ks,k) for k in range(3)]
            cs,sn=np.cos(h),np.sin(h)
            R=np.array([[cs,sn,0],[-sn,cs,0],[0,0,1]])
            for i,(a,b) in enumerate(JET):
                rc=np.einsum('xr,rkc->xkc',rb[a]*active[:,None],c,optimize=True)
                out[i]+=np.einsum('xkc,uk->xuc',rc,ang[b],optimize=True)@R
        return np.stack(out,axis=-2)

    def jets(self,j,x,u,h=0.):
        """Return (len(x),len(u),6,3), physical P, X_x, X_u, X_xx, X_xu, X_uu."""
        return self._jets(j,x,u,h,self.field,True)

    def geometry(self,j,x,u):
        """Return g[...,2,2], Gamma[...,xx/xu/uu,x/u], K. All are float64 scientific observations."""
        x=np.atleast_1d(np.asarray(x,float));u=np.atleast_1d(np.asarray(u,float))
        def extract(Y,average):
            def dot(a,b):
                v=np.sum(a*b,axis=-1)
                if average:v=v.mean(axis=1,keepdims=True)
                return v
            _,V,U,Aa,Bb,Dd=np.moveaxis(Y,-2,0)
            t=[V,U];acc=[Aa,Bb,Dd]
            I=np.stack([np.stack([dot(a,b) for b in t],axis=-1) for a in t],axis=-2)
            inner=np.stack([np.stack([dot(a,b) for b in t],axis=-1) for a in acc],axis=-2)
            gamma=inner@np.linalg.inv(I)
            nAC=dot(Aa,Dd)-np.sum(gamma[...,0,:]*inner[...,2,:],axis=-1)
            nBB=dot(Bb,Bb)-np.sum(gamma[...,1,:]*inner[...,1,:],axis=-1)
            return I,gamma,(nAC-nBB)/np.linalg.det(I)
        m=4 if self.reference is None else max(4,len(self.reference[0].ks))
        angles=2*np.pi*np.arange(2*m+3)/(2*m+3)
        average=extract(self._jets(j,x,angles,0.,self.reference,False),True)
        static=extract(self._jets(j,x,u,0.,None,True),False)
        r=self.m.base(j,x)[0]
        stat=np.ones(x.shape,bool) if j in (2,3) else ((r<=self.m.ri) if j in (1,4) else np.zeros(x.shape,bool))
        out=[]
        for i,(av,st) in enumerate(zip(average,static,strict=True)):
            y=np.broadcast_to(av,st.shape).copy()
            # The certified moving metric has exact reflection parity.
            if i==0:y[...,0,1]=0;y[...,1,0]=0
            y[stat]=st[stat];out.append(y)
        return tuple(out)


def main():
    a=argparse.ArgumentParser()
    a.add_argument('queries',type=Path);a.add_argument('out',type=Path)
    a.add_argument('--field',type=Path);a.add_argument('--reference',type=Path)
    o=a.parse_args();q=json.loads(o.queries.read_text());w=Waist(o.field,o.reference)
    j=int(q['chart']);x=q['x'];u=q['u'];hs=q['h']
    jet=np.stack([w.jets(j,x,u,h) for h in hs]);g,Ga,K=w.geometry(j,x,u)
    np.savez(o.out,jets=jet,g=g,Gamma=Ga,K=K,field_id=w.field_id,metric_id=w.metric_id)
    print(json.dumps(dict(field=w.field_id,metric=w.metric_id,shape=jet.shape,K_range=[float(K.min()),float(K.max())],
                          archive=hashlib.sha256(o.out.read_bytes()).hexdigest())))


if __name__=='__main__':
    main()
