import json,sys
import numpy as np
from scipy.interpolate import CubicSpline,CubicHermiteSpline,BPoly
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
from scipy.integrate import solve_ivp
class Band:
 def __init__(self,doc,cfg):
    self.doc,self.cfg=doc,cfg;self.J=J=cfg['J'];self.N=N=cfg['N'];self.R=R=3*J+2;self.B=B=R+7
    self.k=k=3*np.arange(J+1);q=(2*np.pi/3)*np.arange(4*J+5)/(4*J+5);self.Q=len(q);unit=np.eye(B)
    self.nH=H=unit[:J+1];self.nn=n=unit[J+1:2*J+2];self.nm=m=np.vstack((np.zeros(B),unit[2*J+2:R]))
    cos,sin=np.cos(q[:,None]*k),np.sin(q[:,None]*k)
    self.EH,self.EN,self.EM=cos@H,cos@n,sin@m;self.cf=2*np.cos(3*q[None,:]*np.arange(1,2*J+1)[:,None])/len(q)
    self.tr=np.stack([2*np.sum(H,axis=0)-np.sum(n,axis=0),(-1.)**np.arange(J+1)@(2*H-n)]);self.E=np.vstack((n,m[1:],unit[R:]));self.Id=unit
 def fields(self,y):
    H=self.EH@y;n=self.EN@y;m=self.EM@y;G=2*H*n-n*n-m*m;der=2*(n[:,None]*self.EH+(H-n)[:,None]*self.EN-m[:,None]*self.EM);return H,n,m,G,der
 def flow(self,y):
    j=self.J;R=self.R;rr,p,tx,ty,x,v,z=y[R:];H=self.nH@y;n=self.nn@y;m=self.nm@y;k=self.k;d1=(k*m+2*p*(H-n))/rr;d2=(k*(n-2*H)-2*p*m)/rr;ls=self.tr@y
    hh,nn,mm,g,dg=self.fields(y);K=np.mean(g);KJ=np.mean(dg,axis=0)
    vel=np.r_[d1,d2[1:],p,-rr*K,ls,np.cos(tx),np.cos(ty),np.sin(tx)-np.sin(ty)];N=(k[:,None]*self.nm+2*p*(self.nH-self.nn))/rr;M=(k[:,None]*(self.nn-2*self.nH)-2*p*self.nm)/rr
    N[:,R]=-d1/rr;M[:,R]=-d2/rr;N[:,R+1]=2*(H-n)/rr;M[:,R+1]=-2*m/rr;A=np.zeros((7,self.B));A[0,R+1]=1;A[1]=-rr*KJ;A[1,R]-=K;A[2:4]=self.tr;A[4,R+2]=-np.sin(tx);A[5,R+3]=-np.sin(ty);A[6,R+2]=np.cos(tx);A[6,R+3]=-np.cos(ty);return vel,np.vstack((N,M[1:],A))
 def unpack(self,z):
    return np.vstack((self.left,z[:-1].reshape(self.N-1,self.B),self.right))

def north(C,b0,S):
 def rate(t,v):
    r,p,b,tx,ty,X,Y,z,h=v;g=(1-C*r*r)**-.5;a=b*r;K=g*g*(g*g-a*a)
    return [p,-K*r,b*(3*g-p*(g*g+2))/r if r>1e-15 else 0,g**3+g*g*a,g**3-g*g*a,np.cos(tx),np.cos(ty),np.sin(tx),np.sin(ty)]
 y=solve_ivp(rate,[0,S],[0,1,b0,0,0,0,0,0,0],method='DOP853',rtol=9e-13,atol=5e-14).y[:,-1];r,p,b,tx,ty,x,y,z,h=y;g=(1-C*r*r)**-.5;a=b*r;return dict(R=r,p=-p,K=g*g*(g*g-a*a),n=[g,-a],m=[g*a],ell=[g**3,g*g*a],axis=dict(theta=[tx,ty],height=[z,h],radius=[x,y]),params=[C,b0,S])

