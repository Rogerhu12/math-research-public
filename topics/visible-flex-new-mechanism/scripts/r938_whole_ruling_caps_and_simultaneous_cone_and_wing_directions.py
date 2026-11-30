"""Joint rows for both true wings, the active spherical directrix, and whole-ruling hard contacts."""
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack,eye,diags
from scipy.sparse.linalg import lsmr
from r938_full_closed_spherical_directrix_and_two_actual_wings import RL,RR,SL,SR,hardends
from r938_place_the_constant_slope_material_sector_on_a_hard_ball_location import hardcloud,unit,norm,rotating_rows
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import rotate
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Builder,Observed,N,SCALARS,stack_terms,dot
from r938_match_the_enneper_circumference_and_the_flat_band_tangent_plane import top_rows
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import EDGE,radial_root,ZTOP

class FrozenGrid:
    """Preserve the actual state; replace only its linear spatial directions for this derivative pass."""
    def __init__(self,g,jets):
        self.g=g
        k=jets.shape[-2]
        if 3*k>SCALARS:raise ValueError('too many spherical directions for the observer packing')
        self.B=np.zeros(g.B.shape)
        for u in range(3):self.B[:,:,:,u*k:(u+1)*k]=jets[...,u]
    def __getattr__(self,n):return getattr(self.g,n)

def compressed(matrix,k):
    return sum(matrix[:,3*np.arange(i*k,(i+1)*k)+i] for i in range(3))

def physical_rows(o,par,active_count):
    b=Builder();o.continuum_rows(b,par['acceleration'],par['thin_plate'])
    o.pair_rows(b);o.moment_rows(b);rotating_rows(o,b);top_rows(o,b,active_count)
    T=o.Y[:,1];d=np.repeat(o.g.d,o.g.na);V=o.Y[:,2]/d[:,None]
    gram=np.stack((dot(T,T),dot(T,V),dot(T,V),dot(V,V)),axis=1).reshape(-1,2,2)
    lam,direction=np.linalg.eigh(gram)
    ids=np.argsort(lam[:,0])[:active_count]
    e=direction[ids,0,0];f=direction[ids,1,0]/d[ids];v=e[:,None]*T[ids]+f[:,None]*o.Y[ids,2]
    b.add('small actual singular values',stack_terms(o.b,ids,{1:2*e[:,None]*v,2:2*f[:,None]*v}),
          np.minimum(lam[ids,0]-.76,0.),2.8/np.sqrt(len(ids)))
    return vstack(b.blocks,format='csr'),np.concatenate(b.values),b.classes

def hard_sources():
    (P,ng),(Q,nq)=hardcloud()
    p=2*np.pi*np.arange(72)/72.;_,rim=hardends(p)
    Q=np.vstack((Q,rim));nq=np.vstack((nq,np.tile([0.,0.,1.],(len(p),1))))
    return (P,ng),(Q,nq)

def bound_at(q,d):
    a=np.clip(np.sqrt(np.maximum(0.,dot(q,q)-d*d)),RR,RL)
    return a,(a*a+dot(q,q)-d*d)/(2*a)

