"""Complete three Gram components of the actual installed and corrected complete surface and its parent-compatible CSR."""
import numpy as np
from scipy.sparse import csr_matrix,vstack

import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r805_whole_paired_gram_derivative as csr
import r821_full_material_gram_and_zero_layer_inheritance as previous
from r852_transverse_phase_return_and_one_material_surface import Names,Rings,FOOT,END


class Material(previous.Material):
    def __init__(self,original):
        self.original=original
        self.rings=Rings(original);self.parent=self.rings.parent
        self.parent.reading=original.reading
        self.raw=original.raw;self.p=Names(original.p);self.level=original.level
        self.build=original.build;self.array_id=original.array_id;self.half=original.half

    def reading(self,ph,d,purpose,ref,q):
        b,x=self.rings.split(d,q)
        if not np.any(x):return self.parent.reading(ph,d,purpose,ref,b)
        return super().reading(ph,d,purpose,ref,q)

    def tile(self,ph,d,purpose,ref,q,vals,cuts):
        b,x=self.rings.split(d,q);key=[ph,d,self.level,purpose,ref,self.array_id(q)]+cuts
        name='r852_full_original_rows_with_all_material_compensation_columns'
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
        active=(e>FOOT)&(e<END)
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
            inc=self.p.get('r852_changed_rows_of_one_true_control_interval',ck,variation)
            A=A+paired.coo_embed(csr.from_csr(inc),inc['columns'],n)
        def finish():
            A.eliminate_zeros();cols=np.unique(A.indices);V=A[:,cols].tocsr()
            if len(rec['rows'])!=A.shape[0] or not np.isfinite(V.data).all():raise ArithmeticError('Incomplete or nonfinite material block.')
            return dict(rows=rec['rows'],columns=cols,total_columns=n,y=vals['raw'][rec['rows']],
                       data=V.data,shape=V.shape,indices=V.indices,indptr=V.indptr,parent_columns=len(b))
        return self.p.get(name,key,finish)



def observed(mat,ph,d,ref,q):
    """Inspect the actual finite circumference away from the radial and angular integration nodes."""
    import r829_circulation_and_shift_derivatives as sums
    b,x=mat.rings.split(d,q);r=mat.rings;p=mat.p;g=r.grid(ref);s=g['sigma']
    key=[ph,d,mat.level,ref,mat.array_id(q)]
    name='r852_observed_true_transverse_return_and_independent_complete_mixed_rows'
    if p.filename(name,key).is_file():return p.get(name,key,None)
    if not ph:return p.get(name,key,lambda:dict(phase_zero_original=True))
    prof=r.profile(ph,d,ref,q)
    if not prof['ok']:return p.get(name,key,lambda:dict(chart=False,reason=prof['error'],bad_ell=prof.get('bad_ell')))
    rows=[]
    for e in (.626,.62875,.670,.686,.704,.744,.748):
        t=np.r_[s[0],s[:-1]+.3819660112501051*np.diff(s),s[-1]]
        tkey=key+[float(e).hex(),mat.array_id(t)]
        unit='r852_independent_integral_and_all_pointwise_Gram_at_a_true_material_ring'
        if p.filename(unit,tkey).is_file():rows.append(p.get(unit,tkey,None));continue
        orig=r.original(ph,d,ref,b,e,t)
        U=r.increment(ph,d,ref,q,np.array([e]),t,second=True)[:,0]
        q0=q.copy();q0[-2:]=0
        V=U if np.array_equal(q,q0) else r.increment(ph,d,ref,q0,np.array([e]),t,second=True)[:,0]
        Z=orig['jets']
        # Fixed native metric on this genuine unsheared fillet, independent of the changed position.
        radius=mat.build.radius_at(np.array([e]))
        offset=mat.build.profile.read(radius)[1][0]
        h=1+offset*mat.build.ring.jets(t/mat.build.ring.length)[3]
        def report():
            def read(v):
                u,z=Z[1]+v[1],Z[2]+v[2]
                mixed=np.sum(u*z,axis=1)-orig['source_cross']
                gram=np.stack((np.sum(u*u,axis=1)-1,mixed/h,np.sum(z*z,axis=1)/h**2-1))
                moments=sums.cumulative(t,np.column_stack((mixed,mixed[:,None]*z[:,1:])))[-1]
                return gram,moments
            a,old=read(V);z,new=read(U)
            return dict(ell=e,old_mixed_sums=old,new_mixed_sums=new,old_metric_peaks=np.max(abs(a),axis=1),
                    new_metric_peaks=np.max(abs(z),axis=1),measured_change_angular_Gram=np.max(abs(a[2]-z[2])),
                    actual_axial_six_change=np.max(abs((U-V)[:,:,0]),axis=1))
        rows.append(p.get(unit,tkey,report))
    return p.get(name,key,lambda:dict(chart=True,J=prof['J'],D=prof['D'],K=prof['K'],Q=prof['Q'],
                before_endpoint_roundoff=prof['raw_endpoint'],selected_material_rings=rows,continuous_certificate=False))