class Resonant(Band):
 def __init__(self,doc,conf,alpha,prior=None):
    J=conf['J']; assert J==doc['J']; N=conf['N']; assert not N%2
    # The scalar station is material arclength divided by one total length.
    # Cubic triples share a midpoint; Maclaurin at the true flat rim gives zero state.
    coarse=np.linspace(0,1,N//2+1); knots=.80*coarse**1.65+.20*coarse
    t=self.t=np.empty(N+1);t[::2]=knots; t[1::2]=(knots[1:]+knots[:-1])/2
    X=self.zero=CubicSpline(doc['station'],doc['states'],axis=0)(t)
    W=self.jacobi=CubicSpline(doc['station'],doc['jacobi'],axis=0)(t)
    self.alpha=alpha;self.baseS=doc['S'];self.predict=P=X+alpha*W
    # initialize the algebraic matrices by calling the existing full angular builder.
    book={**doc,'states':P.tolist()};super().__init__(book,conf)
    self.ref=P.copy();self.left=P[0].copy();self.right=P[-1].copy()
    R=self.R;n=north(doc['params'][0],alpha,doc['params'][2]); y=self.right;y[:R]=0;y[:2]=(np.array(n['ell'])+n['n'])/2;y[J+1:J+3]=n['n'];y[2*J+2]=n['m'][0]
    y[R:]=[n['R'],n['p'],np.pi-n['axis']['theta'][0],np.pi-n['axis']['theta'][1],*n['axis']['radius'],n['axis']['height'][1]-n['axis']['height'][0]];self.north=n
    self.flow0=np.array([self.flow(y)[0] for y in X]);self.flow1=np.array([self.flow(y)[1]@z for y,z in zip(X,W)])
    # This solves for the remainder after explicit smooth base and infinitesimal fields.
    # Their continuum equations are identities at every station.
    if prior:
      U=prior['states'];V=prior['reference'];f=CubicSpline(prior['t'],np.asarray(U)-np.asarray(V),axis=0);P=P+f(t);S=prior['S']
    else:S=self.baseS
    self.z=np.r_[P[1:-1].ravel(),S];self.z0=self.z.copy()
 def residual(self,z,jac=False,report=False):
    N,B,J,E,S=self.N,self.B,self.J,self.E,z[-1];cfg=self.cfg;t=self.t;Y=self.unpack(z)
    F=[];ri=[];ci=[];vv=[];offset=0
    def add(val,M=[],b=None):
       nonlocal offset
       val=np.atleast_1d(val);F.extend(val)
       if jac:
        for i,v in M:
         if 0<i<N:
          a,c=np.nonzero(v);ri.append(a+offset);ci.append(c+(i-1)*B);vv.append(v[a,c])
        if b is not None:
         a=np.nonzero(b)[0];ri.append(a+offset);ci.append(np.full(len(a),len(z)-1));vv.append(b[a])
       offset+=len(val)
    G=0;C=0;flow=0; S0=self.baseS; diff=Y-self.predict
    ff=[];jj=[];cp=cfg.get('cap',2.47);reg=cfg.get('regularize',.0001);wang=cfg.get('gauss',1)
    for i,y in enumerate(Y):
       vel,mat=self.flow(y);ff.append(vel);jj.append(mat);H,n,m,g,D=self.fields(y);G=max(G,np.max(abs(g-np.mean(g))));rq=(np.sqrt((t[min(i+1,N)]-t[max(0,i-1)])/2) if 0<i<N else np.sqrt((t[1]-t[0] if i==0 else t[-1]-t[-2])/2))
       add(rq*wang*self.cf@g,[(i,rq*wang*self.cf@D)]);d=np.hypot(H-n,m);cur=abs(H)+d;C=max(C,max(cur))
       if cfg.get('cpen',0):
         pen=cfg['cpen']*rq/np.sqrt(self.Q);d2=np.maximum(d,1e-10);A=np.sign(H)[:,None]*self.EH+(H-n)[:,None]/d2[:,None]*(self.EH-self.EN)+m[:,None]/d2[:,None]*self.EM
         add(pen*np.maximum(0,cur-cp),[(i,pen*(cur>cp)[:,None]*A)])
       if 0<i<N and reg:
         add(reg*rq*diff[i],[(i,reg*rq*self.Id)])
    corrected=S*np.asarray(ff)-S0*(self.flow0+self.alpha*self.flow1)
    fs=np.ones(len(ff[0]));fs[-7:]*=cfg.get('poseWeight',1);fs[-7:-5]*=cfg.get('metricWeight',4);fs[:J+1]*=cfg.get('normalWeight',1)
    for i in range(0,N,2):
       h=t[i+2]-t[i];dw=np.sqrt(h)*fs
       for e,c in [(1,np.array([5,8,-1])/24),(2,np.array([1,4,1])/6)]:
          a=E@(diff[i+e]-diff[i])/h-c@corrected[i:i+3];flow=max(flow,np.max(abs(a)));mat=[]
          for j in range(3):mat.append((i+j,dw[:,None]*((int(j==e)-int(j==0))*E/h-c[j]*S*jj[i+j])))
          add(dw*a,mat,-dw*(c@np.array(ff[i:i+3])))
    if cfg.get('smooth',0):
     T=cfg['smooth']/np.sqrt(N)
     for i in range(1,N):
       f=(t[i]-t[i-1])/(t[i+1]-t[i-1]);q=T*self.nH
       add(q@((1-f)*diff[i-1]+f*diff[i+1]-diff[i]),[(i-1,(1-f)*q),(i,-q),(i+1,f*q)])
    v=np.asarray(F)
    if report:return dict(G=float(G),C=float(C),flow=float(flow),sum=float(v@v),S=float(S),ds=float(S-S0),maxCorrection=float(np.max(abs(diff))))
    if not jac:return v
    A=coo_matrix((np.concatenate(vv),(np.concatenate(ri),np.concatenate(ci))),shape=(len(v),len(z))).tocsr();return v,A
 def fit(self):
    z=self.z.copy();lam=self.cfg.get('damping',1e-4)
    for it in range(self.cfg.get('iterations',35)):
        f,A=self.residual(z,True);loss=f@f
        if np.max(np.abs(f))<self.cfg.get('tol',1e-12):break
        L=(A.T@A).tocsc();d=np.maximum(L.diagonal(),1e-6);rhs=-A.T@f
        for back in range(16):
           delta=spsolve(L+diags(d*lam),rhs);zz=z+delta
           if .7<zz[-1]<6 and min(self.unpack(zz)[:,self.R])>.015:
              f2=self.residual(zz);ls=f2@f2
              if ls<loss:z=zz;lam=max(1e-11,lam*.45);break
           lam*=5
        else:break
    self.z=z;return self.residual(z,report=True)
 def save(self,path):
    doc={k:self.doc[k] for k in ['R','ax','ay','shape','fundamental','poleCore','poleCoreB']};doc.update({k:self.north[k] for k in ['n','m','ell','K','axis','params']})
    doc.update(J=self.J,nr=self.N,t=self.t.tolist(),reference=self.predict.tolist(),states=self.unpack(self.z).tolist(),S=self.z[-1],alpha=self.alpha,report=self.residual(self.z,report=True));json.dump(doc,open(path,'w'));return doc

def export(reference,word,steps,out):
 base=json.load(open(reference)); doc=json.load(open(word));J=doc['J']; R=3*J+2; N=doc['nr']; S=doc['S']; S0=base['S'];t=np.asarray(doc['t']);u=np.linspace(0,1,2*steps+1);a=doc['alpha'];nodes=np.asarray(base['station']);b=Band(doc,dict(J=J,N=N));Y=np.array(doc['states']);ref=np.array(base['states']);jac=np.array(base['jacobi']);Y0=CubicSpline(nodes,ref,axis=0);Y1=CubicSpline(nodes,jac,axis=0);X0=Y0(t);X1=Y1(t);delta=Y-X0-a*X1
 Kref=(2*ref[:,0]-ref[:,J+1])*ref[:,J+1]
 def basevals(tt):
    Z=Y0(tt);k=(2*Z[:,0]-Z[:,J+1])*Z[:,J+1];return Z,k
 p=Y[:,R+1];r=Y[:,R];k0=(2*X0[:,0]-X0[:,J+1])*X0[:,J+1];K=np.asarray([np.mean(b.fields(y)[3]) for y in Y]);K[0]=0;K[-1]=doc['K']
 rc=BPoly.from_derivatives(t,np.stack([r-X0[:,R],S*p-S0*X0[:,R+1],S0*S0*X0[:,R]*k0-S*S*r*K],axis=1))
 U0,k0u=basevals(u);U1=Y1(u);rad=U0[:,R]+rc(u);kg=(S0*S0*U0[:,R]*k0u-rc.derivative(2)(u))/(S*S*rad)
 # Whole field includes the same continuous base and Jacobi solution, not a cubic re-fit of it on the solver nodes.
 uu=U0+a*U1;H=uu[:,:J+1]+CubicSpline(t,delta[:,:J+1],axis=0)(u)
 der=np.asarray([S*b.flow(y)[0]-S0*(b.flow(x)[0]+a*b.flow(x)[1]@w) for y,x,w in zip(Y,X0,X1)])
 n=uu[:,J+1:2*J+2]+CubicHermiteSpline(t,delta[:,J+1:2*J+2],der[:,:J+1],axis=0)(u)
 m=uu[:,2*J+2:R]+CubicHermiteSpline(t,delta[:,2*J+2:R],der[:,J+1:2*J+1],axis=0)(u)
 m=np.column_stack((np.zeros(len(m)),m));co=np.stack((2*H-n,m,n),axis=-1);trueMean=(2*H*n-n*n-m*m)@(np.r_[1,np.ones(J)*.5]);doc2=dict(S=S,steps=steps,r=rad.tolist(),K=kg.tolist(),coeff=co.tolist(),params=doc['params'],core=dict(R=doc['R'],rho=doc['R'],ax=doc['ax'],ay=doc['ay'],roll=doc['shape']),exactNorth=dict(n=doc['n'],m=doc['m'],ell=doc['ell'],axis=doc['axis']),metricKvsMean=float(np.max(abs(kg-trueMean))))
 json.dump(doc2,open(out,'w'))

if __name__=='__main__':
 import pathlib,subprocess
 out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 c={"J":6,"N":90,"gauss":1,"metricWeight":3,"regularize":0.00005,"smooth":0.004,"cpen":0,"damping":0.0005,"iterations":45,"reference":"/dev/shm/osc-c3res/physical-reference.json","out":"/dev/shm/osc-c3res/b","amplitudes":[0,0.0001,0.0004,0.001,0.0025,0.005,0.01,0.02,0.04,0.06,0.08,0.1]}
 reference=out/'reference.json'
 subprocess.run(['node',str(pathlib.Path(__file__).with_name('c3_reference.js')),str(reference),'6','1600','700'],check=True)
 doc=json.load(open(reference));prior=None
 for a in c['amplitudes']:
    b=Resonant(doc,c,a,prior);u=b.fit();p=out/('stage-'+str(a)+'.json');prior=b.save(p);print(json.dumps({'b0':a,**u}),flush=True)
    export(reference,p,650,out/'world-in.json')
    subprocess.run(['node',str(pathlib.Path(__file__).with_name('c3_world.js')),str(out/'world-in.json'),'128'],check=True)
