"""Complete nonradial material sectors, whole-shell Cauchy data, and joint spatial Jacobian rows."""
import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import hstack,vstack,diags,csr_matrix
from scipy.sparse.linalg import lsmr
from r938_full_closed_spherical_directrix_and_two_actual_wings import ConeGrid,SL,SR,RL,RR,TWOPI,product
from r938_differentiate_the_moving_spherical_curve_and_both_attached_ends import signed_weights
from r938_nonplanar_spatial_center_curve_and_two_true_material_wings import registered
from r938_spatial_curve_rulings_with_both_actual_hard_end_tangents import read,refine,full_rays,turn_debt,norm,macro_hard
from r938_ranges_for_the_spatial_middle_curve_and_its_ruling_angles import safe
from r938_whole_ruling_caps_and_simultaneous_cone_and_wing_directions import (
    physical_rows,FrozenGrid,compressed,hard_sources)
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Observed,N
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import rotate
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import radial_root,EDGE
from r938_fit_both_wings_around_a_whole_witness_cone import assess as old_assess

class OvalGrid(ConeGrid):
    def setup(self,c):
        self.w=signed_weights(self.s,self.na,c['left_width'],c['right_width'])
        self.B=product((1-self.w[0],)+tuple(-v for v in self.w[1:]),np.moveaxis(self.base_basis,2,0))
        self.rest=self.base-product(self.w,np.moveaxis(self.base,2,0))
    def apply(self,c):
        self.anchor_phi=int(np.argmin(abs(self.phi-c['p0'])))
        rid=int(np.argmin(abs(self.s-c['s0'])));self.anchor=self.active_start+rid*self.na
        if abs(self.s[rid]-c['s0'])>1.e-10 or abs(self.phi[self.anchor_phi]-c['p0'])>1.e-10:
            raise ValueError('actual nonradial material anchor missing from surface mesh')
        self.raw=registered(self.s[:,None],self.phi[None,:],np.asarray(c['oval_coeff']),c)
        self.retain=self.rest+product(self.w,np.moveaxis(self.raw,2,0));self._added.cache_clear()
    def columns(self,c):
        shape=np.array(c['oval_coeff']);h=1.e-20;out=[]
        for i in range(len(shape)):
            z=shape.astype(complex);z[i]+=1j*h
            six=registered(self.s[:,None],self.phi[None,:],z,c)
            out.append(product(self.w,np.moveaxis(six.imag/h,2,0)))
        rel=self.raw.copy();rel[:,:,0]-=np.array(c['source'])
        for e in np.eye(3):out.append(product(self.w,np.moveaxis(np.cross(e,rel),2,0)))
        for e in np.eye(3):
            d=np.zeros_like(self.raw);d[:,:,0]=e
            out.append(product(self.w,np.moveaxis(d,2,0)))
        cols=np.stack(out,axis=-2)
        if not np.isfinite(cols).all():raise ArithmeticError('nonfinite implicit material or oval shape derivative')
        return cols

def search_merit(row):
    from r938_spatial_steps_on_the_repaired_inner_layer_and_admissible_plane import score
    return score(row)+9.*row['outside_and_opening_excess']

def assess(g,q,c):
    R=old_assess(g,q,c)
    v,record=read(c,g.phi,R['diameter'])
    R['opening_and_moving_anchor']=record
    R['outside_and_opening_excess']=float(np.maximum(v,0).max())
    band=R.pop('conical_annulus')
    band['max_true_radial_acceleration']=band.pop('max_cone_radial_acceleration')
    R['nonradial_full_band']=band
    return R

