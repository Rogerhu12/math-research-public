"""Fit the Dirichlet velocities on the full smooth original upper cap.

The open receiving cylinder is prescribed by the actual vertical normal speed
data and a free horizontal arclength-compatible velocity. Every interpolating
vector field is C2 on the complete initial upper surface and pole.
"""
import json
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline,BPoly
from scipy.sparse.linalg import splu
import cap
import return_control as rr
from return_control import L,norm,peak

def mul(a,b):
    q=a*b[:,0,None]+b*a[:,0,None];q[:,0]=a[:,0]*b[:,0]
    q[:,3]+=2*a[:,1]*b[:,1];q[:,4]+=a[:,1]*b[:,2]+a[:,2]*b[:,1];q[:,5]+=2*a[:,2]*b[:,2]
    return q

def compose(a,f,fp,dd):
    z=a*fp[:,None];z[:,0]=f
    z[:,3:]+=dd[:,None]*a[:,[1,1,2]]*a[:,[1,2,2]]
    return z

def const(a,value):
    z=np.zeros_like(a);z[:,0]=value;return z

def smooth(a,lo,hi):
    p=np.clip((a[:,0]-lo)/(hi-lo),0.,1.)
    return compose(a,p**3*(10-15*p+6*p*p),30*p*p*(1-p)**2/(hi-lo),
                   60*p*(1-p)*(1-2*p)/(hi-lo)**2)

def azimuth(x,z):
    t=np.arctan2(z[:,0],x[:,0]);rho=np.maximum(x[:,0]**2+z[:,0]**2,.01)
    d=np.zeros_like(x);d[:,0]=t;d[:,1:3]=(x[:,:1]*z[:,1:3]-z[:,:1]*x[:,1:3])/rho[:,None]
    for h,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        d[:,h]=(x[:,i]*z[:,j]-z[:,i]*x[:,j]+x[:,0]*z[:,h]-z[:,0]*x[:,h])/rho
        d[:,h]-=2*d[:,j]*(x[:,0]*x[:,i]+z[:,0]*z[:,i])/rho
    return d

def reference():
    mats=[];ns=[];labels=[];native=[]
    for i,name in enumerate(('rectangular','actual-transitions','pole')):
        z=np.load(f'cap/cut-cap-0-{name}.npz')
        shape=z['jets'].shape[:-2];mat=z['jets'].reshape(-1,6,3);N=z['N'].reshape(-1,3)
        native.append(mat);ns.append(N);labels.extend([i]*len(N));mats.append(shape)
    J=np.concatenate(native);N=np.vstack(ns);Q1=J[:,1]/norm(J[:,1])[:,None]
    Q2=np.cross(N,Q1);Q2/=norm(Q2)[:,None];Q=np.stack((Q1,Q2),axis=1)
    A=np.linalg.inv(J[:,1:3]@Q.transpose(0,2,1))
    b0=np.einsum('nfk,nk->nf',J[:,[3,4,4,5]],N).reshape(-1,2,2)
    b=A@b0@A.transpose(0,2,1)
    X=np.concatenate((J[:,:1],Q,b[:,[0,0,1],[0,1,1],None]*N[:,None]),axis=1)
    x,y,z=X.transpose(2,0,1);r2=mul(x,x)+mul(y,y)+mul(z,z);r=np.sqrt(r2[:,0])
    radius=compose(r2,r,.5/r,-.25/r**3);den=radius+y
    iv=compose(den,1/den[:,0],-1/den[:,0]**2,2/den[:,0]**3)
    xi=np.stack((mul(x,iv),mul(z,iv)),axis=2)
    return X,N,b,xi,np.asarray(labels),mats

