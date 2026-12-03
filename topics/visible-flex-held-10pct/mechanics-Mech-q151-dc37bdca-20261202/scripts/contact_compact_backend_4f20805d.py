"""Compact Fourier trial fields and dynamically screened unilateral contact for the common F5 grid."""
import copy
import json

import contact_dense_space_correction_4f20805d as model
import numpy as np
from contact_dense_seed_residual_4f20805d import matrix,reference_stiffness,view_at
from contact_waist_4f20805d import Band,SIGNS,rotate_z,skin
from contact_compact_mapped_4f20805d import build_shell,cache_rows,discard_pages,identity
from q151_ritz import D


class FourierFields:
    """Packed source amplitudes and real Cartesian six jets on one complete angular lattice."""
    def __init__(self,sp,en,packed,u):
        self.sp,self.en,self.packed,self.u=sp,en,packed,np.asarray(u)
        self.mode=en.modes[:,:en.r]
        self.idx=sp.k%len(u)
        self.scale=np.where(sp.k<0,1.,2.)
        if len(np.unique(self.idx))!=len(self.idx):
            raise ValueError('This compact lattice requires distinct source frequency bins')

    @classmethod
    def rings(cls,sp,en,chart,q,side,u):
        table=sp.spectra(chart,q,side)[:,:,sp.k%sp.count,:]
        return cls(sp,en,table,u)

    def apply(self,x,jets=slice(None)):
        pair=(self.mode@x).reshape(-1,2)
        c=(pair[:,0]-1j*pair[:,1])*self.scale
        table=self.packed[jets]
        wave=np.zeros((table.shape[0],table.shape[1],len(self.u),3),complex)
        wave[:,:,self.idx,:]=table*c[None,None,:,None]
        cyl=np.fft.ifft(wave,axis=2).real*len(self.u)
        return self.sp.components(cyl,self.u,True)

    def adj(self,force,jets=slice(None)):
        cyl=self.sp.components(force,self.u)
        dual=np.fft.ifft(cyl,axis=2)[:,:,self.idx,:]*len(self.u)
        coeff=np.einsum('jqkc,jqkc->k',self.packed[jets],dual,optimize=False)*self.scale
        raw=np.column_stack((coeff.real,coeff.imag)).ravel()
        return self.mode.T@raw

    def rows(self,r,chosen,jets=slice(None)):
        table=self.packed[jets,r:r+1]
        u=self.u[chosen]
        ret=np.empty((table.shape[0],1,len(u),3,2*len(self.sp.k)))
        for j,k in enumerate(self.sp.k):
            a=table[:,:,j:j+1]*np.exp(1j*k*u)[None,None,:,None]
            z=self.sp.components(a,u,True)
            ret[...,2*j]=self.scale[j]*z.real
            ret[...,2*j+1]=self.scale[j]*z.imag
        return ret@self.mode


class HybridBasis:
    def __init__(self,base,add,old_size):
        self.base,self.add,self.old_size=base,add,old_size
        self.size,self.shape,self.B,self.H=base.size,base.shape,base.B,base.H

    def apply(self,x):
        return self.base.apply(x[:self.old_size])+self.add.apply(x[self.old_size:])

    def adj(self,load):
        return np.r_[self.base.adj(load),self.add.adj(load,slice(1,None))]


def sample_field(old,sp,en,chart,q,u,side):
    view=old.sample(chart,q,u,side)
    q,u=np.asarray(q),np.asarray(u)
    # Existing small-grid consumers can request individual basis columns.
    # No such materialization occurs in the iterative solver's native or contact operators.
    arr=np.empty((en.r,6,len(q),len(u),3))
    for i,z in enumerate(q):
        spec=sp.spectra(chart,[z],side)
        for j in range(0,len(u),128):
            chunk=u[j:j+128]
            block=(sp.columns(spec,chunk)@en.modes[:,:en.r]).reshape(6,1,len(chunk),3,en.r)
            arr[:,:,i:i+1,j:j+len(chunk)]=np.moveaxis(block,-1,0)
    view.basis.extra.extend(arr)
    view.size+=en.r
    return view


