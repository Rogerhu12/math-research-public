"""A physical initial control changes every relative metric, both endpoint shapes, and its own curvature."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from r938_joint_positive_triangular_material_charts_and_cartesian_tangents_on_the_compact_strong_endpoint import face_coords
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SCALE
from r938_registered_coherent_spatial_jets_and_curvature_and_ordered_contacts import rows as physical_rows
from r938_joint_temporal_endpoint_and_interior_curvature_corrections_on_the_four_change_sphere import curvature_product


def bind_initial(nets):
    for net in nets:
        net.wide=net.geometry(1.,False).copy()
        net.view.reference=net.wide


def endpoint_peaks(nets,radius):
    by_time=[]
    for t in (1.,0.):
        group=[]
        for i,net in enumerate(nets):
            row,packet,_=net.observe(t)
            K=np.prod(packet['k'],axis=1)
            lo,hi=int(K.argmin()),int(K.argmax())
            refs=curvature_product(net.wide)
            patches_read=[]
            for lab,width in getattr(net,'signed_windows',()):
                axis,side,u,v=lab;vi=np.flatnonzero(side*net.raw[:,0,axis]/SCALE[axis]>.1)
                uv=face_coords(net.raw[vi],axis,side)[0][:,0]
                dd=np.max(abs(uv-[u,v]),axis=1)
                rings=[]
                for a,b in ((-1.,.5),(.5,1.),(1.,1.4)):
                    ids=vi[(a*width<dd)&(dd<=b*width)]
                    if len(ids):
                        rings.append(dict(cut=[a,b],count=len(ids),K=[float(K[ids].min()),float(K[ids].max())],
                            reference_K=[float(refs[ids].min()),float(refs[ids].max())],
                            max_kappa_tau=float(net.prior.tau*np.abs(packet['k'][ids]).max())))
                patches_read.append(dict(center=lab,width=width,rings=rings))
            group.append(dict(grid=i,physical_time=1.-t,regions=patches_read,
                minimum=dict(label=net.prior.labels[lo],K=float(K[lo]),target=float(refs[lo])),
                maximum=dict(label=net.prior.labels[hi],K=float(K[hi]),target=float(refs[hi])),
                normalized_positive=max(0.,float(K[hi])*radius**2),
                normalized_negative=max(0.,float(-K[lo])*radius**2),
                max_kappa_tau=float(row['curvature'][0]),max_ball=float(row['balls'][0]),
                curvature_label=row['curvature'][1],ordered_pair=row['balls'][1:3]))
        by_time.append(group)
    return by_time


def initial_load(endrows):
    return np.max([[r[k] for k in ('normalized_positive','normalized_negative','max_kappa_tau','max_ball')]
                   for r in endrows[0]],axis=0)


def priority(init,global_values):
    # The physical reference is itself required to meet both curvature signs,
    # its two principal curvatures and both orders of normal contact.
    a=np.maximum(0.,np.asarray(init)-.995)
    flag=int(np.any(a>0.))
    b=np.asarray(global_values)
    return (flag,float(np.max(a)),float(np.linalg.norm(a)),float(b[0]),float(max(b[1:])))


def make_step(nets,times,slots,peaks,trust,nrows,tau):
    matrices=[];family=[];offset=[];ns=nets[0].setup[3].shape[2]
    ref_data=[net.motion.field(net.setup,1.,net.received(1.),True) for net in nets]
    w0=nets[0].motion.weights(1.)[slots]
    def add(index,intercept,terms):
        block=hstack([sum((csr_matrix(g.ravel()[None,:])*float(w[j]) for g,w in terms),
                           csr_matrix((1,3*ns))) for j in range(len(slots))],format='csr')
        matrices.append(block);family.append(index);offset.append(intercept)
    for net,ref in zip(nets,ref_data,strict=True):
        T0=ref[0][:,1:3];B0=ref[2][:,1:3]
        for t in times:
            wt=net.motion.weights(t)[slots]
            _,packet,tangent=net.observe(t,True)
            Y=packet['Y'];B=tangent[1];W=packet['W'];T=Y[:,1:3];Z=W@T
            lam,U=np.linalg.eigh(Z@Z.swapaxes(1,2))
            for side,sg in ((0,-1.),(1,1.)):
                error=sg*(lam[:,side]-1.)
                for i in np.argsort(-error)[:nrows]:
                    if error[i]<.35*peaks[0]:continue
                    v=U[i,:,side]@W[i]
                    factor=2.*sg/max(.25,peaks[0])
                    J=factor*np.outer(v@B[i,1:3],v@T[i])
                    H=-factor*lam[i,side]*np.outer(v@B0[i],v@T0[i])
                    add(0,error[i]/max(.25,peaks[0]),[(J,wt),(H,w0)])
            for k,val,_,_,J in physical_rows(net,t,packet,tangent,nrows):
                if k and val>=.52*peaks[k]:
                    add(k,val/max(.25,peaks[k]),[(J/max(.25,peaks[k]),wt)])
            if t!=1.:continue
            # det(S) has this product differential even at a repeated eigenvalue.
            curv=packet['k'];K=np.prod(curv,axis=1)
            for side,sg in enumerate((1.,-1.)):
                for i in np.argsort(-sg*K)[:nrows]:
                    if sg*K[i]<=0:continue
                    ii=packet['gram'][i];dual=np.linalg.solve(ii,T[i])
                    corrected=B[i,3:]-(Y[i,3:]@dual.T)@B[i,1:3]
                    A=0.
                    for j in (0,1):
                        a=packet['dirs'][i,:,j]
                        vv=np.array([a[0]**2,2*a[0]*a[1],a[1]**2])
                        J=np.outer(vv@corrected,packet['normal'][i])-2*curv[i,j]*np.outer(a@B[i,1:3],a@T[i])
                        A=A+curv[i,1-j]*J
                    add(3+side,sg*tau*tau*K[i],[(sg*tau*tau*A,w0)])
    if not matrices:return None,dict(reason='empty full-position support')
    A=vstack(matrices,format='csr');A.eliminate_zeros();keep=np.unique(A.indices)
    if not len(keep):return None,dict(reason='all restored first and second derivatives inactive')
    A=A[:,keep];n=len(keep);m=len(family)
    E=csr_matrix((-np.ones(m),(np.arange(m),family)),shape=(m,5))
    res=linprog(np.r_[np.full(2*n,.001),[1.,1.,1.,1.5,1.5]],A_ub=hstack([A,-A,E]),
                b_ub=-np.array(offset),bounds=[(0.,trust)]*(2*n)+[(0.,None)]*5,method='highs')
    info=dict(success=bool(res.success),message=res.message,rows=m,columns=n,slots=slots.tolist())
    if not res.success:return None,info
    step=np.zeros(3*ns*len(slots));step[keep]=res.x[:n]-res.x[n:2*n]
    info['predicted']=res.x[-5:].tolist()
    return step.reshape(len(slots),ns,3),info