def full_trace(base,src,stage,orderA):
    coeff=stage['weights'];od=(len(coeff)-10-3-1)//2
    ex=rr.top(base,src,od);cn=coeff[-ex.shape[-1]:]
    fixed=np.einsum('asucm,m->asuc',ex,cn)[...,None]
    x,z,co,si,k,kp=cap.circle(base,0.)
    T=np.stack((co,co*0,si),axis=1);N=np.stack((-si,si*0,co),axis=1)
    rp=-22*64*si*co**63;rpp=-22*64*(co**64-63*si**2*co**62);rho=1/k
    kpp=3*rp**2/rho**5-rpp/rho**4
    A,A1,A2,A3=[rr.modes(base,orderA,m) for m in range(4)]
    K=k[:,None];P=kp[:,None]
    C=A1/K;C1=A2/K-A1*P/K**2
    C2=A3/K-2*A2*P/K**2-A1*kpp[:,None]/K**2+2*A1*P**2/K**3
    vec=lambda v,col:v[:,:,None]*col[:,None]
    Z=vec(T,A)+vec(N,C)
    Zs=vec(N,C1+K*A)
    Zss=vec(T,-K*(C1+K*A))+vec(N,C2+P*A+K*A1)
    u=np.zeros((3,3,len(base),3,len(A[0])));u[0]=np.stack((Z,Zs,Zss))
    return np.concatenate((fixed,u),axis=-1),np.array([x,z]),T,N,k

def lifting(X,src,stage,orderA):
    # Uniform arclength basis is converted analytically to first/second
    # derivatives in horizontal bearing, then interpolated in that bearing.
    base=np.arange(1536)*L/1536;f,circle,T,N,k=full_trace(base,src,stage,orderA)
    x,z=circle;r2=x*x+z*z
    angle=np.unwrap(np.arctan2(z,x));ap=(x*T[:,2]-z*T[:,0])/r2
    app=(x*N[:,2]-z*N[:,0])*k/r2-2*ap*(x*T[:,0]+z*T[:,2])/r2
    if min(ap)<=0:raise ValueError('positive bearing required')
    def polys(rad):
        d=f[rad,1]/ap[:,None,None]
        dd=(f[rad,2]-d*app[:,None,None])/ap[:,None,None]**2
        vals=np.stack((f[rad,0],d,dd),axis=1)
        return BPoly.from_derivatives(np.r_[angle,angle[0]+2*np.pi],np.concatenate((vals,vals[:1])))
    p0,p1=polys(0),polys(1)
    def evaluate(ids):
        x,y,z=X[ids].transpose(2,0,1);off=y-const(y,1.34)
        bearing=azimuth(x,z);t=angle[0]+(bearing[:,0]-angle[0])%(2*np.pi)
        rho2=mul(x,x)+mul(z,z)
        mask=mul(const(y,1)-smooth(y,1.75,3.10),smooth(rho2,.15,.75))
        m2=mul(mask,off);col=[]
        for pp,chi in ((p0,mask),(p1,m2)):
            data=[pp(t,nu=j) for j in range(3)]
            v=np.stack([np.stack([mul(chi,compose(bearing,*[a[:,c,j] for a in data])) for c in range(3)],axis=2)
                             for j in range(data[0].shape[-1])],axis=3)
            col.append(v)
        return col[0]+col[1]
    return evaluate

def scalar_basis(t,step):
    u=t[:,0]/step;b=5;low=int(np.floor(-.88/step))-b-1;hi=int(np.ceil(.88/step))+2
    i=np.floor(u).astype(int)[:,None]-np.arange(6)[None]
    base=BSpline.basis_element(np.arange(7),extrapolate=False)
    w=u[:,None]-i;ids=i-low;size=hi-low
    if np.min(ids)<0 or np.max(ids)>=size:raise ValueError(('xi basis exceeds its grid',u.min(),u.max()))
    p,d,e=[np.asarray(base(w,r))/step**r for r in range(3)]
    B=np.zeros((len(t),6,6));B[:,0]=p
    for k in (1,2):B[:,k]=d*t[:,k,None]
    for k,i0,j0 in ((3,1,1),(4,1,2),(5,2,2)):
        B[:,k]=d*t[:,k,None]+e*t[:,i0,None]*t[:,j0,None]
    return B,ids,size

