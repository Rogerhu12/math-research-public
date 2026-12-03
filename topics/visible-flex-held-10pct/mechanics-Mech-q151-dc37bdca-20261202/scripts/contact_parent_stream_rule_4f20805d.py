"""Stream original-field Koiter energy and its complete coefficient adjoint at an independent shell rule."""
from copy import copy
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

from amplitude_radial_equilibrium_4f20805d import RadialRule,digest
from contact_compact_backend_4f20805d import FourierFields,HybridBasis
from contact_readback_4f20805d import quadrature
from contact_dense_seed_residual_4f20805d import elastic,matrix
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from q151_ritz import Basis,forms,L,R


class StreamedShell:
    def __init__(self,old,sp,en,rule,angular,radial,cap,order,folder,cache_mib=0,tile_rings=2,guard=None):
        if (angular<old.grid.nt or angular%old.grid.nt or (en is not None and angular<256) or
                min(order,tile_rings)<1 or cache_mib<0):
            raise ValueError('Invalid independent angular lattice, tile size or cache budget')
        self.old,self.sp,self.en=old,sp,en
        self.size=old.size+(0 if en is None else en.r)
        self.u=np.arange(angular)*2*np.pi/angular
        self.schedule=[]
        self.guard=guard if guard is not None else lambda:None
        if rule=='source':
            if radial is not None or cap is None:
                raise ValueError('A source rule uses the complete signed shoulder partition and explicit cap panels')
            material=RadialRule(sp.geometry,order,angular,cap)
            if not material.meta['source_aligned'] or material.meta['original_shoulder_knots']!=856:
                raise ValueError('Expected the complete signed 855-span material shoulder')
            axes=material.axes
            self.rule=dict(kind=rule,**material.meta)
        elif rule=='uniform':
            if radial is None or radial<1:
                raise ValueError('A uniform rule requires a positive number of shoulder panels')
            cap=max(2,round(radial*R/L)) if cap is None else cap
            if cap<1:
                raise ValueError('Expected a positive cap panel count')
            axes={name:quadrature(extent,n,order)[:2] for name,extent,n in
                  (('shoulder',L,radial),('cap',R,cap))}
            self.rule=dict(kind=rule,order=order,nt=angular,shoulder_panels=radial,cap_panels=cap)
        else:
            raise ValueError('Unknown shell integration rule')
        self.rule['radial_node_and_weight_hashes']={k:[digest(q),digest(w)] for k,(q,w) in axes.items()}
        for side in (1,-1):
            for chart in ('shoulder','cap'):
                q,w=axes[chart]
                for first in range(0,len(q),tile_rings):
                    self.schedule.append((chart,side,q[first:first+tile_rings],w[first:first+tile_rings]))
        self.temp=tempfile.TemporaryDirectory(prefix='held-rule-factors-',dir=folder) if cache_mib else None
        self.dir=Path(self.temp.name) if self.temp else None
        free=shutil.disk_usage(folder).free
        self.limit=min(int(cache_mib*2**20),max(0,free-256*2**20))
        self.bytes=0
        self.hits=0
        self.calls=0
        self.total_seconds=0.
        self.latest=None

    def close(self):
        if self.temp:
            self.temp.cleanup()

    def _data(self,i,chart,side,q):
        path=self.dir/(str(i)+'.npz') if self.dir is not None else None
        if path is not None and path.is_file():
            with np.load(path,allow_pickle=False) as saved:
                data={k:saved[k] for k in saved.files}
            self.hits+=1
            return data
        view=self.old.sample(chart,q,self.u,side)
        data=dict(y0=view.grid.y0,B=np.stack(view.basis.B),H=np.stack(view.basis.H),
                  extra=np.stack(view.basis.extra))
        if self.en is not None:
            data['packed']=self.sp.spectra(chart,q,side)[:,:,self.sp.k%self.sp.count,:]
        size=sum(v.nbytes for v in data.values())+8192
        if path is not None and self.bytes+size<=self.limit:
            np.savez(path,**data)
            self.bytes+=path.stat().st_size
        return data

    def block(self,i):
        chart,side,q,w=self.schedule[i]
        data=self._data(i,chart,side,q)
        base=Basis.__new__(Basis)
        base.B,base.H,base.extra=data['B'],data['H'],data['extra']
        base.shape,base.size=self.old.basis.shape,self.old.basis.size
        b=base if self.en is None else HybridBasis(base,FourierFields(self.sp,self.en,data['packed'],self.u),self.old.size)
        block=copy(self.old)
        block.grid=SimpleNamespace(y0=data['y0'],q=q,u=self.u)
        block.basis,block.size=b,self.size
        block.s=ref=copy(self.old.s)
        ref.a,ref.b,_,j=forms(data['y0'])
        if not np.isfinite(j).all() or np.min(j)<=0:
            raise ValueError('Invalid natural surface on a source quadrature tile')
        ref.detai=1/j**2
        ref.ai=(ref.a[2]*ref.detai,-ref.a[1]*ref.detai,ref.a[0]*ref.detai)
        ref.weights=j*w[:,None]*(2*np.pi/len(self.u))
        return block,j

    def evaluate(self,x):
        if x.shape!=(self.size,):
            raise ValueError('Incorrect number of material coefficients')
        start=time.monotonic()
        um=ub=0.
        grad=np.zeros_like(x)
        area=np.inf
        peaks=np.array([[np.inf,-np.inf]]*3)
        for i in range(len(self.schedule)):
            self.guard()
            block,ref_area=self.block(i)
            # Reuse the same current jets for energy, strain and native adjoint.
            y=block.jets(x)
            block.jets=lambda _,saved=y:saved
            calculated=block.forms_at(y)
            block.forms_at=lambda _,saved=calculated:saved
            full,g=block.energy_gradient(x)
            _,j,e,k=calculated
            chart,side,_,_=self.schedule[i]
            skin_sign=-side if chart=='shoulder' else side
            for face,tensor in enumerate((e,e-(skin_sign*block.h/2)*k,e+(skin_sign*block.h/2)*k)):
                u,v,z=tensor
                ai=block.s.ai
                center=(ai[0]*u+2*ai[1]*v+ai[2]*z)/2
                radius=np.sqrt(np.maximum(center**2-block.s.detai*(u*z-v**2),0.))
                peaks[face,0]=min(peaks[face,0],float(np.min(center-radius)))
                peaks[face,1]=max(peaks[face,1],float(np.max(center+radius)))
            bend=float(block.s.invariant(k,block.Cb)[0].sum())
            um+=full-bend
            ub+=bend
            grad+=g
            area=min(area,float(np.min(j/ref_area)))
        if not np.isfinite([um,ub,area]).all() or not np.isfinite(grad).all() or area<=0:
            raise ValueError('Degenerate or nonfinite fine-rule field')
        self.latest=dict(membrane_J=um/1000,bending_J=ub/1000,shell_J=(um+ub)/1000,min_area_ratio=area)
        self.latest['quadrature_strain_extrema']={k+suffix:float(peaks[j,z]) for j,k in enumerate(('middle','exterior','interior'))
                                              for z,suffix in enumerate(('_min','_max'))}
        self.calls+=1
        self.total_seconds+=time.monotonic()-start
        return um+ub,grad,self.latest.copy()

    def explicit_block(self,i):
        block,j=self.block(i)
        if self.en is not None:
            chart,side,q,_=self.schedule[i]
            raw=self.sp.columns(self.sp.spectra(chart,q,side),self.u)
            added=(raw@self.en.modes[:,:self.en.r]).reshape(6,len(q),len(self.u),3,self.en.r)
            base=copy(block.basis.base)
            base.extra=list(base.extra)+list(np.moveaxis(added,-1,0))
            block.basis=base
        return block,j

    def check_actual_field(self,x):
        checks=[]
        groups={}
        for i,(chart,side,_,_) in enumerate(self.schedule):
            groups.setdefault((chart,side),[]).append(i)
        for (chart,side),indices in groups.items():
            self.guard()
            i=indices[len(indices)//2]
            block,_=self.block(i)
            explicit,_=self.explicit_block(i)
            energy,gradient=block.energy_gradient(x)
            values,reference=elastic(explicit.grid.y0,matrix(explicit),x,explicit.s.weights,explicit.Cm,explicit.Cb)
            gerr=np.linalg.norm(gradient-reference)
            ge=float(gerr/max(np.linalg.norm(reference),np.finfo(float).tiny))
            absolute=float(abs(energy-sum(values))/1000)
            if not (np.isfinite(ge) and (ge<1.e-7 or gerr<1.e-11) and absolute<=1.e-10+1.e-7*abs(energy/1000)):
                raise ValueError('The new rule disagrees with explicit Cartesian Koiter evaluation')
            checks.append(dict(chart=chart,side=side,tile=i,energy_abs_J=absolute,gradient_l2_abs=float(gerr),gradient_relative=ge))
        return checks

    def tangent(self,x,W):
        H=np.zeros((self.size,self.size))
        probe=W@np.cos(.713*np.arange(W.shape[1]))/np.sqrt(W.shape[1])
        largest=0.
        for i in range(len(self.schedule)):
            self.guard()
            block,_=self.explicit_block(i)
            local=cartesian_tangent(block,x)
            direct=block.hessian_action(x)(probe)
            delta=np.linalg.norm(local@probe-direct)
            rel=delta/max(np.linalg.norm(direct),np.finfo(float).tiny)
            if not np.isfinite(rel) or (rel>2.e-8 and delta>1.e-11):
                raise ValueError('Streamed material tangent disagrees with the native analytic Hessian action')
            largest=max(largest,float(rel))
            H+=local
        return W.T@H@W,largest

    def energy_gradient(self,x):
        value,gradient,_=self.evaluate(x)
        return value,gradient
