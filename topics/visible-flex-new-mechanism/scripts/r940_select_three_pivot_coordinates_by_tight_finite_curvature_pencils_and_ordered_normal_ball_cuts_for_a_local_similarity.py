"""Select a similarity pivot using finite curvature matrices and the finite Taylor bound for both ordered normals."""
from math import sqrt
import numpy as np
from scipy.optimize import linprog
import r940_apply_a_positive_ellipsoidal_local_similarity_to_both_ends_of_a_measured_spindle_ball_and_its_true_focal_patch as sim


def bending(W,N,F,limit):
    W=np.asarray(W);P=W[0];h,g,H=F.window(P);k=1+F.scale*h;c=F.scale
    b=np.broadcast_to(np.asarray(limit,float),(len(P),))[:,None,None]
    # Whiten the original material columns at these particular source points.
    T=W[1:3].transpose(1,2,0);R=np.linalg.inv(np.linalg.cholesky(T.transpose(0,2,1)@T)).transpose(0,2,1)
    T=T@R;G=np.einsum('nwi,nw->ni',T,g);G2=G[:,:,None]*G[:,None,:]
    HT=T.transpose(0,2,1)@H@T
    a=np.stack([-np.einsum('nw,nw->n',v,N) for v in W[3:]],axis=1)
    II=np.stack((np.stack((a[:,0],a[:,1]),axis=1),np.stack((a[:,1],a[:,2]),axis=1)),axis=1)
    II=R.transpose(0,2,1)@II@R
    def vectors(A):
        D=P-A;dn=np.sum(D*N,axis=1);d=k+c*np.sum(D*g,axis=1)
        m=d[:,None]*N-(c*dn)[:,None]*g
        U=k[:,None,None]*T+c*D[:,:,None]*G[:,None,:]
        B=(k*d)[:,None,None]*II-(c*k*dn)[:,None,None]*HT+(2*c*c*dn)[:,None,None]*G2
        return m,U,B
    m,P0,_=vectors(F.A);norm=np.linalg.norm(m,axis=1)
    normal=m/norm[:,None];C=norm[:,None,None]*P0
    def blocks(A):
        m,U,B=vectors(A);op=C.transpose(0,2,1)@U
        margin=np.sum(m*normal,axis=1)
        raw=[]
        for s in (1.,-1.):
            K=np.zeros((len(P),5,5));K[:,:2,:2]=b*(op+op.transpose(0,2,1))+s*B
            K[:,2:,:2]=np.sqrt(b)*C;K[:,:2,2:]=np.sqrt(b)*C.transpose(0,2,1)
            K[:,2:,2:]=margin[:,None,None]*np.eye(3)
            raw.append(K)
        return np.concatenate(raw)
    base=blocks(F.A)
    J=np.stack([blocks(F.A+ee)-base for ee in np.diag(F.r)],axis=-1)
    return base,J


def balls(F,pairs,r,near):
    linear=[];quad=[];margin=[]
    for sg,kind,P,N,mask,ki,kj in pairs:
        rr=1/max(1/r,near) if kind=='short' else r
        h,g,_=F.window(P);k=1+F.scale*h;D=P-F.A
        d=k+F.scale*np.sum(D*g,axis=1)
        m=d[:,None]*N-F.scale*g*np.sum(D*N,axis=1)[:,None]
        a=np.linalg.norm(m[0]);n=m[0]/a
        y=(P+F.scale*h[:,None]*D)*mask;p,q=y
        v=q-p-sg*rr*(n*mask[0]);vn=np.linalg.norm(v)
        if vn==0:continue
        v=v/vn;vunit=np.linalg.norm(v)
        gT=g[0]-N[0]*(N[0]@g[0])
        # dm has physical vector rows and scalable pivot-coordinate columns.
        J=F.scale*(np.outer(gT,N[0])-np.outer(N[0],gT))*F.r
        projected=(np.eye(3)-np.outer(n,n))@J/a
        position=F.scale*np.diag((h[0]*mask[0]-h[1]*mask[1])*F.r)
        normal_row=sg*rr*v@(mask[0,:,None]*projected)
        L0=v@(q-p-sg*rr*n*mask[0])-rr*vunit;L1=v@position-normal_row
        Q=rr*vunit*(J.T@J)/((.88*a)**2*sqrt(3))
        # Normalization remainder uses |m| >= .88*a along the entire segment.
        linear.append((n@J,.12*a));quad.append((Q,L1,L0));margin.append(float(L0))
    return linear,quad,margin


