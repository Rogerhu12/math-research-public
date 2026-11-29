"""Complete three Gram components of the actual coupled R846 surface and its parent-compatible CSR."""
import numpy as np
from scipy.sparse import csr_matrix,vstack

import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r805_whole_paired_gram_derivative as csr
import r821_full_material_gram_and_zero_layer_inheritance as previous
import r846_exact_source_fillet_stress_and_material_waves as speed
import r846_complete_material_gram_and_true_boundary_work as traction
from r849_world_transverse_position_and_all_controls import Names,Rings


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
        name='r849_full_original_rows_with_all_material_compensation_columns'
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
            inc=self.p.get('r849_changed_rows_of_one_true_control_interval',ck,variation)
            A=A+paired.coo_embed(csr.from_csr(inc),inc['columns'],n)
        def finish():
            A.eliminate_zeros();cols=np.unique(A.indices);V=A[:,cols].tocsr()
            if len(rec['rows'])!=A.shape[0] or not np.isfinite(V.data).all():raise ArithmeticError('Incomplete or nonfinite material block.')
            return dict(rows=rec['rows'],columns=cols,total_columns=n,y=vals['raw'][rec['rows']],
                       data=V.data,shape=V.shape,indices=V.indices,indptr=V.indptr,parent_columns=len(b))
        return self.p.get(name,key,finish)