def operators(xi,mask,step):
    bx,ix,nx=scalar_basis(xi[:,:,0],step);bz,iz,nz=scalar_basis(xi[:,:,1],step)
    raw=[]
    for k in range(6):
        if k==0:v=bx[:,0,:,None]*bz[:,0,None,:]
        else:
            v=bx[:,k,:,None]*bz[:,0,None,:]+bx[:,0,:,None]*bz[:,k,None,:]
            if k>=3:
                i,j=((1,1),(1,2),(2,2))[k-3]
                v+=bx[:,i,:,None]*bz[:,j,None,:]+bx[:,j,:,None]*bz[:,i,None,:]
        raw.append(v)
    ind=(ix[:,:,None]*nz+iz[:,None,:]).reshape(len(xi),36)
    ptr=np.arange(0,36*len(xi)+1,36)
    def sparse(a):return sp.csr_matrix((a.reshape(-1),ind.ravel(),ptr),shape=(len(xi),nx*nz))
    ops=[]
    for k in range(6):
        m=lambda j:mask[:,j,None,None]
        val=raw[k]*m(0)
        if k:val=val+raw[0]*m(k)
        if k>=3:
            i,j=((1,1),(1,2),(2,2))[k-3]
            val=val+raw[i]*m(j)+raw[j]*m(i)
        ops.append(sparse(val))
    return ops

def matrices(op,Q,N,penalty):
    rows=[[],[],[],[],[],[]]
    for c in range(3):
        U,V=op[1],op[2]
        rows[0].append(2*U.multiply(Q[:,0,c,None]));rows[1].append(np.sqrt(2)*(U.multiply(Q[:,1,c,None])+V.multiply(Q[:,0,c,None])))
        rows[2].append(2*V.multiply(Q[:,1,c,None]))
        for j in range(3):rows[3+j].append(op[3+j].multiply((penalty*N[:,c])[:,None]))
    return sp.vstack([sp.hstack(row) for row in rows],format='csr')

def measured(V,Q,N):
    G=np.einsum('nic,njcm->nijm',Q,V[:,1:3],optimize=True);G+=G.swapaxes(1,2).copy()
    b=np.einsum('nicm,nc->nim',V[:,3:],N,optimize=True)
    return np.concatenate((G[:,[0,0,1],[0,1,1]]*np.array([1,np.sqrt(2),1])[None,:,None],b),axis=1)

def stats(U,X,N,b,labels):
    G=measured(U[:,:,:,None],X[:,1:3],N)[:,:,0];G[:,1]/=np.sqrt(2)
    dg=G[:,[0,1,1,2]].reshape(-1,2,2);db=G[:,[3,4,4,5]].reshape(-1,2,2)
    ds=db-(dg@b+b@dg)/2;e=np.max(abs(np.linalg.eigvalsh(dg)),axis=1)
    flat=np.linalg.norm(b,axis=(1,2))<1.e-10;ev=np.linalg.eigvalsh(db[flat])
    return dict(peak=float(max(e)),rms=float(np.sqrt(np.mean(e**2))),
                block_max=[float(max(e[labels==j])) for j in range(3)],worst=int(np.argmax(e)),
                shape_rate=peak(np.linalg.eigvalsh(ds)),flat_count=int(sum(flat)),
                flat_wrong_sign=float(np.max(ev[:,1],initial=0.)),
                flat_first_determinant=peak(np.linalg.det(db[flat]))),e,ds,dg

