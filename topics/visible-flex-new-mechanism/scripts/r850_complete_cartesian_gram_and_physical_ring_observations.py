"""Complete three Gram components of the actual installed and corrected complete surface and its parent-compatible CSR."""
import numpy as np
from scipy.sparse import csr_matrix,vstack

import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r805_whole_paired_gram_derivative as csr
import r821_full_material_gram_and_zero_layer_inheritance as previous
from r850_installed_world_surface_and_transverse_primitive import Names,Rings,FOOT,END,gates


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
        name='r850_full_original_rows_with_all_material_compensation_columns'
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
            inc=self.p.get('r850_changed_rows_of_one_true_control_interval',ck,variation)
            A=A+paired.coo_embed(csr.from_csr(inc),inc['columns'],n)
        def finish():
            A.eliminate_zeros();cols=np.unique(A.indices);V=A[:,cols].tocsr()
            if len(rec['rows'])!=A.shape[0] or not np.isfinite(V.data).all():raise ArithmeticError('Incomplete or nonfinite material block.')
            return dict(rows=rec['rows'],columns=cols,total_columns=n,y=vals['raw'][rec['rows']],
                       data=V.data,shape=V.shape,indices=V.indices,indptr=V.indptr,parent_columns=len(b))
        return self.p.get(name,key,finish)



def observed(mat,ph,d,ref,q):
    """Record complete domain decisions before fitting, with actual norms on independent extra rings."""
    b,z=mat.rings.split(d,q);r=mat.rings;p=mat.p;g=r.grid(ref);s=g['sigma']
    key=[ph,d,mat.level,ref,mat.array_id(q)]
    kind='r850_true_disk_ranges_curves_and_all_Gram_with_preserved_axial_position'
    if p.filename(kind,key).is_file():return p.get(kind,key,None)
    rows=[]
    for ir,e in enumerate(g['ell']):
        if not ph or not gates(e)[1]:continue
        rec=r.ring_center(ph,d,ref,q,ir)
        if not rec['available']:
            rows.append(dict(e=e,available=False,reason=rec['reason'],actual_minimum_margin=rec.get('original_axial_margin')))
        else:
            c=rec['center'];rows.append(dict(e=e,available=True,arc_mass=c['angular_mass'],
                actual_minimum_margin=c['speed_margin'],transverse=c['minimum_transverse'],
                signed_center=[float(c['a'].real),float(c['a'].imag)],residual=abs(c['mean']).item(),
                singular_values=c['center_singular_values'],source_parallel_gap=rec['source_parallel_gap']))
    tests=[]
    q0=np.asarray(q).copy();q0[-1]=0.
    for e in (.630,.686,.742):
        ids=np.flatnonzero(g['ell']==e)
        if len(ids)!=1:raise ValueError('The independent vertical material station is missing.')
        # Include an interior point of each nonuniform arc, with the two real marked ends.
        trial=np.r_[s[0],s[:-1]+.3819660112501051*np.diff(s),s[-1]]
        loc=[ph,d,mat.level,ref,mat.array_id(q),float(e).hex(),mat.array_id(trial)]
        tag='r850_observed_world_material_ring_independent_of_center_nodes'
        if p.filename(tag,loc).is_file():tests.append(p.get(tag,loc,None));continue
        B=r.original(ph,d,ref,b,e,trial)['jets']
        full=r.increment(ph,d,ref,q,np.asarray([e]),trial,second=True)[:,0]
        pre=full if q[-1]==0. else r.increment(ph,d,ref,q0,np.asarray([e]),trial,second=True)[:,0]
        h=r.data(ph,ref,e,trial)['parallel_speed']
        def report():
            def metric(V):
                u,s1=B[1]+V[1],B[2]+V[2]
                return np.stack((np.sum(u*u,axis=1)-1.,np.sum(u*s1,axis=1)/h,np.sum(s1*s1,axis=1)/h**2-1))
            old=metric(pre);new=metric(full)
            ans=dict(e=e,old_Gram_max=np.max(abs(old),axis=1),corrected_Gram_max=np.max(abs(new),axis=1),
                     actual_axial_six_change=np.max(abs((full-pre)[:,:,0]),axis=1),
                     changed_transverse_six=np.max(np.linalg.norm((full-pre)[:,:,1:],axis=2),axis=1),
                     two_angular_peaks_material_labels=np.array([trial[np.argmax(abs(v[2]))] for v in (old,new)]))
            if np.any(ans['actual_axial_six_change']):raise ArithmeticError('The literal conformal layer changed an axial jet.')
            return ans
        tests.append(p.get(tag,loc,report))
    return p.get(kind,key,lambda:dict(complete_center_rows=rows,all_centers_available=all(row['available'] for row in rows),
               measured_material_rings=tests,continuous_certificate=False))
