"""Use actual outer height and horizontal position bearing to parametrize a spatial rolling-center sphere."""
import numpy as np
from scipy.spatial import cKDTree
from scipy import sparse
from scipy.sparse.linalg import lsmr
import r939_construct_an_enlarged_final_round_receiver_and_a_new_initial_nonround_receiver_on_the_same_intrinsic_disk_with_guarded_physical_center_collars as broad
import r939_register_a_complete_spatial_metric_to_a_fixed_induced_metric_by_positive_sparse_two_dimensional_spline_flows as flow

cm=broad.cm
PER=2*np.pi
eye=np.eye(2)

def chart2(p,x,u):
    def edge(W):
        a=W[0,:,0]+1j*W[0,:,1]
        w=(W[:,:,0]+1j*W[:,:,1])/a
        beta=np.stack((u+np.angle(np.exp(1j*(np.angle(a)-u))),w[1].imag,w[2].imag,
                       (w[3]-w[1]**2).imag,(w[4]-w[1]*w[2]).imag,(w[5]-w[2]**2).imag))
        return np.stack((W[:,:,2],beta))
    L=1.18
    a,ap,app=cm.center.hard.stopped(x,.011);b,bp,bpp=cm.center.hard.stopped(1-x,.011)
    A=edge(p.raw.left.raw(p.lower_material+L*a,u));B=edge(p.raw.right.intrinsic(-L*b,u))
    def compose(Q,s,d):
        return np.stack((Q[:,0],s*Q[:,1],Q[:,2],s*s*Q[:,3]+d*Q[:,1],s*Q[:,4],Q[:,5]),axis=1)
    A=compose(A,L*ap,L*app);B=compose(B,L*bp,-L*bpp)
    den=1-a-b;s=(x-a)/den;d=(1-ap-s*(bp-ap))/den
    dd=(-app+s*(app+bpp)-2*d*(bp-ap))/den
    V=A+s*(B-A)
    V[:,1]+=d*(B[:,0]-A[:,0])
    V[:,3]+=2*d*(B[:,1]-A[:,1])+dd*(B[:,0]-A[:,0])
    V[:,4]+=d*(B[:,2]-A[:,2])
    return V

