"""Complete three Gram components of the literal R835 surface and its parent-compatible CSR."""
import numpy as np
from scipy.sparse import csr_matrix,vstack

import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r805_whole_paired_gram_derivative as csr
import r821_full_material_gram_and_zero_layer_inheritance as previous
import r835_positive_triangular_material_map as speed
from r841_same_position_registered_and_unregistered_velocities import Names,Rings
import r841_true_three_latitude_reference_fields as modes
import r841_complete_circle_fits_and_actual_registered_ray_seeds as circular


class Material(previous.Material):
    def __init__(self,original):
        self.original=original
        self.rings=Rings(original);self.parent=self.rings.parent
        self.parent.reading=original.reading
        self.raw=original.raw;self.p=Names(original.p);self.level=original.level
        self.build=original.build;self.array_id=original.array_id;self.half=original.half

    def reading(self,ph,d,purpose,ref,q):
        b,x=self.rings.split(d,q)
        if not np.any(x[:-1]):return self.parent.reading(ph,d,purpose,ref,b)
        return super().reading(ph,d,purpose,ref,q)

    def tile(self,ph,d,purpose,ref,q,vals,cuts):
        b,x=self.rings.split(d,q);key=[ph,d,self.level,purpose,ref,self.array_id(q)]+cuts
        name='r841_full_original_rows_with_all_material_compensation_columns'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        old=self.parent.reading(ph,d,purpose,ref,b)
        rec=self.original.tile(ph,d,purpose,ref,b,old,cuts)
        n=len(q);A=paired.coo_embed(csr.from_csr(rec),rec['columns'],n)
        if rec['total_columns']!=len(b) or not np.array_equal(old['raw'][rec['rows']],rec['y']):
            raise ValueError('Different parent source, material labels or field.')
        spec,sm,ex=self.raw.field(ph,d,purpose,ref);lo,hi,ls,hs=cuts
        ix=np.arange(lo,hi);jx=np.arange(ls,hs);sub=angular.cut(sm,ix,jx);ex=ex[:,lo:hi,ls:hs]
        g=sub['source'];e,s=g['ell'],g['sigma']
        # Both compact endpoints are true spline knots. A tile entirely outside
        # the radial interval has exactly zero new jets, for all new controls.
        active=(e>speed.FOOT)&(e<speed.END)
        if not np.any(active):interval=[]
        elif np.any(x[:-1]):interval=range(0,n,12)
        else:interval=range(len(b),n,12)
        for i in interval:
            stop=min(i+12,n);ck=key+[i,stop]
            def variation():
                pieces=[]
                for j,side in enumerate((1,-1)):
                    T,W=(old['halves'][j][k][lo:hi,ls:hs] for k in ('T','W'))
                    t,w,mask=(vals['halves'][j][k][lo:hi,ls:hs] for k in ('T','W','fixed'))
                    dT=np.zeros((*T.shape,stop-i));dW=np.zeros_like(dT)
                    if np.any(x[:-1]) and i<len(b):
                        end=min(stop,len(b));D=self.parent.direction_set(ph,d,ref,b,sub,spec,ex,side,i,end,False)
                        dT[...,:end-i]=D[2]/g['h'][...,None,None]
                        dW[...,:end-i]=(D[1]-g['a'][...,None,None]*dT[...,:end-i])/g['b'][...,None,None]
                    angle=s+(self.half if side==-1 else 0.)
                    U=self.rings.increment(ph,d,ref,q,e,angle,(i,stop),False)
                    if side==-1:U=U*np.asarray([1.,-1.,-1.])[None,None,None,:,None]
                    ut=U[2]/g['h'][...,None,None]
                    uw=(U[1]-g['a'][...,None,None]*ut)/g['b'][...,None,None]
                    dot=lambda v,D:np.einsum('rsc,rsck->rsk',v,D)
                    a=2*(dot(w-W,dW)+dot(w,uw))
                    c=dot(w-W,dT)+dot(t-T,dW)+dot(w,ut)+dot(t,uw)
                    z=2*(dot(t-T,dT)+dot(t,ut))
                    G=np.stack((a,c,z),axis=2).reshape(-1,stop-i)
                    pos=U[0,mask].reshape(-1,stop-i)/.05
                    pieces.append(csr_matrix(np.vstack((G,pos))))
                D=vstack(pieces,format='csr');cols=np.unique(D.indices);D=D[:,cols]
                return dict(shape=D.shape,data=D.data,indices=D.indices,indptr=D.indptr,columns=i+cols)
            inc=self.p.get('r841_changed_rows_of_one_true_control_interval',ck,variation)
            A=A+paired.coo_embed(csr.from_csr(inc),inc['columns'],n)
        def finish():
            A.eliminate_zeros();cols=np.unique(A.indices);V=A[:,cols].tocsr()
            if len(rec['rows'])!=A.shape[0] or not np.isfinite(V.data).all():raise ArithmeticError('Incomplete or nonfinite material block.')
            return dict(rows=rec['rows'],columns=cols,total_columns=n,y=vals['raw'][rec['rows']],
                       data=V.data,shape=V.shape,indices=V.indices,indptr=V.indptr,parent_columns=len(b))
        return self.p.get(name,key,finish)


def observed(material,ph,d,ref,q):
    p,x=material.rings.split(d,q)
    if not np.any(x[:-1]):return dict(unchanged_parent=True,q=material.array_id(q))
    R=material.rings;key=[ph,d,material.level,ref,material.array_id(q)]
    kind='r841_actual_original_material_Gram_and_curve_volume_at_all_three_marked_latitudes'
    if material.p.filename(kind,key).is_file():return material.p.get(kind,key,None)
    rows=[]
    for i,e in enumerate(modes.CENTRES):
        rec=circular.circle_input(R,ph,d,ref,p,i);s=rec['s'];base=rec['original'];target=rec['source']
        inc=R.increment(ph,d,ref,q,[e],s,None,True)[:,0]
        def measure():
            Z=base+inc
            gram=lambda a:np.stack((np.sum(a[1]**2,-1),np.sum(a[1]*a[2],-1),np.sum(a[2]**2,-1)),axis=-1)
            diff=gram(Z)-gram(target);genuine=np.linalg.svd(Z[0]-Z[0].mean(axis=0),compute_uv=False)
            return dict(ell=e,s=s,original=base,actual=Z,source=target,all_three=diff,maxima=np.max(abs(diff),axis=0),
                        singular_values_of_centered_world_position=genuine,continuous=False)
        rows.append(material.p.get('r841_all_actual_six_jets_and_three_Gram_on_one_true_period',key+[i],measure))
    return material.p.get(kind,key,lambda:dict(maxima=np.stack([z['maxima'] for z in rows]),
              smallest_centered_position_singular_value=[z['singular_values_of_centered_world_position'][-1] for z in rows],
              whole_shell_qualified=False))
