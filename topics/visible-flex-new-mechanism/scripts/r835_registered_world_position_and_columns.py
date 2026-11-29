"""One actual parent position composed with a global, oriented physical material map."""
import numpy as np
import r817_world_screw_and_all_position_jets as rigid
import r829_whole_ring_positions_and_all_shifted_controls as ancestor
import r835_positive_triangular_material_map as gauge
import r835_full_material_geodesic_and_jacobi_shoot as shoot
import r811_eight_marked_length_roots as marked
from r821_true_material_closure_and_implicit_columns import ClosureUnavailable


class Names(ancestor.Names):
    @staticmethod
    def named(kind):
        return 'r835_'+kind[5:] if kind.startswith('r821_') else kind


def compose(z,m,second):
    # z can also have extra old-parameter directions after its spatial component.
    def v(a):
        return a.reshape((len(a),)+(1,)*(z[0].ndim-1))
    def first(i):return v(m[i,:,0])*z[1]+v(m[i,:,1])*z[2]
    out=[z[0],first(1),first(2)]
    if second:
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            A,B=m[i].T;D,E=m[j].T
            out.append(v(A*D)*z[3]+v(A*E+B*D)*z[4]+v(B*E)*z[5]+first(k))
    return np.stack(out)


def map_column(z,m,dm):
    A,B=dm[0].T
    out=[z[1]*A[:,None]+z[2]*B[:,None]]
    for i in (1,2):
        U,V=m[i].T;Ud,Vd=dm[i].T
        out.append((A*U)[:,None]*z[3]+(A*V+B*U)[:,None]*z[4]+(B*V)[:,None]*z[5]
                   +Ud[:,None]*z[1]+Vd[:,None]*z[2])
    return np.stack(out)