class Outer:
    outer_geometry=staticmethod(cm.center.outer)
    def __init__(self,w):
        self.w=w;self.p=w.p;self.r=w.p.r
        self.lo=w.z[0]-w.smooth[1];self.hi=w.z[-1]+w.smooth[1]
        self.maxerr=np.zeros(2);self.calls=0
        delta=w.smooth[0]*np.array([-5.,-2.5,-1.,-.8,-.61,-.42,-.22,0,.22,.42,.61,.8,1.,2.5,5.])
        zz=np.unique(np.clip(np.r_[np.linspace(self.lo,self.hi,75),(w.z[:,None]+delta).ravel()],self.lo,self.hi))
        au=PER*np.arange(136)/136
        z,u=np.meshgrid(zz,au,indexing='ij');z=z.ravel();u=u.ravel()
        H=w.support(z,u);F=cm.center.outer(H,z,u,self.r)
        x=F['X'];beta=np.arctan2(x[:,1],x[:,0])
        self.sz=z;self.su=u;self.tree=cKDTree(np.c_[x[:,2],np.cos(beta),np.sin(beta)])
        self.order=F['outer_z_order'].min()
        if min(self.order,H[5].min())<=0:raise ArithmeticError(f'Inverse seed loses order or convexity: {self.order} {H[5].min()}')
    def normal(self,t,u,seed):
        n=len(t);p=self.p;w=self.w;r=self.r
        L=p.left.section(np.full(n,self.lo),u);U=p.right.section(np.full(n,self.hi),u)
        lower=self.lo-r*L[1]/np.hypot(1,L[1]);upper=self.hi-r*U[1]/np.hypot(1,U[1])
        if (upper<=lower).any():raise ArithmeticError('Two physical endpoint heights cross at a normal angle')
        l=t<=lower;h=t>=upper;mid=~(l|h);H=np.empty((6,n));C=np.empty((6,n));zc=np.empty(n)
        if l.any():H[:,l]=p.raw.left.section(t[l],u[l])
        if h.any():H[:,h]=broad.PolarCenter(p.raw.right,0.).section(t[h],u[h])
        outside=l|h
        if outside.any():
            c,q,_=cm.center.offset.offset_data(H[:,outside],-r);C[:,outside]=c;zc[outside]=t[outside]+r*q
        ids=np.flatnonzero(mid);a=np.full(n,self.lo);b=np.full(n,self.hi)
        z=np.clip(seed[ids],a[ids],b[ids])
        for it in range(76):
            if not len(ids):break
            c=w.support(z,u[ids]);g=np.hypot(1.,c[1]);res=z-r*c[1]/g-t[ids];order=1-r*c[2]/g**3
            if order.min()<=0:raise ArithmeticError(f'Outer height derivative is nonpositive: {order.min()}')
            done=abs(res)<=5e-9
            if done.any():
                ii=ids[done];H[:,ii]=cm.center.offset.offset_data(c[:,done],r)[0];C[:,ii]=c[:,done];zc[ii]=z[done]
                self.maxerr[0]=max(self.maxerr[0],abs(res[done]).max())
            ids2=ids[~done]
            if not len(ids2):ids=ids2;break
            z=z[~done];res=res[~done];order=order[~done];ids=ids2
            a[ids]=np.where(res<0,z,a[ids]);b[ids]=np.where(res>=0,z,b[ids])
            new=z-res/order
            width=b[ids]-a[ids];valid=(new>a[ids]+.002*width)&(new<b[ids]-.002*width)&(it<22)
            z=np.where(valid,new,.5*(a[ids]+b[ids]))
        if len(ids):raise ArithmeticError(f'Outer height residual {abs(res).max()} on {len(ids)} points')
        return H,C,zc
    def eval(self,x,u,second=True):
        self.calls+=1
        chart=chart2(self.p,x,u+self.p.t*np.pi/2)
        t,beta=chart[:,0];J=chart[:,1:3].transpose(2,1,0)
        if np.linalg.det(J).min()<=0:raise ArithmeticError('The true outer physical-height material map folds')
        _,nearest=self.tree.query(np.c_[t,np.cos(beta),np.sin(beta)])
        phi=beta+np.angle(np.exp(1j*(self.su[nearest]-beta)));seed=self.sz[nearest]
        lo=beta-np.pi/2;hi=beta+np.pi/2;ids=np.arange(len(x))
        Out=np.empty((6,len(x)));Cent=Out.copy();zc=np.empty(len(x));uu=zc.copy()
        for it in range(70):
            if not len(ids):break
            H,C,z=self.normal(t[ids],phi,seed);h,p,k,hp,b,rho=H
            if min(h.min(),rho.min())<=0:raise ArithmeticError('Actual outer section fails its positive support or positive horizontal curvature radius')
            res=phi-beta[ids]+np.arctan2(hp,h);done=abs(res)<=2e-8
            if done.any():
                ii=ids[done];Out[:,ii]=H[:,done];Cent[:,ii]=C[:,done];uu[ii]=phi[done];zc[ii]=z[done]
                self.maxerr[1]=max(self.maxerr[1],abs(res[done]).max())
            keep=~done;ids=ids[keep]
            if not len(ids):break
            phi=phi[keep];res=res[keep];seed=z[keep]
            lo[ids]=np.where(res<0,phi,lo[ids]);hi[ids]=np.where(res>=0,phi,hi[ids])
            new=phi-res*((h*h+hp*hp)/(h*rho))[keep]
            valid=(new>lo[ids])&(new<hi[ids])&(it<18)
            phi=np.where(valid,new,.5*(lo[ids]+hi[ids]))
        if len(ids):raise ArithmeticError(f'Bearing residual {abs(res).max()} on {len(ids)} points')
        h,p,k,hp,b,rho=Out;R=np.hypot(h,hp);s=R/h
        y=hp/h;v=b/h-p*hp/h**2;g=-s*s
        Z,U=J[:,:,0],J[:,:,1]
        Fq=p/h;Fa=y
        l1=Z*Fq[:,None]+U*Fa[:,None]
        er=np.c_[np.cos(beta),np.sin(beta),0*beta];et=np.c_[-er[:,1],er[:,0],0*beta]
        X=R[:,None]*er;X[:,2]=t
        T=R[:,None,None]*(l1[:,:,None]*er[:,None,:]+U[:,:,None]*et[:,None,:]);T[:,:,2]=Z
        F=self.outer_geometry(Cent,zc,uu,self.r)
        if np.max(np.linalg.norm(F['X']-X,axis=1))>2e-6:raise ArithmeticError('The recovered position misses its true center parallel')
        F.update(X=X,frame=T,chart=J,Z=zc,phi=uu,H=Out,C=Cent,R=R)
        if not second:return F
        zz=k/h-Fq*Fq-h/rho*v*v
        zu=-h/rho*v*g;aa=s*s-h/rho*g*g
        A=np.empty((len(x),2,2,3))
        for i,j,col in ((0,0,3),(0,1,4),(1,1,5)):
            zj,uj=chart[:,col]
            l2=zz*Z[:,i]*Z[:,j]+zu*(Z[:,i]*U[:,j]+U[:,i]*Z[:,j])+aa*U[:,i]*U[:,j]+Fq*zj+Fa*uj
            v1=R*(l2+l1[:,i]*l1[:,j]-U[:,i]*U[:,j])
            v2=R*(l1[:,i]*U[:,j]+l1[:,j]*U[:,i]+uj)
            val=v1[:,None]*er+v2[:,None]*et;val[:,2]=zj
            A[:,i,j]=val;A[:,j,i]=val
        phi_i=(-h*v/rho)[:,None]*Z+(R**2/(h*rho))[:,None]*U
        ap=np.hypot(1,Cent[1]);E=1-self.r*Cent[2]/ap**3
        z_i=(Z+(self.r*Cent[4]/ap**3)[:,None]*phi_i)/E[:,None]
        ns=9*self.w.nseg;D=np.zeros((len(x),2,3,ns))
        for j in range(self.w.nseg):
            live=(zc>self.w.z[j])&(zc<self.w.z[j+1])
            if not live.any():continue
            V=self.w.bump(zc[live],uu[live],j);dd=V[0];coef=s[live]
            for i in range(2):
                ds=coef*np.tan(uu[live]-beta[live])*(phi_i[live,i]-U[live,i])
                dR=ds[:,None]*dd+coef[:,None]*(z_i[live,i,None]*V[1]+phi_i[live,i,None]*V[3])
                dA=(coef*U[live,i])[:,None]*dd
                D[live,i,:,9*j:9*j+9]=er[live,:,None]*dR[:,None,:]+et[live,:,None]*dA[:,None,:]
        F.update(acc=A,D=D)
        return F

