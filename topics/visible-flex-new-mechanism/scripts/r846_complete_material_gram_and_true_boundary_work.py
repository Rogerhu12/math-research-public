"""Complete three Gram components of the literal R842 surface and its parent-compatible CSR."""
import numpy as np
from scipy.sparse import csr_matrix,vstack

import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r805_whole_paired_gram_derivative as csr
import r821_full_material_gram_and_zero_layer_inheritance as previous
import r846_exact_source_fillet_stress_and_material_waves as speed
from r846_two_stress_balanced_world_position_columns import Names,Rings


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
        name='r846_full_original_rows_with_all_material_compensation_columns'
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
            inc=self.p.get('r846_changed_rows_of_one_true_control_interval',ck,variation)
            A=A+paired.coo_embed(csr.from_csr(inc),inc['columns'],n)
        def finish():
            A.eliminate_zeros();cols=np.unique(A.indices);V=A[:,cols].tocsr()
            if len(rec['rows'])!=A.shape[0] or not np.isfinite(V.data).all():raise ArithmeticError('Incomplete or nonfinite material block.')
            return dict(rows=rec['rows'],columns=cols,total_columns=n,y=vals['raw'][rec['rows']],
                       data=V.data,shape=V.shape,indices=V.indices,indptr=V.indptr,parent_columns=len(b))
        return self.p.get(name,key,finish)



def angular_rule(ring,order):
    p=ring.length
    top=np.r_[1-ring.line.knots,1+ring.line.knots]
    turn=ring.LU*ring.split
    cuts=np.r_[0.,p,top,2+turn,2+ring.LU+top,4+ring.LU+turn,
               np.linspace(0,p,65),*(x+speed.W*np.array([-1,0,1]) for x in speed.CENTRES)]
    return speed.panel(np.clip(cuts,0.,p),order)


def observed(material,ph,d,ref,q):
    """Two actual works per compact strip, signed metric errors and the full parent cross-term."""
    import r750_rigid_annulus as hard
    b,z=material.rings.split(d,q);rings=material.rings;p=material.p
    key=[ph,d,material.level,ref,material.array_id(q)]
    name='r846_true_world_work_and_three_actual_material_strips'
    if p.filename(name,key).is_file():return p.get(name,key,None)
    ring=material.build.ring
    skey=[material.level,ref]
    s,ws=p.get('r846_genuine_complete_angular_quadrature_including_both_bumps',skey,
               lambda:angular_rule(ring,3 if ref==1 else 5))
    g= p.get('r846_world_original_all_material_shoulder_tangents',skey,
             lambda:ring.jets(s/ring.length)[:4])
    Y,T,N,k=g
    rotation=hard.turn(ph);axis=rotation[:,0]
    normal=np.column_stack((np.zeros(len(s)),N))@rotation.T
    tangent=np.column_stack((np.zeros(len(s)),T))@rotation.T
    def dot(x,y):return np.sum(x*y,axis=-1)
    def row(u):
        key_u=[ph,d,material.level,ref,material.array_id(q),float(u).hex()]
        label='r846_observed_ring_stress_and_two_actual_signed_boundary_works'
        if p.filename(label,key_u).is_file():return p.get(label,key_u,None)
        key_b=[ph,d,material.level,ref,material.array_id(b),float(u).hex(),material.array_id(s)]
        label_b='r846_original_parent_on_the_same_world_stress_circle'
        if p.filename(label_b,key_b).is_file():B=p.get(label_b,key_b,None)
        else:
            saved=rings.original(ph,d,ref,b,u,s)
            B=p.get(label_b,key_b,lambda:saved['jets'])
        inc=rings.increment(ph,d,ref,q,np.array([u]),s,None,False)[:,0]
        def work():
            x,Q=material.build.profile.read(material.build.radius_at(np.array([u])))[:2]
            c,st,kap=(float(w[0]) for w in speed.angle(np.array([u])))
            if c<=0.:raise ArithmeticError('Actual stress requested at singular terminal circle.')
            h=1+k*Q[0]
            if np.min(h)<=0.:raise ArithmeticError('Missing positive original material speed.')
            Z=hard.prescribed(material.build,ph,np.column_stack((np.full(len(s),x[0]),Y-Q[0]*N)))
            Zu=c*axis-st*normal;Zs=h[:,None]*tangent
            parent=B[0]-Z;du=B[1]-Zu;ds=B[2]-Zs
            V=parent+inc[0];Vu=du+inc[1];Vs=ds+inc[2]
            A=k/c;D=kap/(h*c*c);trac=k[:,None]*(axis-st/c*normal)
            # Use compensated expansions with actual parent derivatives for very small increments.
            gram=np.stack((2*dot(Zu,Vu)+dot(Vu,Vu),dot(Zu,Vs)+dot(Vu,Zs)+dot(Vu,Vs),
                           2*dot(Zs,Vs)+dot(Vs,Vs)))
            signed=A*gram[0]+D*gram[2]
            cn=2*(A*dot(du,inc[1])+D*dot(ds,inc[2]))
            update=A*(2*dot(B[1],inc[1])+dot(inc[1],inc[1]))+D*(2*dot(B[2],inc[2])+dot(inc[2],inc[2]))
            raw=np.array([ws@signed,ws@(np.maximum(A,0)*dot(Vu,Vu)),ws@(np.maximum(-A,0)*dot(Vu,Vu)),
                          ws@(D*dot(Vs,Vs)),ws@cn,ws@update,ws@(A*dot(inc[1],inc[1])+D*dot(inc[2],inc[2]))])
            return dict(u=u,integrands=raw,works=np.array([ws@dot(trac,V),ws@dot(trac,parent),ws@dot(trac,inc[0])]),
                        maxima=np.max(abs(gram),axis=1),minimum_c=c,complete_period=ring.length)
        return p.get(label,key_u,work)
    cuts=speed.FOOT+(speed.END-speed.FOOT)*np.array([.002,.25,.5,.998])
    boundaries=[row(float(u)) for u in cuts]
    strips=[]
    for i in range(len(cuts)-1):
        u,wu=speed.panel(cuts[i:i+2],6 if ref==1 else 10)
        data=[row(float(v)) for v in u]
        a=wu@np.array([v['integrands'] for v in data])
        dw=boundaries[i+1]['works']-boundaries[i]['works']
        strips.append(dict(endpoints=cuts[i:i+2],integrals=a,boundary_work_difference=dw,
                 full_balance_quadrature_gap=a[0]-a[1]+a[2]-a[3]-2*dw[0],
                 coupled_increment_quadrature_gap=a[5]-a[6]-a[4]-2*dw[2],
                 three_true_Gram_peaks=np.max([v['maxima'] for v in data],axis=0)))
    normalization=speed.both(rings)
    return p.get(name,key,lambda:dict(strips=strips,cut_works=np.array([v['works'] for v in boundaries]),
                 ends=cuts,reference_full_turn=[speed.FOOT,speed.END],actual_improper_endpoint_limit=None,
                 endpoint_sectors_excluded_from_actual_quadrature=True,source_normalization=normalization,
                 signed_order=['total work','parent work','increment work'],unchanged_parent=not np.any(z)))