def optimize(W,N,pairs,f,goal,r,near,iterations=9):
    P=W[0];s=np.sum(((P-f.C)/f.r)**2,axis=1)
    ids=np.flatnonzero((s>f.core*f.core)&(s<1))
    if not len(ids):return None
    B=np.broadcast_to(np.asarray(goal,float),(len(P),))[ids]
    K,J=bending(W[:,ids],N[ids],f,B)
    lin,quad,_=balls(f,pairs,r,near)
    rows=[np.r_[-z,0.] for z,_ in lin];rhs=[a for _,a in lin];v=np.zeros(3)
    old=float(np.linalg.eigvalsh(K)[:,0].min());best=None
    for step in range(iterations):
        matrix=K+np.einsum('nijk,k->nij',J,v)
        w,U=np.linalg.eigh(matrix);lo=w[:,0];ux=U[:,:,0]
        for i in np.argsort(lo)[:min(15,len(lo))]:
            grad=np.einsum('i,ijk,j->k',ux[i],J[i],ux[i])
            rows.append(np.r_[-grad,-1.]);rhs.append(lo[i]-grad@v)
        qe=[]
        for Q,L1,L0 in quad:
            err=v@Q@v-L1@v-L0
            qe.append(err)
            if step==0 or err>1.e-13:
                grad=2*Q@v-L1;rows.append(np.r_[grad*1.e6,0.]);rhs.append((grad@v-err)*1.e6)
        if step and max(qe,default=-1.)<3.e-11 and all(a+z@v>=0 for z,a in lin):
            try:ff=sim.Similarity(f.A+f.r*v,f.C,f.r,f.core,f.scale)
            except ValueError:ff=None
            if ff is not None and (best is None or lo.min()>best[0]):best=(float(lo.min()),ff,step)
        result=linprog([0.,0.,0.,1.],A_ub=np.array(rows),b_ub=np.asarray(rhs),bounds=[(-.55,.55)]*3+[(-.08,.6)],method='highs')
        if not result.success:break
        nv=result.x[:3]
        if np.max(abs(nv-v))<3e-9:break
        v=nv
    if best is None:return None
    return best[1],dict(transition_points=len(ids),steps=best[2],baseline_pencil=old,selected_pencil=best[0])

def fixture():
    C=np.array([0.,0.,.2]);F=sim.Similarity(C+np.array([.015,-.01,.004]),C,[.18,.21,.11],.55,.028)
    P=C+np.array([[.111,.013,.021],[-.055,.076,.061],[.084,-.096,-.042]])
    t=np.array([[1.,.1,.6],[-.3,.5,1.],[.4,1.,-.1]]);u=t[:,[2,0,1]]
    N=np.cross(t,u);N/=np.linalg.norm(N,axis=1)[:,None]
    W=np.stack([P,t,u,.57*N+.13*t,-.29*N+.04*u,.34*N-.06*t]);B=np.array([2.7,2.8,2.6])
    baseline,J=bending(W,N,F,B);III=np.stack([t,u],axis=2)
    R=np.linalg.inv(np.linalg.cholesky(III.transpose(0,2,1)@III)).transpose(0,2,1)
    pair=(1,'far',P[:2],N[:2],np.ones((2,3)),0,0)
    lin,qs,_=balls(F,[pair],.35,2.81);Q,L,y=qs[0]
    P0,N0=F.move(P,N);ray=P0[1]-P0[0]-.35*N0[0];ray/=np.linalg.norm(ray)
    audit=[]
    for v in (np.zeros(3),np.array([.11,-.13,.07]),np.array([-.16,.08,.06])):
        mat=baseline+np.einsum('nijk,k->nij',J,v)
        schur=mat[:,:2,:2]-mat[:,:2,2:]@np.linalg.solve(mat[:,2:,2:],mat[:,2:,:2])
        U=sim.Similarity(F.A+F.r*v,F.C,F.r,F.core,F.scale)
        X,NN=U.move(P,N);WW=U.apply(W);T=WW[1:3].transpose(1,2,0)@R;G=T.transpose(0,2,1)@T
        h,g,_=U.window(P);D=P-U.A;k=1+U.scale*h;speed=k+U.scale*np.sum(D*g,axis=1)
        mag=np.linalg.norm(speed[:,None]*N-(U.scale*np.sum(D*N,axis=1))[:,None]*g,axis=1)
        a=[-np.sum(q*NN,axis=1) for q in WW[3:]]
        II=R.transpose(0,2,1)@np.stack((np.stack(a[:2],axis=1),np.stack(a[1:],axis=1)),axis=1)@R
        real=np.concatenate([mag[:,None,None]*(B[:,None,None]*G+s*II) for s in (1.,-1.)])
        gap=float(np.linalg.eigvalsh(real-schur).min())
        contact=float(ray@(X[1]-X[0]-.35*NN[0])-.35*np.linalg.norm(ray)-(y+L@v-v@Q@v))
        if any(a+r@v<0 for r,a in lin) or min(gap,contact)<-4e-11:raise ArithmeticError(("Finite pivot support or rolling inequality disagrees with true geometry",gap,contact))
        equality=float(abs(real-schur).max()) if not np.any(v) else None
        if equality is not None and equality>2e-11:raise ArithmeticError("The frozen curvature cone is not tight at its pivot")
        audit.append(dict(curvature_minorant=gap,rolling_minorant=contact,tightness=equality))
    return audit
