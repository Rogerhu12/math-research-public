"""Joint finite lower and upper principal-stretch constraints for a moving physical cap and radial circumference."""
import numpy as np
from scipy import sparse
import clarabel
import r940_restore_the_true_fifteenth_world_and_exchange_off_grid_principal_curvatures_before_further_fixed_metric_steps as parent
fresh=parent.fresh
base=fresh.base
cap=base.cap


class RadialRows:
    def __init__(self,bank,H):
        R=H.circle
        s,u=bank.ss,bank.uu
        w,ang,j,_=H.chart.full(s,u)
        c=R.evaluate(w,H.coeff)
        j[:,:,1]/=(H.total-s)[:,None]
        t=H.speed.length(w)*R.cells/R.L
        self.b=R.b(np.clip(t,0,R.cells))[:,3:-3]/c[:,None]
        self.b[w>=R.stop]=0.
        self.proj=np.einsum("nij,nj->ni",bank.L,c[:,None]*j[:,1,:])
        if np.max(abs(np.sum(self.proj**2,axis=1)-1))>3.e-10:
            raise ArithmeticError("angular covector is inconsistent with the full metric Cholesky frame")


def update_frame(bank,H):
    bank.L=H.frame(bank.ss,bank.uu)
    if hasattr(bank,"K"):bank.K=H.curvature(bank.ss,bank.uu)


