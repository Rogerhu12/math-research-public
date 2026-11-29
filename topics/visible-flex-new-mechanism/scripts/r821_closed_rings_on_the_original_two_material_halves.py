"""R821 real positions and derivative columns on the R817/R811/R805 material.

All corrections are integrated in the single world coordinate system of the
right shell. Plus and minus entries returned to an observer are expressed in
its native semicircle frame. The existing left-right shell assembly is separate.
"""
import numpy as np
import r805_complete_angular_position as angular
import r811_full_original_material_ring_operands as operands
import r811_literal_periodic_displacement as tensor
import r821_periodic_tensor_primitives_and_all_position_jets as primitive
import r821_true_material_closure_and_implicit_columns as closure


class Rings:
    def __init__(self,parent):
        self.parent=parent
        self.p=parent.p
        self.raw=parent.raw
        self.level=parent.level
        self.build=parent.build
        self.meshes={}

    def grid(self,ref):
        if ref not in self.meshes:
            self.meshes[ref]=self.p.get('r821_complete_true_support_and_material_knots',[self.level,ref],
                                       lambda:primitive.mesh(self.build,self.level,ref))
        return self.meshes[ref]

    def split(self,d,q):
        q=np.asarray(q,float);base=q[:-12];new=q[-12:]
        if new.shape!=(12,) or not np.isfinite(q).all():raise ValueError('Incomplete R821 parameter vector.')
        self.parent.parts(d,base)
        return base,new

    def native_args(self,ph,d,ref,g,e):
        sm,ex,spec,ix,plus,_=operands.common(self.raw,ph,d,ref,e,g)
        parts=[]
        for side,mask in ((1,plus),(-1,~plus)):
            src,reverse=np.unique(ix[mask],return_inverse=True)
            sg=angular.cut(sm,np.array([0]),src)
            sub=ex[:,:,src]
            parts.append((side,mask,reverse,sg,spec,sub))
        return parts

    def key(self,ph,d,ref,q):
        return [ph,d,self.level,ref,self.parent.array_id(q)]

    def velocity(self,ph,d,ref,b,ir):
        g=self.grid(ref);e=float(g['ell'][ir]);s=g['sigma']
        key=self.key(ph,d,ref,b)+[e.hex(),self.parent.array_id(s)]
        kind='r821_parent_world_angular_velocity_full_physical_ring'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        def assemble():
            y=np.empty((len(s),3))
            for side,mask,rev,sm,spec,ex in self.native_args(ph,d,ref,g,e):
                def physical_half():
                    zz=self.parent.on_true_point_set(ph,d,ref,b,sm,spec,ex,side,False)
                    return zz[2,0,rev]*([1.,-1.,-1.] if side==-1 else np.ones(3))
                y[mask]=self.p.get('r821_parent_world_angular_velocity_at_physical_half',key+[side],physical_half)
            return y
        return self.p.get(kind,key,assemble)

    def velocity_columns(self,ph,d,ref,b,ir,lo,hi):
        g=self.grid(ref);e=float(g['ell'][ir]);s=g['sigma']
        key=self.key(ph,d,ref,b)+[e.hex(),self.parent.array_id(s),lo,hi]
        name='r821_parent_actual_angular_columns_at_full_ring_knots'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        def assemble():
            D=np.zeros((len(s),3,hi-lo))
            for side,mask,rev,sm,spec,ex in self.native_args(ph,d,ref,g,e):
                def physical_half():
                    zz=self.parent.direction_set(ph,d,ref,b,sm,spec,ex,side,lo,hi,False)
                    part=zz[2,0,rev]
                    return part if side==1 else part*np.asarray([1.,-1.,-1.])[None,:,None]
                D[mask]=self.p.get('r821_parent_angular_columns_at_physical_half',key+[side],physical_half)
            return D
        return self.p.get(name,key,assemble)

    def row(self,ph,d,ref,q,ir):
        b,x=self.split(d,q);grid=self.grid(ref);ell=float(grid['ell'][ir]);s=grid['sigma']
        key=self.key(ph,d,ref,q)+[ell.hex()];name='r821_true_compensated_closure_every_full_vector'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        v=self.velocity(ph,d,ref,b,ir)
        def roots():
            try:
                data=closure.finite_input(self.build,ell,s,v,x)
                fit=closure.solve(data)
                return dict(regular=True,data=data,root=fit,seam_velocity_discrepancy=v[-1]-v[0])
            except closure.ClosureUnavailable as err:
                return dict(regular=False,error=str(err),physical_ell=ell,q=self.parent.array_id(q))
        return self.p.get(name,key,roots)

    def values(self,ph,d,ref,q,ir,cols):
        b,x=self.split(d,q);g=self.grid(ref);n=len(g['sigma'])
        if g['hard_vertices'][ir].all():
            return np.zeros((n,3) if cols is None else (n,3,cols[1]-cols[0]))
        if cols is None and not np.any(x):return np.zeros((n,3))
        if cols is not None and cols[1]<=len(b) and not np.any(x):return np.zeros((n,3,cols[1]-cols[0]))
        row=self.row(ph,d,ref,q,ir)
        if not row['regular']:raise closure.ClosureUnavailable(row['error'])
        if cols is None:return row['root']['E']
        lo,hi=cols
        key=self.key(ph,d,ref,q)+[float(g['ell'][ir]).hex(),lo,hi]
        name='r821_every_parent_and_rotation_implicit_three_component_column'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)['E']
        dp=np.zeros((n,3,hi-lo));dx=np.zeros((12,hi-lo))
        if lo<len(b) and np.any(x):
            stop=min(hi,len(b))
            dp[:,:,:stop-lo]=self.velocity_columns(ph,d,ref,b,ir,lo,stop)
        first=max(lo,len(b))
        if first<hi:
            jj=np.arange(first,hi);dx[jj-len(b),jj-lo]=1.
        return self.p.get(name,key,lambda:closure.columns(row['data'],row['root'],dp,dx))['E']

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        grid=self.grid(ref);ls,hs,sg=primitive.stencil(grid,e)
        key=self.key(ph,d,ref,q)+[ls,hs,None if cols is None else list(cols)]
        kind='r821_true_periodic_polynomial_of_corrected_material_velocities'
        b,x=self.split(d,q);count=0 if cols is None else cols[1]-cols[0]
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise ValueError('Outside R821 column interval.')
        if ((not np.any(x) and (cols is None or cols[1]<=len(b))) or sg['hard_vertices'].all()):
            return np.zeros((6 if second else 3,len(e),len(s),3)+(() if cols is None else (count,)))
        if self.p.filename(kind,key).is_file():
            rec=self.p.get(kind,key,None)
        else:
            rows=[self.values(ph,d,ref,q,ir,cols) for ir in range(ls,hs)]
            def make():
                raw=np.stack(rows)
                if cols is None:return dict(coefficients=tensor.table(sg,raw))
                active=np.flatnonzero(np.any(raw!=0.,axis=(0,1,2)))
                return dict(active=active,coefficients=tensor.table(sg,raw[...,active]) if len(active) else None)
            rec=self.p.get(kind,key,make)
        shape=(6 if second else 3,len(e),len(s),3)
        if cols is not None and not len(rec['active']):return np.zeros((*shape,count))
        sk=key+[self.parent.array_id(e),self.parent.array_id(s),second]
        result=self.p.get('r821_same_finite_position_primitive_and_literal_means',sk,
                         lambda:primitive.read(sg,rec['coefficients'],e,s,second))
        if cols is None:return result['jets']
        out=np.zeros((*shape,count));out[...,rec['active']]=result['jets']
        return out

    def position(self,ph,d,ref,q,sm,spec,ex,side,second=True):
        b,x=self.split(d,q)
        old=self.parent.on_true_point_set(ph,d,ref,b,sm,spec,ex,side,second)
        if not np.any(x):return old
        g=sm['source'];e=g['ell'];s=g['sigma']+(self.parent.half if side==-1 else 0.)
        inc=self.increment(ph,d,ref,q,e,s,None,second)
        if side==-1:inc=inc*np.asarray([1.,-1.,-1.])
        return old+inc

    def columns(self,ph,d,ref,q,sm,spec,ex,side,lo,hi,second=True):
        b,_=self.split(d,q);g=sm['source'];e=g['ell'];s=g['sigma']+(self.parent.half if side==-1 else 0.)
        inc=self.increment(ph,d,ref,q,e,s,(lo,hi),second)
        if side==-1:inc=inc*np.asarray([1.,-1.,-1.])[None,None,None,:,None]
        if lo<len(b):
            stop=min(hi,len(b))
            inc[...,:stop-lo]+=self.parent.direction_set(ph,d,ref,b,sm,spec,ex,side,lo,stop,second)
        return inc
