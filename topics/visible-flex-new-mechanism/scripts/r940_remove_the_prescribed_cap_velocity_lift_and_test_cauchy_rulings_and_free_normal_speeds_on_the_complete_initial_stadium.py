"""Complete initial strain with a cylindrical Cauchy extension and a free receiving cap.

The first model uses actual C2 Cartesian fields, including three actual rigid
rotations of the cap and scalar amplitudes times a smooth approximation of its
physical normals. A second model gives every nonhard point an arbitrary normal
speed to measure the remaining two strains even after pointwise relaxation.
"""
import json
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from scipy.sparse.linalg import splu
from scipy.optimize import lsq_linear
import zero as z
from zero import h,cap,surf,dot,norm,record

def product(scalar,vector):
    return np.stack([h.mul(scalar,vector[:,:,i]) for i in range(3)],axis=2)

def jets_of_columns(J,A,Q,native):
    grads=np.einsum('nij,njcm->nicm',A,native[:,1:3],optimize=True)
    old=J[:,[3,4,4,5]].reshape(-1,2,2,3)
    connection=np.einsum('nijc,nac->nija',old,Q,optimize=True)
    cov=native[:,[3,4,4,5]].reshape(len(J),2,2,3,-1)-np.einsum('nija,nacm->nijcm',connection,grads,optimize=True)
    Hess=np.einsum('nia,njb,nabcm->nijcm',A,A,cov,optimize=True)
    return np.concatenate((native[:,:1],grads,Hess[:,[0,0,1],[0,1,1]]),axis=1)

