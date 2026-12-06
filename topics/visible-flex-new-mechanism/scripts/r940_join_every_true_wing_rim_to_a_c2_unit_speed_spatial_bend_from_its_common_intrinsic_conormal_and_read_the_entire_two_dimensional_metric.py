"""C2 continuation from the actual shifted wing via normalized spatial meridians."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from wing import radii,clock,edge,trig,Jet,dot,cross,data,hard,reach,offset,H,edges,sigma
nodes,weights=np.polynomial.legendre.leggauss(12)
def step(x):
    x=np.clip(x,0,1);return x**3*(10-15*x+6*x*x)
def prim(x):
    v=np.clip(x,0,1)
    return v**4*(2.5-3*v+v*v)+np.maximum(x-1,0)
class Meridian:
    def __init__(self,t,u,scale=1.):
        self.u=u;self.t=t
        self.F,self.N,_,_,_,clock0=edge(t,u);self.width=clock0*offset*scale
        raw=[f.deriv() for f in self.F];self.speed=dot(raw,raw).sqrt()
        self.T=[v/self.speed for v in raw];self.eta=cross(self.T,self.N)
        self.b0=-dot(self.N,[f.deriv().deriv() for f in self.F])/(self.speed*self.speed)
    def direction(self,v,limit,steer):
        # theta_s at the sewn material circle is the true hard transverse normal curvature.
        # The steering and its first radial derivative vanish at the circle.
        J=.5*prim(2*v)
        theta=self.width*(v*self.b0+J*(-limit-self.b0))
        st,ct=trig(theta)
        db=self.width*steer*(v*v*(1-v/2))
        sb,cb=trig(db)
        X=[a*cb+b*sb for a,b in zip(self.eta,self.T)]
        tangent=[a*ct+b*st for a,b in zip(X,self.N)]
        dt=self.width*(self.b0+step(2*v)*(-limit-self.b0))
        dv=self.width*steer*(2*v-1.5*v*v)
        derivative=[dt*(-st*a+ct*n)+ct*dv*(-sb*e+cb*T) for a,n,e,T in zip(X,self.N,self.eta,self.T)]
        return tangent,derivative
    def jet(self,v,limit,steer):
        # Two quadratures join at the exact radial cutoff.
        I=[f*0. for f in self.F]
        for a,b in [(0.,min(.5,v)),(.5,v)]:
            if b<=a:continue
            for x,w in zip(nodes,weights):
                t=(a+b)/2+(b-a)/2*x
                if t<0:raise AssertionError
                T,_=self.direction(t,limit,steer)
                I=[f+g*(w*(b-a)/2) for f,g in zip(I,T)]
        P=[f+self.width*g for f,g in zip(self.F,I)]
        T,dT=self.direction(v,limit,steer)
        V=[self.width*f for f in T]
        return np.stack([data(P,0),data(V,0),data(P,1),self.width.f[0][:,None]*data(dT,0),data(V,1),data(P,2)],axis=1)
def forms(Y,d,du,v,den):
    # Use the common physical radial length and the coefficient at fixed length s=d(u)v.
    P=Y[:,1]/d[:,None]
    Z=(Y[:,2]-(du*v)[:,None]*P)/den[:,None]
    A=np.stack([P,Z],axis=1);G=A@A.swapaxes(1,2)
    N=np.cross(A[:,0],A[:,1]);area=np.linalg.norm(N,axis=1);N/=area[:,None]
    raw=np.einsum('ni,nji->nj',N,Y[:,3:])
    s=v*du/d
    h00=raw[:,0]/d**2
    h01=(raw[:,1]-s*raw[:,0])/d/den
    h11=(raw[:,2]-2*s*raw[:,1]+s*s*raw[:,0])/den**2
    shape=np.stack([h00,h01,h01,h11],axis=1).reshape(-1,2,2)
    b=np.linalg.inv(np.linalg.cholesky(G))
    K=np.linalg.eigvalsh(b@shape@b.swapaxes(1,2))
    return G,N,K,area
def angles(count,extra):
    return np.unique(np.r_[2*np.pi*(np.arange(count)+.371)/count-np.pi,np.linspace(-1.026,-.848,extra),
                       (edges[:,None]+sigma*np.array([-1.,-.727,-.391,0,.272,.716,1.])).ravel()])
def main(out):
    out.mkdir(exist_ok=True,parents=True);u=angles(181,85);rad=np.array([0,.065,.20,.367,.5,.65,.84,1.])
    rows=[];refs={}
    for i,t in enumerate(np.linspace(0,np.pi/2,9)):
        m=Meridian(t,u)
        for label,lim,steer in [('true-conormal-bend',1.90,0.),('free-normal-fat-wing',1.48,.25*np.sin(2*t))]:
            Y=[];G=[];K=[];A=[];N=[]
            for v in rad:
                f=m.jet(v,lim,steer);g,n,k,ar=forms(f,m.width.f[0],m.width.data(1),v,m.speed.f[0])
                Y.append(f);G.append(g);N.append(n);K.append(k);A.append(ar)
            Y,G,K,A,N=map(np.array,(Y,G,K,A,N))
            if i==0:refs[label]=np.linalg.inv(np.linalg.cholesky(G))
            b=refs[label];spec=np.linalg.eigvalsh(b@G@b.swapaxes(-2,-1))
            pts,nn=hard(t);p=Y[:,:,0].reshape(-1,3);n=N.reshape(-1,3);tree=cKDTree(np.r_[p,pts])
            balls=[]
            for s in (-1,1):
                ds,ids=tree.query(p+s*reach*n);j=int(ds.argmin());balls.append([float(ds[j]-reach),j,int(ids[j])])
            peak=np.unravel_index(abs(spec-1).argmax(),spec.shape);kp=np.unravel_index(abs(K).argmax(),K.shape)
            kr0=float(abs(K[0]-np.sort(np.stack([-2/(1+radii(u).f[0]**2)**2,2/(1+radii(u).f[0]**2)**2],axis=-1),axis=1)).max())
            row=dict(i=i,t=t,label=label,relative_gram=float(abs(spec-1).max()),metric_peak=[float(rad[peak[0]]),float(u[peak[1]])],
                true_tube_local_peak=float(abs(K).max()),curvature_peak=[float(rad[kp[0]]),float(u[kp[1]])],hard_seam_curvature_error=kr0,
                radial_metric_error=float(abs(G[:,:,0,0]-1).max()),minimum_area_ratio=float(A.min()),signed_balls=balls)
            print('TRUE_CONORMAL_WING',json.dumps(row),flush=True);rows.append(row)
            np.savez_compressed(out/f'{label}-{i}.npz',phase=t,material_u=u,material_v=rad,all_jets=Y,normals=N,true_curvatures=K,
                                 material_width=m.width.f[0],material_width_prime=m.width.data(1),metric=G,phase_spectrum=spec)
        (out/'all-c2-conormal-fields.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=='__main__':main(Path(sys.argv[1]))