def collect_native(old,base,sp,en):
    g=base.grid
    data=np.empty((6,len(g.q),len(sp.k),3),complex)
    for chart,side,idx in model.groups(base):
        for batch in np.array_split(idx,max(1,(len(idx)+3)//4)):
            data[:,batch]=sp.spectra(chart,g.q[batch],side)[:,:,sp.k%sp.count,:]
    return FourierFields(sp,en,data,g.u)


def reference_blocks(old,sp,en,nt,checkpoint=None):
    size=old.size+en.r;g=old.grid;u=np.arange(nt)*2*np.pi/nt
    H=np.zeros((size,size));trans=np.zeros((3,size));rot=np.zeros_like(trans)
    pos=np.zeros(3);area=0.
    ident=dict(enrichment=model.rawsha(en.modes[:,:en.r]),weights=model.rawsha(g.w),natural=model.rawsha(g.y0),
        angular=nt,polar_source=model.sha(model.HERE/'contact_phase_analytic_source_4f20805d.py'),
        reference_implementation=model.sha(model.HERE/'contact_dense_seed_residual_4f20805d.py'))
    finished=0
    if checkpoint is not None and checkpoint.exists():
        with np.load(checkpoint,allow_pickle=False) as saved:
            model.check(json.loads(str(saved['identity']))==ident,'Cached reference block identity differs')
            H=saved['H'];trans=saved['trans'];rot=saved['rot'];pos=saved['pos']
            area=float(saved['area']);finished=int(saved['finished'])
    visited=0
    for chart,side,rows in model.groups(old):
        for idx in rows:
            visited+=1
            if visited<=finished:
                continue
            view=view_at(old,sp,en,chart,g.q[[idx]],u,side,idx)
            y=view.grid.y0
            w=np.linalg.norm(np.cross(y[1],y[2]),axis=-1)*g.w[idx]*(2*np.pi/nt)
            modes=matrix(view)
            H+=reference_stiffness(y,modes,w,old.Cm,old.Cb)
            if side>0 and g.d[idx]<=.1*D:
                weights=w[0];r=y[0,0]
                pos+=weights@r;area+=weights.sum()
                trans+=np.einsum('u,uck->ck',weights,modes[0,0])
                for i,a in enumerate(np.eye(3)):
                    rot[i]+=np.einsum('u,uc,uck->k',weights,np.cross(a,r),modes[0,0])
            if checkpoint is not None and (visited%4==0 or visited==len(g.q)):
                temp=checkpoint.with_name(checkpoint.name+'.tmp')
                with temp.open('wb') as file:
                    np.savez(file,identity=json.dumps(ident,sort_keys=True),H=H,trans=trans,rot=rot,pos=pos,area=area,finished=visited)
                temp.replace(checkpoint)
    for i,a in enumerate(np.eye(3)):
        rot[i]-=np.cross(a,pos/area)@trans
    return (H+H.T)/2,np.vstack((trans,rot))/area


def cache_upper_controls(shell,rows):
    mask=((shell.grid.d<=.1*D)&(shell.grid.side>0))[:,None]
    native_frame=shell.frame
    native_whitener=shell.whitener
    direct=native_frame(mask)
    norms=np.linalg.norm(rows,axis=1)
    model.check(np.all(np.isfinite(norms)) and np.all(norms>0),'A common upper constraint has zero norm')
    shell.compact_upper_row_errors=np.linalg.norm(direct-rows,axis=1)/norms
    shell.compact_uncached_upper_relative=float(np.linalg.norm(direct-rows)/np.linalg.norm(rows))
    stored=rows.copy()
    cached=None
    def frame(density):
        if np.array_equal(np.asarray(density),mask):
            return stored.copy()
        return native_frame(density)
    def whiten(gauge=None):
        nonlocal cached
        if gauge is None or not np.array_equal(np.asarray(gauge),stored):
            return native_whitener(gauge)
        if cached is None:
            value=native_whitener(stored)
            cached=(value,shell.last_whitened_min)
        shell.last_whitened_min=cached[1]
        return cached[0].copy()
    shell.frame=frame
    shell.whitener=whiten


def make_shells(a,old,sp,en):
    H,A=reference_blocks(old,sp,en,a.nt,getattr(a,'reference_cache',None))
    base=build_shell(a,old,sp) if getattr(a,'operator_cache',None) else model.dense_shell(a,old,sp,None,False)
    base.operator_cache=getattr(a,'operator_cache',None)
    base.reference_stiffness=lambda:H[:old.size,:old.size]
    rich=copy.copy(base);rich.s=copy.copy(base.s)
    extra=collect_native(old,base,sp,en)
    rich.basis=HybridBasis(base.basis,extra,old.size)
    rich.size=old.size+en.r
    rich.s.basis=rich.basis
    def position(force):
        return np.r_[base.position_adjoint(force),extra.adj(force[None],slice(0,1))]
    rich.position_adjoint=rich.position_row=position
    rich.sample=lambda chart,q,u,side:sample_field(old,sp,en,chart,q,u,side)
    rich.enrichment=list(old.enrichment)+[f'source_fourier_{i}' for i in range(en.r)]
    model.native_geometry(rich)
    rich.reference_stiffness=lambda:H
    cache_upper_controls(base,A[:,:old.size])
    cache_upper_controls(rich,A)
    return base,rich,H,A


class Scan:
    """Store full positions and reconstruct derivative rows on current conservative candidates."""
    def __init__(self,old,base,sp,en,chart,side,q,u,radial_weights,native=None):
        self.old,self.base,self.sp,self.en=old,base,sp,en
        self.chart,self.side=chart,side
        self.q,self.u=np.asarray(q),np.asarray(u)
        self.native=None if native is None else np.asarray(native)
        self.sign=-side if chart=='shoulder' else side
        nr,nt=len(q),len(u);ne=len(old.basis.extra)
        self.ref=np.empty((nr,nt,3))
        self.cols=None
        self.weights=np.empty((nr,nt))
        self.B=np.empty((nr,*old.basis.B[0].shape[1:]))
        self.add=FourierFields.rings(sp,en,chart,self.q,side,self.u)
        self.cache={}
        self.rebuilds=0;self.active_candidates=0;self.selections=0;self.cached_nodes=0
        if self.native is not None:
            g=base.grid
            self.ref[:]=g.y0[0,self.native]
            if hasattr(base.basis,'table') and np.all(np.diff(self.native)==1):
                self.cols=base.basis.table[self.native[0]:self.native[-1]+1,0]
            else:
                self.cols=np.empty((nr,nt,3,ne))
                for j,field in enumerate(base.basis.extra):
                    self.cols[...,j]=field[0,self.native]
            self.weights[:]=base.weights[self.native]
            self.B[:]=base.basis.B[0][self.native];self.H=base.basis.H[0]
        else:
            if base.operator_cache:
                key=identity(old)|dict(radial=model.rawsha(self.q),angular=model.rawsha(self.u),side=side,chart=chart)
                def row(i):
                    view=old.sample(chart,self.q[i:i+1],self.u,side)
                    return np.stack([field[0,0] for field in view.basis.extra],axis=-1)
                self.cols=cache_rows(base.operator_cache,'scan-'+chart+'-'+str(side)+'-'+str(nt),(nr,nt,3,ne),key,row)
            else:
                self.cols=np.empty((nr,nt,3,ne))
            for i in range(0,nr,2):
                sl=slice(i,i+2)
                view=old.sample(chart,self.q[sl],self.u,side)
                self.ref[sl]=view.grid.y0[0]
                self.weights[sl]=np.linalg.norm(np.cross(view.grid.y0[1],view.grid.y0[2]),axis=-1)*radial_weights[sl,None]*(2*np.pi/nt)
                self.B[sl]=view.basis.B[0];self.H=view.basis.H[0]
                if not base.operator_cache:
                    for j,field in enumerate(view.basis.extra):
                        self.cols[sl,...,j]=field[0]

    def positions(self,x):
        n=self.old.basis.size
        m=np.einsum('rmk,mkc->rmc',self.B,x[:n].reshape(self.old.basis.shape))
        y=self.ref+np.einsum('rmc,um->ruc',m,self.H,optimize=True)
        for i in range(0,len(self.q),8):
            sl=slice(i,i+8)
            y[sl]+=self.cols[sl]@x[n:self.old.size]
            discard_pages(self.cols)
        if len(x)>self.old.size:
            y+=self.add.apply(x[self.old.size:],slice(0,1))[0]
        return y

    def build(self,r,ids,rich):
        u=self.u[ids];q=self.q[r:r+1]
        f=self.old.sample(self.chart,q,u,self.side)
        if self.native is not None:
            # Exact dense native natural geometry; original 201 directions
            # replay the production basis also at the embedded old angular nodes.
            i=self.native[r]
            f.grid.y0=self.base.grid.y0[:,i:i+1][:,:,ids]
            for j,src in enumerate(self.base.basis.extra):
                f.basis.extra[j]=src[:,i:i+1][:,:,ids]
        if rich:
            full=self.add.rows(r,ids,slice(0,3))
            f.basis.extra.extend(np.moveaxis(full,-1,0))
            f.size+=self.en.r
        return Band(f,self.sign,self.weights[r:r+1,ids])

    def bands(self,x,centers,radius,h):
        pos=self.positions(x)
        d2=np.full(pos.shape[:2],np.inf)
        for ctr in centers:
            v=pos-ctr
            d2=np.minimum(d2,np.einsum('ruc,ruc->ru',v,v))
        near=d2<=(radius+h/2+1.e-8)**2
        guard=d2<=(radius+h/2+1.+1.e-8)**2
        self.active_candidates=int(np.sum(near))
        self.selections+=1
        rich=len(x)>self.old.size
        for r in np.flatnonzero(np.any(near,axis=1)):
            key=(r,rich)
            cached=self.cache.get(key)
            if cached is None or np.any(near[r]&~cached[0]):
                allowed=guard[r].copy()
                ids=np.flatnonzero(allowed)
                if len(ids)>192:
                    chosen=np.flatnonzero(near[r])
                    for i in range(0,len(chosen),128):
                        self.rebuilds+=1
                        yield self.build(r,chosen[i:i+128],rich)
                    continue
                previous=self.cache.pop(key,None)
                if previous is not None:
                    self.cached_nodes-=int(previous[0].sum())
                while self.cache and self.cached_nodes+len(ids)>1024:
                    oldest=next(iter(self.cache))
                    self.cached_nodes-=int(self.cache.pop(oldest)[0].sum())
                cached=(allowed,self.build(r,ids,rich))
                self.cache[key]=cached;self.cached_nodes+=len(ids);self.rebuilds+=1
            yield cached[1]


class DynamicContact:
    def __init__(self,old,base,sp,en,p):
        self.shell=base
        self.h,self.radius=base.h,p.radius
        self.scans=[]
        g=base.grid
        qmax=min(model.L,np.ceil(.30*g.nr/model.L)*model.L/g.nr)
        for chart,side,rows in model.groups(base):
            idx=rows[g.q[rows]>=qmax] if chart=='shoulder' else rows
            if len(idx):
                self.scans.append(Scan(old,base,sp,en,chart,side,g.q[idx],g.u,None,idx))
        nodes,w=np.polynomial.legendre.leggauss(3)
        edges=np.linspace(0.,qmax,p.contact_radial+1)
        q=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*nodes/2).ravel()
        weight=(np.diff(edges)[:,None]*w/2).ravel()
        u=np.arange(p.contact_angular)*2*np.pi/p.contact_angular
        for side in (1,-1):
            self.scans.append(Scan(old,base,sp,en,'shoulder',side,q,u,weight))
        eq=old.sample('shoulder',[0.],[np.pi/2,3*np.pi/2],1)
        natural=skin(eq.grid.y0,-1,base.h)[0][0]
        self.rest_centers=natural.copy()
        self.rest_centers[:,1]+=SIGNS*p.radius
        self.short_axis_skin_width_mm=float(natural[0,1]-natural[1,1])

    def value(self,x,angle,d,penalty,pose_rotation=None,translation=None):
        rotation=rotate_z(np.eye(3),angle).T
        if pose_rotation is not None:
            rotation=pose_rotation@rotation
        translation=np.zeros(3) if translation is None else translation
        centers=self.rest_centers.copy();centers[:,1]+=SIGNS*d
        body_centers=(centers-translation)@rotation
        finger=dict(active_area_mm2=0.,active_nodes=0,peak_overlap_mm=0.,pressure_normal_force_N=0.)
        stats=dict(h_mm=self.h,fingers=[finger.copy(),finger.copy()])
        total=0.;grad=np.zeros_like(x);gd=np.zeros(2);moment=np.zeros(3);force=np.zeros(3)
        for scan in self.scans:
            for b in scan.bands(x,body_centers,self.radius,self.h):
                e,g,c,m,f=b.contribution(x,rotation,translation,centers,self.radius,penalty,stats)
                total+=e;grad+=g;gd+=c;moment+=m;force+=f
        for i,f in enumerate(stats['fingers']):
            f['outward_center_force_N']=float(-gd[i]);f['center_travel_mm']=float(d[i])
        stats['pose_moment_Nmm']=moment.tolist();stats['pose_force_N']=force.tolist()
        return total,grad,gd,float(moment[2]),stats

    def diagnostics(self):
        return dict(scanned=sum(s.ref.shape[0]*s.ref.shape[1] for s in self.scans),
            candidates=sum(s.active_candidates for s in self.scans),band_rebuilds=sum(s.rebuilds for s in self.scans),
            cached_ring_bands=sum(len(s.cache) for s in self.scans))

