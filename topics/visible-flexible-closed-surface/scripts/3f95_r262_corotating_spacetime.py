"""Co-rotating Cartesian corrections on the original labelled material grid."""
from pathlib import Path
from types import SimpleNamespace
import hashlib

import numpy as np
from scipy.sparse import csr_matrix


def frame(h):
    a=1.5*float(h)
    co,si=np.cos(a),np.sin(a)
    return np.array(((co,-si,0.),(si,co,0.),(0.,0.,1.)))


def install(C,normal,sliced):
    R=C.R
    B=R.B
    digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    original_space=R.Space
    original_normal=normal.CompleteNormal

    class Space(original_space):
        def identity(self):
            return {**super().identity(),'correction_frame':'Q(3h/2) Cartesian at u-3h/2',
                    'corotating_physical_source':digest}

        def points(self,c,j,x,u,h):
            r=self.factors(j,np.asarray(x))[0]
            a=B.angular(np.asarray(u)-1.5*h,self.modes)
            delta=np.einsum('l,xr,uk,lrkc->xuc',self.time([h])[0],r,a,c,optimize=True)
            return self.parent.six(j,x,u,h)[0]+delta@frame(h).T

        def endpoint_gradient(self,groups,w0,w1):
            result=np.zeros(self.shape)
            for h,weights in ((0.,w0),(self.time_endpoint,w1)):
                start=0
                for j,v,u in groups:
                    stop=start+len(u)
                    result+=np.einsum('t,r,uk,uc->trkc',self.time([h])[0],
                        self.factors(j,np.array([v]))[0][0],B.angular(np.asarray(u)-1.5*h,self.modes),
                        weights[start:stop]@frame(h),optimize=True)
                    start=stop
                if start!=len(weights):raise ValueError('material point count')
            return result

        def registration(self,c,gradient=False):
            if not gradient:return super().registration(c,False)
            x,y=[np.concatenate([self.points(c,j,[v],u,h)[0] for j,v,u in self.groups])
                 for h in (0.,self.time_endpoint)]
            w=self.weights
            xc,yc=x-w@x,y-w@y
            left,singular,right=np.linalg.svd(xc.T@(w[:,None]*yc))
            rot=left@right
            err=yc-xc@rot
            delta=float(np.sqrt(np.sum(w[:,None]*err**2)))
            if delta<1e-12 or singular[-1]<1e-10*singular[0]:
                raise ArithmeticError('degenerate all-O(3) gradient')
            wy=w[:,None]*err/delta
            return delta,self.endpoint_gradient(self.groups,-wy@rot.T,wy)

        def optimization_material(self,c,gradient=False):
            if not gradient:return super().optimization_material(c,False)
            kind=self.material_witness['kind']
            if kind=='literal-outer-equator-opposite-chord':
                u=np.array([0.,np.pi])
            elif kind=='literal-outer-equator-triangle':
                u=2*np.pi*np.arange(3)/3
            else:raise ValueError('unknown material witness')
            x,y=[self.points(c,0,[0.],u,h)[0] for h in (0.,self.time_endpoint)]
            xc,yc=x-x.mean(axis=0),y-y.mean(axis=0)
            rx,ry=[float(np.sqrt(np.mean(np.sum(q*q,axis=-1)))) for q in (xc,yc)]
            # For two points the centered RMS is one half of the chord.
            delta=abs(ry-rx)
            if min(rx,ry,delta)<1e-12:raise ArithmeticError('degenerate material radii')
            sign=1 if ry>rx else -1
            return delta,self.endpoint_gradient([(0,0.,u)],-sign*xc/(len(u)*rx),
                                                sign*yc/(len(u)*ry))

    class Grid(sliced.Grid):
        def factors_at(self,h):
            if not hasattr(self,'_phase_cache'):self._phase_cache={}
            key=float(h)
            if key not in self._phase_cache:
                self._phase_cache[key]=([B.angular(self.u-1.5*key,self.s.modes,j)
                                        for j in range(3)],frame(key))
            return self._phase_cache[key]

        def apply(self,c,i):
            a,b=B.JET[i]
            out=np.empty((*self.point_shape,3))
            for j,h in enumerate(self.h):
                ang,q=self.factors_at(h)
                z=np.tensordot(self.T[j],c,axes=(0,0))
                z=np.einsum('xr,rkc->xkc',self.R[a],z,optimize=True)
                out[j]=np.einsum('uk,xkc->xuc',ang[b],z,optimize=True)@q.T
            return out

        def adjoint(self,y,i):
            a,b=B.JET[i]; out=np.zeros(self.s.shape)
            for j,h in enumerate(self.h):
                ang,q=self.factors_at(h)
                z=np.einsum('uk,xuc->xkc',ang[b],y[j]@q,optimize=True)
                z=np.einsum('xr,xkc->rkc',self.R[a],z,optimize=True)
                out+=self.T[j,:,None,None,None]*z[None]
            return out

        def sobolev_diagonal(self):
            r,dr=self.R[:2]; diagonal=np.zeros(self.s.shape[:-1])
            for j,h in enumerate(self.h):
                ang,_=self.factors_at(h);a,da=ang[:2]
                sums=np.einsum('xr,uk,xu->rk',dr**2,a**2,self.l**2+self.b**2,optimize=True)
                sums+=np.einsum('xr,uk,xu->rk',r**2,da**2,self.m**2,optimize=True)
                sums+=2*np.einsum('xr,uk,xu->rk',dr*r,a*da,self.b*self.m,optimize=True)
                diagonal+=self.T[j,:,None,None]**2*sums[None]
            return np.maximum(diagonal/self.npoints,1e-16)

    def actual_six(g,c,at):
        h,x,u=at
        ang,q=g.factors_at(g.h[h])
        out=g.base[h,x,u].copy()
        for i,(a,b) in enumerate(B.JET):
            out[i]+=np.einsum('t,r,k,trkc->c',g.T[h],g.R[a][x],ang[b][u],c,optimize=True)@q.T
        return out

    def coefficient_row(g,at,covectors):
        h,x,u=at;out=np.zeros(g.s.shape)
        ang,q=g.factors_at(g.h[h])
        for i,v in covectors:
            a,b=B.JET[i]
            out+=np.einsum('t,r,k,c->trkc',g.T[h],g.R[a][x],ang[b][u],v@q,optimize=True)
        return csr_matrix(out.reshape(1,-1))

    class BodyObservation:
        def __init__(self,z,ih,rotation):
            self.z,self.ih,self.rotation=z,ih,rotation
        def __getitem__(self,key):
            if key not in (2,3):raise IndexError('the Gram assembler requires its V,U')
            return self.z[key][self.ih:self.ih+1]@self.rotation

    class CompleteNormal(original_normal):
        def __init__(self,gs,obs,weights,scale,reg):
            grids=[]; observations=[]; masses=[]
            for grid,z,w in zip(gs,obs,weights,strict=True):
                for ih,h in enumerate(grid.h):
                    ang,q=grid.factors_at(h)
                    grids.append(SimpleNamespace(s=grid.s,R=grid.R,U=ang,l=grid.l,b=grid.b,m=grid.m,
                        labels=grid.labels,h=grid.h[ih:ih+1],T=grid.T[ih:ih+1],
                        npoints=len(grid.labels)*len(grid.u)))
                    observations.append(BodyObservation(z,ih,q))
                    masses.append(w[ih:ih+1])
            super().__init__(grids,observations,masses,scale,reg)

    R.Space=Space
    C.actual_six=actual_six
    C.coefficient_row=coefficient_row
    normal.CompleteNormal=CompleteNormal
    sliced.Grid=Grid
    return Grid
