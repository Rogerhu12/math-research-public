"""Literal world fillet fields both before and after the original material map."""
import numpy as np
import r775_true_annulus_data as native
import r811_literal_periodic_displacement as tensor
import r829_whole_ring_positions_and_all_shifted_controls as family
import r835_positive_triangular_material_map as gauge
import r835_registered_world_position_and_columns as previous
import r841_true_three_latitude_reference_fields as modes


class Names(family.Names):
    @staticmethod
    def named(k):return 'r841_'+k[5:] if k.startswith('r821_') else k


def coefficients(grid,vel):
    radial,angular=vel
    e=np.log1p(grid['ell']/native.HC);s=grid['sigma']
    radial=radial.copy();radial[[0,-1],:]=0.
    angular=angular.copy();angular[-1]=angular[0]
    R=tensor.derivative_triplet(radial,e,False);R[:,[0,-1]]=0.
    A=tensor.derivative_triplet(angular,s,True)
    return dict(radial=R,angular=A)

def aligned(grid,C,e,s,second):
    re=tensor.weights(np.log1p(grid['ell']/native.HC),np.log1p(e/native.HC),False)
    se=tensor.weights(grid['sigma'],s,True)
    r=C['radial'];ang=C['angular'];nmode=ang.shape[2]
    # The nodal C2 tensor is a sum of at most twelve separated products, exactly.
    # Sparse weights interpolate only the two physical vertices on each side.
    rs=[sum(re[d][a]@r[a] for a in range(3)) for d in range(3 if second else 2)]
    ss=[sum(se[d][a]@ang[a].reshape(len(grid['sigma']),-1) for a in range(3)).reshape(len(e),nmode,3)
        for d in range(3 if second else 2)]
    out=[np.einsum('ni,nic->nc',rs[d],ss[k]) for d,k in tensor.DER[:6 if second else 3]]
    inv=1/(native.HC+e[:,None])
    if second:
        out[3]=(out[3]-out[1])*inv**2;out[4]*=inv
    out[1]*=inv
    return np.stack(out)


