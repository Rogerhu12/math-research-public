"""Shape and registration derivatives at fixed true outer coordinates, with a moving actual reference."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import sparse
from scipy.sparse.linalg import lsmr
import r939_select_receiver_dimensions_by_all_five_real_support_displacements_then_fit_ordered_spatial_worlds_and_their_two_material_coordinates_to_the_initial_immersion as entry

bearing=entry.bearing;flow=entry.flow;cm=bearing.cm;PER=2*np.pi

def tangents(surface,field,x,u):
    q,alpha,Jm=field.read(x,u)
    F=surface.eval(q,alpha,True);w=surface.w
    t,beta=bearing.chart2(w.p,q,alpha+w.p.t*np.pi/2)[:,0]
    H=F['H'];C=F['C'];zc=F['Z'];am=F['phi']
    Z,U=F['chart'][:,:,0],F['chart'][:,:,1]
    h,p,k,hp,b,rho=H;R=np.hypot(h,hp);s=R/h
    vv=b/h-p*hp/h**2
    phi_i=(-h*vv/rho)[:,None]*Z+(R**2/(h*rho))[:,None]*U
    a=np.hypot(1,C[1]);E=1-surface.r*C[2]/a**3
    z_i=(Z+(surface.r*C[4]/a**3)[:,None]*phi_i)/E[:,None]
    n=w.delta.size;D=np.zeros((len(q),2,3,n));live=(zc>w.p.lo)&(zc<w.p.hi)
    if live.any():
        vals=w.variation(zc[live],am[live]);er=np.c_[np.cos(beta[live]),np.sin(beta[live]),np.zeros(live.sum())];et=np.c_[-er[:,1],er[:,0],er[:,2]]
        for i in range(2):
            ds=s[live]*np.tan(am[live]-beta[live])*(phi_i[live,i]-U[live,i])
            dR=ds[:,None]*vals[0]+s[live,None]*(z_i[live,i,None]*vals[1]+phi_i[live,i,None]*vals[3])
            D[live,i]=er[:,:,None]*dR[:,None,:]+et[:,:,None]*(s[live]*U[live,i])[:,None,None]*vals[0][:,None,:]
    F['T']=Jm@F['frame'];F['I']=F['T']@F['T'].transpose(0,2,1)
    F['shape']=np.einsum('nij,njkd->nikd',Jm,D);F['Jm']=Jm
    return F

def edges(w,ng):
    n,wg=leggauss(ng);cuts=np.unique(np.r_[w.raw_breaks,(w.p.lo+(w.p.hi-w.p.lo)*w.rk),
                    w.p.lo+w.width*np.array([0,.18,.4,.72,1]),w.p.hi-w.width*np.array([0,.18,.4,.72,1])])
    z=(cuts[:-1,None]+(1+n)*np.diff(cuts)[:,None]/2).ravel()
    weights=(np.diff(cuts)[:,None]*wg/2).ravel();return z,weights

def area_axes(w,na,ng):
    z,weights=edges(w,ng);der=np.zeros((3,w.delta.size));p=w.p
    # The full physical integral includes the original shoulders and disks in the saved comparison routine.
    ar=entry.compare.footprint(w,na,ng);lens=entry.compare.mirrors(w,ng+3)
    if min(v['min_outer_order'] for v in lens)<=0:raise ArithmeticError('The oriented meridian formula requires an ordered physical branch')
    for i,a0 in enumerate((0,np.pi/2)):
        u=np.full_like(z,a0);H=w.support(z,u);V=w.variation(z,u)
        der[i]=np.einsum('n,nk->k',weights*H[1]/np.hypot(1,H[1]),V[1])
    u=PER*(np.arange(na)+.373)/na
    for start in range(0,len(z),9):
        idx=np.arange(start,min(start+9,len(z)));Z,U=np.meshgrid(z[idx],u,indexing='ij')
        G=w.support(Z.ravel(),U.ravel());V=w.variation(Z.ravel(),U.ravel())
        pz=G[1];a=np.hypot(1,pz);coeff=G[5]*pz/a+p.r*(np.arctan(pz)+pz/a**2)
        wt=PER*np.repeat(weights[idx]/na,na)
        der[2]+=np.einsum('n,nk->k',wt*coeff,V[1])+np.einsum('n,nk->k',wt*a,V[5])
    return np.array([v['length'] for v in lens]+[ar['total']]),der

def projections(Ei,Ej,V,f,x,u,label):
    T=V['T'];wi=np.einsum('ni,nik->nk',Ei,T);wj=np.einsum('ni,nik->nk',Ej,T)
    shp=np.einsum('nk,njkd,nj->nd',wj,V['shape'],Ei)+np.einsum('nk,njkd,nj->nd',wi,V['shape'],Ej)
    mats=[sparse.csr_matrix(shp)]
    if label:
        rb,rx,ru=f.basis(x,u)
        def dot(p,q):return np.einsum('nk,nk->n',p,q)
        for k,sc in ((0,1.),(1,PER)):
            dj=V['Jm']@V['acc'][:,:,k]
            bias=dot(wj,np.einsum('ni,nik->nk',Ei,dj))+dot(wi,np.einsum('ni,nik->nk',Ej,dj))
            b0=dot(wj,V['frame'][:,k]);b1=dot(wi,V['frame'][:,k])
            mats.append(rb.multiply((sc*bias)[:,None])+rx.multiply((sc*(b0*Ei[:,0]+b1*Ej[:,0]))[:,None])
                        +ru.multiply((sc*(b0*Ei[:,1]+b1*Ej[:,1]))[:,None]))
    return sparse.hstack(mats,format='csr')

def step(surfaces,fields,x,u,opt):
    F=[s.center_material_tangents(f,x,u) if hasattr(s,'center_material_tangents') else tangents(s,f,x,u) for s,f in zip(surfaces,fields)]
    G=F[0]['I'];n0=surfaces[0].w.delta.size
    sizes=[s.w.delta.size+(2*f.size if i else 0) for i,(s,f) in enumerate(zip(surfaces,fields))];total=sum(sizes)
    offsets=np.r_[0,np.cumsum(sizes)]
    X=[];rhs=[];mom=[]
    for i in range(1,len(F)):
        lam,E,log=flow.spectral(G,F[i]['I'])
        wt=.35+np.max(abs(log),axis=1)**1.7;wt/=max(1,np.sqrt(np.mean(wt*wt)))
        for j,k in ((0,0),(0,1),(1,1)):
            left,right=E[:,:,j],E[:,:,k]
            A=projections(left,right,F[0],fields[0],x,u,False);B=projections(left,right,F[i],fields[i],x,u,True)
            fac=wt/lam[:,j] if j==k else np.sqrt(2)*wt*np.divide(log[:,1]-log[:,0],lam[:,1]-lam[:,0],out=2/lam.sum(axis=1),where=lam[:,1]-lam[:,0]>1e-8*lam[:,1])
            # In a G-orthonormal frame with symmetric infinitesimal motion, dH_ij =
            # v_i dI v_j - (lambda_i+lambda_j) v_i dG v_j /2.
            pieces=[A.multiply((-fac*(lam[:,j]+lam[:,k])/2)[:,None]),sparse.csr_matrix((len(x),offsets[i]-n0)),
                    B.multiply(fac[:,None]),sparse.csr_matrix((len(x),total-offsets[i+1]))]
            X.append(sparse.hstack(pieces));rhs.append(wt*log[:,j] if j==k else np.zeros(len(x)))
    for s in surfaces:mom.append(area_axes(s.w,*opt['moment_grid']))
    # The geometric rows have native units of inverse spatial length.
    if opt.get('bends') is not None:
        for i,s in enumerate(surfaces):
            R,M=opt['bends'](s.w)
            X.append(sparse.hstack([sparse.csr_matrix((len(R),offsets[i])),sparse.csr_matrix(M),
                                    sparse.csr_matrix((len(R),total-offsets[i]-n0))],format='csr'))
            rhs.append(R)
    budget=opt['moment_weight']*np.sqrt(len(x))
    def physical(i,j,a,b):
        v,M=mom[i];w,N=mom[j];row=np.zeros(total)
        row[offsets[i]:offsets[i]+n0]=M[a]/v[a]
        row[offsets[j]:offsets[j]+n0]-=N[b]/w[b]
        X.append(sparse.csr_matrix(row[None,:]*budget));rhs.append(np.array([budget*np.log(v[a]/w[b])]))
    for i in range(1,len(F)):physical(i,0,2,2)
    for j in (0,1):physical(len(F)-1,0,j,1-j)
    A=sparse.vstack(X,format='csr');R=np.concatenate(rhs);scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),.1)
    fit=lsmr(A@sparse.diags(1/scale),-R,damp=opt['ridge'],atol=3e-6,btol=3e-6,maxiter=opt['lsmr_iterations'])
    v=fit[0]/scale;ds=[];dl=[]
    for i,s in enumerate(surfaces):
        d=v[offsets[i]:offsets[i+1]];ds.append(d[:n0].reshape(s.w.delta.shape))
        dl.append(d[n0:].reshape(2,-1).T if i else np.zeros_like(fields[0].c))
    return ds,dl,dict(moments=[v.tolist() for v,_ in mom],residual=np.sqrt(np.mean(R**2)),predicted=np.sqrt(np.mean((R+A@v)**2)),iterations=fit[2])