def material(surface,f,x,u,second=False):
    q,a,J=f.read(x,u);F=surface.eval(q,a,second)
    T=J@F['frame'];F.update(g=T@T.transpose(0,2,1),T=T,Jm=J)
    return F

def increment(surface,f,G,x,u,settings):
    V=material(surface,f,x,u,True);v,E,log=flow.spectral(G,V['g']);T=V['T'];J=V['Jm']
    B,Bx,Bu=f.basis(x,u);ns=V['D'].shape[-1]
    dS=np.einsum('nij,njkd->nikd',J,V['D'])
    weight=settings['base_weight']+np.max(abs(log),axis=1)**settings['tail_power']
    weight/=max(1,np.sqrt(np.mean(weight*weight)))
    blocks=[];res=[]
    for i,j in ((0,0),(0,1),(1,1)):
        u0,u1=E[:,:,i],E[:,:,j]
        w0=np.einsum('ni,nik->nk',u0,T);w1=np.einsum('ni,nik->nk',u1,T)
        if i==j:fac=weight/v[:,i]
        else:
            diff=v[:,1]-v[:,0];fac=np.sqrt(2)*weight*np.divide(log[:,1]-log[:,0],diff,out=2/v.sum(axis=1),where=diff>1e-8*v[:,1])
        M=[]
        def dot(a,b):return np.einsum('nk,nk->n',a,b)
        for l,scale in ((0,1.),(1,PER)):
            d=J@V['acc'][:,:,l]
            zero=dot(w1,np.einsum('ni,nik->nk',u0,d))+dot(w0,np.einsum('ni,nik->nk',u1,d))
            left=dot(w0,V['frame'][:,l]);right=dot(w1,V['frame'][:,l])
            M.append(B.multiply((scale*fac*zero)[:,None])+Bx.multiply((scale*fac*(right*u0[:,0]+left*u1[:,0]))[:,None])
                     +Bu.multiply((scale*fac*(right*u0[:,1]+left*u1[:,1]))[:,None]))
        val=np.einsum('nk,njkd,nj->nd',w1,dS,u0)+np.einsum('nk,njkd,nj->nd',w0,dS,u1)
        M.append(sparse.csr_matrix(fac[:,None]*val));blocks.append(sparse.hstack(M));res.append(weight*(log[:,i] if i==j else 0*log[:,i]))
    A=sparse.vstack(blocks,format='csr');R=np.concatenate(res);scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1e-3)
    sol=lsmr(A@sparse.diags(1/scale),-R,damp=settings['ridge'],atol=1.5e-6,btol=1.5e-6,maxiter=200)
    step=sol[0]/scale
    return step[:2*f.size].reshape(2,f.size).T,step[-ns:].reshape(surface.w.extra.shape),dict(predicted=float(np.sqrt(np.mean((R+A@step)**2))),
                    old_rms=float(np.sqrt(np.mean(R*R))),iterations=int(sol[2]))
