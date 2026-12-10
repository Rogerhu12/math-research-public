"""Prescribe the actual scalar mean curvature on a radial disk domain. Integrate
both Codazzi equations without dividing by either principal form component.
Boundary compensation uses the two signed Fourier moments of a single real h_j.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson,simpson
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from glancing_spindle_bvp import System,cut,dot,norm,fit_pose
from spindle_low_p import tilt

def cum(y,x):
    return cumulative_simpson(y,x=x,axis=0,initial=0.)

class Mean:
    def __init__(self,word,n,Q,J,L,calibration=None,system=None):
        self.S=S=System(word,n,Q,J,2) if system is None else system
        r=S.r;p=S.p[:,0];self.x=x=cum(1/(p*r),r);u=(r-1)/(r[-1]-1);self.J=J;self.L=L
        e,b,sc,R,top,cone=word;self.word=word
        self.j=js=np.arange(-J,J+1);self.anyjs=np.abs(js)
        F=np.exp(1j*js[:,None]*S.q);self.F=F
        k=1/np.sin(e)
        self.inner=np.maximum(0.,np.minimum(1.,(r-1-.003)/.032))
        flatwin=np.array([1-cut(v) for v in self.inner])
        outside=np.maximum(0.,np.minimum(1.,(u-.008)/.038))
        cuff=np.maximum(0.,np.minimum(1.,(.94-u)/.07))
        env=np.array([cut(v)*cut(w) for v,w in zip(outside,cuff)])
        self.radial=env[:,None]*np.polynomial.legendre.legvander(2*u-1,L-1)
        self.shapes=env[:,None]*np.exp(-((u[:,None]-np.array([.12,.27,.47,.68,.83])[None,:])/.095)**2)
        self.Hbase=-.5*(S.t[:,0]/r+S.tp[:,0])
        self.Abase=.25*(-S.tp[:,0]+S.t[:,0]/r)
        Hs=np.zeros((n,2*J+1))
        for k0,rv in enumerate(r):
            ellang=np.arcsin(min(np.sin(e+.045),rv/k))
            nr,mr,lr,*_=S.src(ellang)
            Hs[k0]=np.real(np.exp(-1j*js[:,None]*S.q)@((nr+lr)/2))/Q
        self.h0=Hs*flatwin[:,None];self.h0[:,J]-=flatwin*self.Hbase
        nr,mr,lr,*_=S.sp0;target=F.conj()@((lr-nr-2j*mr)/4)/Q
        self.target=target.real.copy();self.target[J]-=self.Abase[0]
        self.mu=r[:,None]**2*np.exp(-x[:,None]*js)
        self.ker=self.mu*(js[None,:]-p[:,None])
        self.hard= -self.mu[0]*(self.target-self.h0[0]/2)
        if calibration is None:
            self.coe=[]
            for j in range(J+1):
                idx=[J] if j==0 else [J+j,J-j]
                mat=simpson(self.ker[:,idx,None]*self.shapes[:,None,:],x=x,axis=0)
                bias=self.hard[idx]-simpson(self.ker[:,idx]*self.h0[:,idx],x=x,axis=0)
                jac=-simpson(self.ker[:,idx,None]*self.radial[:,None,:],x=x,axis=0)
                normmat=np.linalg.norm(mat,axis=1)
                inv=np.linalg.pinv(mat/normmat[:,None],rcond=1e-13)/normmat[None,:]
                self.coe.append((inv@bias,inv@jac,np.linalg.svd(mat/normmat[:,None],compute_uv=False)))
        else:self.coe=calibration
        self.H=self.h0.copy();self.B=[]
        for j,(a,A,sing) in enumerate(self.coe):
            idx=[J] if j==0 else [J+j,J-j]
            self.H[:,idx]+= (self.shapes@a)[:,None]
            self.B.append(self.radial+self.shapes@A)
        self.targetMount=(tilt(1.349999999999997).T,np.array([-.43641289372105174,0.,3.1904333670668286-(.6439345073993352*(1+np.pi/40))]))
        self.K=S.t*S.tp/S.r[:,None]

    def fields(self,c):
        S=self.S;j=self.J
        h=self.H.copy()
        for i,v in enumerate(c.reshape(j+1,self.L)):
            idx=[j] if not i else [j-i,j+i];h[:,idx]+=(self.B[i]@v)[:,None]
        y=self.ker*h
        # Propagate each Fourier sign in the numerically stable direction.
        C=np.empty_like(h)
        k=self.J
        pred=cum(y[:,:k],self.x)
        C[:,:k]=(pred-self.hard[None,:k])/self.mu[:,:k]
        backward=cum(y[::-1,k:],-self.x[::-1])[::-1]
        C[:,k:]=-backward/self.mu[:,k:]
        # Directed compensation leaves a finite quadrature remainder. Smoothly
        # kill that actual remainder across the last pre-cuff interval and
        # retain its derivative in both full unprojected Codazzi audits.
        u=(self.S.r-1)/(self.S.r[-1]-1)
        close=np.array([1-cut((v-.935)/.025) for v in u])
        C[:,:k]*=close[:,None]
        a=C+h/2;H=(h@self.F).real+self.Hbase[:,None]
        A=a@self.F+self.Abase[:,None]
        return H+2*A.real,-2*A.imag,H-2*A.real,H,A,a
    def residual(self,c):
        l,m,n,H,A,a=self.fields(c)
        form=np.abs(H)+2*np.abs(A)
        return np.r_[np.arcsinh((H**2-4*abs(A)**2-self.K)*3).ravel(),(.18*np.maximum(0.,form-1.60)).ravel(),.002*c]
    def evaluate(self,c,training=False,fixed=False):
        S=self.S;r=S.r[:,None];p=S.p;q=S.q;J=self.J
        l,m,n,H,A,a=self.fields(c)
        Rv=S.R;X=Rv*S.rad;T0=S.tan
        frame=np.stack((S.rad,T0,S.normal),axis=-1)
        Xs=[];Us=[];Vs=[];Ns=[]
        eye=np.broadcast_to([1.,0.,0.],X.shape)
        for k in range(len(r)-1,-1,-1):
            Xs.append(X.copy());Us.append(frame[:,:,0].copy());Vs.append(frame[:,:,1].copy());Ns.append(frame[:,:,2].copy())
            if k==0:break
            ds=S.proper[k-1]-S.proper[k]
            v=ds*np.column_stack(((m[k]+m[k-1])/2,-(l[k]+l[k-1])/2,0*q))
            t=norm(v);cr=np.cross(v,eye)
            aa=.5*np.sinc(t/(2*np.pi))**2
            bb=np.where(t<.02,1/6-t*t/120+t**4/5040,(1-np.sinc(t/np.pi))/np.maximum(1e-16,t*t))
            X=X+ds*np.einsum('qij,qj->qi',frame,eye+aa[:,None]*cr+bb[:,None]*np.cross(v,cr))
            frame=frame@Rotation.from_rotvec(v).as_matrix()
        X,U,T,N=[np.array(z[::-1]) for z in [Xs,Us,Vs,Ns]];V=S.dQ(X);Vq=S.dQ(V);Uq=S.dQ(U)
        Nac=np.cross(U,V);area=norm(Nac);Nac/=np.maximum(area[:,:,None],1e-14)
        E=dot(U,U);F=dot(U,V)/r;G=dot(V,V)/r**2
        det=np.maximum(1e-14,E*G-F*F)
        L=l*dot(Nac,N);M=dot(Uq,Nac)/r;B=dot(Vq,Nac)/r**2
        hcur=(L*G+B*E-2*M*F)/(2*det);cur=abs(hcur)+np.sqrt(np.maximum(0.,hcur*hcur-(L*B-M*M)/det))
        nr,mr,lr,U0,T0,N0=S.sp0
        rot,zh=fit_pose(S.points,X[0],[U0,T0,N0],[U[0],T[0],N[0]])
        def seam(rot,zh):
            return [X[0]-S.points@rot-zh,U[0]-U0@rot,V[0]-T0@rot,
                    l[0,:,None]*N[0]-lr[:,None]*N0@rot,Uq[0]-(np.cos(self.word[0])*T0+mr[:,None]*N0)@rot,
                    Vq[0]-(-np.cos(self.word[0])*U0+nr[:,None]*N0)@rot]
        fseam=seam(rot,zh);mseam=seam(*self.targetMount)
        gd=H**2-4*np.abs(A)**2-self.K;formal=np.abs(H)+2*np.abs(A)
        if training:
            parts=fseam if not fixed else mseam
            return np.r_[1.5*np.arcsinh(2*gd).ravel(),F.ravel(),(G-1).ravel(),
                         (.15*np.maximum(0.,formal-1.65)).ravel(),
                         np.concatenate([((1.15 if k<3 else .24)*np.sqrt(len(r))*v).ravel() for k,v in enumerate(parts)]), .002*c]
        cd1=p*(S.d@(r*n))-S.dQ(m)-p*l;cd2=(p*(S.d@(r*r*m))-r*S.dQ(l))/r
        return dict(outerII=float(max(np.max(abs(l[-1])),np.max(abs(m[-1])),np.max(abs(n[-1])))),E=float(np.max(abs(E-1))),F=float(np.max(abs(F))),G=float(np.max(abs(G-1))),
                    Gauss=float(np.max(abs(gd))),Cd1=float(np.max(abs(cd1))),Cd2=float(np.max(abs(cd2))),C=float(np.max(cur)),
                    Cform=float(np.max(formal)),minArea=float(np.min(area)),proper=float(S.proper[-1]),
                    capMoments=float(np.max(abs(a[0]-self.target))),capII=float(max(np.max(abs(l[0]-lr)),np.max(abs(n[0]-nr)),np.max(abs(m[0]-mr)))),
                    condMoments=float(min(z[-1][-1] for z in self.coe)),freeSeam=[float(np.max(norm(v))) for v in fseam],
                    fixedSeam=[float(np.max(norm(v))) for v in mseam],inferredPole=zh.tolist(),inferredAxis=(np.array([0,0,1])@rot).tolist())

from functools import lru_cache
from scipy.optimize import brentq

class Profile:
    def __init__(self,word,n,Q,J):
        self.S=System(word,n,Q,J,2);s=self.S;r=s.r
        self.raw=s.t[:,0].copy();self.der=s.tp[:,0].copy()
        u=(r-1)/(r[-1]-1);self.W=np.zeros((len(u),2));self.dW=self.W.copy()
        self.J=J;self.Q=Q;self.word=word
        for j,(a,b) in enumerate([(.055,.59),(.31,.90)]):
            v=(u-a)/(b-a);good=(v>0)&(v<1)
            # C-infinity bump, maximum at its midpoint.
            z=v[good];w=np.exp(4-1/(z*(1-z)))
            self.W[good,j]=w
            self.dW[good,j]=w*(1-2*z)/(z*z*(1-z)**2*(r[-1]-1)*(b-a))
    def build(self,v,L,cal=None):
        s=self.S;r=s.r;a=self.raw
        z=np.arctanh(a)+self.W@v
        t=np.tanh(z);dt=(1-t*t)*(self.der/(1-a*a)+self.dW@v)
        s.t=t[:,None];s.tp=dt[:,None];s.p=np.sqrt(1-s.t*s.t)
        s.proper=cum(1/s.p[:,0],r)
        return Mean(self.word,len(r),self.Q,self.J,L,cal,s)
    def angularbound(self,C=1.65):
        s=self.S;rad=s.rad;n0,m0,l0,U0,T0,N0=s.sp0
        R,Z=s.R,(.6439345073993352*(1+np.pi/40))
        O=tilt(1.349999999999997).T
        P=s.points@O+[-.43641289372105174,0.,3.1904333670668286-Z]
        V0=U0@O;V1=rad
        chord=R*rad-P;d=norm(chord);unit=chord/d[:,None]
        th0=np.arccos(np.clip(dot(unit,V0),-1,1));th1=np.arccos(np.clip(dot(unit,V1),-1,1))
        # Necessary bound under a true global curvature limit along each material geodesic.
        # Include endpoints of all linear-angle pieces for exact integration.
        def capacity(a,b,L):
            points=sorted(set(np.clip([0.,L,a/C,L-b/C,(a-b+C*L)/(2*C)],0,L)))
            out=0.
            for u,v in zip(points[:-1],points[1:]):
                z=(u+v)/2;A=a-C*z;B=b-C*(L-z)
                if max(A,B)<=0:out+=v-u
                elif A>=B:out+=(np.sin(a-C*u)-np.sin(a-C*v))/C
                else:out+=(np.sin(b-C*(L-v))-np.sin(b-C*(L-u)))/C
            return out
        Ls=[brentq(lambda l:capacity(a,b,l)-di,0.,di+2*np.pi/C+1) for di,a,b in zip(d,th0,th1)]
        return dict(C=C,chord=float(d.max()),required=float(max(Ls)),q=float(s.q[np.argmax(Ls)]))

def solve(word,J,L,N,Q,bud):
    bas=Profile(word,315,96,J);train=Profile(word,N,Q,J);fine=Profile(word,151,128,J)
    size=(J+1)*L
    # Immutable objective evaluations cache only an identical radial word.
    # The baseline index grid in Mean is shared with mutable System, so keep
    # only one radial state live per grid. Finite differences remain deterministic.
    cache=[None,None]
    def model(v):
        key=tuple(v)
        if key!=cache[0]:
            basis=bas.build(v,L);cache[:]=[key,train.build(v,L,basis.coe)]
        return cache[1]
    gate=train.angularbound(C=10/({1.75:5.9,1.98:6.05,2.18:6.24}[word[3]]))
    v0=np.array([.31,.24]);nvar=2+size
    lo=np.r_[[-.90,-.90],-2.7*np.ones(size)];hi=-lo
    def residual(z,kind):
        M=model(z[:2]);c=z[2:]
        if kind==0:
            # This is a genuine endpoint pose seed. Select l=1 and varying
            # physical proper length before entering the complete solve.
            ev=M.evaluate(c)
            return np.r_[1.8*(np.array(ev['inferredPole'])-M.targetMount[1]),2.0*(np.array(ev['inferredAxis'])-np.array([0.,0.,1.])@M.targetMount[0]),
                         1.5*np.minimum(0.,M.S.proper[-1]-gate['required']),.012*z]
        out=M.evaluate(c,True,True);return np.r_[out,np.sqrt(N*Q)*np.minimum(0.,M.S.proper[-1]-gate['required']),.012*z[:2]]
    starts=[]
    # True signed dipole fields of opposite senses; each allowed to change
    # meridian depth. All runs use the same full fixed-pose objective at the end.
    for sign in [-1,1]:
        k=np.zeros(nvar);k[:2]=v0;k[2+L:2+2*L:2]=.6*sign
        sel=np.r_[0,1,np.arange(2+L,2+2*L)]
        expand=lambda t:np.r_[t[:2],np.zeros(L),t[2:],np.zeros((J-1)*L)]
        a=least_squares(lambda t:residual(expand(t),0),k[sel],bounds=(lo[sel],hi[sel]),max_nfev=14)
        starts.append((np.linalg.norm(a.fun),expand(a.x),int(a.nfev)))
    start=min(starts,key=lambda v:v[0])[1]
    res=least_squares(lambda z:residual(z,1),start,bounds=(lo,hi),max_nfev=bud,ftol=2e-8,xtol=2e-8,gtol=1e-8)
    stages={}
    for label,z in [('raw',np.r_[v0,np.zeros(size)]),('dipole',start),('final',res.x)]:
        f=bas.build(z[:2],L);mf=fine.build(z[:2],L,f.coe)
        stages[label]=dict(rad=z[:2].tolist(),**mf.evaluate(z[2:]))
    co=model(res.x[:2]).evaluate(res.x[2:])
    data=dict(word=list(word),J=J,L=L,train=[N,Q],budget=bud,nfev=int(res.nfev),seeds=[[v[0],v[2]] for v in starts],gate=gate,
              audit=stages,coarse=co)
    return data,res.x
def main():
    rows=[]
    for R,top,cone in [(1.75,.972,.13),(1.98,.987,.25),(2.18,.995,.35)]:
        word=(1.2,.965,np.pi/2+.105,R,top,cone)
        for J,L,N,Q,bud in [(4,4,41,32,26),(7,5,59,48,34)]:
            out,c=solve(word,J,L,N,Q,bud)
            print('STABLE_HOPF_MOUNT '+json.dumps(out),flush=True);rows.append(dict(out,controls=c.tolist()))
    Path('full_stable_hopf_mount.json').write_text(json.dumps(rows))
if __name__=='__main__':main()