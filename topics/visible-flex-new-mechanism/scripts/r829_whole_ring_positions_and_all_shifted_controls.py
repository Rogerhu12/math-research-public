"""One material displacement for both angular halves, evaluated at genuine shifted parent labels."""
import numpy as np

import r811_literal_periodic_displacement as tensor
import r817_world_screw_and_all_position_jets as rigid
import r821_periodic_tensor_primitives_and_all_position_jets as primitive
import r827_source_bound_whole_ring_and_material_jets as parent
import r829_circulation_and_shift_derivatives as change


class Names(parent.Names):
    @staticmethod
    def named(kind):
        return 'r829_'+kind[5:] if kind.startswith('r821_') else kind


class Rings(parent.Rings):
    def __init__(self,original):
        super().__init__(original)
        self.p=Names(original.p)

    def grid(self,ref):
        if ref in self.meshes:return self.meshes[ref]
        old=self.parent.original.rings.grid(ref)
        def make():
            e=tensor.merge_labels(change.cuts(),old['ell'])
            hard=np.broadcast_to(((e<=change.FOOT)|(e>=change.END))[:,None],(len(e),len(old['sigma']))).copy()
            return dict(**{**old,'ell':e,'hard_vertices':hard})
        self.meshes[ref]=self.p.get('r829_all_old_and_both_true_fillet_windows',[self.level,ref],make)
        return self.meshes[ref]

    def original(self,ph,d,ref,b,e,sigma,cols=None):
        key=self.key(ph,d,ref,b)+[float(e).hex(),self.parent.array_id(sigma),
                                  None if cols is None else list(cols)]
        name='r829_true_unchanged_parent_at_actual_world_material_points'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        grid=dict(sigma=sigma,half=self.parent.half)
        parts=[]
        for side,mask,rev,sm,spec,ex in self.native_args(ph,d,ref,grid,e):
            if not np.any(mask):continue
            def make_half():
                g=sm['source']
                if cols is None:
                    src=self.parent.on_true_point_set(ph,d,ref,b,sm,spec,ex,side,False)
                    jets=rigid.world(src,self.build.target(ph).origin,side)[:,0,rev]
                    return dict(jets=jets,source_cross=(g['a']*g['h'])[0,rev])
                src=self.parent.direction_set(ph,d,ref,b,sm,spec,ex,side,*cols,False)
                jets=src[:,0,rev]
                if side==-1:jets=jets*np.array([1.,-1.,-1.])[None,None,:,None]
                return dict(jets=jets)
            half=self.p.get('r829_native_world_half_at_true_shifted_labels',key+[side],make_half)
            parts.append((mask,half))
        def assembled():
            out=np.empty((3,len(sigma),3)+(() if cols is None else (cols[1]-cols[0],)))
            v=np.empty(len(sigma)) if cols is None else None
            for mask,z in parts:
                out[:,mask]=z['jets']
                if cols is None:v[mask]=z['source_cross']
            return dict(jets=out,source_cross=v)
        return self.p.get(name,key,assembled)

    def one(self,ph,d,ref,b,ir,cols=None):
        g=self.grid(ref);e=g['ell'][ir];s=g['sigma']
        key=self.key(ph,d,ref,b)+[float(e).hex(),self.parent.array_id(s),None if cols is None else list(cols)]
        name='r829_single_true_ring_circulation_and_projected_area'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        v=self.original(ph,d,ref,b,e,s)
        if cols is None:return self.p.get(name,key,lambda:change.moments(s,v['jets'],v['source_cross']))
        old=self.one(ph,d,ref,b,ir);D=self.original(ph,d,ref,b,e,s,cols)
        return self.p.get(name,key,lambda:change.moment_columns(s,v['jets'],old,D['jets']))

    def profile(self,ph,d,ref,b,cols=None):
        key=self.key(ph,d,ref,b)+[None if cols is None else list(cols)]
        name='r829_both_actual_zero_end_motion_integrals'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        e=self.grid(ref)['ell']
        active=np.flatnonzero((e>change.FOOT)&(e<change.END))
        z=[self.one(ph,d,ref,b,i,cols) for i in active]
        old=None if cols is None else self.profile(ph,d,ref,b)
        def make():
            u=np.zeros((len(e),)+(() if cols is None else (cols[1]-cols[0],)))
            v=np.zeros_like(u)
            u[active]=np.asarray([a['b'] for a in z]);v[active]=np.asarray([a['w'] for a in z])
            return change.motion(e,u,v) if cols is None else change.motion_columns(e,old,u,v)
        return self.p.get(name,key,make)

    def values(self,ph,d,ref,q,ir,cols):
        b,x=self.split(d,q);t=float(x[0]);g=self.grid(ref);s=g['sigma'];e=g['ell'][ir]
        shape=(len(s),3)+(() if cols is None else (cols[1]-cols[0],))
        if g['hard_vertices'][ir].all() or (t==0. and (cols is None or cols[1]<=len(b))):
            return np.zeros(shape)
        key=self.key(ph,d,ref,q)+[float(e).hex(),None if cols is None else list(cols)]
        name='r829_real_shifted_displacement_and_every_old_and_new_column'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)['D']
        z=self.profile(ph,d,ref,b)
        row=self.one(ph,d,ref,b,ir);old=self.original(ph,d,ref,b,e,s)['jets']
        tau,theta=t*z['tau'][ir],t*z['theta'][ir]
        kk=self.p.get('r829_actual_complete_positive_arclength_inverse',key[:-1],
                      lambda:change.reindex(s,row,tau))
        at=old if tau==0. else self.original(ph,d,ref,b,e,kk['k'])['jets']
        if cols is None:
            return self.p.get(name,key,lambda:dict(D=change.turn(theta,at[0],1)-old[0]))['D']
        lo,hi=cols;end=min(hi,len(b));width=hi-lo
        ut=np.zeros(width);wt=np.zeros(width)
        if lo<=len(b)<hi:
            ut[len(b)-lo]=z['tau'][ir];wt[len(b)-lo]=z['theta'][ir]
        if lo<end and t!=0.:
            j=(lo,end);dz=self.profile(ph,d,ref,b,j)
            ut[:end-lo]=t*dz['tau'][ir];wt[:end-lo]=t*dz['theta'][ir]
            od=self.original(ph,d,ref,b,e,s,j)['jets'][0]
            ad=od if tau==0. else self.original(ph,d,ref,b,e,kk['k'],j)['jets'][0]
            dr=self.one(ph,d,ref,b,ir,j)
        else:od=ad=dr=None
        def make():
            dk=row['L']*ut[None,:]/(
                row['h'][kk['cell']]+kk['q']*(row['h'][kk['cell']+1]-row['h'][kk['cell']]))[:,None]
            if dr is not None:
                dk[:,:end-lo]=change.reindex_columns(s,row,dr,kk,tau,ut[:end-lo])
            inc=at[2,:,:,None]*dk[:,None,:]+change.cross_x(at[0],1)[:,:,None]*wt[None,None,:]
            if ad is not None:inc[:,:,:end-lo]+=ad
            out=change.turn(theta,inc,1)
            if od is not None:out[:,:,:end-lo]-=od
            return dict(D=out)
        return self.p.get(name,key,make)['D']

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        g=self.grid(ref);lo,hi,sg=primitive.stencil(g,e)
        b,x=self.split(d,q);count=0 if cols is None else cols[1]-cols[0]
        shape=(6 if second else 3,len(e),len(s),3)
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise ValueError('Invalid physical column interval.')
        if sg['hard_vertices'].all() or (x[0]==0. and (cols is None or cols[1]<=len(b))):
            return np.zeros(shape+(() if cols is None else (count,)))
        key=self.key(ph,d,ref,q)+[lo,hi,None if cols is None else list(cols)]
        name='r829_actual_periodic_position_displacement_tensor'
        if self.p.filename(name,key).is_file():tab=self.p.get(name,key,None)
        else:
            values=np.stack([self.values(ph,d,ref,q,i,cols) for i in range(lo,hi)])
            def assemble():
                if cols is None:return dict(C=tensor.table(sg,values))
                active=np.flatnonzero(np.any(values,axis=(0,1,2)))
                return dict(active=active,C=tensor.table(sg,values[...,active]) if len(active) else None)
            tab=self.p.get(name,key,assemble)
        if cols is not None and not len(tab['active']):return np.zeros((*shape,count))
        tag=key+[self.parent.array_id(e),self.parent.array_id(s),second]
        actual=self.p.get('r829_literal_complete_position_tensor_six_jets',tag,
                          lambda:tensor.read(sg,tab['C'],e,s,second))
        if cols is None:return actual
        out=np.zeros((*shape,count));out[...,tab['active']]=actual
        return out
