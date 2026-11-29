"""Both true world translations, their analytic derivatives, and all old control columns."""
import numpy as np

import r811_literal_periodic_displacement as tensor
import r817_world_screw_and_all_position_jets as rigid
import r829_whole_ring_positions_and_all_shifted_controls as prior
import r832_three_ring_moments_and_all_velocity_columns as motion


class Names(prior.Names):
    @staticmethod
    def named(kind):
        return 'r832_'+kind[5:] if kind.startswith('r821_') else kind


class Rings(prior.Rings):
    def __init__(self,material):
        super().__init__(material)
        self.p=Names(material.p)

    def split(self,d,q):
        q=np.asarray(q,float)
        if q.ndim!=1 or len(q)<3 or not np.isfinite(q).all():
            raise ValueError('Finite original controls and two physical translation amplitudes required.')
        b=q[:-2];self.parent.parts(d,b)
        return b,q[-2:]

    def grid(self,ref):
        if ref in self.meshes:return self.meshes[ref]
        old=self.parent.original.rings.grid(ref)
        def make():
            e=tensor.merge_labels(motion.cuts(),old['ell'])
            for a in (*[j for w in motion.WINDOWS for j in w],*motion.RETURN):
                if not np.any(e==a):raise ValueError('A true translation cut was collapsed into an incompatible native label.')
            hard=np.broadcast_to(((e<=motion.FOOT)|(e>=motion.END))[:,None],(len(e),len(old['sigma']))).copy()
            return dict(**{**old,'ell':e,'hard_vertices':hard})
        self.meshes[ref]=self.p.get('r832_original_and_real_translation_window_grid',[self.level,ref],make)
        return self.meshes[ref]

    def original(self,ph,d,ref,b,e,sigma,cols=None):
        key=self.key(ph,d,ref,b)+[float(e).hex(),self.parent.array_id(sigma),None if cols is None else list(cols)]
        name='r832_parent_world_position_and_fixed_source_components'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        grid=dict(sigma=sigma,half=self.parent.half);parts=[]
        for side,mask,rev,sm,spec,ex in self.native_args(ph,d,ref,grid,e):
            if not np.any(mask):continue
            def one_half():
                if cols is None:
                    g=sm['source']
                    src=self.parent.on_true_point_set(ph,d,ref,b,sm,spec,ex,side,False)
                    jets=rigid.world(src,self.build.target(ph).origin,side)[:,0,rev]
                    return dict(jets=jets,cross=(g['a']*g['h'])[0,rev],radial=(g['a']**2+g['b']**2)[0,rev])
                jets=self.parent.direction_set(ph,d,ref,b,sm,spec,ex,side,*cols,False)[:,0,rev]
                if side==-1:jets=jets*np.array([1.,-1.,-1.])[None,None,:,None]
                return dict(jets=jets)
            parts.append((mask,self.p.get('r832_original_one_world_half_at_exact_material_labels',key+[side],one_half)))
        def join():
            shape=(3,len(sigma),3)+(() if cols is None else (cols[1]-cols[0],))
            out=dict(jets=np.empty(shape))
            if cols is None:out.update(cross=np.empty(len(sigma)),radial=np.empty(len(sigma)))
            for mask,z in parts:
                out['jets'][:,mask]=z['jets']
                if cols is None:out['cross'][mask]=z['cross'];out['radial'][mask]=z['radial']
            return out
        return self.p.get(name,key,join)

    def one(self,ph,d,ref,b,e,cols=None):
        s=self.grid(ref)['sigma'];key=self.key(ph,d,ref,b)+[float(e).hex(),None if cols is None else list(cols)]
        name='r832_true_three_moment_velocity_or_its_exact_old_control_derivatives'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        old=self.original(ph,d,ref,b,e,s)
        if cols is None:
            return self.p.get(name,key,lambda:motion.cov(s,old['jets'],old['cross'],old['radial']))
        q=self.one(ph,d,ref,b,e);D=self.original(ph,d,ref,b,e,s,cols) if q['weight']!=0. else None
        return self.p.get(name,key,lambda:dict(v=motion.columns(s,old['jets'],D['jets'],q)
                      if D is not None else np.zeros((3,cols[1]-cols[0]))))

    def profile(self,ph,d,ref,b,which,cols=None):
        key=self.key(ph,d,ref,b)+[which,None if cols is None else list(cols)]
        name='r832_single_velocity_Hermite_primitive_and_compact_return'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        e=self.grid(ref)['ell'];a,_,_,z=motion.WINDOWS[which]
        sel=e[(e>=a)&(e<=z)]
        shape=(3,)+(() if cols is None else (cols[1]-cols[0],))
        v=[np.zeros(shape) if n==a or n==z else self.one(ph,d,ref,b,n,cols)['v'] for n in sel]
        return self.p.get(name,key,lambda:motion.primitive(sel,np.stack(v),which))

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        b,amplitudes=self.split(d,q)
        e=np.asarray(e,float);s=np.asarray(s,float)
        count=0 if cols is None else cols[1]-cols[0]
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise ValueError('Invalid control interval.')
        shape=(6 if second else 3,len(e),len(s),3)+(() if cols is None else (count,))
        if np.all((e<=motion.FOOT)|(e>=motion.END)) or (not np.any(amplitudes) and
                                              (cols is None or cols[1]<=len(b))):
            return np.zeros(shape)
        key=self.key(ph,d,ref,q)+[self.parent.array_id(e),None if cols is None else list(cols),second]
        name='r832_true_radial_primitive_value_first_and_second_derivative'
        if self.p.filename(name,key).is_file():z=self.p.get(name,key,None)
        else:
            pieces=[]
            for j,(a,_,_,_) in enumerate(motion.WINDOWS):
                if not np.any((e>a)&(e<motion.END)):continue
                if cols is None:
                    if amplitudes[j]:
                        pieces.append((None,amplitudes[j],self.profile(ph,d,ref,b,j)))
                    continue
                lo,hi=cols;end=min(hi,len(b))
                if amplitudes[j] and lo<end:
                    pieces.append((slice(0,end-lo),amplitudes[j],self.profile(ph,d,ref,b,j,(lo,end))))
                if lo<=len(b)+j<hi:
                    pieces.append((len(b)+j-lo,1.,self.profile(ph,d,ref,b,j)))
            def make():
                val=np.zeros((3,len(e),3)+(() if cols is None else (count,)))
                for target,scale,profile in pieces:
                    vv=scale*np.stack(motion.read(profile,e))
                    if target is None:val+=vv
                    else:val[...,target]+=vv
                return dict(radial=val)
            z=self.p.get(name,key,make)
        out=np.zeros(shape)
        out[0]=z['radial'][0,:,None];out[1]=z['radial'][1,:,None]
        if second:out[3]=z['radial'][2,:,None]
        return out
