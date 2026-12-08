"""Direct geometric load of a complete marked SPD field at actual inverse harmonic positions."""
import numpy as np
from free_harmonic_density import back
from soft_marks import stress_from_chart


def stress(sample, M):
    """Apply the cotangent dJ/dG(z)=M to the full physical shape and chart translations."""
    ph=sample.phase;Kinv=sample.Kinv;Tz=sample.registered_tangents
    V=(M+M.swapaxes(1,2))@Tz
    pulled=Kinv@V
    f=sample.scale*pulled
    dK=-Tz@pulled.swapaxes(1,2)
    W=sample.Wraw@sample.L.T
    H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    Hc=sample.b.jets(sample.chart)[:,[3,4,4,5]].reshape(-1,2,2,2)
    spatial=np.einsum('pai,paqi->pq',f,H)+np.einsum('pia,paqi->pq',dK,Hc)
    pin=-np.einsum('pqi,pq->pi',Kinv,spatial)
    g,m=sample.samples.pull_load(f,sample.L,sample.Wraw[:,1:3])
    g+=np.einsum('hij,ij->h',sample.dL,m)
    o=sample.o;N=o.density.size
    fa=o.density[...,None,None]*(o.inverse@o.T)/(o.density.mean()*N)
    g-=.5*np.sum(V*Tz)*ph.deriv(fa,sample.L,sample.dL,sample.T)
    load=sample.b.b[0].T@pin
    for a in range(2):load+=sample.b.b[1+a].T@dK[:,:,a]
    rhs=back(load.reshape(*ph.sh,2),ph.sh)*N
    g+=ph.deriv(2*stress_from_chart(o,rhs)@o.T/N,sample.L,sample.dL,sample.T)
    return np.r_[g,pin.sum(0)]


def normalized(sample):
    H=sample.phase.ref.H;Q=np.linalg.cholesky(H/np.sqrt(np.linalg.det(H)))
    G=sample.worldG;det=np.sqrt(np.linalg.det(G));S=(Q.T@G@Q)/det[:,None,None]
    return Q,det,S


def shear(sample):
    _,_,S=normalized(sample)
    return np.c_[.5*(S[:,0,0]-S[:,1,1]),S[:,0,1]]


def components_load(sample,weights):
    Q,d,S=normalized(sample)
    wa,wb=weights[:,1],weights[:,2]
    V=np.empty_like(S);V[:,0,0]=wa/2;V[:,1,1]=-wa/2;V[:,0,1]=V[:,1,0]=wb/2
    inverse=np.linalg.inv(sample.worldG)
    M=(Q@V@Q.T)/d[:,None,None]+.5*(weights[:,0]-(V*S).sum((1,2)))[:,None,None]*inverse
    return stress(sample,M)