class Rings(family.Rings):
    def __init__(self,material):
        super().__init__(material)
        self.mat=material;self.p=Names(material.p)

    def split(self,d,q):
        n=modes.count(d);q=np.asarray(q,float)
        if len(q)<=n or q.ndim!=1 or not np.isfinite(q).all():raise ValueError('Invalid fillet field controls.')
        p=q[:-n];self.mat.rings.split(d,p)
        return p,q[-n:]

    def grid(self,ref):return self.mat.rings.grid(ref)

    def scalar_profile(self,ref,i):
        return self.p.get('r841_true_radial_source_moment_profiles_and_four_support_determinants',
                          [self.level,ref,i],lambda:modes.profile(self.build,i,ref))

    def local_grid(self,ref,i):
        prof=self.scalar_profile(ref,i);base=self.grid(ref)
        return self.p.get('r841_three_physical_circles_local_tensor_mesh',[self.level,ref,i],
                          lambda:modes.grid(self.build,ref,prof,base))

    def one_mode(self,ph,d,ref,j,e,s,second):
        ring,mode,idx=modes.coordinate(d,j);a,c,b=modes.WINDOWS[ring];keep=(e>a)&(e<b)
        n=6 if second else 3;out=np.zeros((n,len(e),3))
        if not np.any(keep):return out
        # The unique physical function is independent of which finite degree contains this mode.
        label=[ph,self.level,ref,ring,mode,(list(divmod(idx,2*d+1)) if mode=='radial' else idx)]
        grid=self.local_grid(ref,ring)
        kind='r841_complete_C2_reference_velocity_tensor'
        if self.p.filename(kind,label).is_file():C=self.p.get(kind,label,None)
        else:
            prof=self.scalar_profile(ref,ring)
            C=self.p.get(kind,label,lambda:coefficients(grid,modes.factors(self.build,ph,d,j,prof,grid)))
        key=label+[self.parent.array_id(e[keep]),self.parent.array_id(s[keep]),second]
        out[:,keep]=self.p.get('r841_paired_true_material_velocity_and_all_six_jets',key,
                              lambda:aligned(grid,C,e[keep],s[keep],second))
        return out

    def field(self,ph,d,ref,x,r,s,second):
        key=[ph,d,self.level,ref,self.parent.array_id(x),self.parent.array_id(r),self.parent.array_id(s),second]
        kind='r841_actual_sum_of_all_physical_reference_velocities'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        z=np.zeros((6 if second else 3,len(r),3))
        for j in np.flatnonzero(x):z+=x[j]*self.one_mode(ph,d,ref,j,r,s,second)
        return self.p.get(kind,key,lambda:z)

    def map_for(self,d,p,e,s):
        b,v=self.mat.rings.split(d,p);P=2*self.parent.half
        r=np.full(len(s),e);rad,ang=self.mat.rings.coefficients(d,e,s)
        key=[d,self.level,float(e).hex(),self.parent.array_id(s),self.parent.array_id(v)]
        m=self.p.get('r841_actual_original_registered_material_coordinates',key,
                    lambda:gauge.literal(r,s,P,d,v,rad,ang))
        return b,v,r,m,rad,ang

    def installed(self,ph,d,ref,q,e,s,cols,second):
        p,z=self.split(d,q);x,t=z[:-1],z[-1];P=2*self.parent.half
        out=np.zeros((6 if second else 3,len(s),3)+(() if cols is None else (cols[1]-cols[0],)))
        if not np.any(x) and (cols is None or cols[1]<=len(p)):return out
        key=self.key(ph,d,ref,q)+[float(e).hex(),self.parent.array_id(s),None if cols is None else list(cols),second]
        kind='r841_true_installed_shape_and_all_original_registered_control_effects'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        b,v,r,m,rad,ang=self.map_for(d,p,e,s);R,S=m[0].T
        def same(w,at,ss,j):
            return self.field(ph,d,ref,w,at,ss,second) if j is None else self.one_mode(ph,d,ref,j,at,ss,second)
        def terms(j=None):
            base=same(x,r,s,j)
            if not np.any(v):return base,base
            moved=previous.compose(same(x,R,S,j),m,second)
            return base,moved
        def blend(j=None):
            if t==0. or not np.any(v):return same(x,r,s,j)
            if t==1.:return previous.compose(same(x,R,S,j),m,second)
            b0,b1=terms(j);return (1.-t)*b0+t*b1
        if cols is None:
            actual=blend();return self.p.get(kind,key,lambda:actual)
        lo,hi=cols
        # An old map column can move this real C2 tensor through a material seam.
        # Its position/first-jet variation only uses true spatial second derivatives.
        start=max(lo,len(b));stop=min(hi,len(p))
        if t and np.any(x) and start<stop:
            if second:raise ValueError('A spatial third derivative is not a C2 physical input.')
            V=self.field(ph,d,ref,x,R,S,True)
            for j in range(start,stop):
                tag=[d,self.level,float(e).hex(),self.parent.array_id(s),self.parent.array_id(v),j-len(b)]
                dm=self.p.get('r841_true_original_material_map_control_direction',tag,
                    lambda:gauge.direction(r,s,P,d,v,j-len(b),rad,ang))
                out[...,j-lo]=t*previous.map_column(V,m,dm)
        for j in range(max(lo,len(p)),min(hi,len(q)-1)):
            out[...,j-lo]=blend(j-len(p))
        if lo<=len(q)-1<hi and np.any(x) and np.any(v):
            b0,b1=terms();out[...,len(q)-1-lo]=b1-b0
        return self.p.get(kind,key,lambda:out)

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        e=np.asarray(e,float);s=np.asarray(s,float);p,x=self.split(d,q)
        ans=np.zeros((6 if second else 3,len(e),len(s),3)+(() if cols is None else (cols[1]-cols[0],)))
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise ValueError('Invalid actual control interval.')
        if not np.any(x[:-1]) and (cols is None or cols[1]<=len(p)):return ans
        # Nonzero registration can bring genuine labels outside a window into it.
        # The full R835 outer registration support is the only safe radial early exit.
        for i in np.flatnonzero((e>gauge.FOOT)&(e<gauge.END)):
            ans[:,i]=self.installed(ph,d,ref,q,e[i],s,cols,second)
        return ans
