"""Physical spindle boundary data and annular Gauss-Codazzi matching.
A signed meridian angle makes the radial Gauss law and the curvature ratios
regular even at a flat terminal circle. All reported spatial seams and metrics
are evaluated on the integrated Cartesian surface.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.integrate import cumulative_simpson
from scipy.spatial.transform import Rotation
from spindle_new_thick_receiver import base,rotation
from actual_spherical_cylinder import dmat,dq,dot,norm,unit
WORDS=[{"b":0.9375,"par":[0.84,0.4178943293233041,0.46654675858358885,2.25,0.005641713809299188,0.7633844628698925,4.112016593091782],"ex":0,"delta":0.037206188721582295,"psi":0.72},{"b":0.9375,"par":[0.8400000000196924,0.41773453853704784,0.46261213639335236,2.249999999531905,0.0024966974402940365,0.7643677030860431,4.109864603589153],"ex":0,"delta":0.03512604224681854,"psi":0.72},{"b":0.83,"par":[0.8400000000000001,0.42248159696080595,0.4346099091906639,2.25,-0.014902738837840436,0.7708255344680291,4.150309741830379],"ex":0,"delta":0.017232548194006086,"psi":0.72}]
class Model:
    def __init__(self,w,n,m,j,k):
        self.w=w;self.N=n;self.j=j;self.k=k;self.u=u=np.linspace(0.,1.,n)[:,None]
        self.q=q=2*np.pi*np.arange(m)/m;self.Dmat=dmat(n,1)
        R,bs,bl,H,dx,tilt,D=w['par'];self.R=R;self.tau=D/10;self.zR=bs*(1+.05*np.pi/2)
        e=self.e=np.arccos(.8)+w['ex'];d=self.d=5/3;b=w['b'];c0=.96;z0=.28
        O=rotation(tilt);self.pos,N,_,_=base(np.full(m,e),q,b)
        self.pos=self.pos@O.T+[dx,0,H];N=N@O.T
        X=np.cos(e)*c0+np.sin(e)*np.cos(q)*z0;Y=np.sin(e)*np.sin(q)
        Z=np.cos(e)*z0-np.sin(e)*np.cos(q)*c0;sl=np.hypot(X,Y);vv=np.sqrt(1-(b*Z)**2)
        ph=np.arctan2(Y,X)/b;vc=(1-(b*z0)**2)**.5
        M=O@np.array([[b*z0,0,vc],[0,1,0],[vc,0,-b*z0]])
        S=np.stack((b*Z*np.cos(ph),b*Z*np.sin(ph),vv),axis=1)@M.T
        T=np.stack((-np.sin(ph),np.cos(ph),0*ph),axis=1)@M.T
        Zl=-np.sin(e)*z0-np.cos(e)*np.cos(q)*c0
        xl=-np.sin(e)*c0+np.cos(e)*np.cos(q)*z0;yl=np.cos(e)*np.sin(q)
        ul=-Zl/sl;vl=(X*yl-Y*xl)/sl
        self.U=ul[:,None]*S+vl[:,None]*T
        self.T=unit(np.cross(N,self.U));self.Norm=N
        a=dot(self.T,S);v=dot(self.T,T)
        k1=b*sl/(d*vv);k2=vv/(d*b*sl)
        n0=-(k1*a*a+k2*v*v);m0=-(k1*a*ul+k2*v*vl)
        self.v0=np.log(n0/(-1/d));self.b0=m0/n0
        self.co=np.cos(np.arange(j+1)[:,None]*q)
        self.si=np.sin(np.arange(1,j+1)[:,None]*q)
        self.P=np.polynomial.legendre.legvander(2*u[:,0]-1,k-1)
        self.modes=self.P*(1-(1-u)**3)
        self.arc=16*(u*(1-u))**2*self.P
        v=1-u;z=np.clip(v/.2,0,1)
        gate=np.ones_like(z);gate[z==0]=0
        select=(z>0)&(z<1);t=z[select]
        gate[select]=np.exp(-.18*(1-t)**4/t**2)
        self.gate=gate
        self.osc=0*z
        self.osc[select]=.06*t**5*(1-t)**4*np.exp(-.07*(1-t)**4/t**2)*np.sin(2*np.pi/t)
        self.rad=np.stack((np.cos(q),np.sin(q),0*q),axis=-1)
        self.tan=np.stack((-np.sin(q),np.cos(q),0*q),axis=-1)
        self.nvar=1+k*(2*j+2)

    def calc(self,p,detail=False):
        u=self.u;j=self.j;k=self.k;L=p[0];d=self.d;q=self.q;du=self.Dmat
        # sin(theta)/r and theta_s solve Gauss as sin(theta)*theta_s/r.
        theta=self.gate*(-self.e*(1-u)**2*(1+2*u)-L/d*u*(1-u)**2+self.arc@p[1:1+k,None])+self.osc
        pmet=np.cos(theta);r=d*np.sin(self.e)+L*cumulative_simpson(pmet[:,0],x=u[:,0],initial=0.)[:,None]
        rr=np.maximum(.14,r);th_s=(du@theta)/L
        th_s[0]=-1/d;th_s[-1]=0.
        i=1+k;vc=p[i:i+k*(j+1)].reshape(k,j+1);bc=p[i+k*(j+1):].reshape(k,j)
        v=(1-u)**3*self.v0+self.modes@vc@self.co
        b=(1-u)**3*self.b0+self.modes@bc@self.si
        n=np.sin(theta)/rr*np.exp(v);m=n*b;ell=th_s*np.exp(-v)+n*b*b
        cd1=(du@n)/L-(dq(m)+pmet*(ell-n))/rr
        cd2=(du@m)/L-(dq(ell)-2*pmet*m)/rr
        K=pmet*0+th_s*np.sin(theta)/rr
        formC=abs((ell+n)/2)+np.sqrt(((ell-n)/2)**2+m*m)
        fr=np.stack((self.U,self.T,self.Norm),axis=-1)
        x=self.pos.copy();xs=[x];us=[self.U];step=L/(len(r)-1)
        eye=np.broadcast_to([1.,0.,0.],x.shape)
        for h in range(1,len(r)):
            vec=step*np.stack(((m[h-1]+m[h])/2,-(ell[h-1]+ell[h])/2,0*q),axis=1)
            mag=norm(vec);a=.5*np.sinc(mag/(2*np.pi))**2
            c=np.where(mag<.025,1/6-mag**2/120+mag**4/5040,(1-np.sinc(mag/np.pi))/np.maximum(1e-20,mag**2))
            ax=np.cross(vec,eye);inc=eye+a[:,None]*ax+c[:,None]*np.cross(vec,ax)
            x=x+step*np.einsum('qij,qj->qi',fr,inc);fr=fr@Rotation.from_rotvec(vec).as_matrix()
            xs.append(x);us.append(fr[:,:,0].copy())
        X=np.array(xs);U=np.array(us);V=dq(X);Uq=dq(U);Xqq=dq(X,2)
        U_s=np.einsum('ij,jqa->iqa',du,U)/L
        F=dot(U,V)/rr;G=dot(V,V)/rr**2;E=dot(U,U)
        NN=unit(np.cross(U,V));a=dot(NN,U_s);b=dot(NN,Uq)/rr;c=dot(NN,Xqq)/rr**2
        ar2=E*G-F*F
        half=(E*c+G*a-2*F*b)/(2*np.maximum(ar2,1e-9));det=(a*c-b*b)/np.maximum(ar2,1e-9)
        C=abs(half)+np.sqrt(np.maximum(0,half*half-det))
        th=np.arctan2(dot(X[-1],self.tan).sum(),dot(X[-1],self.rad).sum())
        O=Rotation.from_rotvec([0,0,th]).as_matrix();Uo=self.rad@O.T;To=self.tan@O.T
        join=[X[-1]-self.R*Uo-[0,0,self.zR],U[-1]-Uo,V[-1]-self.R*To,
             U_s[-1],Uq[-1]-To,Xqq[-1]+self.R*Uo]
        if detail:
            return dict(L=L,rend=float(r[-1,0]),rmin=float(r.min()),cd=[float(abs(k).max()) for k in [cd1,cd2]],
                        E=float(abs(E-1).max()),F=float(abs(F).max()),G=float(abs(G-1).max()),
                        K=[float(K.min()),float(K.max())],C=float(C.max()),formalC=float(formC.max()),
                        join=[float(norm(z).max()) for z in join],minArea2=float(ar2.min()),
                        normalCap=float(norm(np.cross(self.U,self.T)-self.Norm).max()))
        weight=np.sqrt(len(r));cost=[.65*np.arcsinh(cd1),.65*np.arcsinh(cd2),F,G-1,
                  .11*np.arcsinh(np.maximum(0,C-1/self.tau)),.20*np.maximum(0,formC-1/self.tau),
                  .50*np.maximum(0,norm(X-[0,0,.98])-5*self.tau),4*np.minimum(0,r-.42),
                  np.array([3.5*weight*np.sqrt(len(q))*(r[-1,0]-self.R)])]
        cost.extend(weight*(1.7 if i<2 else .65 if i==2 else .10)*z for i,z in enumerate(join))
        return np.concatenate([np.clip(z,-1e4,1e4).ravel() for z in cost]+[.012*p[1:]])

def main():
    result=[]
    for i,w in enumerate(WORDS):
        for n,m,k,j,steps in [(23,28,3,3,30),(31,36,4,4,38)]:
            M=Model(w,n,m,j,k);audit=Model(w,101,112,j,k)
            c=np.zeros(M.nvar);c[0]=2.35;c[1]=-1.25
            lo=np.full(M.nvar,-2.2);hi=-lo;lo[0]=1.25;hi[0]=3.75
            s=least_squares(M.calc,c,bounds=(lo,hi),max_nfev=steps,ftol=1e-10,xtol=1e-10,gtol=1e-10)
            row=dict(word=i,training=[n,m],nvar=M.nvar,budget=steps,nfev=s.nfev,reason=s.status,
                     initial=audit.calc(c,True),coarse=M.calc(s.x,True),fine=audit.calc(s.x,True))
            print('SPINDLE_DEVELOP '+json.dumps(row),flush=True);result.append(dict(row,controls=s.x.tolist()))
            Path('full_spindle_development.json').write_text(json.dumps(result))
if __name__=='__main__':main()