def observed(material,phase,degree,ref,q):
    """Read the actual vertical cap, both independent projected differentials and every signed radial term."""
    import r750_rigid_annulus as hard
    b,z=material.rings.split(degree,q);rings=material.rings;p=material.p
    key=[phase,degree,material.level,ref,material.array_id(q)]
    tag='r849_original_and_transverse_true_cap_balance_and_pointwise_axial_floor'
    if p.filename(tag,key).is_file():return p.get(tag,key,None)
    ring=material.build.ring;gridkey=[material.level,ref]
    s,ws=p.get('r846_genuine_complete_angular_quadrature_including_both_bumps',gridkey,
                 lambda:traction.angular_rule(ring,3 if ref==1 else 5))
    Y,T,N,k=p.get('r846_world_original_all_material_shoulder_tangents',gridkey,lambda:ring.jets(s/ring.length)[:4])
    rotation=hard.turn(phase);axis=rotation[:,0]
    def rotate(V):return V@rotation[:,1:].T
    n=rotate(N);tangent=rotate(T)
    def dot(x,y):return np.sum(x*y,axis=-1)
    def row(u):
        uk=key+[float(u).hex(),material.array_id(s)]
        kind='r849_actual_two_projection_operators_and_complete_signed_circumferences'
        if p.filename(kind,uk).is_file():return p.get(kind,uk,None)
        B=rings.original(phase,degree,ref,b,float(u),s)['jets']
        U=rings.increment(phase,degree,ref,q,np.array([u]),s,second=False)[:,0]
        # Read both actual R846 axial columns separately from the new transverse column.
        # Their material dependence is fixed, so the amplitudes and inherited field do not enter this operand.
        axialkey=[phase,degree,material.level,ref,float(u).hex(),material.array_id(s)]
        cols=p.get('r849_two_actual_R846_axial_six_jets_on_the_real_cap_ordinate',axialkey,
                   lambda:material.original.rings.increment(phase,degree,ref,b,np.array([u]),s,
                                                            (len(b)-2,len(b)),True)[:,0])
        def compute():
            x,Q=material.build.profile.read(material.build.radius_at(np.array([u])))[:2]
            c,st,_=(a[0] for a in speed.angle(np.array([u])))
            h=1+k*Q[0]
            if np.min(h)<=0.:raise ArithmeticError('Degenerate true reference circle.')
            Z=hard.prescribed(material.build,phase,np.column_stack((np.full(len(s),x[0]),Y-Q[0]*N)))
            Zu=c*axis-st*n;Zs=h[:,None]*tangent
            def field(F):
                V=F[0]-Z;Vu=F[1]-Zu;Vs=F[2]-Zs
                E=2*dot(Zu,Vu)+dot(Vu,Vu);G=2*dot(Zs,Vs)+dot(Vs,Vs)
                W=dot(Zu,Vs)+dot(Zs,Vu)+dot(Vu,Vs)
                radial=F[1]@rotation[:,1:];angular=F[2]@rotation[:,1:]/h[:,None]
                A=dot(radial,radial);Bcross=dot(radial,angular);D=dot(angular,angular)
                large=.5*(A+D+np.hypot(A-D,2*Bcross))
                floor=np.abs(large-1.);worst=int(np.argmax(floor))
                deficit=dot(F[1]+n,F[1]+n)
                # Each component is a full true angular integral at this same radius.
                terms=np.array([ws@(dot(Vs,Vs)/h),ws@(k*dot(n,V)),ws@(G/h),ws@(k*E),
                     ws@(np.maximum(k,0)*deficit),ws@(np.maximum(-k,0)*deficit),ws@h,
                     (ws@abs(k)),c*c/(1+st)])
                return dict(integrals=terms,all_Gram=np.array([np.max(abs(E)),np.max(abs(W/h)),np.max(abs(G/h**2))]),
                         floor_max=float(floor[worst]),floor_witness=dict(u=u,s=s[worst],
                               transverse_Gram=np.array([[A[worst],Bcross[worst]],[Bcross[worst],D[worst]]])),
                         maximum_boundary_mismatch=float(np.max(np.linalg.norm(V,axis=1))))
            parent=field(B);child=parent if not np.any(z) else field(B+U)
            cols_t=np.einsum('ascm,cq->asqm',cols,rotation[:,1:])
            dE=2*np.einsum('sc,scm->sm',B[1],cols[1])
            dF=(np.einsum('sc,scm->sm',B[1],cols[2])+np.einsum('sc,scm->sm',B[2],cols[1]))/h[:,None]
            dG=2*np.einsum('sc,scm->sm',B[2],cols[2])/h[:,None]**2
            return dict(parent=parent,child=child,
                        genuine_R846_column_response=dict(
                           transverse_six_max=np.max(np.abs(cols_t),axis=(1,2)),
                           complete_original_Gram_derivative=np.stack([np.max(np.abs(v),axis=0) for v in (dE,dF,dG)])))
        return p.get(kind,uk,compute)
    ends=speed.FOOT+(speed.END-speed.FOOT)*np.array([0.,.25,.5,.75,1.])
    ends[[0,-1]]=[speed.FOOT,speed.END]
    endpoint=[row(float(u)) for u in ends]
    # Integrate each full substrip once, then use its stored sums for all four cap-directed paths.
    bands=[]
    for lo,hi in zip(ends[:-1],ends[1:],strict=True):
        e,w=speed.panel(np.r_[lo,hi,[v for v in speed.START+speed.L*np.array([.001,.0015,.95,.98,.99,.995,.9985,.999]) if lo<v<hi]],6 if ref==1 else 10)
        rr=[row(float(u)) for u in e]
        bands.append({name:w@np.array([v[name]['integrals'] for v in rr]) for name in ('parent','child')})
    reports={}
    for name in ('parent','child'):
        cap=endpoint[-1][name];tail=np.zeros(9);out=[]
        for i in range(len(bands)-1,-1,-1):
            tail=tail+bands[i][name];here=endpoint[i][name]['integrals']
            left=here[0]+tail[4]-tail[5]-2*speed.KT*tail[8]-2*cap['integrals'][1]
            right=here[2]+tail[3];denom=here[6]+tail[7]
            out.append(dict(u=float(ends[i]),nonnegative_meridian_parts=tail[4:6].copy(),
                      angular_displacement_energy=here[0],source_slack=tail[8],terminal_normal_term=cap['integrals'][1],
                      signed_LHS=left,signed_metric_RHS=right,finite_quadrature_gap=left-right,
                      finite_metric_floor_read=abs(left)/denom,denominator=denom))
        reports[name]=dict(strips=list(reversed(out)),actual_vertical_cap=cap)
    return p.get(tag,key,lambda:dict(ends=ends,reports=reports,
                  projection_witnesses=[{name:v[name]['floor_witness']|{'observed_lower_bound':v[name]['floor_max']}
                                         for name in ('parent','child')} for v in endpoint],
                  two_axial_column_checks=[v['genuine_R846_column_response'] for v in endpoint],
                  elliptic_open_coincidence=None,continuous_floor_certificate=False))
