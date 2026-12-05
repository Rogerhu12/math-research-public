"""All times, physical tensors and moving marked points for the released two-pole movie."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from scipy.special import logsumexp

import r939_dilate_complete_moving_sphere_patches_at_the_two_actual_time_spectrum_extrema_and_eliminate_the_common_scale as patches
import r939_interpolate_the_saved_world_for_working_steps_and_return_to_its_true_polar_jets_on_independent_material_points as driver

mob=patches.mobius;TAU=2*np.pi


def round_frame(y):
    ref=np.zeros_like(y)
    use=abs(y[:,2])>.85
    ref[use,0]=1.;ref[~use,2]=1.
    e=np.cross(y,ref);e/=np.linalg.norm(e,axis=1)[:,None]
    return np.stack([e,np.cross(y,e)],axis=-1)


def lattice(cyl,n,m,phase):
    # Include the two physical caps and the original marked directions. All tested motions use the same points.
    far=cyl.end+1.65
    T=np.r_[np.linspace(-far,far,n)+.020*phase,-far-1.17,far+1.17]
    A=TAU*(np.arange(m)+phase)/m
    return np.vstack([mob.from_cylinder(T[:,None],A).reshape(-1,3),[0.,0.,-1.],[0.,0.,1.]])


def warp(t,steps):
    M=np.eye(4)
    for entry in steps:M=mob.lorentz(np.array(entry)@np.array([t,4*t*(1-t)]))@M
    return M


class Deformation:
    def __init__(self,movie):
        self.movie=movie;self.packets=[];self.centers={}

    def fixed_centers(self,t,actual):
        key=t,actual,len(self.packets)
        if key not in self.centers:
            w=np.array(self.packets)
            self.centers[key]=self.movie.jets(t,w[:,0],w[:,1],actual)[0].reshape(-1,3)
        return self.centers[key]

    def native(self,t,T,A,coef,actual):
        j=self.movie.jets(t,T,A,actual)
        if not len(self.packets):return j,None
        K=patches.columns(j,patches.patch_jets(T,A,t,self.packets),self.fixed_centers(t,actual))
        return j+K@coef,K

    def values(self,t,M,y,coef,actual=False,need_columns=False):
        inv=np.linalg.inv(M)
        n,ell=mob.move(inv,y);B=round_frame(y)
        den=np.exp(-ell)
        dn=(inv[1:,1:]-n[...,None]*inv[0,1:])/den[:,None,None]
        rotation=dn@B
        regular=np.hypot(n[:,0],n[:,1])>1e-9
        out=np.empty((len(n),3));P=np.empty((len(n),3,2));Kp=None
        if need_columns:Kp=np.zeros((len(n),3,2,len(coef)))
        if np.any(regular):
            T,A,r,z,north,east=mob.tangent_basis(n[regular])
            j,K=self.native(t,T,A,coef,actual)
            E=np.stack([north,east],axis=1)
            trans=(E@rotation[regular])/r[:,None,None]
            out[regular]=j[0];P[regular]=np.stack([j[1],j[2]],axis=-1)@trans
            if need_columns and K is not None:
                Kp[regular]=np.einsum('ndjc,njk->ndkc',np.stack([K[1],K[2]],axis=-2),trans,optimize=True)
        if np.any(~regular):
            # The round sphere is 2 dz at the pole. The finite near-pole limit uses its true Cartesian jet.
            nj=n[~regular];jp=self.movie.pole_jets(t,actual)
            for j,side in enumerate([-1,1]):
                mask=(~regular)&(side*n[:,2]>0)
                if not np.any(mask):continue
                a=jp[:,j];v=np.stack([a[1],a[2]],axis=-1)
                q=n[mask,:2]/(1+side*n[mask,2,None])
                H=np.stack([np.stack([a[3],a[4]],axis=-1),np.stack([a[4],a[5]],axis=-1)],axis=-1)
                out[mask]=a[0]+q@v.T+.5*np.einsum('ni,dij,nj->nd',q,H,q)
                first=v+np.einsum('dij,nj->ndi',H,q)
                dZ=(rotation[mask,:2,:]-side*q[:,:,None]*rotation[mask,2,None,:])/(1+side*n[mask,2,None,None])
                P[mask]=first@dZ
        G=P.swapaxes(-1,-2)@P
        if np.min(np.linalg.det(G))<=0:raise ValueError('A measured time slice lost rank')
        return out,P,G,Kp


def all_data(deform,ts,steps,y,coef,actual=False,columns=False):
    return [deform.values(t,warp(t,steps),y,coef,actual,columns) for t in ts]


def spectra(G,reference):
    L=np.linalg.inv(np.linalg.cholesky(reference))
    H=L@G@L.swapaxes(-1,-2);mu,U=np.linalg.eigh(H)
    return np.log(mu),L.swapaxes(-1,-2)@U


def one_reference(G,power=1400):
    H=G.mean(axis=0)
    eig,V=spectra(G,H);scale=patches.common_scale(eig,power)
    return H*np.exp(scale)[...,None,None],eig,V


def report(G,ref):
    eg,_=spectra(G,ref);er=abs(np.expm1(eg));i=np.unravel_index(np.argmax(er),er.shape)
    return dict(max=float(er[i]),location=[int(a) for a in i],min_eig=float(np.exp(eg.min())),max_eig=float(np.exp(eg.max())))


def limits_for_caps(movie):
    from fractions import Fraction as F
    from r939_certify_every_time_and_both_poles_of_the_complete_spherical_material_chart_from_its_finite_spline_controls import times,rational
    R=movie.files;cs=R.data;coeff=np.array([rational(v) for v in cs['chart'][:,:,0].ravel()],dtype=object).reshape(len(movie.times),-1)
    shift=np.array([rational(v) for v in cs['shift'][:,0]],dtype=object)
    W=times(len(movie.times)).reshape(-1,len(movie.times));C=W@coeff;d=W@shift
    pos=0
    hi=np.zeros(len(C),dtype=object);lo=np.zeros(len(C),dtype=object)
    for k,B in enumerate(R.reg.blocks):
        for j in range(1 if k==0 else 2):
            count=B.shape[1];v=C[:,pos:pos+count];pos+=count
            hi+=np.abs(v[:,-1]);lo+=np.abs(v[:,0]) if k else 0
    return float(rational(R.reg.cut)-max(np.max(hi+np.abs(d)),np.max(lo+np.abs(d))))-.004


def choose_packets(d,ts,steps,y,fields,width,number):
    G=np.stack([v[2] for v in fields]);H=G.mean(axis=0)
    eg,_=spectra(G,H)
    hi=eg[...,1].argmax(axis=0);lo=eg[...,0].argmin(axis=0)
    delta=np.ptp(np.stack([eg[...,0].min(axis=0),eg[...,1].max(axis=0)]),axis=0)
    cap=limits_for_caps(d.movie)
    for i in np.argsort(delta)[::-1]:
        for it in (hi[i],lo[i]):
            n,_=mob.move(np.linalg.inv(warp(ts[it],steps)),y[i:i+1])
            if np.hypot(n[0,0],n[0,1])<1e-7:continue
            T,A=mob.to_cylinder(n);tc=float(T[0]);ac=float(A[0]);w,r=width
            if abs(tc)+w>=cap:continue
            t=float(ts[it]);v=[tc,ac,w,r,t,.46]
            separated=all(((tc-o[0])/(.66*w))**2+2*(1-np.cos(ac-o[1]))/(.72*r)**2+
                          ((t-o[4])/.26)**2>1 for o in d.packets)
            if separated:d.packets.append(v)
            if len(d.packets)>=number:return
    if not d.packets:raise ValueError(('No bridge support within the protected caps',cap))


def variation(d,ts,steps,y,coef,select):
    y=y[select]
    fields=all_data(d,ts,steps,y,coef,columns=True)
    G=np.stack([v[2] for v in fields]);H=G.mean(axis=0);eg,V=spectra(G,H)
    K=[]
    da=1.3e-5
    for it,t in enumerate(ts):
        p=fields[it][1];kp=fields[it][3]
        mat=np.einsum('ndi,ndjc->nijc',p,kp,optimize=True)
        shape=mat+mat.swapaxes(1,2)
        columns=[]
        M=warp(t,steps)
        for a in np.eye(6):
            step=mob.lorentz(da*a)@M
            h=d.values(t,step,y,coef)[2]
            columns.append((h-G[it])/da)
        pose=np.stack(columns,axis=-1)
        K.append(np.concatenate([shape,np.stack([t*pose,4*t*(1-t)*pose],axis=-1).reshape(len(y),2,2,12)],axis=-1))
    K=np.stack(K);mean=K.mean(axis=0)
    mu=np.exp(eg)
    dv=np.einsum('tnik,tnijc,tnjk->tnkc',V,K,V,optimize=True)/mu[...,None]
    dv-=np.einsum('tnik,nijc,tnjk->tnkc',V,mean,V,optimize=True)
    # Eliminate the common scalar first. Include both leading high/low times, with actual generalized eigenvectors.
    hi=np.argsort(eg[...,1],axis=0)[-2:];lo=np.argsort(eg[...,0],axis=0)[:2]
    A=[];b=[];idx=np.arange(len(y))
    for h in hi:
        for l in lo:
            A.append(dv[h,idx,1]-dv[l,idx,0]);b.append(-eg[h,idx,1]+eg[l,idx,0])
    A=np.concatenate(A);b=np.concatenate(b)
    lim=[.028]*len(coef)+[.025]*12
    solution=linprog(np.r_[np.zeros(len(lim)),1.],A_ub=np.column_stack([A,-np.ones(len(A))]),
                     b_ub=b,bounds=[(-v,v) for v in lim]+[(0.,None)],method='highs')
    if not solution.success:raise ValueError(solution.message)
    return solution.x[:len(coef)],solution.x[len(coef):-1].reshape(6,2),float(solution.x[-1])


def witness(X0,X1):
    A=X0-X0.mean(axis=0);B=X1-X1.mean(axis=0)
    rms=np.sqrt(max(0.,(np.sum(A**2)+np.sum(B**2)-2*np.linalg.svd(A.T@B,compute_uv=False).sum())/len(A)))
    d0=pdist(X0);d1=pdist(X1)
    return dict(chord=float(abs(d0-d1).max()/2),all_orthogonal_rms=float(rms),
                old_poles_as_common_marks=float(abs(d0[-1]-d1[-1])/2),diameter_samples=[float(d0.max()),float(d1.max())])
