"""Use full two-ended physical Gram, principal curvature and diameter on every free H/r/q step."""
import numpy as np
from c9e73f4a_volterra_physical_fit import Directional,theta,dot
from c9e73f4a_volterra_free import Free

class Physical(Directional):
    def real(self,o):
        r=self.r[:,None];s=self.s;w=self.w;b=self.ds[:,None,None]
        x=(s-.32*s[-1])/(.4*s[-1]);y=np.clip(x,0,1);b2=(60*y*(1-y)*(1-2*y)/(.4*s[-1])**2)[:,None,None]
        # The stored relative position uses a physical length normalization.
        dx=o['ret']*(.25+s[-1]);xl=o['xleft'];X=xl+w*dx
        el=o['OL'][:,:,:,0];er=o['ro'][:,:,:,0];nl=o['OL'][:,:,:,2];nr=o['ro'][:,:,:,2]
        T=o['dt'];U=o['du'];P=(o['h']/r)[:,:,None]*((1-w)*nl+w*nr)+2*b*(er-el)+b2*dx
        V=theta(T)/r[:,:,None]
        ql=self.Ls[2][None]+theta(theta(xl-self.Ls0[None]));xr=o['xright']
        qr=(np.stack([z[5] for z in self.rc])+theta(theta(xr-self.RX)))@o['rot'].T
        Z=(ql+w*(qr-ql))/r[:,:,None]**2
        n=np.cross(T,U);d=dot(n,n);n/=np.sqrt(d[:,:,None]);A,B,C=dot(n,P),dot(n,V),dot(n,Z)
        H=((o['G']+1)*A-2*o['F']*B+(o['E']+1)*C)/(2*d)
        K=abs(H)+np.sqrt(np.maximum(0,H*H-(A*C-B*B)/d))
        return K,2*np.linalg.norm(X,axis=-1),dot(n,X)
    def residual(self,z,weight,with_links=False):
        o=self.build(z,with_links);K,D,S=self.real(o);ix=self.id
        # Punish both genuine physical walls. Interpolation and cap are checked separately.
        v=self.read(o,weight);v=np.r_[v,(.55*np.maximum(0,K[ix]-3.88)).ravel(),(1.5*np.maximum(0.,D[ix]-2.58)).ravel()]
        return v,o,K,D
    def build(self,z,links):
        self.saved=[]
        o=super().build(z,links);o['xleft'],o['xright']=self.saved
        return o
    def shoot(self,*a):
        O,X,D=super().shoot(*a);self.saved.append(X);return O,X,D

def fit(model,nq=64,steps=6,rad=7,cap=4,checkpoint=None):
    free=Free(model,rad,cap);x=np.zeros(free.n);z=np.zeros(model.length);trace=[]
    # Spectral blocks in h remain a true global field even when each finite solve selects only a subspace.
    rng=np.random.default_rng(20261205);damp=.003
    for it in range(steps):
        free.bind(x);f=Physical(model,nq);o=f.build(z,False);op=o['op'];ww=1+.5*np.minimum(3.,op[f.id]/max(1e-6,np.quantile(op,.75)))
        v,o,K,D=f.residual(z,ww);n=len(z);cols=[]
        # Retain all radius and physical cap columns. The h block cycles over all angular and radial scales.
        ids=np.sort(rng.choice(n,min(24,n),False));dirs=np.eye(n)[:,ids]
        if len(trace) and np.linalg.norm(prev)>0:dirs=np.column_stack([dirs,prev/np.linalg.norm(prev)])
        eps=3.e-5
        for col in dirs.T:
            val,*_=f.residual(z+eps*col,ww);cols.append((val-v)/eps)
        for j in range(len(x)):
            a=x.copy();a[j]+=eps;free.bind(a);ff=Physical(model,nq);val,*_=ff.residual(z,ww);cols.append((val-v)/eps)
        J=np.asarray(cols,dtype=np.float64).T;G=J.T@J
        d=np.maximum(np.diag(G),1e-7);deltas=np.linalg.solve(G+np.diag(damp*d+1.e-6),-J.T@v)
        dz=dirs@deltas[:dirs.shape[1]];dx=deltas[dirs.shape[1]:]
        alpha=1/max(1,np.max(abs(dx))/1.3,np.max(abs(dz))/1.5)
        quality=lambda o,K,D:(np.sqrt(np.mean(o['op']**2))+.17*o['op'].max()+.10*np.maximum(0.,K.max()*D.max()-10.))
        old=quality(o,K,D);prev=0*dz;accepted=0.
        for mult in [1.,.6,.3,.15,.06,.02]:
            a=alpha*mult;xx=x+a*dx;zz=z+a*dz
            if np.max(abs(xx[rad:]),initial=0)>7:continue
            free.bind(xx);ff=Physical(model,nq);vn,on,kn,dn=ff.residual(zz,ww)
            if vn@vn<v@v and quality(on,kn,dn)<old*1.005:
                x=xx;z=zz;prev=a*dz;accepted=a;break
        damp=max(.00005,damp*.7) if accepted else damp*4
        trace.append([it,float(op.max()),float(K.max()*D.max()),float(v@v),float(accepted)])
        if checkpoint is not None:checkpoint(it+1,z,x,trace)
    free.bind(x);return z,x,trace
