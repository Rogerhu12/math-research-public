"""Joint variations of the true center parallels, relative metric, real principal curvatures and ordered ball contacts."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_couple_changes_of_the_actual_initial_induced_metric_to_all_moving_outer_parallel_surfaces_and_two_ordered_material_labels as labels
import r939_exchange_normalized_acceleration_witnesses_on_a_graded_center_bridge_with_all_three_true_angular_boundary_spectra as moving

def restore(net):
    B=moving.boundary.Basis.__new__(moving.boundary.Basis)
    lo,hi=net['cut'];C=net['C'];moving.boundary.P.Basis.__init__(B,lo,hi,10,4*(C.shape[1]-1))
    B.t=net['knots'];B.nr=C.shape[0];B.rad=BSpline(B.t,np.eye(B.nr),5)
    B.greville=np.array([B.t[i+1:i+6].mean() for i in range(B.nr)])
    B.zg=lo+B.greville*B.span;B.free=np.arange(3,B.nr-3);B.idx=np.r_[0:3,B.nr-3:B.nr]
    B.D1=np.diff(np.eye(B.nr),axis=0)*5/((B.t[6:-1]-B.t[1:-6])*B.span)[:,None]
    B.D2=4*np.diff(B.D1,axis=0)/((B.t[6:-2]-B.t[2:-6])*B.span)[:,None]
    B.coeff=net['hard_rows'];B.freq=2*np.arange(B.coeff.shape[1])
    if np.any(C[B.idx]):raise ValueError('Unexpected nonzero free coefficients on the registered hard controls')
    return B

def control_family(B):
    v=np.linspace(0.,8.,B.na)
    A=np.maximum(0.,1-abs(v[:,None]-np.arange(9)))
    Q=np.zeros((B.nr,B.na,len(B.free),9))
    for j,i in enumerate(B.free):Q[i,:,j,:]=A
    return Q.reshape(B.nr,B.na,-1)

def traces(B,Q,widths,z,t):
    f,d,dd=moving.P.graft(z,B.z0,B.z1,widths);x=(z-B.z0)/B.span
    E,E1,E2=[B.rad(x,i)[:,B.free]/B.span**i for i in range(3)]
    D=(f[:,None]*E,d[:,None]*E+f[:,None]*E1,dd[:,None]*E+2*d[:,None]*E1+f[:,None]*E2)
    a0,a1,a2=[B.angle(t,i) for i in range(3)]
    gram=lambda E,A:(sparse.csr_matrix(E[:,:,None].__mul__(A[:,None,:]).reshape(len(z),-1))@sparse.csr_matrix(Q[B.free].reshape(-1,Q.shape[-1]))).tocsr()
    return [gram(e,a) for e,a in ((D[0],a0),(D[1],a0),(D[2],a0),(D[0],a1),(D[1],a1),(D[0],a0+a2))]

def principal(H,D,r):
    _,p,acc,_,b,rho=H;a=np.hypot(1.,p);c=1/(a*rho);v=-b/a;q=acc/a**3
    A=np.empty((len(q),2,2));A[:,0,0]=c;A[:,0,1]=A[:,1,0]=c*v;A[:,1,1]=c*v*v-q
    v0,T=np.linalg.eigh(A);den=1+r*v0
    if den.min()<=0:raise ArithmeticError('The saved center parallel has already crossed a focal point')
    kval=v0/den
    diag=sparse.diags
    dq=diag(1/a**3)@D[2]-diag(3*acc*p/a**5)@D[1]
    dc=-diag(c*p/a**2)@D[1]-diag(c/rho)@D[5]
    dv=-diag(1/a)@D[4]+diag(b*p/a**3)@D[1]
    jac=[]
    for j in range(2):
        x,y=T[:,0,j],T[:,1,j];l=x+v*y
        jac.append(diag(den[:,j]**-2)@(diag(l*l)@dc+diag(2*c*l*y)@dv-diag(y*y)@dq))
    return kval,jac,dq

def ordered(W,V,hard,r):
    P=W.reshape(6,-1,3);N=np.cross(P[2],P[1]);area=np.linalg.norm(N,axis=1);N/=area[:,None]
    cross=lambda d,v:np.cross(d.transpose(0,2,1),v[:,None,:]).transpose(0,2,1)
    dN=cross(V[2],P[1])-cross(V[1],P[2])
    dN=(dN-N[:,:,None]*np.einsum('ni,nid->nd',N,dN)[:,None,:])/area[:,None,None]
    X=np.vstack([P[0],hard[0]]);Nx=np.vstack([N,hard[1]]);nt=len(X);nv=len(N)
    sign3=np.array([1.,1.,-1.]);X=np.vstack([X,X*sign3]);Nx=np.vstack([Nx,Nx*sign3])
    def rows(Y,ix):
        local=ix%nt;ans=np.zeros((len(ix),3,Y.shape[-1]));sel=local<nv;ans[sel]=Y[local[sel]]
        ans[ix>=nt]*=sign3[:,None];return ans
    tree=cKDTree(X);cuts=[];slacks=[]
    for sgn in (-1.,1.):
        dist,ind=tree.query(X+sgn*r*Nx,k=12)
        i=np.repeat(np.arange(len(X)),12);j=ind.ravel();v=X[j]-X[i];d2=np.sum(v*v,axis=1)
        allowed=(d2>.022**2)&((i%nt<nv)|(j%nt<nv))
        i,j,v,d2=i[allowed],j[allowed],v[allowed],d2[allowed]
        val=2*sgn*r*np.einsum('ia,ia->i',Nx[i],v)/d2
        ids=np.argsort(val)[-min(len(i),108):];i,j,v,d2,val=i[ids],j[ids],v[ids],d2[ids],val[ids]
        delta=rows(V[0],j)-rows(V[0],i)
        cuts.append((2*sgn*r*(np.einsum('nad,na->nd',rows(dN,i),v)+np.einsum('na,nad->nd',Nx[i],delta))-2*val[:,None]*np.einsum('na,nad->nd',v,delta))/d2[:,None])
        slacks.append(np.maximum(0.,1.-val))
    return np.vstack(cuts),np.concatenate(slacks)

def direction(states,r):
    nf=len(states);k=states[0]['Q'].shape[-1];n=k+18;nd=nf*n
    mats=[];bvec=[]
    def add(A,b,tail=(0.,0.)):
        A=sparse.csr_matrix(A);m=A.shape[0]
        z=sparse.csr_matrix(np.broadcast_to(np.asarray(tail),(m,2)))
        mats.append(sparse.hstack((A,-A,z),format='csr'));bvec.append(np.broadcast_to(b,(m,)))
    def local(i,A,b,tail=(0.,0.)):
        A=sparse.csr_matrix(A);m=len(b)
        add(sparse.hstack((sparse.csr_matrix((m,i*n)),A,sparse.csr_matrix((m,nd-i*n-A.shape[1])))),b,tail)
    fold=[];forms=[]
    for i,s in enumerate(states):
        B,Q,C=s['bridge'].B,s['Q'],s['bridge'].C;W=s['W'];H=s['H'];z=s['z'];t=s['t'];x,u=s['x'],s['u']
        D=traces(B,Q,s['bridge'].widths,z,t);K,dK,dq=principal(H,D,r);q=H[2]/np.hypot(1.,H[1])**3
        if np.max(abs(K-s['original_k']))>5e-6:raise ValueError('Principal curvatures disagree with the saved direct parallel')
        fold.append(float(abs(K).max()));units=max(.025,fold[-1]-1/r)
        for j in range(2):
            for sign in (-1.,1.):
                y=sign*K[:,j];ids=np.argsort(y)[-300:]
                local(i,sign*dK[j][ids],1/r-y[ids],(0.,-units))
        local(i,dq,np.maximum(0.,np.max(q)+.002-q))
        local(i,-D[5],np.maximum(0.,H[5]-.0017))
        max_support=np.sqrt((s['budget']-r)**2-z*z)
        local(i,D[0],np.maximum(0.,max_support-H[0]))
        free=Q[B.free].reshape(-1,k);F=sparse.kron(sparse.eye(len(B.free)),B.radius_controls(),format='csr')
        base=C[B.free].ravel();local(i,-F@free,np.maximum(0.,F@base-.002))
        top=np.repeat(np.sqrt((s['budget']-r)**2-B.zg[B.free]**2),B.na)
        local(i,free,np.maximum(0.,top-base));local(i,-free,np.maximum(0.,base-.0001))
        slab=sparse.kron(sparse.eye(len(B.free)),B.angle(np.array([np.pi/2]),0))
        local(i,slab@free,np.maximum(0.,s['slab']-r-slab@base))
        V=labels.var.support_variations(W,r,s['bridge'],Q);A,_=labels.var.angular_material(W,x,u)
        V=np.concatenate((V,A),axis=-1)
        forms.append(labels.var.physical_gram(W,V))
        b,slack=ordered(W,V,s['hard'],r);local(i,b,slack+.00001)
    metric_start=0.;logs=[]
    for i in range(1,nf):
        S=states[i];l,a=labels.spectral_rows(states[0]['G'],forms[0],S['G'],forms[i],k,i,nf)
        l=l.ravel();logs.append(float(abs(l).max()))
        for sgn in (-1.,1.):
            y=sgn*l;ix=np.argsort(y)[-190:];add(sgn*a[ix],-y[ix],(-1.,0.))
        metric_start=max(metric_start,logs[-1])
    A=np.zeros((nf*2,nd))
    for i in range(nf):
        A[2*i,i*n:i*n+k]=1.;A[2*i+1,i*n+k:(i+1)*n]=1.
    mats.append(sparse.csr_matrix(np.column_stack((A,A,np.zeros((nf*2,2))))));bvec.append(np.tile([.36,.038],nf))
    penalty=np.tile(np.r_[np.full(k,.001),np.full(18,.003)],nf)
    result=linprog(np.r_[penalty,penalty,1/metric_start,1.2],A_ub=sparse.vstack(mats,format='csr'),b_ub=np.concatenate(bvec),
        bounds=[(0.,.045)]*(2*nd)+[(0.,metric_start+1e-6),(0.,1.000001)],method='highs')
    if not result.success:raise ArithmeticError(result.message)
    step=(result.x[:nd]-result.x[nd:2*nd]).reshape(nf,n)
    return step,dict(cuts=sum(M.shape[0] for M in mats),variables=nd,initial_max_abs_log=logs,initial_true_focal=fold,
        proposed_log=float(result.x[-2]),proposed_curvature_excess_fraction=float(result.x[-1]),
        physical_norms=abs(step[:,:k]).sum(axis=1).tolist(),label_norms=abs(step[:,k:]).sum(axis=1).tolist())
