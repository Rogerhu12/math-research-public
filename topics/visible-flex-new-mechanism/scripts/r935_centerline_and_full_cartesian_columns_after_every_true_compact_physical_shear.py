"""True simultaneous spatial controls through each C3 compact physical shear."""
import numpy as np

from r935_compact_physical_shear_with_curvature_and_ordered_partner_step_polynomials import axes,clock,potential,shape,PAIR
from r935_finite_curvature_and_contacts_of_a_positive_stretch_centerline import State
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra


def third(x,s):
    e=axes(s)[:2];v=(x-np.asarray(s['center']))@e.T;B=np.asarray(s['matrix']);rr=s['radius']**2
    w=-2*v/rr;P=-2*np.eye(2)/rr
    h=np.maximum(0.,1.-np.sum(v*v,axis=1)/rr);u=v@B;q=.5*np.sum(v*u,axis=1)
    t=np.empty((len(x),2,2,2))
    for i,j,k in np.ndindex(2,2,2):
        bw=uw=up=pw=0.
        for a,b,c in ((i,j,k),(j,k,i),(k,i,j)):
            bw+=B[a,b]*w[:,c];uw+=u[:,a]*w[:,b]*w[:,c]
            up+=u[:,a]*P[b,c];pw+=P[a,b]*w[:,c]
        t[:,i,j,k]=4*h**3*(bw+up)+12*h*h*uw+q*(24*h*w[:,i]*w[:,j]*w[:,k]+12*h*h*pw)
    return np.einsum('ia,jb,kc,nijk->nabc',e,e,e,t,optimize=True)


def transfer(Y,J,s,side,t):
    a=clock(s,side,t)*s['step']
    if not a:return Y,J
    _,g,H=potential(Y[:,0],s);H3=third(Y[:,0],s)
    T=Y[:,1:3];U=J[:,1:3];dx=J[:,0]
    grad=np.einsum('ni,nqic->nqc',g,J)
    dH=np.einsum('nijk,nkc->nijc',H3,dx)
    grad[:,1:3]+=np.einsum('nai,nij,njc->nac',T,H,dx)
    for n,(i,j) in enumerate(PAIR):
        grad[:,3+n]+=np.einsum('ni,nij,njc->nc',Y[:,3+n],H,dx)
        grad[:,3+n]+=np.einsum('ni,nijc,nj->nc',T[:,i],dH,T[:,j])
        grad[:,3+n]+=np.einsum('nic,nij,nj->nc',U[:,i],H,T[:,j])+np.einsum('ni,nij,njc->nc',T[:,i],H,U[:,j])
    return shape(Y,s,side,t),J+a*grad[:,:,None,:]*axes(s)[2][None,None,:,None]


def base_columns(c,model,p,pose,t,order,ids):
    b=State(c,model,p,pose,t,order);n=len(b.X)
    scalar=(b.P[:,:,ids,None,None]*np.eye(3)[None,None,None,:,:]).transpose(0,1,3,2,4).reshape(n,6,3,-1)
    poses=b.P[:,:,b.base:].reshape(n,6,13,3).swapaxes(2,3)
    return b.X,np.concatenate((b.V[:,:,:,None],scalar,poses),axis=3)


