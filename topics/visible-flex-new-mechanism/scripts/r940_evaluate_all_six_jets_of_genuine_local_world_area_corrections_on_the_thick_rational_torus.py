"""Actual six spatial jets of compactly varying world dilations and normal translations."""
from pathlib import Path
from types import ModuleType
import ast
import hashlib
import math
import sys
import numpy as np
from scipy.linalg import expm
from scipy.spatial import ConvexHull,distance,cKDTree
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body

OLD='r940_price_the_intrinsic_periods_and_normalize_the_area_of_the_five_step_torus_before_relabeling_it'
def load_harmonic():
    raw=Path('scripts',OLD+'.py').read_bytes()
    if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!='6b5d1b4d449457627d716e263481f4d1e70d049f':raise ValueError('changed periodic derivative source')
    module=ModuleType(OLD);module.np=np
    tree=ast.parse(raw)
    tree.body=[v for v in tree.body if isinstance(v,ast.FunctionDef) and v.name in ('gradient','minusdiv','waves')]
    exec(compile(tree,OLD,'exec'),module.__dict__);sys.modules[OLD]=module
    import r940_differentiate_all_marked_harmonic_torus_area_moments_with_two_periodic_poisson_solutions_on_the_actual_closed_shape as pressure
    return pressure

harmonic=load_harmonic()
D_MAX=9.4815804;R=D_MAX/10
ANCHORS=np.array([[36/96,8/32],[84/96,8/32]])
TARGET_AREA=233.334319


def grid(n,m):
    s,t=np.meshgrid(np.arange(n)/n+1/8,np.arange(m)/m,indexing='ij')
    return np.stack((s,t),axis=-1)


def unit(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1.e-30)


def spin(W):
    return unit(np.cross(W[...,1,:],W[...,2,:]))


def basis(n,x):
    return np.stack([math.comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)],axis=-1)


def evaluate(P,coords):
    dims=coords.shape[:-1]
    z=(coords.reshape(-1,2)%1)*[96,32]
    i=np.floor(z).astype(int);z-=i
    p=P[i[:,0]%96,i[:,1]%32].astype(float)/body.D
    W=[]
    for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        net=np.diff(np.diff(p,n=a,axis=1),n=b,axis=2)
        v=np.einsum('pi,pijd,pj->pd',basis(5-a,z[:,0]),net,basis(5-b,z[:,1]),optimize=True)
        W.append(v*((1,5,20)[a]*(1,5,20)[b]*96**a*32**b))
    return np.stack(W,axis=1).reshape(*dims,6,3)


class Body:
    def __init__(self):
        f=next(Path('saved-registered-inputs').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
        z=next(Path('world-correction').rglob('actual-area-normalized-affine-torus-controls-and-hodge-trials.npz'))
        self.J=np.load(f)['J'];self.parent=np.load(z)['true_initial_chord_directions']
        self.b=np.zeros((5,3,3));self.b[0]=np.diag([1,-1,0])/np.sqrt(2);self.b[1]=np.diag([1,1,-2])/np.sqrt(6)
        for j,(a,b) in enumerate(((0,1),(0,2),(1,2))):self.b[j+2,a,b]=self.b[j+2,b,a]=1/np.sqrt(2)
        s,u=np.meshgrid((np.arange(8)+.5)/8,(np.arange(4)+.5)/4,indexing='ij')
        self.anchor=np.stack((s,u),axis=-1).reshape(-1,2)
        self.nd=2*len(self.anchor)+1

    def phase(self,h):
        t=np.clip(h,0,1)*47;j=min(46,int(t));a=t-j
        P=(1-a)*body.control(self.J[j])+a*body.control(self.J[j+1])
        center=evaluate(P,self.anchor)
        w=np.array([np.interp(h,np.linspace(0,1,len(self.parent)),z) for z in self.parent.T])
        aff=expm(np.einsum('k,kij->ij',w*1e-6,self.b))-np.eye(3)
        return P,center[:,0],spin(center),aff

    def jets(self,phase,coords):
        P,C,N,A=phase;W=evaluate(P,coords).reshape(-1,6,3)
        V=np.zeros((len(W),6,3,self.nd))
        V[:,:,:,-1]=W@A.T
        for i,(c,n) in enumerate(zip(C,N)):
            y=W[:,0]-c
            width=1.65
            g=np.exp(-np.sum(y*y,axis=1)/(2*width**2));g1=[]
            for a in (1,2):g1.append(-g*np.sum(y*W[:,a],axis=1)/width**2)
            V[:,0,:,2*i]=g[:,None]*n
            V[:,0,:,2*i+1]=g[:,None]*y
            for k in range(2):
                V[:,k+1,:,2*i]=g1[k][:,None]*n
                V[:,k+1,:,2*i+1]=g1[k][:,None]*y+g[:,None]*W[:,1+k]
            for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
                aa=W[:,1+a];bb=W[:,1+b];ab=W[:,3+k]
                gab=g*(np.sum(y*aa,axis=1)*np.sum(y*bb,axis=1)/width**4
                       -(np.sum(aa*bb,axis=1)+np.sum(y*ab,axis=1))/width**2)
                V[:,3+k,:,2*i]=gab[:,None]*n
                V[:,3+k,:,2*i+1]=gab[:,None]*y+g1[a][:,None]*bb+g1[b][:,None]*aa+g[:,None]*ab
        return W,V


def normalize(W,V,derivative=False):
    T=W[:,1:3];G=T@T.swapaxes(-1,-2);rho=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    area=rho.mean();s=math.sqrt(TARGET_AREA/area)
    if not derivative:return s*W,s
    inv=np.linalg.inv(G);v=V[:,1:3]
    dlog=-.5*np.einsum('p,pij,pia,pjak->k',rho,inv,T,v,optimize=True)/rho.sum()
    return s*W,s*(V+W[:,:,:,None]*dlog),s


def geometry(W,allpairs=False):
    T=W[:,1:3];G=T@T.swapaxes(-1,-2);N=spin(W)
    E=np.einsum('pid,pd->pi',W[:,3:],N)
    II=E[:,[0,1,1,2]].reshape(-1,2,2)
    S=np.linalg.solve(G,II);hh=np.trace(S,axis1=1,axis2=2)/2
    z=np.sqrt(np.maximum(hh**2-np.linalg.det(S),0));K=np.stack((hh-z,hh+z),axis=1)
    i,j=cKDTree(W[:,0]).query_pairs(4.02,output_type='ndarray').T
    d=W[i,0]-W[j,0];ll=np.sum(d*d,axis=1)
    qa=np.sum(d*N[i],axis=1);qb=np.sum(d*N[j],axis=1)
    o=ll/np.maximum(2*np.maximum(abs(qa),abs(qb)),1e-30)
    cross=ll/(np.sqrt((qa+qb)**2+ll*np.sum((N[i]-N[j])**2,axis=1))+abs(qa+qb)+1e-30)
    F=1/np.max(abs(K),axis=1)
    ids=np.unique(np.r_[np.argsort(F)[:55],np.argsort(-K[:,1])[:5],np.argsort(K[:,0])[:5]])
    pairs=np.unique(np.r_[np.argsort(o)[:45],np.argsort(cross)[:45]])
    result=dict(focal=float(F.min()),ordinary=float(o.min()),opposite=float(cross.min()))
    return result,(ids,i[pairs],j[pairs])


def diameter(W):
    p=W[:,0];h=ConvexHull(p).vertices;d=distance.squareform(distance.pdist(p[h]))
    i,j=np.unravel_index(d.argmax(),d.shape)
    return float(d[i,j]),[int(h[i]),int(h[j])]