def cap_rows(c,g,obs,jets,dg,dc,Djac,hard,top):
    direction,speed,_=g.cone;D=obs.D;C=np.array(c['apex']);W=np.array(c['target'])
    widths=len(Djac);k=dg.shape[1];rows=[];values=[];labels=[]
    def put(name,val,ids,e,jd,w):
        if not len(ids):return
        J=np.outer(jd,Djac);J[:,-k:]+=e
        rows.append(csr_matrix(w*J));values.append(w*val)
        labels.append(dict(name=name,rows=len(ids),maximum=float(np.max(val))))
    def hard_caps(name,points,normals,sg):
        tau=.1*D;hp=sg*.1*normals;q=C-(points+sg*tau*normals)
        a,b=bound_at(q,tau);val=direction@q.T-b[None,:]
        take=min(top,val.size);idx=np.argpartition(val.ravel(),-take)[-take:]
        ii,jj=np.unravel_index(idx,val.shape);keep=val[ii,jj]>0.;ii=ii[keep];jj=jj[keep]
        plane=direction[ii]-q[jj]/a[jj,None]
        partial=np.einsum('isk,ik->is',dg[ii],q[jj])+plane@dc.T
        jd=-dot(plane,hp[jj])+.1*tau/a[jj]
        put(name,val[ii,jj],ii,partial,jd,1.8/np.sqrt(max(1,len(ii))))
    for sg in (-1.,1.):
        hard_caps('disk normal ball '+str(sg),*hard[0],sg)
        # Physical side is stationary; use all four requested relative phases at actual positions.
        for phase in (0.,np.pi/4,np.pi/2,np.pi):
            hard_caps('stationary normal ball '+str((sg,phase)),rotate(hard[1][0],-phase),
                      rotate(hard[1][1],-phase),sg)
    # Target witness versus every physical point, and versus every true inward center on the cone.
    normal=unit(-np.cross(direction,speed));idx=int(np.argmin(abs(g.s-(SL+SR)/2)))
    dv=jets[idx,:,4]  # d(X_sphi)=d(gamma_phi) on the complete cone.
    dcross=-(np.cross(dg,speed[:,None])+np.cross(direction[:,None],dv))
    dn=(dcross-normal[:,None]*dot(normal[:,None],dcross)[...,None])/norm(np.cross(direction,speed))[:,None,None]
    for off in (0.,.1):
        q=C-W-off*D*normal
        a,b=bound_at(q,(.3+off)*D)
        val=dot(q,direction)-b;ids=np.flatnonzero(val>0)
        plane=direction-q/a[:,None]
        J=np.einsum('isk,ik->is',dg,q)+plane@dc.T-off*D*np.einsum('ik,isk->is',plane,dn)
        jd=-off*dot(plane,normal)+(.3+off)**2*D/a
        put('exterior witness against whole generator offset '+str(off),val[ids],ids,J[ids],jd[ids],
            3./np.sqrt(max(1,len(ids))))
    # The two exact geodesic models start with the unambiguous inward directions from each hard piece.
    A,B=hardends(g.phi);p=g.phi;r=float(radial_root(EDGE))
    ta=np.stack((np.cos(p)-r*r*np.cos(3*p),np.sin(p)+r*r*np.sin(3*p),2*r*np.cos(2*p)),axis=-1)/(1+r*r)
    tb=-np.stack((np.cos(p),np.sin(p),0*p),axis=-1)
    for rad,Q,tan,span,tag in ((RL,A,ta,1.25,'Enneper'),(RR,B,tb,1.,'planar')):
        for t in (0.,.20,.35):
            tau=.1*D;y=t/(2*tau);allow=span-t+4*tau*(1-np.cos(y))
            dal=.4*(1-np.cos(y)-y*np.sin(y))
            q=C-Q-t*tan;vec=q-rad*direction;dist=norm(vec)
            ids=np.flatnonzero(dist>allow);unitv=vec[ids]/dist[ids,None]
            J=unitv@dc.T-rad*np.einsum('ik,isk->is',unitv,dg[ids])
            put(tag+' hard tangent length '+str(t),dist[ids]-allow,ids,J,-dal*np.ones(len(ids)),
                2./np.sqrt(max(1,len(ids))))
    if not rows:return csr_matrix((0,widths)),np.empty(0),labels
    return vstack(rows,format='csr'),np.concatenate(values),labels

def plan(grids,q,reports,c,curve,par,cfg,hard):
    blocks=[];values=[];record=[];k=len(c['shape'])+3
    for g,r in zip(grids,reports,strict=True):
        jets,dg,dc=g.shape_jets(c,curve)
        old=Observed(g,q,r);extra=Observed(FrozenGrid(g,jets),q,r)
        A,b,labels=physical_rows(old,par,cfg['active_rows'])
        raw,b2,l2=physical_rows(extra,par,cfg['active_rows'])
        if labels!=l2 or not np.array_equal(b,b2):raise ArithmeticError('shape and wing rows do not describe the same surface')
        J=compressed(raw,k);blocks.append(hstack((A,J),format='csr'));values.append(b)
        Djac=np.r_[old.jd.reshape(-1),compressed(csr_matrix(extra.jd.reshape(1,-1)),k).toarray().ravel()]
        B,b3,contacts=cap_rows(c,g,old,jets,dg,dc,Djac,hard,cfg['active_rows'])
        blocks.append(B);values.append(b3);record.append(dict(physical=labels,apex=contacts))
    A=vstack(blocks,format='csr');b=np.concatenate(values);reg=par['regularizer']
    rad=np.r_[np.full(N,par['trust']),np.full(k-3,par['shape_trust']),np.full(3,par['pose_trust'])]
    scale=1./np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg**2),.15)
    G=A.multiply(scale).tocsr();lhs=vstack((G,diags(reg*scale)),format='csr')
    sol=lsmr(lhs,-np.r_[b,np.zeros(N+k)],atol=2e-7,btol=2e-7,maxiter=330)
    v=scale*sol[0];v/=max(1.,np.max(abs(v)/rad))
    return v[:N],v[N:],dict(rows=A.shape[0],wing_directions=N,cone_directions=k,nnz=A.nnz,
           iterations=int(sol[2]),predicted_residual=float(norm(A@v+b)),initial_residual=float(norm(b)),
           peak_by_space=[float(np.max(abs(w))) for w in (v[:N],v[N:-3],v[-3:])],by_grid=record)
