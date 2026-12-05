"""Fixed physical 2396 quadrant. Compute capacity moments and their true Cartesian-shape gradients."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from c9e73f4a_transport_parent import reopen
from c9e73f4a_boundary_forcing import ConformalLength

def dot(a,b):
    return np.einsum('...i,...i->...',a,b)

def controls(t,u):
    # t and u are orthogonal native tensor axes of a physical quadrature rule.
    for lo,hi in ((.125,.365),(.15,.55),(.25,.75),(.46,.92)):
        x=(2*t-lo-hi)/(hi-lo);gate=np.maximum(0.,1-x*x);w=2/(hi-lo)
        b=gate**3;bt=-6*w*x*gate*gate;btt=w*w*(-6*gate**2+24*x*x*gate)
        for h,hu,huu in ((.5*(1+np.cos(2*u)),-np.sin(2*u),-2*np.cos(2*u)),(.5*(1-np.cos(2*u)),np.sin(2*u),2*np.cos(2*u)),(np.cos(6*u),-6*np.sin(6*u),-36*np.cos(6*u)),(np.cos(8*u),-8*np.sin(8*u),-64*np.cos(8*u))):
            yield (bt[:,None]*h,b[:,None]*hu,btt[:,None]*h,bt[:,None]*hu,b[:,None]*huu)

def physical(j,delta=None):
    T,U,P,Y,Z=j
    n=np.cross(T,U);ar=np.linalg.norm(n,axis=-1);n=n/ar[...,None]
    E,F,G=dot(T,T),dot(T,U),dot(U,U);L,B,N=dot(P,n),dot(Y,n),dot(Z,n)
    A,H,D,Ka=G/ar,-F/ar,E/ar,(L*N-B*B)/ar
    if delta is None:return A,H,D,Ka
    e=np.array([1.,0.,0.])
    for dt,du,dtt,dtu,duu in delta:
        dn0=np.cross(e,U)*dt[...,None]+np.cross(T,e)*du[...,None]
        da=dot(n,dn0);dn=(dn0-n*da[...,None])/ar[...,None]
        dE=2*T[...,0]*dt;dF=U[...,0]*dt+T[...,0]*du;dG=2*U[...,0]*du
        dL=dtt*n[...,0]+dot(P,dn);dB=dtu*n[...,0]+dot(Y,dn);dN=duu*n[...,0]+dot(Z,dn)
        yield (dG-A*da)/ar,(-dF-H*da)/ar,(dE-D*da)/ar,(dL*N+L*dN-2*B*dB-Ka*da)/ar

def primal(j):
    T,U,P,Y,Z=j;n=np.cross(T,U);ar=np.linalg.norm(n,axis=-1);n=n/ar[...,None]
    if not (np.all(np.isfinite(j)) and np.all(ar>0)):raise ValueError('nonregular sampled geometry')
    return dot(U,U)/ar,-dot(T,U)/ar,dot(T,T)/ar,(dot(P,n)*dot(Z,n)-dot(Y,n)**2)/ar

def run(g,rad,nq,test_dir=None,stepsize=0.):
    ss=np.unique(np.r_[0.,1.,g.base.ends,g.conformal_breaks,np.linspace(0.,1.,rad+1)])
    ss=ss[np.r_[True,np.diff(ss)>1e-9]];ss[-1]=1.
    ns=len(ss);nodes_=np.arange(ns*(nq+1)).reshape(ns,nq+1)
    nodes=np.stack([nodes_[:-1,:-1],nodes_[1:,:-1],nodes_[:-1,1:],nodes_[1:,1:]],axis=-1)
    freev=nodes_[1:-1].ravel();freea=nodes_[:,1:-1].ravel();Ntot=nodes_.size
    ds=np.diff(ss)[:,None];du=(np.pi/2)/nq;w=ds*du/4;gg=[.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]
    blocks=[];M=np.zeros(nodes.shape+(4,));I=np.broadcast_to(nodes[:,:,:,None],M.shape);J=np.broadcast_to(nodes[:,:,None,:],M.shape)
    e=np.array([1.,0.,0.])
    for x in gg:
        tv=ss[:-1]+x*ds[:,0]
        for y in gg:
            uv=(np.arange(nq)+y)*du
            jets=np.concatenate([np.stack([np.moveaxis(z,0,-1) for z in g.world_jets(tv[i:i+4],uv)[1:]]) for i in range(0,len(tv),4)],axis=1)
            if test_dir is not None:
                for k,ctrl in enumerate(controls(tv,uv)):
                    jets[:,:,:,0]+=stepsize*test_dir[k]*np.stack(ctrl)
            A,H,D,Ka=primal(jets);gx=np.array([y-1,1-y,-y,y]);gy=np.array([x-1,-x,1-x,x])/du;N=np.array([(1-x)*(1-y),x*(1-y),(1-x)*y,x*y])
            for h,i,j in ((w*A/ds**2,gx,gx),(w*H/ds,gx,gy),(w*H/ds,gy,gx),(w*D,gy,gy)):
                M+=np.einsum('ab,k,l->abkl',h,i,j)
            blocks.append([tv,uv,jets,A,H,D,Ka,gx,gy,N])
    K=sparse.coo_matrix((M.ravel(),(I.ravel(),J.ravel())),shape=(Ntot,Ntot)).tocsr()
    v=np.zeros(Ntot);v[nodes_[-1]]=1.;a=np.broadcast_to(np.linspace(0,np.pi/2,nq+1),(ns,nq+1)).ravel().copy()
    fv=splu(K[freev,:][:,freev].tocsc());fa=splu(K[freea,:][:,freea].tocsc())
    v[freev]+=fv.solve(-(K@v)[freev]);a[freea]+=fa.solve(-(K@a)[freea])
    vs0=v[nodes];as0=a[nodes];modes=np.array([2,4,6,8])
    def scatter(val):
        return np.bincount(nodes.ravel(),weights=val.ravel(),minlength=Ntot)
    V=np.zeros((Ntot,4));Q=np.zeros_like(V);moment=np.zeros(4);C=0.;E=0.;curvarea=0.
    for b in blocks:
        t,u,js,A,H,D,Ka,gx,gy,N=b;vs,vu=vs0@gx/ds,vs0@gy;ats,au=as0@gx/ds,as0@gy
        val=vs0@N;av=as0@N;cs=np.cos(av[...,None]*modes);sn=np.sin(av[...,None]*modes)
        sf=np.sin(np.pi*val)**2;p=sf[...,None]*cs;pv=np.pi*np.sin(2*np.pi*val)[...,None]*cs;pa=-sf[...,None]*sn*modes
        wm=(4/(2*np.pi))*w
        moment+=np.sum(wm[...,None]*Ka[...,None]*p,axis=(0,1))
        C+=4*np.sum(w*(A*vs*vs+2*H*vs*vu+D*vu*vu))
        E+=4*np.sum(w*(A*ats*ats+2*H*ats*au+D*au*au));curvarea+=4*np.sum(w*Ka)
        for k in range(4):
            V[:,k]+=scatter((wm*Ka*pv[:,:,k])[...,None]*N)
            Q[:,k]+=scatter((wm*Ka*pa[:,:,k])[...,None]*N)
        b.extend([vs,vu,ats,au,p])
    val=np.r_[2*np.pi/C,E/(2*np.pi),moment]
    if test_dir is not None:return val
    P=np.zeros_like(V);Z=np.zeros_like(Q);P[freev]=fv.solve(V[freev]);Z[freea]=fa.solve(Q[freea])
    grads=np.zeros((6,16))
    for b in blocks:
        t,u,js,A,H,D,Ka,gx,gy,N,vs,vu,ats,au,p=b
        Ps=np.einsum('abik,i->abk',P[nodes],gx)/ds[...,None];Pu=np.einsum('abik,i->abk',P[nodes],gy)
        Zs=np.einsum('abik,i->abk',Z[nodes],gx)/ds[...,None];Zu=np.einsum('abik,i->abk',Z[nodes],gy)
        for k,(dA,dH,dD,dKa) in enumerate(physical(js,controls(t,u))):
            gradC=4*np.sum(w*(dA*vs**2+2*dH*vs*vu+dD*vu**2))
            gradE=4*np.sum(w*(dA*ats**2+2*dH*ats*au+dD*au**2))
            grads[0,k]+=-2*np.pi/C**2*gradC;grads[1,k]+=gradE/(2*np.pi)
            M=(4/(2*np.pi))*p*dKa[...,None]-(dA*vs+dH*vu)[...,None]*Ps-(dH*vs+dD*vu)[...,None]*Pu-(dA*ats+dH*au)[...,None]*Zs-(dH*ats+dD*au)[...,None]*Zu
            grads[2:,k]+=np.sum(w[...,None]*M,axis=(0,1))
    return val,grads,curvarea,[float(abs((K@v)[freev]).max()),float(abs((K@a)[freea]).max())],ns

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('source','warm','collar','state','sha','mix','guide'):p.add_argument(n)
    p.add_argument('--scale',type=int,default=1);p.add_argument('--fd',action='store_true');a=p.parse_args()
    g,ch,c,*_=reopen(Path(a.source),Path(a.warm),Path(a.collar),Path(a.state),a.sha,Path(a.mix),Path(a.guide))
    val,J,cur,err,ns=run(g,64*a.scale,8*a.scale)
    print(json.dumps(dict(shape=a.sha,nodes=[ns,8*a.scale+1],target_T=ConformalLength(ch,c).prefix[-1],values=val.tolist(),gradient=J.tolist(),gauss_area=cur,weak=err)),flush=True)
    if a.fd:
        d=np.random.default_rng(20261205).normal(size=16);d/=np.linalg.norm(d)
        plus=run(g,64*a.scale,8*a.scale,d,2e-7);minus=run(g,64*a.scale,8*a.scale,d,-2e-7)
        fd=(plus-minus)/4e-7;print(json.dumps(dict(direction=d.tolist(),fd=fd.tolist(),adjoint=(J@d).tolist(),difference=(fd-J@d).tolist())),flush=True)
