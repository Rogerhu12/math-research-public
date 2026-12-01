"""The literal complete grids, assembled and applied one original time at once.

No spatial point, time, physical coefficient, residual, or reference component
is removed.  Only allocation and summation order change.  Own cache files are
reproducible local intermediates, never repository or workflow artifacts.
"""
from contextlib import contextmanager
import gc
import hashlib
import importlib.util
import mmap
import os
from pathlib import Path
import resource

import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


S = module('3f95_root_rolled_streamed_spacetime')
R, B = S.R, S.R.B
counter = 0


def discard(*arrays):
    """Release clean mapped pages; the literal file remains available."""
    seen = set()
    for value in arrays:
        while value is not None:
            if isinstance(value,np.memmap):
                mm = value._mmap
                if id(mm) not in seen:
                    seen.add(id(mm))
                    if hasattr(mm,'madvise'):
                        mm.madvise(mmap.MADV_DONTNEED)
                break
            value = getattr(value,'base',None)


def existing_cache_or_map(array,name):
    if isinstance(array,np.memmap) and Path(array.filename).parent == S.CACHE:
        return array
    return S.mapped(array,name)


class LiteralParentFrames:
    """Recompute the unchanged parent with the original chart/vector arguments."""
    def __init__(self, grid):
        self.s, self.blocks, self.u = grid.s, grid.blocks, grid.u
        self.h = grid.h.copy()
        self.shape = (*grid.point_shape, 6, 3)
        self.ndim, self.dtype = 5, np.dtype(float)
        self.cached_index, self.cached_frame = None, None

    def frame(self, ih):
        ih = int(ih)
        if ih < 0:
            ih += len(self.h)
        if ih != self.cached_index:
            self.cached_frame = np.concatenate([
                np.stack(self.s.parent.six(j,x,self.u,self.h[ih]),axis=-2)
                for j,x in self.blocks])
            self.cached_index = ih
        return self.cached_frame

    def __getitem__(self, key):
        key = key if isinstance(key,tuple) else (key,)
        first, rest = key[0], key[1:]
        if isinstance(first,(int,np.integer)):
            return self.frame(first)[rest] if rest else self.frame(first)
        if first is Ellipsis:
            return np.asarray(self)[key]
        indices = np.arange(len(self.h))[first]
        result = np.stack([self.frame(i) for i in np.atleast_1d(indices)])
        return result[(slice(None),*rest)] if rest else result

    def __array__(self, dtype=None, copy=None):
        result = np.stack([self.frame(i) for i in range(len(self.h))])
        if dtype is not None:
            result = result.astype(dtype,copy=False)
        return result


