"""Integrate trial Hodge stresses and area on actual rational torus patches."""
import numpy as np
from scipy.linalg import expm
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body
import r940_construct_two_degree_one_periodic_quartic_dirichlet_trials_on_all_exact_quintic_patches_of_the_certified_torus as old


def basis():
    b=np.zeros((5,3,3))
    b[0]=np.diag([1,-1,0])/np.sqrt(2);b[1]=np.diag([1,1,-2])/np.sqrt(6)
    for k,(i,j) in enumerate(((0,1),(0,2),(1,2))):
        b[k+2,i,j]=b[k+2,j,i]=1/np.sqrt(2)
    return b


def densities(control,trial,den,gauss=8):
    n,m=trial.shape[:2]
    x,w=np.polynomial.legendre.leggauss(gauss);x=(1+x)/2;w=w/2
    b4,b5=old.bern(4,x),old.bern(5,x)
    def sample(p,B,C):
        return np.einsum('ai,xijd,bj->xabd',B,p,C,optimize=True)
    charts=trial.reshape(-1,6,6,2).astype(float)/den
    charts[:,:,:,0]+=np.arange(6)[None,:,None]/(5*n)
    charts[:,:,:,1]+=np.arange(6)[None,None,:]/(5*m)
    norms=[];psi=[];mass=[]
    for start in range(0,len(control),36):
        p=control[start:start+36].astype(float)/body.D
        u=charts[start:start+len(p)]
        a=sample(5*np.diff(p,axis=1),b4,b5);b=sample(5*np.diff(p,axis=2),b5,b4)
        du=sample(5*np.diff(u,axis=1),b4,b5);dv=sample(5*np.diff(u,axis=2),b5,b4)
        cross=np.cross(a,b);area=np.linalg.norm(cross,axis=-1)
        weight=(w[:,None]*w[None,:])[None,:,:]*area
        v=(du[:,:,:,:,None]*b[:,:,:,None,:]-dv[:,:,:,:,None]*a[:,:,:,None,:])/area[:,:,:,None,None]
        norms.append((cross/area[:,:,:,None]).reshape(-1,3))
        psi.append(v.reshape(-1,2,3));mass.append(weight.ravel())
    return np.concatenate(norms),np.concatenate(psi),np.concatenate(mass)


def quantities(data):
    n,v,mass=data;B=basis()
    M=np.einsum('p,pia,pja->ij',mass,v,v,optimize=True)
    area=mass.sum()
    c=np.array([np.einsum('pi,ij,pj->p',n,b,n,optimize=True) for b in B])
    da=-np.einsum('kp,p->k',c,mass)/area
    dM=[]
    for k,b in enumerate(B):
        dM.append(2*np.einsum('p,pia,ab,pjb->ij',mass,v,b,v,optimize=True)
            +np.einsum('p,pia,pja->ij',mass*c[k],v,v,optimize=True))
    return area,M,np.array(dM),da


def transformed(data,L):
    n,v,mass=data
    A=expm(L);P=A@A
    q=np.linalg.norm(n@expm(-L),axis=-1)
    M=np.einsum('p,pia,ab,pjb->ij',mass/q,v,P,v,optimize=True)
    return mass@q,M


def periods(M,dM=None):
    det=np.linalg.det(M);H=M/np.sqrt(det)
    z=np.array([np.log(H[0,0]),H[0,1]])
    if dM is None:return z
    A=np.linalg.inv(M);res=[]
    for v in dM:
        t=.5*np.trace(A@v)
        res.append([v[0,0]/M[0,0]-t,(v[0,1]-t*M[0,1])/np.sqrt(det)])
    return z,np.array(res).T
