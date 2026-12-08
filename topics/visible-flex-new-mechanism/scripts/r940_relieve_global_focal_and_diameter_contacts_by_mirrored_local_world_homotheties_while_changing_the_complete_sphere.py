"""Registered whole-world vertical fields plus compact physical homotheties and translations at active tube feet."""
from itertools import product
import numpy as np
from scipy.spatial import cKDTree
from ray_graph_world import source_frame, geodesic, spectrum
from resolved_vertical_variation import Slopes
from tilted_height_world import pack


def make_sites(P,d):
    x=abs(source_frame(P)[0]);z=spectrum(P,d);families=Slopes();sites=[]
    def choose(i,kind):
        c=x[i].copy()
        b=min(.96,.86*(c[1]-1.08),.74*(np.hypot(c[0],c[2])-.065))
        if b<.36:return False
        for axis in (0,2):
            if c[axis]<.15*b:c[axis]=0.
        if any(np.linalg.norm(c-v['center'])<.50*min(b,v['radius']) for v in sites):return False
        sites.append(dict(center=c,radius=b,reason=kind))
        return True
    # Include both determinant and diameter banks, and sample the independent upper and shoulder belts.
    for k in (2,3,5,4):
        m=0
        for i in np.argsort(z[:,k])[:15000:12]:
            m+=choose(i,k)
            if m>=4:break
    for lo,hi in ((1.8,2.5),(2.5,3.1),(3.1,3.8)):
        ids=np.flatnonzero((x[:,1]>lo)&(x[:,1]<hi)&(np.hypot(x[:,0],x[:,2])>1.))
        if len(ids):
            slack=np.min(z[ids][:,[2,3,5]],axis=1)
            m=0
            for j in np.argsort(-slack)[::max(1,len(ids)//300)]:
                m+=choose(ids[j],6)
                if m==2:break
    return sites


class DilationAndHeight:
    def __init__(self,sites):
        self.slopes=Slopes()
        self.sites=sites;self.n=self.slopes.n+2*len(sites)
        self.orbits=[]
        for site in sites:
            C=site['center']
            self.orbits.append(np.unique(np.asarray(list(product((-1.,1.),repeat=3)))*C,axis=0))
    @staticmethod
    def cutoff(q,B):
        a=.26*B;den=B*B-a*a
        u=np.clip((np.einsum('ni,ni->n',q,q)-a*a)/den,0,1)
        value=1-u**3*(10+u*(-15+6*u))
        d=-30*u*u*(1-u)**2/den;dd=-60*u*(1-u)*(1-2*u)/den**2
        return value,2*d[:,None]*q,2*d,4*dd
    def gradient(self,X,loads):
        # loads include the two Jacobian factors from the metric variation.
        grad=np.zeros((loads.shape[1],self.n))
        chunk=18000
        for b in range(0,len(X),chunk):
            sl=slice(b,b+chunk)
            grad[:,:self.slopes.n]+=loads[sl,:,1,1].T@self.slopes.basis(X[sl,1])[1]
        tree=cKDTree(X)
        for j,(site,orbit) in enumerate(zip(self.sites,self.orbits)):
            radius=site['radius'];offset=self.slopes.n+2*j
            for C in orbit:
                ids=np.asarray(tree.query_ball_point(C,radius),int)
                if not len(ids):continue
                q=X[ids]-C;psi,g,_,_=self.cutoff(q,radius);T=-C/np.linalg.norm(C);M=loads[ids]
                grad[:,offset]+=psi@np.trace(M,axis1=2,axis2=3)+np.einsum('ni,npij,nj->p',g,M,q)
                grad[:,offset+1]+=np.einsum('ni,npij,j->p',g,M,T)
        return grad
    def field(self,X,D,c,S=None):
        # All columns use the unperturbed world X and its genuine material jets; the step is affine.
        out=X.copy();first=D.copy();sec=None if S is None else S.copy()
        h=self.slopes.n;y=X[:,1];b,bp,bpp=self.slopes.basis(y)
        wc=c[:h];v=b@wc;p=bp@wc;a=bpp@wc
        out[:,1]+=v;first[:,:,1]+=D[:,:,1]*p[:,None]
        pairs=((0,0,0),(0,1,1),(1,1,2))
        if sec is not None:
            for i,j,k in pairs:sec[:,k,1]+=p*S[:,k,1]+a*D[:,i,1]*D[:,j,1]
        for j,(site,orbit) in enumerate(zip(self.sites,self.orbits)):
            scale,translation=c[h+2*j:h+2*j+2];R=site['radius']
            if scale==0 and translation==0:continue
            for C in orbit:
                q=X-C;ids=np.flatnonzero(np.einsum('ni,ni->n',q,q)<R*R)
                if not len(ids):continue
                q=q[ids];psi,gr,d2,d4=self.cutoff(q,R)
                vec=scale*q-translation*C/np.linalg.norm(C)
                e=D[ids];gi=(e@gr[:,:,None])[:,:,0]
                out[ids]+=psi[:,None]*vec
                first[ids]+=scale*psi[:,None,None]*e+gi[:,:,None]*vec[:,None]
                if sec is not None:
                    for i,ii,k in pairs:
                        Si=S[ids,k]
                        psi2=np.sum(Si*gr,axis=1)+d2*np.sum(e[:,i]*e[:,ii],axis=1)
                        psi2+=d4*np.sum(e[:,i]*q,axis=1)*np.sum(e[:,ii]*q,axis=1)
                        sec[ids,k]+=scale*(psi[:,None]*Si+gi[:,i,None]*e[:,ii]+gi[:,ii,None]*e[:,i])+psi2[:,None]*vec
        return out,first,sec
    def packed(self,P,c):
        W=geodesic(P);X,D,S=self.field(W[:,0],W[:,1:3],c,W[:,3:])
        return pack(np.concatenate((X[:,None],D,S),axis=1))
    def level(self,lv,c):
        X,D,_=self.field(lv['X'],lv['D'],c)
        ar=np.linalg.norm(np.cross(D[:,0],D[:,1]),axis=1);G=D@D.transpose(0,2,1)
        if min(ar)<=0:raise ArithmeticError('physical material rank')
        return dict(lv,X=X,D=D,A=ar[:,None,None]*np.linalg.inv(G),area=ar)
    def derivative_bound(self,c):
        # Disjoint sign copies may overlap near coordinate mirror planes. Count them conservatively.
        n=self.slopes.n;bound=np.dot(abs(c[:n]),1.875/np.diff(self.slopes.edges,axis=1)[:,0])
        for j,(site,orbit) in enumerate(zip(self.sites,self.orbits)):
            R=site['radius'];A,B=abs(c[n+2*j:n+2*j+2]);w=3.75/(1-.26**2)
            # A point cannot be in opposite-coordinate copies separated by >=2R.
            C=site['center'];multiplicity=2**int(np.sum((C>0)&(C<R)))
            bound+=multiplicity*(A*(1+w)+B*w/R)
        return bound
