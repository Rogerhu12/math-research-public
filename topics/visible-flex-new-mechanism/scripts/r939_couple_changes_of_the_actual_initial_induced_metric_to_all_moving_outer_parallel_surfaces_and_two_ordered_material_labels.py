"""Compose an ordered physical outer graph with a compact, explicitly bounded diffeomorphism of its two material coordinates."""
import numpy as np
import r939_differentiate_the_complete_center_support_and_physical_bearing_envelopes_in_the_true_material_metric_of_a_widening_bridge as var

def material(x,u,c):
    x=np.asarray(x).ravel();u=np.asarray(u).ravel();d=.964
    v=np.clip((x-.018)/d,0.,1.);ok=(v>0)&(v<1)
    # Explicit polynomial rather than absolute values of endpoint cuts; the extension by zero is C2.
    P=np.polynomial.Polynomial
    f=64*P([0,1,-1])**3;A=np.zeros((2,6,len(x)))
    A[0,0]=x;A[1,0]=u;A[0,1]=1;A[1,2]=1
    idx=0;dguard=np.zeros(2)
    for j in range(3):
        f0=f*P([-1,2])**j
        for m in (0,2,4):
            for a in (0,1):
                if a==0:G,G1=np.cos(m*u),-m*np.sin(m*u)
                elif m==0:G,G1=np.ones_like(u),np.zeros_like(u)
                else:G,G1=np.sin(m*u),m*np.cos(m*u)
                G2=-m*m*G
                V,V1,V2=[np.where(ok,f0.deriv(i)(v)/d**i,0.) for i in range(3)]
                A[a]+=c[idx]*np.stack((V*G,V1*G,V*G1,V2*G,V1*G1,V*G2))
                dguard[a]+=abs(c[idx])*((12+2*j)/d+m);idx+=1
    if max(dguard)>=.9:raise ArithmeticError('A material chart exceeds its global derivative guard')
    return A,float(1-max(dguard))

def pull(W,A):
    d=W.shape[1:-1];Y=W.reshape(6,-1,3);x,u=A
    def grad(i):return Y[1]*x[i,:,None]+Y[2]*u[i,:,None]
    def hess(i,j,k):
        return grad(k)+Y[3]*(x[i]*x[j])[:,None]+Y[4]*(x[i]*u[j]+u[i]*x[j])[:,None]+Y[5]*(u[i]*u[j])[:,None]
    return np.stack((Y[0],grad(1),grad(2),hess(1,1,3),hess(1,2,4),hess(2,2,5))).reshape((6,)+d+(3,))

def state(W,bridge,r,x,u):
    C=var.radial_controls(bridge.B);world=var.support_variations(W,r,bridge,C)
    labels,meta=var.angular_material(W,x,u);cols=np.concatenate((world,labels),axis=-1)
    return C,meta,var.physical_gram(W,cols)

def spectral_rows(G0,W0,Gi,Wi,shape_size,i,frames):
    B=np.linalg.inv(np.linalg.cholesky(G0))
    eigen,O=np.linalg.eigh(B@Gi@B.transpose(0,2,1))
    V=B.transpose(0,2,1)@O
    n,d=eigen.shape;size=Wi.shape[-1];rows=np.zeros((n,d,frames,size))
    f0=np.einsum('nap,nabd,nbp->npd',V,W0,V,optimize=True)
    fi=np.einsum('nap,nabd,nbp->npd',V,Wi,V,optimize=True)
    rows[:,:,0]=-f0;rows[:,:,i]=fi/eigen[:,:,None]
    log=np.log(np.maximum(1.e-14,eigen))
    return log,rows.reshape(n*d,frames*size)
