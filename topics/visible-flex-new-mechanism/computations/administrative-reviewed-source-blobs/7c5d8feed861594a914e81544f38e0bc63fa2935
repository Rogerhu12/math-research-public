"""Positive linear deformations of the entire returned helical position and its ordered moments."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_feasible_cartesian_line_intervals_for_the_two_principal_curvatures_and_ordered_contacts import ParallelPath,ParallelEndpoint
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box


BASIS=np.array([np.diag(v) for v in np.eye(3)]+[
    np.outer(np.eye(3)[i],np.eye(3)[j])+np.outer(np.eye(3)[j],np.eye(3)[i])
    for i,j in ((0,1),(0,2),(1,2))])


def positive(A):
    if not np.isfinite(A).all() or not np.array_equal(A,A.T):return False
    a,b,c,d,e,f=map(Fraction,map(float,(A[0,0],A[1,1],A[2,2],A[0,1],A[0,2],A[1,2])))
    return a>0 and a*b>d*d and a*b*c+2*d*e*f>a*f*f+b*e*e+c*d*d


def blend(knots,t):
    w=np.zeros(len(knots))
    if t<=knots[0]:w[0]=1;return w
    if t>=knots[-1]:w[-1]=1;return w
    i=int(np.searchsorted(knots,t,side='right')-1);u=(t-knots[i])/(knots[i+1]-knots[i])
    if u<=.5:
        w[i+1]=u**3*(10+u*(-15+6*u));w[i]=1-w[i+1]
    else:
        v=1-u;w[i]=v**3*(10+v*(-15+6*v));w[i+1]=1-w[i]
    return w


class PhysicalPath(ParallelPath):
    def source(self,e,h):
        return super().actual(e,h)

    def actual(self,e,h):
        t,phys,Y,ms=self.source(e,h)
        A=np.tensordot(blend(self.knots,phys),self.frames,axes=1)
        return t,phys,Y@A,[v@A for v in ms]


class PhysicalEndpoint(ParallelEndpoint):
    def values(self,label,unused=None):
        start,P=super().values(label)
        return start,[sum(x*Box(float(a)) for x,a in zip(P,col,strict=True)) for col in self.final_frame.T]


def proposals(sh,e,h,row,tau,number):
    _,t,Y0,m0=sh.source(e,h)
    A=np.tensordot(blend(sh.knots,t),sh.frames,axes=1)
    Y=Y0@A;W=sh.mesh.W;T=Y[:,1:3];Z=W@T
    E,U=np.linalg.eigh(Z@Z.swapaxes(1,2))
    G=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G))
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=np.einsum('nid,nd->ni',Y[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    kval,P=np.linalg.eigh(L@II@L.swapaxes(1,2));P=L.swapaxes(1,2)@P
    result=[]
    for j,sg in ((0,-1.),(1,1.)):
        ids=np.argsort(-sg*(E[:,j]-1.))[:number]
        for i in ids:
            v=U[i,:,j]@W[i];v0=v@Y0[i,1:3];v1=v@T[i]
            value=sg*(E[i,j]-1);D=2*sg*((v0@BASIS)@v1)
            result.append((0,value,D))
            if not j:result.append((3,value,D))
    for i in np.argsort(-np.abs(kval).max(axis=1))[:number]:
        correction=Y[i,3:]@np.linalg.solve(G[i],T[i]).T
        B=Y0[i,3:]-correction@Y0[i,1:3]
        for j,k in enumerate(kval[i]):
            v=P[i,:,j];q=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
            d=(q@B@BASIS)@N[i]-2*k*((v@Y0[i,1:3]@BASIS)@(v@T[i]))
            result.append((1,tau*abs(k),tau*np.sign(k)*d))
    lookup=sh.mesh.short.index
    ix={tuple(x):j for j,x in enumerate(sh.mesh.labels)}
    i0,j0=(ix[tuple(x)] for x in row['balls'][1:3])
    for i,j in ((i0,j0),(j0,i0)):
        if (i,j) in sh.mesh.short.same or (j,i) in sh.mesh.short.same:continue
        if (i,j) in lookup:
            z,side=lookup[i,j]
            chords=[(raw[z,0],raw[z,side]) for raw in m0]
        else:
            v=Y0[j,0]-Y0[i,0];chords=[(v,v)]
        for u,f in chords:
            U1=u@A;F1=f@A;den=U1@U1
            if den<=0:continue
            proj=N[i]@F1;sg=np.sign(proj);score=2*tau*abs(proj)/den
            coeff=np.linalg.solve(G[i],T[i]@F1)
            dp=((f-coeff@Y0[i,1:3])@BASIS)@N[i]
            dsq=2*(u@BASIS)@U1
            result.append((2,score,(2*tau*sg*dp-score*dsq)/den))
    return t,result


def direction(shells,seen,keys,knots,frames,peaks,tau,family,trust,change_end,number):
    movable=np.arange(1,len(knots) if change_end else len(knots)-1)
    rows=[];rhs=[];families=[]
    for net,e,h in keys:
        t,items=proposals(shells[net],e,h,seen[net,e,h],tau,number)
        w=blend(knots,t)[movable]
        for f,value,D in items:
            if not np.isfinite(D).all():continue
            rows.append((w[:,None]*D[None,:]).ravel()/peaks[f])
            rhs.append(-value/peaks[f]);families.append(f)
    if not rows:return None,dict(reason='no physical rows')
    d=len(movable)*6;weights=np.array([1.4,.85,.85,.4]);weights[family]+=1.6
    J=np.asarray(rows);epi=-np.eye(4)[families]
    out=linprog(np.r_[np.full(2*d,.0006),weights],
        A_ub=np.c_[J,-J,epi],b_ub=rhs,bounds=[(0.,trust)]*(2*d)+[(0,None)]*4,method='highs')
    info=dict(rows=len(J),variables=d,status=int(out.status),message=out.message,movable_knots=movable.tolist())
    if not out.success:return None,info
    step=np.zeros_like(frames)
    step[movable]=np.einsum('nk,kij->nij',(out.x[:d]-out.x[d:2*d]).reshape(-1,6),BASIS)
    info['predicted']=out.x[-4:].tolist()
    return step,info
