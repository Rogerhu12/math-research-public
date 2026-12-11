"""Finite shared-metric windows using the actual full angular mean of a closed Hu world."""
import math

import clarabel
import numpy as np
from scipy import sparse


def cone_for_squared_norm(constant,linear,value,jacobian):
    # A(c)>=||Y(c)||² iff ||(2Y(c),A(c)-1)||<=A(c)+1.
    a=float(constant);b=np.asarray(linear)
    return np.r_[a+1,2*np.ravel(value),a-1],np.vstack((b,2*jacobian,b))


def gram_rows(on,fit,c,keep,eps,contacts,x,b):
    p=fit.pack;_,U,V,_,_,_=x;_,dU,dV,_,_,_=b
    na=fit.na;n=int(np.sum(keep));R=np.sqrt(p.E)
    U=U/R[:,None];V=V/p.r[:,None]
    dU=dU/R[:,None,None];dV=dV/p.r[:,None,None]
    # The material angle dependence has absolute frequency <=7 in Cartesian components.
    # A 16-point or finer equiangular quadrature integrates its squared norm exactly.
    if na<=14:raise ValueError('An angular Nyquist alias would change the shared metric')
    grouped={}
    def packed(values):
        freq=np.fft.rfft(values,axis=0)/na
        shape=(-1,n) if values.ndim==3 else (-1,)
        return np.concatenate([freq[0].real.reshape(shape),math.sqrt(2)*freq[1:8].real.reshape(shape),
                               math.sqrt(2)*freq[1:8].imag.reshape(shape)],axis=0)
    for i,v,kind in contacts:
        if kind!='gram':continue
        row=i//na
        if row not in grouped:
            lo=row*na;sl=slice(lo,lo+na)
            grouped[row]=[packed(q[sl]) for q in (U,V,dU,dV)]
        yu,yv,ju,jv=grouped[row];Y=v[0]*yu+v[1]*yv;J=v[0]*ju+v[1]*jv
        mean=float(Y@Y);dmean=2*Y@J
        t=v[0]*U[i]+v[1]*V[i];dt=v[0]*dU[i]+v[1]*dV[i]
        on(*cone_for_squared_norm((1+eps)*mean,(1+eps)*dmean,t,dt))
        factor=math.sqrt(1-eps)
        on(*cone_for_squared_norm(float(t@t),2*t@dt,factor*Y,factor*J))


def angular_contacts(hard,fit,c,bank,extra=10):
    X,T,G,*_=hard.eigen_data(fit,c)
    gr=G.reshape(fit.nr,fit.na,2,2);m=gr.mean(axis=1)
    ev,V=np.linalg.eigh(m);iv=(V/np.sqrt(ev)[:,None,:])@V.transpose(0,2,1)
    lam,D=np.linalg.eigh(iv[:,None]@gr@iv[:,None])
    physical=iv[:,None]@D
    physical/=np.maximum(1e-15,np.linalg.norm(physical,axis=2,keepdims=True))
    for j in (0,1):
        scores=np.abs(lam[:,:,j]-1)
        ids=set(np.argsort(scores.ravel())[-extra:].tolist())
        ids.update((np.arange(fit.nr)*fit.na+np.argmax(scores,axis=1)).tolist())
        for i in ids:
            bank.add(i,physical[i//fit.na,i%fit.na,:,j],'gram')


def physical_step(hard,fit,c,bank,eps,trust,gradient):
    p=fit.pack
    x,b=p.world(c,True);keep=np.arange(len(c))!=len(c)-3
    b=b[:,:,:,keep];n=int(keep.sum());X,U,V,L,M,Q=x;bX,bU,bV,bL,bM,bQ=b
    vec=[];mats=[];cones=[]
    def add(v,B,soc=True):
        v=np.atleast_1d(v);vec.append(v);mats.append(-np.atleast_2d(B))
        cones.append(clarabel.SecondOrderConeT(len(v)) if soc else clarabel.NonnegativeConeT(len(v)))
    add(np.full(n,trust),np.eye(n),False);add(np.full(n,trust),-np.eye(n),False)
    gram_rows(add,fit,c,keep,eps,list(bank.data.values()),x,b)
    seen=set()
    for i,v,kind in bank.data.values():
        a=v[0]/math.sqrt(p.E[i]);d=v[1]/p.r[i];t=a*U[i]+d*V[i];dt=a*bU[i]+d*bV[i]
        if kind=='focal':
            aa=a*a*L[i]+2*a*d*M[i]+d*d*Q[i];daa=a*a*bL[i]+2*a*d*bM[i]+d*d*bQ[i]
            rows=np.stack((U[i],V[i]));ga=np.linalg.solve(rows@rows.T,rows@aa)
            vv=aa-ga@rows;dd=daa-ga[0]*bU[i]-ga[1]*bV[i]
            add(np.r_[t@t,.29*vv],np.vstack((2*t@dt,.29*dd)))
        if i in seen:continue
        seen.add(i)
        J=np.stack((U[i]/math.sqrt(p.E[i]),V[i]/p.r[i]))[:,:2];A,_,B=np.linalg.svd(J);O=(A@B).T
        E=np.stack((bU[i,:2]/math.sqrt(p.E[i]),bV[i,:2]/p.r[i]))
        E=np.einsum('abk,bc->ack',E,O);J=J@O
        add([J.trace()-.07,J[0,0]-J[1,1],J[0,1]+J[1,0]],
            np.stack((E[0,0]+E[1,1],E[0,0]-E[1,1],E[0,1]+E[1,0])))
        add(np.r_[1.06,X[i,:2]],np.vstack((np.zeros(n),bX[i,:2])))
        add([.02-X[i,2],X[i,2]+.705],np.stack((-bX[i,2],bX[i,2])),False)
    solver=clarabel.DefaultSettings();solver.verbose=False;solver.max_iter=100
    solver.tol_feas=2e-9;solver.tol_gap_abs=2e-9;solver.tol_gap_rel=2e-9
    so=clarabel.DefaultSolver(sparse.eye(n,format='csc')*.025/trust,-gradient[keep],
              sparse.csc_matrix(np.vstack(mats)),np.concatenate(vec),cones,solver).solve()
    if str(so.status) not in ('Solved','AlmostSolved'):return None,str(so.status)
    d=np.zeros_like(c);d[keep]=so.x
    return d,str(so.status)
