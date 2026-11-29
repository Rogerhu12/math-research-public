"""R821 all three finite Gram rows on the original two halves, with the original row order.

The old physical CSR is retained. Each added term differentiates the true
integrated position increment on the very same grid and representation.
"""
from types import SimpleNamespace

import numpy as np
from scipy.sparse import csr_matrix,vstack
import r775_same_position_primitive as gram
import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r805_whole_paired_gram_derivative as csr
import r817_all_screw_and_underlying_material_columns as prior
from r821_closed_rings_on_the_original_two_material_halves import Rings


class Material:
    def __init__(self,parent):
        self.parent=parent
        self.rings=Rings(parent)
        self.raw=parent.raw
        self.p=parent.p
        self.level=parent.level
        self.build=parent.build
        self.array_id=parent.array_id
        self.half=parent.half
        self.old_job=SimpleNamespace(material=parent,p=self.p,level=self.level,array_id=self.array_id,
                                     raw=self.raw,build=self.build,s=dict(hulls=[]),
                                     original_marked=getattr(self.p,'marked',None))

    def reading(self,ph,d,purpose,ref,q):
        b,x=self.rings.split(d,q)
        base=self.parent.reading(ph,d,purpose,ref,b)
        if not np.any(x):return base
        key=[ph,d,self.level,purpose,ref,self.array_id(q)]
        name='r821_all_actual_three_Gram_entries_and_all_original_position_rows'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        spec,sm,ex=self.raw.field(ph,d,purpose,ref)
        g=sm['source'];e,s=g['ell'],g['sigma']
        tangential=g['h'][...,None];cross=g['a'][...,None];radial=g['b'][...,None]
        L=base['one_length'];shape=g['h'].shape;n=3*len(e)*len(s)
        def measure():
            halves=[]
            for j,side in enumerate((1,-1)):
                state=base['halves'][j];old=base['raw'][j*L:(j+1)*L];fixed=state['fixed']
                angle=s+(self.half if side==-1 else 0.)
                delta=self.rings.increment(ph,d,ref,q,e,angle,None,False)
                if side==-1:delta=delta*np.asarray([1.,-1.,-1.])
                if np.any(delta[:,fixed]):raise ArithmeticError('Physical angular correction moved a prescribed sleeve point.')
                dt=delta[2]/tangential;dw=(delta[1]-cross*dt)/radial
                T,W=state['T'],state['W']
                dot=lambda a,b:np.einsum('rsc,rsc->rs',a,b)
                change=np.stack((dot(2*W+dw,dw),dot(W,dt)+dot(T+dt,dw),dot(2*T+dt,dt)),axis=-1)
                z=old.copy();G=z[:n].reshape(*shape,3);G+=change
                peak=np.max(abs((G[...,0]+G[...,2])*.5)+np.hypot((G[...,0]-G[...,2])*.5,G[...,1]))
                details=dict(T=T+dt,W=W+dw,fixed=fixed,full_Gram_max=float(peak),
                     Gram_component_maxima=np.max(abs(G),axis=(0,1)),position_max=state['position_max'],
                     rms=float(np.sqrt(np.mean(z*z))))
                halves.append(dict(raw=z,stats=details))
            return paired.measure(sm,spec,d,q,ex,tuple(halves))
        return self.p.get(name,key,measure)

    def tile(self,ph,d,purpose,ref,q,vals,cuts):
        b,x=self.rings.split(d,q);key=[ph,d,self.level,purpose,ref,self.array_id(q)]+cuts
        name='r821_full_original_rows_with_all_material_compensation_columns'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        old=self.parent.reading(ph,d,purpose,ref,b)
        core,_,_=self.parent.parts(d,b)
        anc=self.parent.native_base(ph,d,purpose,ref,core)
        rec=prior.tile(self.old_job,ph,d,purpose,ref,b,old,anc,cuts)
        n=len(q);A=paired.coo_embed(csr.from_csr(rec),rec['columns'],n)
        if rec['total_columns']!=len(b) or not np.array_equal(old['raw'][rec['rows']],rec['y']):
            raise ValueError('Different parent source, material labels or field.')
        spec,sm,ex=self.raw.field(ph,d,purpose,ref);lo,hi,ls,hs=cuts
        ix=np.arange(lo,hi);jx=np.arange(ls,hs);sub=angular.cut(sm,ix,jx);ex=ex[:,lo:hi,ls:hs]
        g=sub['source'];e,s=g['ell'],g['sigma']
        # Both compact endpoints are true spline knots. A tile entirely outside
        # the radial interval has exactly zero new jets, for all new controls.
        from r817_world_screw_and_all_position_jets import LEFT,RIGHT
        active=(e>LEFT)&(e<RIGHT)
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
            inc=self.p.get('r821_changed_rows_of_one_true_control_interval',ck,variation)
            A=A+paired.coo_embed(csr.from_csr(inc),inc['columns'],n)
        def finish():
            A.eliminate_zeros();cols=np.unique(A.indices);V=A[:,cols].tocsr()
            if len(rec['rows'])!=A.shape[0] or not np.isfinite(V.data).all():raise ArithmeticError('Incomplete or nonfinite material block.')
            return dict(rows=rec['rows'],columns=cols,total_columns=n,y=vals['raw'][rec['rows']],
                       data=V.data,shape=V.shape,indices=V.indices,indptr=V.indptr,parent_columns=len(b))
        return self.p.get(name,key,finish)