class Rings(ancestor.Rings):
    def __init__(self,material):
        super().__init__(material);self.p=Names(material.p)

    def split(self,d,q):
        n=gauge.count(d);q=np.asarray(q,dtype=float)
        if q.ndim!=1 or len(q)<=n or not np.isfinite(q).all():raise ValueError('Invalid registered material field.')
        b=q[:-n];self.parent.parts(d,b)
        return b,q[-n:]

    def grid(self,ref):return self.parent.original.rings.grid(ref)

    def one(self,ph,d,ref,b,e,s,cols=None,second=True,source=False):
        s=np.asarray(s,float);P=2*self.parent.half
        sg=np.where(s==P,P,np.mod(s,P));key=self.key(ph,d,ref,b)+[float(e).hex(),self.parent.array_id(sg),
               None if cols is None else list(cols),second,source]
        name='r835_actual_world_one_radius_original_or_its_unchanged_parent_columns'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        parts=[]
        for side,mask,rev,sm,spec,ex in self.native_args(ph,d,ref,dict(sigma=sg,half=self.parent.half),e):
            if not np.any(mask):continue
            def read():
                if source:
                    z=sm['source']['source'][:6 if second else 3]
                    # Only spatial derivatives enter the source Christoffel/curvature.
                    return rigid.world(z,self.build.ring.origin,side)[:,0,rev]
                if cols is None:
                    z=self.parent.on_true_point_set(ph,d,ref,b,sm,spec,ex,side,second)
                    return rigid.world(z,self.build.target(ph).origin,side)[:,0,rev]
                z=self.parent.direction_set(ph,d,ref,b,sm,spec,ex,side,*cols,second)[:,0,rev]
                if side==-1:z=z*np.array([1.,-1.,-1.])[None,None,:,None]
                return z
            parts.append((mask,self.p.get('r835_original_half_at_exact_paired_material_points',key+[side],read)))
        def join():
            out=np.empty((6 if second else 3,len(sg),3)+(() if cols is None else (cols[1]-cols[0],)))
            for ix,z in parts:out[:,ix]=z
            return out
        return self.p.get(name,key,join)

    def coefficients(self,d,e,s):
        P=self.parent.half*2
        rad=self.p.get('r835_analytic_radial_products_and_all_fixed_material_breaks',[d,float(e).hex()],
                       lambda:gauge.radial_integrals([e],d))
        ang=self.p.get('r835_exact_real_periodic_Fourier_products_and_primitive',
              [d,float(P).hex(),self.parent.array_id(s)],lambda:gauge.angular_integrals(s,P,d))
        return rad,ang

    def pulled(self,ph,d,ref,b,m,cols,second):
        rv,sv=m[0].T;e,ix=np.unique(rv,return_inverse=True)
        out=np.empty((6 if second else 3,len(sv),3)+(() if cols is None else (cols[1]-cols[0],)))
        for j,x in enumerate(e):
            pick=ix==j
            out[:,pick]=self.one(ph,d,ref,b,x,sv[pick],cols,second)
        return out

    def row(self,ph,d,ref,q,e,s,cols,second):
        b,v=self.split(d,q);P=2*self.parent.half
        key=self.key(ph,d,ref,q)+[float(e).hex(),self.parent.array_id(s),None if cols is None else list(cols),second]
        name='r835_literal_displacement_with_true_old_and_new_material_columns'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        r=np.full(len(s),e);rad,ang=self.coefficients(d,e,s)
        mid=key[:-2];m=self.p.get('r835_matched_registered_material_pair_and_both_coordinate_jets',mid,
                               lambda:gauge.literal(r,s,P,d,v,rad,ang))
        if cols is None:
            orig=self.one(ph,d,ref,b,e,s,None,second);z=self.pulled(ph,d,ref,b,m,None,second)
            return self.p.get(name,key,lambda:compose(z,m,second)-orig)
        first,stop=cols;end=min(stop,len(b));i=max(first,len(b))
        if second and i<stop:
            raise ValueError('Only C2 true parent guaranteed: no third spatial derivative is assigned to a moved curvature column.')
        a=old=None
        if first<end and np.any(v):
            a=self.pulled(ph,d,ref,b,m,(first,end),second);old=self.one(ph,d,ref,b,e,s,(first,end),second)
        if i<stop:
            z=self.pulled(ph,d,ref,b,m,None,True)
            dm=self.p.get('r835_all_true_coordinate_derivatives_in_this_control_interval',mid+[i,stop],
                  lambda:np.stack([gauge.direction(r,s,P,d,v,j-len(b),rad,ang) for j in range(i,stop)]))
        def make():
            out=np.zeros((6 if second else 3,len(s),3,stop-first))
            if a is not None:out[...,:end-first]=compose(a,m,second)-old
            if i<stop:out[...,i-first:]=np.stack([map_column(z,m,x) for x in dm],axis=-1)
            return out
        return self.p.get(name,key,make)

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        e,s=np.asarray(e,float),np.asarray(s,float);b,v=self.split(d,q)
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise ValueError('Bad paid control interval.')
        shape=(6 if second else 3,len(e),len(s),3)+(() if cols is None else (cols[1]-cols[0],))
        out=np.zeros(shape)
        if not np.any(v) and (cols is None or cols[1]<=len(b)):return out
        for j in np.flatnonzero((e>gauge.FOOT)&(e<gauge.END)):
            out[:,j]=self.row(ph,d,ref,q,e[j],s,cols,second)
        return out

    def shoot(self,ph,d,ref,b):
        key=self.key(ph,d,ref,b);name='r835_complete_registered_normal_flow_finite_fit'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        e=shoot.radial_nodes(ref);s=self.grid(ref)['sigma'];actual=[];source=[]
        for x in e:
            k=key+[float(x).hex(),self.parent.array_id(s)]
            for src,rows in ((False,actual),(True,source)):
                kind='r835_literal_source_or_parent_connection_and_curvature'
                # Fixed source depends on true labels, not on phase, controls or target.
                h=k if not src else [self.level,ref,float(x).hex(),self.parent.array_id(s)]
                if self.p.filename(kind,h+[src]).is_file():one=self.p.get(kind,h+[src],None)
                else:
                    try:z=self.one(ph,d,ref,b,x,s,None,True,src)
                    except (ClosureUnavailable,marked.BranchUnavailable) as exc:
                        why=str(exc)
                        return self.p.get(name,key,lambda:dict(available=False,reason=why,ell=float(x),source=src))
                    def measured():
                        try:return dict(available=True,connection=shoot.geometry(z))
                        except ValueError as exc:
                            if str(exc)!='Degenerate measured normal chart.':raise
                            return dict(available=False,reason=str(exc),ell=float(x),source=src)
                    one=self.p.get(kind,h+[src],measured)
                if not one['available']:return self.p.get(name,key,lambda:one)
                rows.append(one['connection'])
        def trace():
            try:return shoot.trace(e,s,np.stack(actual),np.stack(source),64 if ref==1 else 96)
            except (ValueError,FloatingPointError) as exc:return dict(available=False,reason=str(exc))
        result=self.p.get('r835_true_RK_normal_variation_and_Jacobi_evolution',key,trace)
        def fitted():
            if not result.get('available'):return dict(available=False,reason=result.get('reason','Measured crossing or registration failed.'))
            try:return shoot.fit(result,d)
            except (np.linalg.LinAlgError,FloatingPointError) as exc:return dict(available=False,reason=str(exc))
        return self.p.get(name,key,fitted)
