"""Exact derivatives at individual material points, and compact normal curvature corrections on the physical movie."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import r939_rebuild_a_single_twice_differentiable_spindle_movie_from_radial_acceleration_primitives_and_two_analytic_polar_caps as base


def multiply(x,y):
    v,a,b,aa,ab,bb=x;w,c,d,cc,cd,dd=y
    return np.stack((v*w,a*w+v*c,b*w+v*d,aa*w+2*a*c+v*cc,ab*w+a*d+b*c+v*cd,bb*w+2*b*d+v*dd))


def paired_body(B,t,s,u):
    if B.time!=t:
        B.data_at_time=[v(t) for v in B.data];B.time=t
    pos,vel,K,DP,DV=B.data_at_time
    ix=np.clip(np.searchsorted(B.s,s,side='right')-1,0,len(B.s)-2);m=B.mid[ix]
    d=(s-B.s[ix])[:,None,None];dh=(B.s[ix+1]-B.s[ix])[:,None,None]
    a=(B.macro[m+1]-B.macro[m])[:,None,None];z=(s-B.macro[m])[:,None,None]/a
    P=[z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2/a,60*z*(1-z)*(1-2*z)/a**2]
    V=[z**3*(-4+7*z-3*z*z),z*z*(-12+28*z-15*z*z)/a,z*(-24+84*z-60*z*z)/a**2]
    dk=(K[ix+1]-K[ix])/dh
    at=[pos[ix]+d*vel[ix]+.5*d*d*K[ix]+d**3*dk/6,vel[ix]+d*K[ix]+.5*d*d*dk,K[ix]+d*dk]
    for l in range(3):at[l]+=P[l]*DP[m]+V[l]*DV[m]
    expo=B.w[None,:]*np.exp(1j*u[:,None]*B.k[None,:])
    return np.stack([np.einsum('nkc,nk->nc',at[i],expo*(1j*B.k[None,:])**j).real
                     for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])


def paired(X,t,s,u):
    s=np.asarray(s);u=np.asarray(u)
    if s.shape!=u.shape or s.ndim!=1:raise ValueError('one angle per native radial point')
    out=np.zeros((6,len(s),3));theta=(X.pole-abs(s))/X.S
    core=theta>X.inner-1e-12
    if core.any():out[:,core]=paired_body(X.body,t,s[core],u[core])
    for p in X.polar:
        idx=np.flatnonzero((p.side*s>=0)&(theta<X.outer))
        if not len(idx):continue
        h,k,yaw=p.params(t);R=Rotation.from_quat(base.unit(p.quats(t))).as_matrix()@base.rz(k+yaw)
        J=base.cap.spindle_six(X.S,float(h),theta[idx],p.side*u[idx]-k)@R.T;J[0]+=p.C(t)
        J[1]*=p.side;J[2]*=p.side
        q,q1,q2=base.gate((theta[idx]-X.inner)/(X.outer-X.inner));ds=-p.side/(X.S*(X.outer-X.inner))
        diff=out[:,idx]-J
        out[:,idx]=J+base.cap.radial_product(q,q1*ds,q2*ds*ds,diff[:,:,None,:])[:,:,0]
    return out


def principal(J):
    P=J[1:3].transpose(1,2,0);g=P.transpose(0,2,1)@P
    n=base.unit(np.cross(J[2],J[1]))
    b=np.einsum('knc,nc->nk',J[3:],n)
    II=np.stack([b[:,0],b[:,1],b[:,1],b[:,2]],axis=-1).reshape(-1,2,2)
    inv=np.linalg.inv(np.linalg.cholesky(g));vals,ray=np.linalg.eigh(inv@II@inv.transpose(0,2,1))
    return vals,inv.transpose(0,2,1)@ray,P,g,n


def bump_jets(t,s,u,row):
    st,ut,tt,ws,wu,wt,Ls,Lu=row[:8]
    # Product of three finite supports. A smooth angular distance avoids a seam at two pi.
    ds=s-st;du=u-ut;zero=np.zeros_like(s);one=np.ones_like(s)
    shift=np.stack((Ls*ds+Lu*np.sin(du),Ls*one,Lu*np.cos(du),zero,zero,-Lu*np.sin(du)))
    z=1-(ds/ws)**2-2*(1-np.cos(du))/wu**2
    pos=np.maximum(z,0.);q=pos**4;qd=4*pos**3;qdd=12*pos**2
    zs=-2*ds/ws**2;zu=-2*np.sin(du)/wu**2
    win=np.stack([q,qd*zs,qd*zu,qdd*zs**2-2*qd/ws**2,qdd*zs*zu,
                  qdd*zu**2-2*qd*np.cos(du)/wu**2])
    return .5*max(0.,1-((t-tt)/wt)**2)**4*multiply(win,multiply(shift,shift))


def apply(J,t,s,u,rows,coef):
    w=J.copy()
    for r,c in zip(rows,coef):
        if c==0 or abs(t-r[2])>=r[5]:continue
        w+=c*bump_jets(t,s,u,r)[:,:,None]*r[8:11]
    return w


def locate(z,X,count,allow):
    best=[]
    for t,J in zip(z['times'],z['world']):
        v,R,P,g,n=principal(J);a=np.argmax(abs(v),axis=1);idx=np.arange(len(a))
        k=v[idx,a];order=np.argsort(abs(k))[-260:][::-1]
        for i in order:
            s,u=z['s'][i],z['u'][i]
            if X.pole-abs(s)<(X.inner+.025)*X.S:continue
            best.append((abs(k[i]),float(t),float(s),float(u),k[i],g[i]@R[i,:,a[i]],n[i]))
    best.sort(key=lambda b:b[0],reverse=True)
    allr=[]
    for val,t,s,u,k,L,n in best:
        if val<allow and len(allr)>=3:break
        # Select separate material/temporal neighborhoods of real physical bends.
        if any(((s-r[0])/.15)**2+2*(1-np.cos(u-r[1]))/.43**2+((t-r[2])/.26)**2<1. for r in allr):continue
        ws=min(.40,max(.065,X.pole-X.inner*X.S-abs(s))*.94)
        if ws>X.pole-X.inner*X.S-abs(s):ws=.92*(X.pole-X.inner*X.S-abs(s))
        allr.append(np.r_[s,u,t,ws,.63,.48,L,n,k])
        if len(allr)>=count:break
    return np.array(allr)


def bending_rows(J,ss,uu,t,rr,count):
    vals,dirs,P,g,n=principal(J)
    out=[];vs=[]
    for j in [0,1]:
        for sg in [-1,1]:
            k=vals[:,j];ids=np.argsort(sg*k)[-count:];d=dirs[ids,:,j]
            x=J[:,ids];p=P[ids];v=np.einsum('nij,nj->ni',p,d)
            acc=d[:,0,None]**2*x[3]+2*d.prod(axis=1)[:,None]*x[4]+d[:,1,None]**2*x[5]
            gamma=np.linalg.solve(g[ids],np.einsum('nci,nc->ni',p,acc)[...,None])[...,0]
            grad=[]
            for r in rr:
                Z=bump_jets(t,ss[ids],uu[ids],r)
                Zvv=d[:,0]**2*Z[3]+2*d.prod(axis=1)*Z[4]+d[:,1]**2*Z[5]
                Zcov=Zvv-gamma[:,0]*Z[1]-gamma[:,1]*Z[2]
                Zv=d[:,0]*Z[1]+d[:,1]*Z[2]
                grad.append(sg*((n[ids]@r[8:11])*Zcov-2*k[ids]*(v@r[8:11])*Zv))
            out.append(np.array(grad).T);vs.append(sg*k[ids])
    return np.vstack(out),np.concatenate(vs)


def repair(z,rr,coefficient_limit):
    rows=[];vals=[]
    for j,t in zip(z['world'],z['times']):
        A,b=bending_rows(j,z['s'],z['u'],float(t),rr,20)
        rows.append(A);vals.append(b)
    A=np.vstack(rows);v=np.concatenate(vals);m=len(rr)
    res=linprog(np.r_[np.zeros(m),1],A_ub=np.column_stack([A,-np.ones(len(v))]),b_ub=-v,
                bounds=[(-coefficient_limit,coefficient_limit)]*m+[(0,None)],method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return res.x[:-1],dict(rows=len(v),old=float(v.max()),linear_peak=float(res.fun))
