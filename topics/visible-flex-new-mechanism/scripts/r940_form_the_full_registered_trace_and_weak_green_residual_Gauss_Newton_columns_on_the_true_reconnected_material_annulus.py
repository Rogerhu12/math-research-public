"""Metric derivatives of every discrete weak residual and both complete end traces in selected smooth world directions."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from all_soft_release import FREQ, MODES, H, gate
from true_two_ends import screen,wall_screen


def residual_quadratics(z, indices):
    V,F,u,psi=z['V'],z['F'],z['u'],z['psi']
    n=len(z['s']);hhat=2*np.pi*H/((z['s'][1]-z['s'][0])*n)
    X=V[F]
    a=X[:,1]-X[:,0];b=X[:,2]-X[:,0]
    normal=np.cross(a,b)
    da=np.linalg.norm(normal,axis=1);area=da/2
    B=np.stack((np.cross(a-b,normal),np.cross(b,normal),np.cross(normal,a)),axis=1)/da[:,None,None]**2
    uface=u[F]-u[F][:,:1]
    wface=psi[F]-psi[F][:,:1]
    P=np.einsum('nij,ni->nj',B,uface)
    Q=np.einsum('nij,ni->nj',B,wface)
    h=np.linalg.norm(P,axis=1)
    if np.min(h)<=1e-12:raise ArithmeticError('zero discrete potential gradient')
    wedge=(np.roll(uface,1,axis=1)-np.roll(uface,-1,axis=1))/2
    base=(area[:,None,None]*(B@B.swapaxes(1,2))).ravel()
    rr=np.repeat(F,3,axis=1).ravel();cc=np.tile(F,(1,3)).ravel()
    Kfree=coo_matrix((base,(rr,cc)),shape=(len(V),len(V))).tocsc()
    free=np.arange(n,len(V)-n)
    Dir=Kfree[free][:,free].tocsc()
    edge=np.arange(len(V)-n,len(V));belt=np.arange(n)
    TD=screen(n)[0];TW=wall_screen(n,hhat)[0]
    rc=np.r_[np.repeat(edge,n),np.repeat(belt,n)];dc=np.r_[np.tile(edge,n),np.tile(belt,n)]
    K=Kfree+coo_matrix((np.r_[TD.ravel(),TW.ravel()],(rc,dc)),shape=Kfree.shape).tocsc()
    del rc,dc,rr,cc,base,Kfree,X,a,b,normal
    harmonic=splu(K);del K
    # One scalar factor is shared by all components and subdirections.
    shield=gate(z['W6'],float(z['L']))[:,0]
    count=len(indices);source=np.empty((len(free),count))
    ends=np.empty((2*n,count))
    maxres=0.
    def assemble(loc):
        return np.bincount(F.ravel(),weights=loc.ravel(),minlength=len(V))
    for k,idx in enumerate(indices):
        component,*m=MODES[int(idx)]
        values=shield.copy()
        for j,freq in enumerate(m):
            v=FREQ*freq*V[:,j]
            values *= np.sin(v) if j==component else np.cos(v)
        sv=values[F]
        grad=np.einsum('nij,ni->nj',B,sv-sv[:,:1])
        div=grad[:,component]
        def dk(grad_field):
            dot=np.sum(grad*grad_field,axis=1)
            amp=div[:,None]*grad_field-grad*grad_field[:,component,None]
            amp[:,component]-=dot
            return assemble(area[:,None]*np.einsum('nij,nj->ni',B,amp))
        rhs=-dk(P)
        du=harmonic.solve(rhs)
        ends[:n,k]=du[edge]-np.mean(du[edge]);ends[n:,k]=du[belt]-np.mean(du[belt])
        df=du[F]-du[F][:,:1]
        dp=np.einsum('nij,ni->nj',B,df)
        log_h=(np.sum(P*dp,axis=1)-P[:,component]*np.sum(grad*P,axis=1))/h**2
        dd=(np.roll(df,1,axis=1)-np.roll(df,-1,axis=1))/2
        rhs_weak=assemble((dd-wedge*log_h[:,None])/h[:,None])-.5*dk(Q)
        source[:,k]=rhs_weak[free]
    del harmonic
    weak_pull=np.asarray(psi[free]@source)
    lu=splu(Dir);Gw=np.empty((count,count))
    for lo in range(0,count,6):
        sl=slice(lo,min(count,lo+6));p=lu.solve(source[:,sl])
        maxres=max(maxres,float(np.max(abs(Dir@p-source[:,sl]))))
        Gw[:,sl]=source.T@p
    T0=np.r_[u[edge]-np.mean(u[edge]),u[belt]-np.mean(u[belt])]
    weights=np.vstack((TD@ends[:n],TW@ends[n:]))
    hard_pull=T0@weights
    Gh=ends.T@weights
    def psd(a):
        a=(a+a.T)/2
        val,v=np.linalg.eigh(a)
        if np.min(val)<-1e-7*max(1.,np.max(val)):raise ArithmeticError(('indefinite Gauss-Newton kernel',val))
        return a,val
    Gw,sw=psd(Gw);Gh,sh=psd(Gh)
    data=dict(weak_response_eigenvalues=sw.tolist(),trace_response_eigenvalues=sh.tolist(),
              backsolve_error=maxres,columns=list(map(int,indices)),source_vertices=len(free))
    return Gh/z['T'],Gw/z['J'],hard_pull/z['T'],weak_pull/z['J'],data