class Grid(S.OriginalGrid):
    def __init__(self,s,radial,angles,phases,offset,label):
        global counter
        self.s,self.label = s,label
        self.number = counter
        counter += 1
        u = 2*np.pi*(np.arange(angles)+offset)/angles
        marks = np.concatenate([a+np.array([-.003,-.0015,0,.0015,.003])
                                for a in 2*np.pi*np.arange(3)/3])
        extra_angles=getattr(s.parent,'material_angular_nodes',())
        self.u = np.unique(np.mod(np.r_[u,marks,extra_angles],2*np.pi))
        if offset == .5:
            self.h = np.linspace(0,B.END,phases)
        else:
            self.h = np.unique(np.r_[0.,B.END,B.END*(np.arange(phases-1)+offset)/(phases-1)])
        self.T = s.time(self.h)
        self.U = [B.angular(self.u,s.modes,d) for d in range(3)]
        native_radial=getattr(s.parent,'material_radial_nodes',{})
        self.blocks = [(j,np.unique(np.r_[B.radial_points(s.m,j,radial,offset),
                            native_radial.get(j,())])) for j in range(6)]
        self.labels = [(j,float(v)) for j,x in self.blocks for v in x]
        rad,metric,gamma,kg = [],[],[],[]
        for j,x in self.blocks:
            rad.append(s.factors(j,x))
            gg,ga,kk = s.reference.geometry(j,x,self.u)
            metric.append(gg);gamma.append(ga);kg.append(kk)
        self.R = [np.concatenate(q) for q in zip(*rad,strict=True)]
        self.metric = S.mapped(np.concatenate(metric),self.prefix('metric'))
        self.gamma = S.mapped(np.concatenate(gamma),self.prefix('gamma'))
        self.kg = S.mapped(np.concatenate(kg),self.prefix('kg'))
        self.point_shape = (len(self.h),len(self.labels),len(self.u))
        self.npoints = int(np.prod(self.point_shape))
        if os.environ.get('VISIBLE_COMPLETE_RECOMPUTE_BASE') == '1':
            self.base = LiteralParentFrames(self)
        else:
            path = S.CACHE/(self.prefix('base')+'.new.npy')
            base = np.lib.format.open_memmap(path,mode='w+',dtype=float,
                                           shape=(*self.point_shape,6,3))
            start = 0
            for j,x in self.blocks:
                for ih,h in enumerate(self.h):
                    base[ih,start:start+len(x)] = np.stack(s.parent.six(j,x,self.u,h),axis=-2)
                    base.flush()
                    discard(base)
                start += len(x)
            base.flush()
            destination = S.CACHE/(self.prefix('base')+'.npy')
            os.replace(path,destination)
            del base
            self.base = np.load(destination,mmap_mode='r',allow_pickle=False)
        E,F,G = self.metric[...,0,0],self.metric[...,0,1],self.metric[...,1,1]
        self.l = 1/np.sqrt(E)
        self.m = 1/np.sqrt(G-F*F/E)
        self.b = -self.m*F/E
        self._diagonal = self.sobolev_diagonal()
        B.emit('prepared-literal-time-sliced-six-chart-grid',label=label,
               axes=list(self.point_shape),points=self.npoints,
               gaussian_range=[float(self.kg.min()),float(self.kg.max())],
               spatial_points_removed=False,time_slices_removed=False,
               family_angular_nodes=len(extra_angles),
               family_radial_nodes=sum(len(v) for v in native_radial.values()),
               parent_base_recomputed=isinstance(self.base,LiteralParentFrames),
               max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        discard(self.base,self.metric,self.gamma,self.kg)

    def prefix(self,name):
        return 'time-sliced-%d-%s'%(self.number,name)

    @contextmanager
    def slice(self,ih,need_base=True):
        original = self.h,self.T,self.base,self.point_shape
        try:
            self.h = original[0][ih:ih+1]
            self.T = original[1][ih:ih+1]
            self.base = original[2][ih:ih+1] if need_base else None
            self.point_shape = (1,*original[3][1:])
            yield
        finally:
            self.h,self.T,self.base,self.point_shape = original

    def reduce(self,rows):
        peak = max(rows,key=lambda x:x['peak'])
        curvature = max(rows,key=lambda x:x['K'])
        out = dict(peak=peak['peak'],at=peak['at'],K=curvature['K'],
                   K_at=curvature['K_at'],grid=self.label,
                   actual_points=self.npoints,actual_time_slices=len(self.h))
        for key in ('offset','diameter_sample'):
            out[key] = max(x[key] for x in rows)
        for key in ('support','rho_min','minimum_area'):
            out[key] = min(x[key] for x in rows)
        return out

    def evaluate(self,c,details=False):
        rows,storage = [],[]
        if details:
            for index in range(4):
                shape = self.point_shape if index==3 else (*self.point_shape,3)
                path = S.CACHE/(self.prefix('detail-%d'%index)+'.new.npy')
                storage.append(np.lib.format.open_memmap(path,mode='w+',dtype=float,shape=shape))
        for ih in range(len(self.h)):
            with self.slice(ih):
                value = S.OriginalGrid.evaluate(self,c,details)
            if details:
                rows.append(value[0])
                for dest,array in zip(storage,value[1:],strict=True):
                    dest[ih:ih+1] = array
                    dest.flush()
                    discard(dest)
            else:
                rows.append(value)
            del value
            discard(self.base)
        summary = self.reduce(rows)
        if not details:
            return summary
        saved = []
        for index,value in enumerate(storage):
            value.flush()
            destination = S.CACHE/(self.prefix('detail-%d'%index)+'.npy')
            os.replace(value.filename,destination)
            saved.append(np.load(destination,mmap_mode='r',allow_pickle=False))
        del storage
        gc.collect()
        return (summary,*saved)

    def tangent(self,c,v,u):
        out = np.empty((*self.point_shape,3))
        for ih in range(len(self.h)):
            with self.slice(ih,need_base=False):
                out[ih:ih+1] = S.OriginalGrid.tangent(self,c,v[ih:ih+1],u[ih:ih+1])
        discard(v,u)
        return out

    def tangent_adjoint(self,y,v,u):
        out = np.zeros(self.s.shape)
        for ih in range(len(self.h)):
            with self.slice(ih,need_base=False):
                out += S.OriginalGrid.tangent_adjoint(self,y[ih:ih+1],v[ih:ih+1],u[ih:ih+1])
        discard(v,u)
        return out

    def contact_scores(self,c,original):
        metric,curvature = np.empty(self.point_shape),np.empty(self.point_shape)
        for ih in range(len(self.h)):
            with self.slice(ih):
                a,b = original(self,c)
            metric[ih:ih+1],curvature[ih:ih+1] = a,b
            discard(self.base)
        return metric,curvature

    def release_linear(self,observation):
        discard(self.base,self.metric,self.gamma,self.kg,*observation[1:])


def fixture():
    Contact = module('3f95_root_complete_spacetime_curvature_contacts')
    s = R.C.Space(12,5,2)
    rng = np.random.default_rng(4311201)
    c,d = [rng.normal(size=s.shape)*.00001 for _ in range(2)]
    args = (s,11,38,5,.231,'same-literal-complete-grid')
    old,new = S.OriginalGrid(*args),Grid(*args)
    assert old.labels==new.labels
    for name in ('h','u','T','metric','gamma','kg','base','_diagonal'):
        if not np.array_equal(getattr(old,name),getattr(new,name)):
            raise ArithmeticError(('literal full grid changed',name))
    a,b = old.evaluate(c,True),new.evaluate(c,True)
    errors = {'details':max(float(np.max(abs(x-y))) for x,y in zip(a[1:],b[1:],strict=True)),
              'summary':max(abs(a[0][k]-b[0][k]) for k in ('peak','K','offset','support','rho_min','diameter_sample','minimum_area'))}
    jo,jn = old.tangent(d,a[2],a[3]),new.tangent(d,b[2],b[3])
    errors['jacobian'] = float(np.max(abs(jo-jn)))
    y = rng.normal(size=jo.shape)
    ao,an = old.tangent_adjoint(y,a[2],a[3]),new.tangent_adjoint(y,b[2],b[3])
    errors['adjoint_relative'] = float(np.linalg.norm(ao-an)/max(1.,np.linalg.norm(ao)))
    left,right = float(np.sum(jn*y)),float(np.sum(d*an))
    errors['adjoint_pairing'] = abs(left-right)/max(1.,abs(left),abs(right))
    x,z = Contact.scores(old,c),new.contact_scores(c,Contact.scores)
    errors['all_contact_scores'] = max(float(np.max(abs(v-w))) for v,w in zip(x,z,strict=True))
    if max(errors.values())>3e-11:
        raise ArithmeticError(('actual time-sliced complete grid and operator',errors))
    B.emit('actual-time-sliced-complete-grid-fixture',
           source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           field=B.sha(c),unknowns=s.size,actual_points=new.npoints,
           actual_time_slices=len(new.h),literal_base_and_metric_equal=True,
           errors=errors,max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
           physical_points_removed=False,whole_continuous_proof=False)


if __name__ == '__main__':
    fixture()