def run():
    out=Path('out');out.mkdir(exist_ok=True)
    X,N,b,xi,labels,shapes=reference();n=len(X);s0=np.load('rim.npz')
    mat=smooth(X[:,:,1],1.395,2.13)
    for tag in ('0-0','2-1'):
        stage=np.load('stage-'+tag+'.npz');report={}
        for idx,(step,order,penalty,reg) in enumerate(((.145,8,.002,1.e-7),(.100,14,.002,2.e-8),(.072,20,.002,5.e-8),(.072,20,.009,5.e-8))):
            ell=lifting(X,s0,stage,order)
            # Include samples from every source chart, with a genuine held grid.
            ids=np.unique(np.r_[np.flatnonzero(labels==0)[::3],np.flatnonzero(labels==1)[::2],np.flatnonzero(labels==2)[::4]])
            op=operators(xi[ids],mat[ids],step);M=matrices(op,X[ids,1:3],N[ids],penalty)
            base=measured(ell(ids),X[ids,1:3],N[ids]);base[:,3:]*=penalty
            weights=np.zeros(len(ids))
            for i,c in enumerate((.65,.25,.10)):
                yes=labels[ids]==i;weights[yes]=np.sqrt(c/sum(yes)*len(ids))
            ww=np.tile(weights,6)
            F=base.transpose(1,0,2).reshape(6*len(ids),-1)*ww[:,None]
            D=M.multiply(ww[:,None]).tocsc();sc=np.sqrt(np.asarray(D.power(2).sum(axis=0)).ravel())
            active=sc>1.e-9;D=D[:,active]@sp.diags(1/sc[active]);K=D.T@D+reg*sp.eye(D.shape[1])
            fac=splu(K.tocsc());free=-fac.solve(D.T@F)
            rem=np.vstack((F+D@free,np.sqrt(reg)*free))
            for mode in ('same-smooth-rim','free-horizontal'):
                a=np.zeros(rem.shape[1]);a[0]=1
                if mode=='free-horizontal':
                    a[1:]=np.linalg.lstsq(np.vstack((rem[:,1:],.005*np.eye(len(a)-1))),np.r_[-rem[:,0],np.zeros(len(a)-1)],rcond=1e-11)[0]
                co=np.zeros(len(sc));co[active]=free@a/sc[active];co=co.reshape(3,-1).T;U=np.empty_like(X)
                for chunk in np.array_split(np.arange(n),12):
                    op=operators(xi[chunk],mat[chunk],step)
                    U[chunk]=np.einsum('njcm,m->njc',ell(chunk),a,optimize=True)+np.stack([o@co for o in op],axis=1)
                rec,e,ds,dg=stats(U,X,N,b,labels)
                s=np.arange(64)*L/64
                P,_,_,_,_=full_trace(s,s0,stage,order)
                outer=np.einsum('asucm,m->asuc',P,a);v=outer[0,0]
                desired=stage['cap_velocity'][s0['rim']]
                rec.update(lift=mode,step=step,free_coefficients=int(len(co)*3),active_coefficients=int(sum(active)),selected_sites=len(ids),all_sites=n,
                    raw_horizontal_drift_vs_PL=peak(v[:,[0,2]]-desired[:,[0,2]]),rim_height_difference=peak(v[:,1]-desired[:,1]),
                    half_weak_diameter=float((v[32,2]-v[0,2])/2),max_velocity=peak(U[:,0]),max_velocity_gradient=peak(U[:,1:3]),
                    max_cut_positive_variation=peak(ds[labels==1]))
                report[f'{idx}-{mode}']=rec
                print('ACTUAL_ENTIRE_SMOOTH_CAP_VERTICAL_RESPONSE',tag,idx,mode,json.dumps(rec),flush=True)
                np.savez_compressed(out/f'{tag}-{idx}-{mode}-smooth-upper-cap.npz',
                   true_initial=X,labels=labels,actual_velocity=U,deltaG=dg,deltaS=ds,free_xyz_coefficients=co,
                   angular_horizontal_coefficients=a,rim_position_velocity=v,rim_all_three_source_traces=outer)
                (out/(tag+'-smooth-initial-cap-dirichlet-report.json')).write_text(json.dumps(report,indent=2))
if __name__=='__main__':run()