def fit(previous,cfg):
    # Keep the actual selected 711 witness, material radius, parity, material origin and frame.
    c=dict(previous);x2,x3,x4,y2,y3,y4=c['oval_coeff']
    d=np.hypot(x2,y2);psi=np.arctan2(x2,y2) if d else 0.
    c['sl']=SL;c['oval_coeff']=[d,float(psi),x3,y3,x4,y4,0.]
    p=np.arange(cfg['samples'])*TWOPI/cfg['samples'];span=np.array(cfg['initial_fit_bounds'],float)
    calls=0;starts=[c];records=[];nres=11*len(p)+11+len(span)
    for tilt in cfg['spatial_tilts']:
        base=dict(c);base['oval_coeff']=[*c['oval_coeff'][:-1],tilt]
        def residual(z):
            nonlocal calls
            calls+=1
            try:
                cs=refine(base,z);v,_=read(cs,p,cfg['initial_finite_diameter'])
                positive=np.maximum(v,0)
                return np.r_[positive.ravel()/np.sqrt(len(p)),.9*positive.max(axis=1),.009*z/span]
            except (ArithmeticError,ValueError):return np.full(nres,100.+np.linalg.norm(z))
        try:
            initial,fields=read(base,p,cfg['initial_finite_diameter'])
            res=least_squares(residual,np.zeros(len(span)),bounds=(-span,span),x_scale=span,max_nfev=cfg['fit_evaluations'],
                              ftol=3.e-5,xtol=3.e-5,gtol=3.e-5)
            proposed=refine(base,res.x);v,out=read(proposed,p,cfg['initial_finite_diameter'])
            starts.append(proposed);records.append(dict(initial=fields,final=out,candidate=proposed,maximum=float(v.max())))
        except (ArithmeticError,ValueError) as err:records.append(dict(initial_tilt=tilt,unavailable=repr(err)))
    return starts,dict(received_oval=previous,transfer=c,initial_D=cfg['initial_finite_diameter'],
                       fit_attempts=records,residual_calls=calls)

def segment_rows(c,angles,hard,D,cap):
    X,Y,n,A,B,kappa,T1,T2,TL,TR,_,_=full_rays(c,angles);H=Y-X;den=np.sum(H*H,axis=1)
    # Angular coordinates of both hard points can change with the new oval parameters.
    # Their rows must therefore include the moving *material* label, not freeze the hard point in space.
    val=[norm(X-A)-1.25,norm(Y-B)-1.]
    W=np.array(c['target']);tr=[]
    def direct(P,Q,Z,r):
        d=Q-P;t=np.clip(np.sum((Z-P)*d,axis=-1)/np.sum(d*d,axis=-1),0,1)
        return r-norm(P+t[...,None]*d-Z)
    val.append(direct(X,Y,W,.3*D));val.append(direct(X-.1*D*n,Y-.1*D*n,W,.4*D))
    val.append(.1*D*kappa-1)
    val.extend((turn_debt(X-A,TL,T1,1.25,.1*D),turn_debt(B-Y,T2,TR,1.,.1*D)))
    val.extend(np.full_like(angles,v) for v in macro_hard(c,D))
    for sg in (-1.,1.):
        for j,phase in ((0,0.),(1,0.),(1,np.pi/2),(1,np.pi)):
            P,N0=hard[j];Q=rotate(P+sg*.1*D*N0,-phase) if phase else P+sg*.1*D*N0
            if cap is None:
                delta=Q[None]-X[:,None];t=np.clip(np.einsum('apj,aj->ap',delta,H)/den[:,None],0,1)
                distance=norm(delta-t[:,:,None]*H[:,None])
                idx=np.argmin(distance,axis=1);tr.append(idx)
            else:idx=cap[len(tr)];tr.append(idx)
            val.append(direct(X,Y,Q[idx],.1*D))
    return np.concatenate(val),tr

def conditioning(ob,amount):
    # A singular value has a usable linear variation even when its squared
    # eigenvalue is very small. The signed area reference is frozen for this step.
    from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Builder,stack_terms
    T=ob.Y[:,1];D=np.repeat(ob.g.d,ob.g.na);V=ob.Y[:,2]/D[:,None]
    A=np.cross(T,V);M=np.stack((T,V),axis=-1);_,sing,Vt=np.linalg.svd(M,full_matrices=False)
    ids=np.argsort(sing[:,1])[:2*amount];U0=Vt[ids,1]
    small=sing[ids,1];x,y=U0.T
    tangent=(x[:,None]*T[ids]+y[:,None]*V[ids])/small[:,None]
    B=Builder();B.add('least singular stretch of the spatial frame',
        stack_terms(ob.b,ids,{1:x[:,None]*tangent,2:(y/D[ids])[:,None]*tangent}),
        np.minimum(small-.65,0.),4./np.sqrt(len(ids)))
    n=ob.n.reshape(-1,ob.g.na,3);avg=np.roll(n,1,axis=1)+np.roll(n,-1,axis=1)
    avg[1:]+=n[:-1];avg[:-1]+=n[1:];vec=avg.reshape(-1,3)[ids];nn=norm(vec)
    use=nn>.30
    if np.any(use):
        ids=ids[use];v=vec[use]/nn[use,None];area=np.sum(A[ids]*v,axis=1)
        B.add('signed area against neighboring material normals',
           stack_terms(ob.b,ids,{1:np.cross(V[ids],v),2:np.cross(v,T[ids])/D[ids,None]}),
           np.minimum(area-.30,0.),3.2/np.sqrt(len(ids)))
    return vstack(B.blocks,format='csr'),np.concatenate(B.values)