def input_fields(ref,J,A,Q):
    names,raw,rim,state,dstate,controls,position,report=z.real_belt(ref.y,2304,.00048,False)
    retained=np.load('old/complete-hard-tangent-traces.npz')
    report.update(rim_vs_retained_1536=record(rim-retained['hard_rim']),
                  natural_return_vs_retained=record(raw[:,:,:,:,0]-retained['natural_return_native_six']),
                  initial_return=record(position-ref.raw[:,:,0]))
    # A change in the waist's vertical director supplies the exact first
    # variation of a bent cylinder on the j=0 open collar.
    y=ref.y;clock=np.array([z.clock(a) for a in y])
    b=(y-clock[:,0])[:,None,None,None];bp=(1-clock[:,1])[:,None,None,None];bpp=-clock[:,2,None,None,None]
    phi=dstate[:,8:11];n=len(state);om=2j*np.pi*np.fft.fftfreq(n,z.L/n);om[n//2]=0.
    def ds(t):return np.fft.ifft(np.fft.fft(t,axis=0)*om[:,None,None],axis=0).real
    phis=ds(phi);phiss=ds(phis)
    j=np.arange(384)*(n//384);phi=phi[j];phis=phis[j];phiss=phiss[j]
    raw[:,:,0]+=b*phi;raw[:,:,1]+=bp*phi;raw[:,:,2]+=b*phis
    raw[:,:,3]+=bpp*phi;raw[:,:,4]+=bp*phis;raw[:,:,5]+=b*phiss
    # Literal static receiving cap as a lift; upper rigid translations,
    # rotations, and all free physical fields are allowed by the solve.
    a=np.clip((y-.30)/1.04,0,1)
    chi=(1-a**3*(10-15*a+6*a*a))[:,None,None,None]
    dc=(-30*a*a*(1-a)**2/1.04)[:,None,None,None]
    dd=(-60*a*(1-a)*(1-2*a)/1.04**2)[:,None,None,None]
    old=raw;raw=np.stack((chi*old[:,:,0],chi*old[:,:,1]+dc*old[:,:,0],chi*old[:,:,2],
                chi*old[:,:,3]+2*dc*old[:,:,1]+dd*old[:,:,0],chi*old[:,:,4]+dc*old[:,:,2],chi*old[:,:,5]),axis=2)
    native=raw.reshape(-1,6,3,len(names));nr=len(native);out=np.zeros((len(J),6,3,len(names)))
    for ii in np.array_split(np.arange(nr),28):
        out[ii]=jets_of_columns(J[ii],A[ii],Q[ii],native[ii])
    report['upper_native_end_six']=record(native[-384:])
    report['lower_native_six_max_difference']=record(raw[0]-rim)
    return out,names,report,state,dstate

def normal_field(xi,N,resolution):
    # This globally C4 spline is an actual Cartesian vector. It is not
    # normalized, and its real first and second derivatives enter every test.
    nodes=np.linspace(-1.12,1.12,resolution);xx,yy=np.meshgrid(nodes,nodes,indexing='ij')
    distance,inds=cKDTree(xi[:,0]).query(np.c_[xx.ravel(),yy.ravel()],k=6)
    weights=1/np.maximum(distance,1.e-7)**2;weights/=weights.sum(axis=1)[:,None]
    nodal=np.einsum('ni,nic->nc',weights,N[inds]).reshape(resolution,resolution,3)
    nodal=gaussian_filter(nodal,sigma=(.70,.70,0),mode='nearest')
    x,y=xi[:,0].T;T=xi[:,1:3];result=[]
    for k in range(3):
        p=RectBivariateSpline(nodes,nodes,nodal[:,:,k],kx=5,ky=5,s=0)
        ds=np.stack((p.ev(x,y,dx=1),p.ev(x,y,dy=1)),axis=1)
        aa=p.ev(x,y,dx=2);ab=p.ev(x,y,dx=1,dy=1);bb=p.ev(x,y,dy=2)
        d2=np.stack((aa,ab,ab,bb),axis=1).reshape(-1,2,2)
        H=T@d2@T.transpose(0,2,1)
        sec=H[:,[0,0,1],[0,1,1]]+np.einsum('nai,ni->na',xi[:,3:],ds)
        result.append(np.c_[p.ev(x,y),np.einsum('nai,ni->na',T,ds),sec])
    return np.stack(result,axis=2),nodal,nodes

def rigid_fields(mask,orig):
    return np.stack([product(mask,np.cross(axis,orig)) for axis in np.eye(3)],axis=-1)

def director_matrix(basis,Q,field):
    a=np.einsum('nac,nc->na',Q,field[:,0])
    S=z.strain(Q,field[:,1:3,:,None])[:,:,0]
    W,U,V=basis.op[:3]
    return sp.vstack((W.multiply(S[:,0,None])+U.multiply(2*a[:,0,None]),
        W.multiply(S[:,1,None])+U.multiply(np.sqrt(2)*a[:,1,None])+V.multiply(np.sqrt(2)*a[:,0,None]),
        W.multiply(S[:,2,None])+V.multiply(2*a[:,1,None])),format='csr')

def projected(system,unit):
    n=len(unit);rows=[system[i*n:(i+1)*n] for i in range(3)]
    urows=sum(row.multiply(unit[:,k,None]) for k,row in enumerate(rows))
    return sp.vstack([row-urows.multiply(unit[:,k,None]) for k,row in enumerate(rows)],format='csr')

def density(b,ids):
    M=b[ids];v=M[:,[0,0,1],[0,1,1]].copy();v[:,1]*=np.sqrt(2)
    size=norm(v);unit=v/np.maximum(size[:,None],1.e-12);unit[size<1.e-9]=0
    return v,unit

def fitted(system,B,w):
    ww=np.tile(np.sqrt(w),3);mat=system.multiply(ww[:,None]).tocsc();rhs=B*ww[:,None]
    sc=np.maximum(np.sqrt(np.asarray(mat.power(2).sum(axis=0)).ravel()),1.e-13)
    mat=mat@sp.diags(1/sc)
    K=mat.T@mat;fac=splu((K+1.e-10*sp.eye(K.shape[0])).tocsc())
    coef=-fac.solve(mat.T@rhs)/sc[:,None]
    rem=rhs+(system@coef)*ww[:,None]
    wa=lsq_linear(rem[:,1:],-rem[:,0],bounds=(-50,50),tol=1.e-12).x
    return np.r_[1.,wa],coef,np.linalg.norm(rem@np.r_[1.,wa]),np.linalg.svd(rem[:,1:],compute_uv=False)

def run():
    out=Path('out');out.mkdir(exist_ok=True)
    ref=surf.Reference(0.);orig,J,A,mask,origdiag=z.actual_reference(ref)
    _,xi=h.stereographic(orig);bound=h.Boundary(ref.raw[0],ref.raw[0])
    Q=orig[:,1:3];N=ref.table[:,9:12];n=len(Q)
    b=dot(orig[:,[3,4,4,5]],N[:,None]).reshape(n,2,2)
    forced,names,meta,state,dstate=input_fields(ref,J,A,Q)
    hard=np.arange(len(ref.s));active=np.arange(n)>=len(hard)
    strains=z.strain(Q,forced[:,1:3]);rfields=rigid_fields(mask,orig)
    rstrain=z.strain(Q,rfields[:,1:3])
    info=dict(input=meta,initial=origdiag,names=names,baseline=z.scalar_stats(strains[:,:,0],ref.labels))
    np.savez_compressed(out/'new-2304-ruling-and-whole-receiving-cap-input.npz',true_full_velocities=forced,
        hard_names=np.asarray(names),initial=state,initial_derivatives=dstate,
        material_labels=ref.labels,initial_physical_quadratic_form=b)
    print('NEW_INITIAL_RECEIVING_CAP_AND_TRUE_NEGATIVE_BELT',json.dumps(info),flush=True)
    (out/'whole-normal-velocity-separation.json').write_text(json.dumps(info,indent=2))
    return_rows=np.arange(len(ref.y)*len(ref.s)).reshape(len(ref.y),len(ref.s))
    caprows=np.flatnonzero(ref.labels==1).reshape(len(ref.alpha),-1)
    for stage,(spacing,ngrid,sy,sx) in enumerate(((.145,137,4,4),(.095,223,3,3),(.071,297,3,3))):
        work=np.unique(np.r_[return_rows[::sy,::sx].ravel(),caprows[::2,::sx].ravel(),
                  np.flatnonzero(ref.labels==2)[::2],np.flatnonzero(ref.labels==3)[::2],hard])
        w=z.blockweights(ref.labels[work]);q=Q[work];B0=h.Basis(xi[work],mask[work],spacing,bound)
        m=B0.dim
        PN,nodal,nodes=normal_field(xi,N,ngrid)
        mats=[z.basis_operator(B0,q),sp.csr_matrix(rstrain[work].transpose(1,0,2).reshape(3*len(work),3)),
                 director_matrix(B0,q,PN[work])]
        system=sp.hstack(mats,format='csr')
        base=strains[work];fullnorm,unit=density(b,work);unit[~active[work]]=0
        archive={};st={}
        for kind in ['physical','normal-relaxation']:
            irel=(kind=='normal-relaxation')
            mat=projected(system,unit) if irel else system
            ge=base-unit[:,:,None]*np.einsum('nij,ni->nj',base,unit)[:,None] if irel else base
            amp,vec,value,spectrum=fitted(mat,ge.transpose(1,0,2).reshape(3*len(work),-1),w)
            v=vec@amp;cart=v[:3*m].reshape(3,m).T;rot=v[3*m:3*m+3];ncoef=v[3*m+3:]
            field=np.einsum('nkcm,m->nkc',forced,amp)+np.einsum('nkcm,m->nkc',rfields,rot)
            for ids in np.array_split(np.arange(n),32):
                B=h.Basis(xi[ids],mask[ids],spacing,bound)
                field[ids]+=B.apply(cart)+product(B.apply(ncoef[:,None])[:,:,0],PN[ids])
            real=z.strain(Q,field[:,1:3,:,None])[:,:,0]
            form,us=density(b,np.arange(n));us[~active]=0
            relax=real-us*np.einsum('ni,ni->n',us,real)[:,None]
            W=np.einsum('ni,ni->n',us,real)/(2*np.maximum(1.e-12,norm(form)));W[~active]=0
            rd=z.scalar_stats(real,ref.labels)
            pd=z.scalar_stats(relax,ref.labels)
            normals=-np.einsum('na,nac->nc',dot(field[:,1:3],N[:,None]),Q)
            dr=dot(orig[:,0],normals)+dot(field[:,0],N)
            deltaII=dot(field[:,[3,4,4,5]],N[:,None]).reshape(n,2,2)
            dG=real[:,[0,1,1,2]].reshape(n,2,2);dG[:,0,1]/=np.sqrt(2);dG[:,1,0]/=np.sqrt(2)
            deltaS=deltaII-(dG@b+b@dG)/2
            datum=dict(actual=rd,normal_speed_relaxation=pd,weights=amp.tolist(),reduced_singular=spectrum.tolist(),
                working_norm=float(value),world_speed=float(max(norm(field[:,0]))),
                normal_direction_approximation=float(max(norm(PN[:,0]-N))),
                normal_direction_RMS=float(np.sqrt(np.mean(norm(PN[:,0]-N)**2))),
                peak_relaxed_normal_speed=record(W),peak_actual_shape_derivative=record(np.linalg.eigvalsh(deltaS)),
                actual_support_derivative=[float(min(dr)),float(max(dr))],
                hard_velocity_difference=record(field[hard]-np.einsum('nkcm,m->nkc',forced[hard],amp)),
                hard_four_mark_age=record(np.einsum('ncm,m->nc',dstate[::len(dstate)//4,2:5],amp)-dstate[::len(dstate)//4,2:5,0]))
            st[kind]=datum;archive[kind+'_six']=field;archive[kind+'_weights']=amp
            archive[kind+'_spatial_coeffs']=v;archive[kind+'_true_strain']=real
            archive[kind+'_unrestricted_normal_speed']=W
        info[str(stage)]=st
        np.savez_compressed(out/('actual-and-normal-relaxed-collar-velocity-'+str(stage)+'.npz'),**archive,
            director_nodes=nodes,director_samples=nodal,basis_centers=B0.cen,work=work,
            reference_shape_operator=b,regular_positions=xi[:,0])
        (out/'whole-normal-velocity-separation.json').write_text(json.dumps(info,indent=2))
        print('PHYSICAL_RULING_AND_SMOOTH_NORMAL_VERSUS_FREE_NORMAL_SPEED',stage,len(work),m,json.dumps(st),flush=True)
if __name__=='__main__':run()