def true_rows(Y,J,h,radius,pairs):
    T=Y[:,1:3];H=Y[:,3:];U=J[:,1:3];V=J[:,3:]
    I=T@T.swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(h));wh=L@T
    ev,axes=np.linalg.eigh(wh@wh.swapaxes(1,2));Z=np.einsum('nai,nick->nack',L,U)
    # The generalized metric eigenvectors are columns in the whitened chart.
    tangent=axes.swapaxes(1,2)@wh
    delta=np.einsum('nai,nack->nick',axes,Z)
    dG=2*np.einsum('nic,nick->nik',tangent,delta)
    _,K,E,_,N=spectra(Y,h)
    # Contract the physical normal variation with the tangential part of H.
    Gamma=np.linalg.solve(I,T@H.swapaxes(1,2)).swapaxes(1,2)
    dH=np.einsum('nc,nick->nik',N,V-np.einsum('nri,nick->nrck',Gamma,U))
    p=E.swapaxes(1,2);t=p@T;u=np.einsum('nai,nick->nack',p,U)
    w=np.stack((p[:,:,0]**2,2*p[:,:,0]*p[:,:,1],p[:,:,1]**2),axis=2)
    dK=radius*(np.einsum('nai,nik->nak',w,dH)-2*K[:,:,None]*np.einsum('nac,nack->nak',t,u))
    i,j=np.asarray(pairs,int).reshape(-1,2).T
    d=Y[j,0]-Y[i,0];D=J[j,0]-J[i,0]
    coeff=np.linalg.solve(I[i],(T[i]@d[:,:,None]))[:,:,0]
    projection=np.einsum('ic,ic->i',N[i],d);delta_proj=np.einsum('ic,ick->ik',N[i],D-np.einsum('ni,nick->nck',coeff,U[i]))
    length=np.einsum('ic,ic->i',d,d)
    scale=np.maximum(length,1.e-8*radius**2)
    ball=(2*radius*abs(projection)-length)/scale
    db=(2*radius*np.sign(projection)[:,None]*delta_proj-2*np.einsum('nc,nck->nk',d,D))/scale[:,None]
    moving=length>1.e-8*radius**2
    db[moving]-=(ball[moving]/scale[moving])[:,None]*2*np.einsum('nc,nck->nk',d[moving],D[moving])
    return ev-1.,dG,radius*K,dK,ball,db



def derivatives(scene,layers,order,ids,times,cfg):
    from scipy.spatial import cKDTree
    npar=1+3*len(ids)+13;H=np.zeros((npar,npar));b=np.zeros(npar);radius=cfg['working_radius']
    ends=[]
    for leg,c in enumerate(scene.grid[:2]):
        for t in times:
            y,J=base_columns(c,*scene.shape,t,order,ids)
            for s in layers:y,J=transfer(y,J,s,leg,t)
            if t==1:ends.append((y[:,0].copy(),J[:,0].copy()))
            T=y[:,1:3];normal=np.cross(T[:,0],T[:,1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
            d=cKDTree(y[:,0]);ix=np.arange(len(y))
            pairs=set()
            for sign in (-1,1):
                _,j=d.query(y[:,0]+sign*radius*normal,k=2)
                j=np.where(j[:,0]==ix,j[:,1],j[:,0])
                gaps=np.sum((y[j,0]-y[:,0]-sign*radius*normal)**2,axis=1)-radius**2
                for i in np.argsort(gaps)[:cfg['active']]:
                    pairs.add((i,j[i]));pairs.add((j[i],i))
            h0=np.linalg.inv(c.L);g=h0@h0.swapaxes(1,2)
            e,de,k,dk,ball,db=true_rows(y,J,g,radius,sorted(pairs))
            for vals,design,penalty,knee in ((e,de,1.,0.),(k,dk,cfg['curvature_weight'],1.)):
                a=vals.ravel();M=design.reshape(-1,npar);use=np.argsort(-np.abs(a))[:cfg['active']]
                z=penalty*np.sign(a[use])*np.maximum(0.,abs(a[use])-knee);G=penalty*M[use]
                H+=G.T@G;b-=G.T@z
            act=ball>0;M=cfg['ball_weight']*db[act];H+=M.T@M;b-=M.T@(cfg['ball_weight']*ball[act])
    (x,J0),(y,J1)=ends
    from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
    for q in registration(x,y,rounds=cfg['rounds'])['components']:
        ii=q['indices'];ww=q['weights'];v=np.sqrt(max(0.,q['lower_squared']))
        if not 1.e-15<v<.3*cfg['working_D']:continue
        resid=y[ii]-x[ii]@q['rotation'].T-q['translation']
        dq=J1[ii]-np.einsum('ij,njk->nik',q['rotation'],J0[ii])
        G=cfg['amplitude_weight']/(v*cfg['working_D'])*np.einsum('n,nj,njk->k',ww,resid,dq)
        H+=np.outer(G,G);b+=G*cfg['amplitude_weight']*(.3-v/cfg['working_D'])
    return H,b