def plan(grids,q,reports,c,par,cfg,hard):
    blocks=[];values=[];stats=[];k=len(c['oval_coeff'])+6
    flags=lambda x:np.isfinite(x).all()
    for g,r in zip(grids,reports,strict=True):
        cols=g.columns(c);ob=Observed(g,q,r);extra=Observed(FrozenGrid(g,cols),q,r)
        A,b,labels=physical_rows(ob,par,cfg['active_rows'])
        X,b2,labels2=physical_rows(extra,par,cfg['active_rows'])
        if labels!=labels2 or not np.array_equal(b,b2):raise ValueError('spatial rows differ between the two parameter blocks')
        blocks.append(hstack((A,compressed(X,k)),format='csr'));values.append(b)
        low1,val1=conditioning(ob,cfg['active_rows']);low2,val2=conditioning(extra,cfg['active_rows'])
        if not np.array_equal(val1,val2):raise ValueError('low stretch rows refer to different material points')
        blocks.append(hstack((low1,compressed(low2,k)),format='csr'));values.append(val1)
        Dj=np.r_[ob.jd.ravel(),compressed(csr_matrix(extra.jd.reshape(1,-1)),k).toarray().ravel()]
        angles=g.phi;D=ob.D;v,which=segment_rows(c,angles,hard,D,None)
        hot=np.concatenate([j*g.na+np.argsort(-row)[:(1 if 7<=j<11 else cfg['active_rows'])] for j,row in enumerate(v.reshape(-1,g.na))])
        hot=hot[v[hot]>0.]
        if len(hot):
            h=2.e-6;reported=[]
            def take(nc,diam):return segment_rows(nc,angles,hard,diam,which)[0][hot]
            dd=(take(c,D+h)-take(c,D-h))/(2*h);J=np.outer(dd,Dj)
            for j in range(k):
                e=np.zeros(k);e[j]=h
                plus=refine(c,e);minus=refine(c,-e)
                try:d=(take(plus,D)-take(minus,D))/(2*h)
                except ValueError:
                    try:d=(take(plus,D)-v[hot])/h
                    except ValueError:d=(v[hot]-take(minus,D))/h
                    reported.append(j)
                J[:,N+j]+=d
            if not flags(J):raise ArithmeticError('nonfinite physical whole-line rows')
            weight=2.9/np.sqrt(len(hot));blocks.append(csr_matrix(J*weight));values.append(v[hot]*weight)
        else:reported=[]
        stats.append(dict(rows=labels,largest_full_segment_rows=float(v.max()),positive_selected_count=len(hot),
                          selected_spatial_shape_sides=reported))
    A=vstack(blocks,format='csr');b=np.concatenate(values);reg=par['regularizer'];mx=par['trust']
    scale=1/np.maximum(.15,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg**2))
    M=vstack((A.multiply(scale),diags(reg*scale)),format='csr')
    res=lsmr(M,-np.r_[b,np.zeros(N+k)],atol=2.e-7,btol=2.e-7,maxiter=330)
    v=scale*res[0]
    limit=np.r_[np.full(N,mx),par['shape_trust']*np.array([.5,4.,.333,.333,.25,.25,.8]),np.full(3,par['pose_trust']),np.full(3,par['translation_trust'])]
    v/=max(1.,np.max(abs(v)/limit))
    return v[:N],v[N:],dict(columns=N+k,rows=A.shape[0],nnz=A.nnz,iterations=int(res[2]),data_by_grid=stats)
