"""Use a positive-to-negative transverse birth on the attained corrected port and evolve its actual frame and spatial jets."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.optimize import brentq
from r940_build_complete_pole_regular_spatial_disks_with_four_semi_geodesic_jets_on_the_flux_closed_chiral_rim import Port,TAU
def profile(L,c):
    x=Poly([0,1]);f=.49*L*x*(1+c*L*x)*(1-x*x)**4;b=x**3*(1-x)**4
    A=(-c/L-f.integ()(1))/b.integ()(1);dd=f+A*b;d=Poly([c])+L*dd.integ();J=Poly([1])+L*d.integ()
    return lambda z:(J(z/L),d(z/L),dd(z/L))
class Develop:
    def __init__(self,port,n):
        self.port=port;self.n=n;self.freq=np.arange(n//2+1);self.freq[-1]=0;u=TAU*np.arange(n)/n
        a=np.linspace(0,TAU,4*n+1);clock=port.clock(a);theta=np.interp(u,clock,a)
        for _ in range(3):theta-=(port.clock(theta)-u)*port.J*TAU/np.linalg.norm(port.x(theta/TAU,1),axis=1)
        edge,sp,form=port.physical(theta);X=edge[0,0];T=port.x(theta/TAU,1);T/=np.linalg.norm(T,axis=1)[:,None]
        W=-edge[1,0];N=np.cross(W,T);assert np.linalg.det(np.stack((T,-W,N),axis=2)).min()>.99
        self.start=np.column_stack((1/form['k'],-form['m']/form['k'],X,T,W,N));self.drift=float(abs(port.clock(theta)-u).max())
    def diff(self,v):
        shape=(len(self.freq),)+(1,)*(v.ndim-1)
        return np.fft.irfft((1j*self.freq).reshape(shape)*np.fft.rfft(v,axis=0),n=self.n,axis=0)
    def stage(self,y,z,prof):
        J,dJ,dd=prof(z);beta=dJ/J;D=max(0,dd/J);J*=self.port.J;p,h=y[:,:2].T;px,hx=self.diff(y[:,:2]).T
        rhs=np.empty_like(y);rhs[:,0]=(h*px-p*hx)/J+beta*p*(1-h*h+D*p*p)
        rhs[:,1]=(h*hx-D*p*px)/J-beta*h*(1+h*h-D*p*p)
        n=(h*h-D*p*p)/p;m=h/p;T=y[:,5:8];W=y[:,8:11];N=y[:,11:14]
        rhs[:,2:5]=W;rhs[:,5:8]=-m[:,None]*N;rhs[:,8:11]=-n[:,None]*N;rhs[:,11:14]=m[:,None]*T+n[:,None]*W
        return rhs
    def audit(self,z,y,prof):
        J,dp,dd=prof(z);D=max(0,dd/J);J*=self.port.J;p,h=y[:,:2].T;k=1/p;m=h/p;n=(h*h-D*p*p)/p
        X,T,W,N=y[:,2:5],y[:,5:8],y[:,8:11],y[:,11:14];Xu=self.diff(X);Xuu=self.diff(Xu);Wu=self.diff(W);Xzz=-n[:,None]*N
        dn=np.cross(W,Xu);dn/=np.linalg.norm(dn,axis=1)[:,None]
        dot=lambda x,y:(x*y).sum(axis=1)
        g,e,b=dot(Xu,Xu),dot(W,W),dot(W,Xu);A=-dot(Xuu,dn);B=-dot(Wu,dn);C=-dot(Xzz,dn)
        det=g*e-b*b;tr=(e*A+g*C-2*b*B)/det;gauss=(A*C-B*B)/det;rr=.5*(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*gauss)))
        E=np.zeros((len(y),2,2));E[:,0,0]=g/J**2-1;E[:,1,1]=e-1;E[:,0,1]=E[:,1,0]=b/J
        G=np.linalg.eigvalsh(E)
        return dict(z=z,radial_scale=J,Jprime=dp*self.port.J,target_K=-D,relative_gram=float(abs(G).max()),Xu_mismatch=float(np.linalg.norm(Xu-J*T,axis=1).max()),actual_focal=float(.286*rr.max()),nominal_focal=float((.143*(abs(k+n)+np.sqrt((k-n)**2+4*m**2))).max()),K_range=[float(gauss.min()),float(gauss.max())],mixed_max=float(abs(m).max()),mixed_period=float(m.mean()*TAU*J),inverse_k_min=float(p.min()),radius=float(np.linalg.norm(X,axis=1).max()))
    def run(self,L,out):
        prof=profile(L,self.port.c);y=self.start.copy();z=0;rows=[self.audit(0,y,prof)];states=[y.copy()];steps=0
        for z1 in np.linspace(0,L,33)[1:]:
            while z<z1:
                J,d,dd=prof(z);p,h=y[:,:2].T;v=(abs(h)+np.sqrt(max(dd/J,0))*abs(p)).max()/(self.port.J*J)
                dt=min(z1-z,.18*TAU/(self.n*max(.10,v)),.0015)
                a=self.stage(y,z,prof);b=self.stage(y+dt*a/2,z+dt/2,prof);c=self.stage(y+dt*b/2,z+dt/2,prof);d=self.stage(y+dt*c,z+dt,prof)
                y+=dt*(a+2*b+2*c+d)/6;z+=dt;steps+=1
                if not np.isfinite(y).all() or y[:,0].min()<.06 or abs(y[:,1]).max()>10:
                    print(json.dumps(dict(stopped_inside=z,L=L,angles=self.n)),flush=True);break
            if not np.isfinite(y).all() or y[:,0].min()<.06 or abs(y[:,1]).max()>10:break
            row=self.audit(z,y,prof);rows.append(row);states.append(y.copy())
            if row['actual_focal']>1.4 or row['relative_gram']>.08:break
        dest=out/f'negative-rim-development-{L}-{self.n}.npz';np.savez_compressed(dest,z=np.array([v['z'] for v in rows]),state=np.array(states))
        ans=dict(L=L,angles=self.n,steps=steps,reached_flat=bool(abs(rows[-1]['z']-L)<1e-10),initial=rows[0],last=rows[-1],best_positive_width=max([r['z'] for r in rows if r['actual_focal']<1 and r['relative_gram']<.0001]+[0.]),member=hashlib.sha256(dest.read_bytes()).hexdigest())
        print(json.dumps(ans),flush=True);return ans
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    rim=next(root.rglob('constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz'));assert hashlib.sha256(rim.read_bytes()).hexdigest()==cfg['rim'];port=Port(rim);rows=[]
    for n in cfg['angles']:
        D=Develop(port,n)
        for L in cfg['L']:
            if n==1024 and L==.45:
                saved=next(root.rglob('negative-rim-development-0.45-1024.npz'));b=np.load(saved);prof=profile(L,port.c);old=[D.audit(float(z),y,prof) for z,y in zip(b['z'],b['state'])]
                rows.append(dict(L=L,angles=n,restored_only=True,initial=old[0],last=old[-1],checked_step_stop=.027284053344203585,source=hashlib.sha256(saved.read_bytes()).hexdigest()));print(json.dumps(rows[-1]),flush=True);continue
            rows.append(D.run(L,out))
    (out/'all-outward-physical-developments.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
