"""Compose whole-sphere equivariant physical diffeomorphisms while keeping the waist fixed."""
import numpy as np
from mirrored_contact_homotheties import DilationAndHeight


class ComposedWorld(DilationAndHeight):
    def field(self,X,D,c,S=None):
        # Apply the axial height once, followed by each mirror orbit in the declared order.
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
            # The members of one reflection orbit use the same input. Different orbits compose.
            X,D,S=out,first,sec
            out=X.copy();first=D.copy();sec=None if S is None else S.copy()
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

    def minimum_invertibility(self,c):
        """Global degree and lower Lipschitz test for each constituent before composition."""
        n=self.slopes.n
        # Monotone height derivative is even; the smoothstep slopes are nonnegative.
        # The absolute majorant below also covers overlapping transitions.
        axial=1.-np.dot(abs(c[:n]),1.875/np.diff(self.slopes.edges,axis=1)[:,0])
        margins=[axial]
        w=3.75/(1-.26**2)
        for j,site in enumerate(self.sites):
            a,b=abs(c[n+2*j:n+2*j+2]);R=site['radius'];C=site['center']
            multiplicity=2**int(np.sum((C>0)&(C<R)))
            margins.append(1.-multiplicity*(a*(1+w)+b*w/R))
        return np.asarray(margins)