def direction(banks,states,W,H,trust,before,axes=None):
    # The two enclosed bounds use the same nonzero radial change in the exact new H and the exact affine world.
    n=W.nw;R=H.circle;l=R.n-6;two=hasattr(H,"both_rows");nr=l*(1+int(two));nq=n+nr
    geo=[];act=[];uniform=[]
    for bank,st in zip(banks,states):
        rows=H.both_rows(bank) if two else RadialRows(bank,H);sh=st["sh"];ids=set()
        for side in (0,1):
            z=(2*side-1)*st["log"][:,side]
            ids.update(base.separated(bank.ss,bank.uu,z,34,.13,.15))
            k=1.01*abs(sh["k"][:,side])
            for j in base.separated(bank.ss,bank.uu,k,64,.086,.10):
                geo.append((cap.focal_row(W,sh,bank.B,j,side),max(.9965,k[j]+1e-6)-k[j]))
        for j in sorted(ids):act.append((bank,st,j,rows))
        for j in range(0,len(bank.ss),max(1,len(bank.ss)//85)):uniform.append((bank,st,j,rows))
        if st["pairs"]:
            for f in st["pairs"]:
                for a in f[:24]:geo.append((bank.sphere_row(st,a),.9965-a[0]))
        d=2*np.linalg.norm(sh["w"][:,0],axis=1)
        for j in base.separated(bank.ss,bank.uu,d,10,.15,.14):
            x=sh["w"][j,0];geo.append((2*x[W.coord]*bank.B[0][j]/np.linalg.norm(x),10.093-d[j]))
    peak=np.exp(max(.002,before["log"]*.90));lo=1./peak;m=len(act)
    stride=2+int(two);N=nq+1+stride*m;iG=nq;S=[];rhs=[];cones=[];identity=np.eye(2)
    def soc(Q,b):
        S.append(sparse.csr_matrix(-Q));rhs.extend(b);cones.append(clarabel.SecondOrderConeT(len(b)))
    def psd(Q,b):
        soc(np.stack((Q[0,0]+Q[1,1],Q[0,0]-Q[1,1],2*Q[0,1])),
                  [b[0,0]+b[1,1],b[0,0]-b[1,1],2*b[0,1]])
    def derivatives(bank,st,j,rows):
        T=st["E"][j];d=bank.physical_col(j);P=np.outer(rows.proj[j],rows.proj[j])
        B=np.einsum("ac,bck->abk",T,d);B=B+B.swapaxes(0,1)
        A=2*P[:,:,None]*rows.b[j]
        if two:
            V=np.outer(rows.a[j],rows.a[j]);A=np.concatenate((A,2*V[:,:,None]*rows.v[j]),axis=2)
        return T,d,P,B,A
    for k,(bank,st,j,rows) in enumerate(act):
        T,d,P,B,A=derivatives(bank,st,j,rows);G=T@T.T
        ze=nq+1+stride*k;zc=ze+1
        g=np.zeros((2,2,N));g[:,:,:n]=B;g[:,:,n:nq]=-lo*A;g[:,:,zc]=-lo*P;g[:,:,iG]=identity
        if two:g[:,:,zc+1]=-lo*np.outer(rows.a[j],rows.a[j])
        psd(g,G-lo*identity)
        g.fill(0);g[:,:,:n]=-B;g[:,:,n:nq]=peak*A;g[:,:,ze]=-identity;g[:,:,iG]=identity
        psd(g,peak*identity-G)
        q=np.zeros((8,N));q[0,ze]=q[1,ze]=1.;q[2:,:n]=2*d.reshape(6,n)
        soc(q,[1.,-1.,0.,0.,0.,0.,0.,0.])
        q=np.zeros((3,N));q[0,zc]=q[1,zc]=1.;q[2,n:n+l]=2*rows.b[j]
        soc(q,[1.,-1.,0.])
        if two:
            q=np.zeros((3,N));q[0,zc+1]=q[1,zc+1]=1.;q[2,n+l:nq]=2*rows.v[j];soc(q,[1.,-1.,0.])
    if two:
        K,J=H.curvature_rows();C=np.vstack((J,-J));right=.953-np.r_[K,-K]
    else:C=R.const_ineq[:,3:-3];right=-1.3e-7-R.const_ineq@H.coeff
    ge=np.zeros((len(geo)+len(C),N))
    ge[:len(geo),:n]=np.stack([v for v,b in geo]);ge[len(geo):,n:nq]=C
    bnd=np.r_[[b for v,b in geo],right]
    lim=np.r_[trust/(1+(W.frequency/8)**2),np.full(nr,trust*2.5)]
    D=sparse.vstack([ge,sparse.eye(nq,N),-sparse.eye(nq,N)],format="csr");S.append(D)
    rhs.extend(np.r_[bnd,lim,lim]);cones.append(clarabel.NonnegativeConeT(D.shape[0]))
    q=np.zeros(N);q[iG]=1.;q[nq+1:]=1.e-7/max(1,m)
    deriv=[];res=[]
    for bank,st,j,rows in uniform:
        T,d,P,B,A=derivatives(bank,st,j,rows)
        G=T@T.T-identity;dg=np.concatenate((B,-A),axis=2)
        deriv.extend((dg[0,0],np.sqrt(2.)*dg[0,1],dg[1,1]))
        res.extend((G[0,0],np.sqrt(2.)*G[0,1],G[1,1]))
    deriv=np.asarray(deriv);bw=.20/len(deriv);q[:nq]+=bw*deriv.T@np.asarray(res)
    main=np.diag(np.r_[.24*(1+(W.frequency/8)**4),np.full(nr,.035)])+bw*(deriv.T@deriv)
    if axes is not None:
        lengths,jac,target_length,target_deriv=axes
        for length,grad in zip(lengths,jac):
            rr=np.r_[grad/length,np.zeros(l),-target_deriv/target_length]
            weight=1.1
            main+=weight*np.outer(rr,rr);q[:nq]+=weight*np.log(length/target_length)*rr
    mat=sparse.block_diag((main,sparse.eye(N-nq)*1e-9),format="csc")
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=85;opts.time_limit=150
    answer=clarabel.DefaultSolver(sparse.triu(mat,format="csc"),q,sparse.vstack(S,format="csc"),np.asarray(rhs),cones,opts).solve()
    if answer.x is None:return None,dict(status=str(answer.status))
    y=np.asarray(answer.x);gap=float(y[iG]);bad=0.
    for bank,st,j,rows in act:
        T,d,P,B,A=derivatives(bank,st,j,rows)
        T=T+np.einsum("ack,k->ac",d,y[:n]);a=rows.b[j]@y[n:n+l]
        h=identity+(2*a+a*a)*P;g=T@T.T
        if two:
            a=rows.v[j]@y[n+l:nq];h+=(2*a+a*a)*np.outer(rows.a[j],rows.a[j])
        bad=max(bad,-np.linalg.eigvalsh(g-lo*h+gap*identity)[0],-np.linalg.eigvalsh(peak*h-g+gap*identity)[0])
    info=dict(status=str(answer.status),sites=m,new_target_peak=peak,returned_slack=gap,
              true_two_sided_violation=float(bad),radial_l2=float(np.linalg.norm(y[n:nq])),world_l2=float(np.linalg.norm(y[:n])))
    if not np.isfinite(y).all() or bad>5e-6:return None,info
    return (y[:n],y[n:nq]),info
