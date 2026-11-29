"""Complete three Gram components of the literal R832 surface and its parent-compatible CSR."""
import numpy as np
from scipy.sparse import csr_matrix,vstack

import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r805_whole_paired_gram_derivative as csr
import r821_full_material_gram_and_zero_layer_inheritance as previous
import r832_three_ring_moments_and_all_velocity_columns as speed
from r832_literal_world_translations_and_six_jets import Names,Rings


class Material(previous.Material):
    def __init__(self,original):
        self.original=original
        self.rings=Rings(original);self.parent=self.rings.parent
        self.parent.reading=original.reading
        self.raw=original.raw;self.p=Names(original.p);self.level=original.level
        self.build=original.build;self.array_id=original.array_id;self.half=original.half

    def tile(self,ph,d,purpose,ref,q,vals,cuts):
        b,x=self.rings.split(d,q);key=[ph,d,self.level,purpose,ref,self.array_id(q)]+cuts
        name='r832_full_original_rows_with_all_material_compensation_columns'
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
        elif np.any(x):interval=range(0,n,12)
        else:interval=range(len(b),n,12)
        for i in interval:
            stop=min(i+12,n);ck=key+[i,stop]
            def variation():
                pieces=[]
                for j,side in enumerate((1,-1)):
                    T,W=(old['halves'][j][k][lo:hi,ls:hs] for k in ('T','W'))
                    t,w,mask=(vals['halves'][j][k][lo:hi,ls:hs] for k in ('T','W','fixed'))
                    dT=np.zeros((*T.shape,stop-i));dW=np.zeros_like(dT)
                    if np.any(x) and i<len(b):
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
            inc=self.p.get('r832_changed_rows_of_one_true_control_interval',ck,variation)
            A=A+paired.coo_embed(csr.from_csr(inc),inc['columns'],n)
        def finish():
            A.eliminate_zeros();cols=np.unique(A.indices);V=A[:,cols].tocsr()
            if len(rec['rows'])!=A.shape[0] or not np.isfinite(V.data).all():raise ArithmeticError('Incomplete or nonfinite material block.')
            return dict(rows=rec['rows'],columns=cols,total_columns=n,y=vals['raw'][rec['rows']],
                       data=V.data,shape=V.shape,indices=V.indices,indptr=V.indptr,parent_columns=len(b))
        return self.p.get(name,key,finish)


def observed(material,phase,d,ref,q):
    b,t=material.rings.split(d,q)
    if not np.any(t):return dict(unchanged_parent=True,q=material.array_id(q))
    R=material.rings;g=R.grid(ref);e,s=g['ell'],g['sigma']
    key=[phase,d,material.level,ref,material.array_id(q)]
    name='r832_actual_all_ring_mean_mixed_projected_and_radial_moments'
    if material.p.filename(name,key).is_file():return material.p.get(name,key,None)
    rows=[]
    profiles=[R.profile(phase,d,ref,b,i) if t[i]!=0. else None for i in range(2)]
    for i in np.flatnonzero((e>speed.FOOT)&(e<speed.END)):
        rk=key+[float(e[i]).hex()];kind='r832_measured_actual_position_and_each_true_complete_ring_moment'
        if material.p.filename(kind,rk).is_file():
            rows.append(material.p.get(kind,rk,None));continue
        old=R.original(phase,d,ref,b,e[i],s)
        inc=R.increment(phase,d,ref,q,e[i:i+1],s,None,False)[:,0]
        which=next((j for j,z in enumerate(speed.WINDOWS) if z[0]<e[i]<z[-1]),None)
        nominal=R.one(phase,d,ref,b,e[i]) if which is not None and t[which]!=0. else None
        def read():
            before=speed.native_moments(s,old['jets'],old['cross'],old['radial'])
            after=speed.native_moments(s,old['jets']+inc,old['cross'],old['radial'])
            return dict(ell=float(e[i]),window=which,after_radial=after['radial_mean'],
                        before_radial=before['radial_mean'],after_mixed_moments=after['transverse'],
                        before_mixed_moments=before['transverse'],before_circulation_mean=before['mixed_mean'],
                        after_circulation_mean=after['mixed_mean'],angular_difference=np.max(abs(after['angular']-before['angular'])),
                        pivot=nominal['pivot'] if nominal is not None else None,
                        discriminant=nominal['delta'] if nominal is not None else None,
                        guard=nominal['weight'] if nominal is not None else None,
                        full_nodal_cancellation=bool(nominal is not None and t[which]==1. and nominal['weight']==1. and
                                               speed.WINDOWS[which][1]<=e[i]<=speed.WINDOWS[which][2]))
        rows.append(material.p.get(kind,rk,read))
    return material.p.get(name,key,lambda:dict(rows=rows,net_return=[a['net'] if a is not None else None for a in profiles],
                           continuous_bound=False))
