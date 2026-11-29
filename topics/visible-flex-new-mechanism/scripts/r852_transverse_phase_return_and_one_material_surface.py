"""Full two-half material position for the R852 transverse shift and rotation with both end frames closed."""
import numpy as np
import r811_literal_periodic_displacement as tensor
import r821_periodic_tensor_primitives_and_all_position_jets as primitive
import r829_circulation_and_shift_derivatives as old
import r829_whole_ring_positions_and_all_shifted_controls as original
import r852_material_circulation_holonomy_and_all_columns as op

FOOT,END=op.FOOT,op.END
count,extend=op.count,op.extend


class Names(original.Names):
    @staticmethod
    def named(k):return 'r852_'+k[5:] if k.startswith('r821_') else k


class Rings(original.Rings):
    def __init__(self,mat):
        super().__init__(mat)
        self.mat=mat;self.p=Names(mat.p)

    def split(self,d,q):
        q=np.asarray(q,float);n=count(d)
        if q.ndim!=1 or len(q)<=n or not np.isfinite(q).all():raise ValueError('Incomplete physical R852 controls.')
        self.mat.rings.split(d,q[:-n])
        return q[:-n],q[-n:]

    def grid(self,ref):
        if ref in self.meshes:return self.meshes[ref]
        base=self.mat.rings.grid(ref)
        def make():
            e=tensor.merge_labels(op.cuts(),base['ell'])
            hard=np.broadcast_to(((e<=FOOT)|(e>=END))[:,None],(len(e),len(base['sigma']))).copy()
            return dict(**{**base,'ell':e,'hard_vertices':hard})
        self.meshes[ref]=self.p.get('r852_two_signed_pairs_of_native_transverse_arclength_windows',[self.level,ref],make)
        return self.meshes[ref]

    def base(self,ph,d,ref,b,c,e,s,cols=None):
        # Return physical P,Pu,Ps of the explicitly installed input. Only axis-wave conversion
        # and the separate radial centering translation precede the purely transverse layer.
        key=self.key(ph,d,ref,b)+[float(c).hex(),float(e).hex(),self.parent.array_id(s),None if cols is None else list(cols)]
        name='r852_true_parent_and_distinct_paired_shoulder_installation'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        half=self.parent.half;n=len(b)
        A,I,Ip=op.source_wave(e,s,half,ph)
        od=self.original(ph,d,ref,b,e,s)
        if cols is None and not c:return dict(jets=od['jets'],source_cross=od['source_cross'])
        marks=s if len(s)==2 and s[0]==0. and s[1]==half else np.array([0.,half])
        C=np.zeros((3,2))
        if I or Ip:
            mm=self.original(ph,d,ref,b,e,marks)['jets']
            C[0]=self.build.target(ph).origin-mm[0,:,1:].mean(axis=0)
            C[1]=-mm[1,:,1:].mean(axis=0)
        translated=np.zeros_like(od['jets']);translated[:,:,0]=A
        translated[0,:,1:]=I*C[0];translated[1,:,1:]=I*C[1]+Ip*C[0]
        if cols is None:return self.p.get(name,key,lambda:dict(jets=od['jets']+c*translated,source_cross=od['source_cross']))
        lo,hi=cols;width=hi-lo
        u=np.zeros((*od['jets'].shape,width));stop=min(n,hi)
        if lo<stop:
            u[...,:stop-lo]=self.original(ph,d,ref,b,e,s,(lo,stop))['jets']
            if c!=0. and (I or Ip):
                m=self.original(ph,d,ref,b,e,marks,(lo,stop))['jets']
                v=-m[0,:,1:,:].mean(axis=0);vu=-m[1,:,1:,:].mean(axis=0)
                u[0,:,1:,:stop-lo]+=c*I*v;u[1,:,1:,:stop-lo]+=c*(I*vu+Ip*v)
        if lo<=n<hi:u[...,n-lo]=translated
        return self.p.get(name,key,lambda:dict(jets=u))

    def one(self,ph,d,ref,q,ir,cols=None):
        b,x=self.split(d,q);g=self.grid(ref);s=g['sigma'];e=float(g['ell'][ir])
        key=self.key(ph,d,ref,b)+[x[0].hex(),e.hex(),self.parent.array_id(s),None if cols is None else list(cols)]
        kind='r852_original_cross_metric_transverse_arc_and_signed_projected_area'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        z=self.base(ph,d,ref,b,x[0],e,s)
        pivot=np.r_[0.,self.build.target(ph).origin]
        centered=(z['jets'][0]-pivot,z['jets'][1],z['jets'][2])
        if cols is None:
            try:row=op.moments(s,centered,z['source_cross'])
            except op.ClosureUnavailable as ex:return self.p.get(kind,key,lambda:dict(ok=False,error=str(ex)))
            return self.p.get(kind,key,lambda:dict(ok=True,**row))
        row=self.one(ph,d,ref,q,ir)
        if not row['ok']:raise op.ClosureUnavailable(row['error'])
        D=self.base(ph,d,ref,b,x[0],e,s,cols)['jets']
        return self.p.get(kind,key,lambda:op.moment_columns(s,centered,row,D))

    def profile(self,ph,d,ref,q,cols=None):
        b,x=self.split(d,q);e=self.grid(ref)['ell'];key=self.key(ph,d,ref,q)+[None if cols is None else list(cols)]
        kind='r852_actual_full_radial_holonomy_and_two_closed_endpoint_primitives'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        active=np.flatnonzero((e>FOOT)&(e<END))
        if cols is None:
            w=np.zeros_like(e);k=np.zeros_like(e)
            for ir in active:
                z=self.one(ph,d,ref,q,ir)
                if not z['ok']:
                    return self.p.get(kind,key,lambda:dict(ok=False,error=z['error'],bad_ell=e[ir]))
                w[ir],k[ir]=z['W'],z['K']
            try:ans=op.motion(e,w,k,ph*x[1],x[2])
            except op.ClosureUnavailable as ex:return self.p.get(kind,key,lambda:dict(ok=False,error=str(ex)))
            return self.p.get(kind,key,lambda:dict(ok=True,**ans))
        row=self.profile(ph,d,ref,q)
        if not row['ok']:raise op.ClosureUnavailable(row['error'])
        lo,hi=cols;width=hi-lo;db=np.zeros(width);dt=np.zeros(width)
        n=len(b)
        if lo<=n+1<hi:db[n+1-lo]=ph
        if lo<=n+2<hi:dt[n+2-lo]=1
        w=np.zeros((len(e),width));k=np.zeros_like(w)
        stop=min(n+1,hi)
        if lo<stop:
            for ir in active:
                z=self.one(ph,d,ref,q,ir,(lo,stop));w[ir,:stop-lo],k[ir,:stop-lo]=z['W'],z['K']
        return self.p.get(kind,key,lambda:op.motion_columns(e,row,w,k,db,dt))

    def values(self,ph,d,ref,q,ir,cols):
        b,x=self.split(d,q);g=self.grid(ref);e=float(g['ell'][ir]);s=g['sigma'];n=len(b)
        out=np.zeros((len(s),3)+(() if cols is None else (cols[1]-cols[0],)))
        if not ph or not FOOT<e<END or (not np.any(x) and (cols is None or cols[1]<=n)):return out
        key=self.key(ph,d,ref,q)+[e.hex(),None if cols is None else list(cols),self.parent.array_id(s)]
        kind='r852_one_actual_transversely_shifted_material_circle_all_controls'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)['displacement']
        od=self.original(ph,d,ref,b,e,s)['jets']
        base=self.base(ph,d,ref,b,x[0],e,s)['jets']
        chart=(np.any(x[1:]) or (cols is not None and cols[1]>n+1))
        if chart:
            z=self.profile(ph,d,ref,q)
            if not z['ok']:raise op.ClosureUnavailable(z['error'])
            shift,angle=z['q'][ir],z['alpha'][ir]
            row=self.one(ph,d,ref,q,ir)
            kk=self.p.get('r852_positive_transverse_arclength_inverse_at_every_original_material_label',key[:-2]+[key[-1]],
                          lambda:old.reindex(s,row,shift))
            s1=kk['k']
            at=base if shift==0. else self.base(ph,d,ref,b,x[0],e,s1)['jets']
        else:shift,angle,s1,at=0.,0.,s,base
        pivot=np.r_[0.,self.build.target(ph).origin]
        if cols is None:
            rotated=at[0] if angle==0. else pivot+old.turn(angle,at[0]-pivot,1)
            out[:,1:]=rotated[:,1:]-od[0,:,1:];out[:,0]=base[0,:,0]-od[0,:,0]
        else:
            lo,hi=cols;width=hi-lo;k=min(n,hi)
            d0=np.zeros_like(out)
            if lo<k:d0[...,:k-lo]=self.original(ph,d,ref,b,e,s,(lo,k))['jets'][0]
            d1=self.base(ph,d,ref,b,x[0],e,s,cols)['jets'][0]
            d2=d1 if shift==0. else self.base(ph,d,ref,b,x[0],e,s1,cols)['jets'][0]
            out[:,0]=d1[:,0]-d0[:,0]
            if chart:
                dz=self.profile(ph,d,ref,q,cols)
                dr=self.one(ph,d,ref,q,ir,cols)
                dk=old.reindex_columns(s,row,dr,kk,shift,dz['q'][ir])
                dv=d2+at[2,:,:,None]*dk[:,None,:]+old.cross_x(at[0]-pivot,1)[:,:,None]*dz['alpha'][ir]
                out[:,1:]=old.turn(angle,dv,1)[:,1:]-d0[:,1:]
            else:out[:,1:]=d2[:,1:]-d0[:,1:]
        return self.p.get(kind,key,lambda:dict(displacement=out,arc_phase=shift,world_angle=angle))

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        b,z=self.split(d,q);g=self.grid(ref);lo,hi,sg=primitive.stencil(g,e)
        shape=(6 if second else 3,len(e),len(s),3)+(() if cols is None else (cols[1]-cols[0],))
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise IndexError('Incomplete real physical control interval.')
        if not ph or sg['hard_vertices'].all() or (not np.any(z) and (cols is None or cols[1]<=len(b))):
            return np.zeros(shape)
        key=self.key(ph,d,ref,q)+[lo,hi,None if cols is None else list(cols)]
        tag='r852_one_periodic_physical_displacement_tensor_on_both_original_halves'
        if self.p.filename(tag,key).is_file():tab=self.p.get(tag,key,None)
        else:
            values=np.stack([self.values(ph,d,ref,q,i,cols) for i in range(lo,hi)])
            def assemble():
                if cols is None:return dict(C=tensor.table(sg,values))
                active=np.flatnonzero(np.any(values,axis=(0,1,2)))
                return dict(active=active,C=tensor.table(sg,values[...,active]) if len(active) else None)
            tab=self.p.get(tag,key,assemble)
        out=np.zeros(shape)
        if tab['C'] is not None:
            v=tensor.read(sg,tab['C'],e,s,second)
            if cols is None:return v
            out[...,tab['active']]=v
        return out
