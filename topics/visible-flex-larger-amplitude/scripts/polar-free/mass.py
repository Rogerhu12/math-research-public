"""Global sign-changing curvature mass coordinates, original polar states.
Use the actual saved Cartesian parent on fixed meridian 3. No fitting replay."""
import os,pathlib,hashlib,zipfile,numpy as np,json
from scipy.linalg import solve
from scipy.fft import dct
word=int(os.environ['MASS_GC'])
raw=pathlib.Path('parent.zip').read_bytes()
assert len(raw)==2331675 and hashlib.sha256(raw).hexdigest()=='a27f05373738a9f5e0cdc90900f9b4ec800b250b0832dc8a0ab57272e13249ba'
with zipfile.ZipFile('parent.zip') as z:
    for name in ['fixed.npz','metric.json','p_source.py']:
        key,=[n for n in z.namelist() if n.split('/')[-1]==name]
        pathlib.Path('orig_'+name).write_bytes(z.read(key))
ap=pathlib.Path('orig_p_source.py').read_bytes()
assert hashlib.sha256(ap).hexdigest()=='c095f4c30e96b69710bb1216dc7b8ec49481f0f4ed796317228e59dd9490361b'
s=ap.decode();ns={}
os.environ['CAP_WORD']='5'
exec(s[:s.index('def shoot')]+s[s.index('class Grid'):s.index('allrows=')],ns)
parent=ns['Grid'](86,38)
V=np.load('orig_fixed.npz')['v38']
prevw=json.loads(pathlib.Path('orig_metric.json').read_text())[-1]['W']
init=parent.full(V,prevw)
orig=(1.46,-3.,2.3,0.,0.)
new=[orig,(1.60,-3.,2.3,0.,0.),(1.44,-4.2,4.25,-.9,0.),(1.56,-1.6,-.2,1.05,0.),
     (1.49,-2.7,5.4,-7.,3.6),(1.38,-2.4,0.,2.8,-1.6)][word]
def setm(t):
    global H,b,d,e,f
    H,b,d,e,f=np.array(orig)*(1-t)+np.array(new)*t
def geom(x,a):
    v=1-x*x; y=x*x
    U=1+y*(a+y*(b+y*(d+y*(e+y*f))))
    Up=x*(2*a+y*(4*b+y*(6*d+y*(8*e+10*y*f))))
    Upp=2*a+y*(12*b+y*(30*d+y*(56*e+90*y*f)))
    P=v*Up-x*U
    V2=H*H*v+P*P
    return v*U/np.sqrt(V2),-P/np.sqrt(V2),U*(U+2*x*v*Up-v*v*Upp)/V2,H/(U*np.sqrt(V2)),U
def project(x,z):
    c=dct(z,type=1,axis=0)/(len(z)-1)
    c[[0,-1]]*=.5
    return np.polynomial.chebyshev.chebval(1-2*x,c).T
class Grid(ns['Grid']):
    def __init__(self,N,J,wide=0):
        super().__init__(N,J)
        self.M=4*J+5+wide
        self.q=(np.arange(self.M)+.5)*np.pi/self.M
        self.C=np.cos(self.k[:,None]*self.q)
        self.S=np.sin(self.k[1:,None]*self.q)
        self.PC=2*self.C.T/self.M;self.PC[:,0]*=.5
        self.PS=2*self.S.T/self.M
        k=2*np.arange(1,2*J+1)[:,None]
        self.prim=(np.cos(k*self.q).T*(2/self.M))@(np.sin(k*self.q)/k)
        self.Cq=-self.S*self.k[1:,None]
        self.Sq=self.C[1:]*self.k[1:,None]
    def pole(self,sigma):
        t=self.q.astype(np.result_type(sigma,float));m=np.sqrt(1+sigma**2)
        for _ in range(11):t-=(t+.5*sigma/m*np.sin(2*t)-self.q)/(1+sigma/m*np.cos(2*t))
        p=1/(m+sigma*np.cos(2*t))
        return np.r_[p@self.PC,(p*sigma*np.sin(2*t))@self.PS]
    def full(self,v,W):
        u=np.zeros(self.free.shape,dtype=v.dtype)
        u[self.free]=v[:-2];u[-1]=self.pole(v[-2]);u[0,1]=-W
        return u
    def vec(self,u,sg,a):return np.r_[u[self.free],sg,a]
    def start(self):
        z=project(self.x,init)
        q=self.q[None,:].repeat(len(z),axis=0)
        for _ in range(12):
            arg=q[:,None,:]*parent.k[None,1:,None]
            n=z[:,0:1]+np.einsum('ij,ijk->ik',z[:,1:39],np.cos(arg))
            defect=z[:,0:1]*(q-self.q)+np.einsum('ij,ijk->ik',z[:,1:39]/parent.k[1:],np.sin(arg))
            q-=defect/n
        assert np.max(abs(defect))<1e-11
        m=np.einsum('ij,ijk->ik',z[:,39:],np.sin(arg))
        u=np.c_[(1/n)@self.PC,(m/n)@self.PS]
        return self.vec(u,V[-2],V[-1]),-u[0,1]
    def field(self,u,B,c,la):
        J=self.J
        p=u[:,:J+1]@self.C;y=u[:,J+1:]@self.S
        h=p*p*la[:,None]+y*y-la[:,None];T=h@self.prim
        pt=u[:,1:J+1]@self.Cq;yt=u[:,J+1:]@self.Sq
        a=u[:,0:1]
        P=a*yt+c[:,None]*(h*p+T*pt)
        Y=-la[:,None]*a*pt+c[:,None]*((1+la[:,None]+h)*y+T*yt)
        return p,y,h,T,pt,yt,P,Y
    def fun(self,v,W,jac=False):
        u=self.full(v,W)
        B,c,l,chi,U=geom(self.x,v[-1])
        p,y,h,T,pt,yt,P,Y=self.field(u,B,c,l)
        F=B[:,None]*(self.D@u)-np.c_[P@self.PC,Y@self.PS]
        J,N=self.J,self.N
        F[-1,0]=F[0,J+1]
        f=F[self.rows]
        if not jac:return f
        bsize=2*J+1
        # Differentiate each angular block separately, then insert radial D.
        M=np.kron(B[:,None]*self.D,np.eye(bsize)).reshape(N+1,bsize,N+1,bsize)
        dp=np.vstack((self.C,0*self.S));dy=np.vstack((0*self.C,self.S))
        dpt=np.vstack((self.C[0]*0,self.Cq,self.S*0))
        dyt=np.vstack((0*self.C,self.Sq))
        for i in range(N):
            dh=2*(l[i]*p[i]*dp+y[i]*dy);dt=dh@self.prim
            dP=u[i,0]*dyt+c[i]*(h[i]*dp+dh*p[i]+T[i]*dpt+dt*pt[i])
            dY=-l[i]*u[i,0]*dpt+c[i]*((1+l[i]+h[i])*dy+y[i]*dh+T[i]*dyt+dt*yt[i])
            dP[0]+=yt[i];dY[0]-=l[i]*pt[i]
            M[i,:,i,:]-=np.c_[dP@self.PC,dY@self.PS].T
        M[-1,0]=M[0,J+1]
        G=M[self.rows]
        vp=v.astype(complex);vp[-2]+=1j*1e-19
        va=v.astype(complex);va[-1]+=1j*1e-19
        return f,np.c_[G[:,self.free],self.fun(vp,W).imag*1e19,self.fun(va,W).imag*1e19]
    def solve(self,v,W):
        for it in range(18):
            f,A=self.fun(v,W,True)
            norm=max(abs(f))
            if norm<1e-11:return v,it,norm,True
            delta=solve(A,-f,overwrite_a=True,check_finite=False)
            for j in range(12):
                vt=v+2.**-j*delta
                if abs(vt[-2])>.65 or np.max(abs(vt))>20:continue
                p=self.full(vt,W)[:,:self.J+1]@self.C
                if p.min()<.06 or p.max()>11:continue
                loss=max(abs(self.fun(vt,W)))
                if loss<norm:
                    v=vt;break
            else:break
        return v,it,max(abs(self.fun(v,W))),False
    def audit(self,v,W):
        u=self.full(v,W);J=self.J
        x=(1-np.cos((np.arange(2*self.N)+.5)*np.pi/(2*self.N)))*.5
        z=project(x,u);dz=project(x,self.D@u)
        B,c,la,ch,U=geom(x,v[-1])
        gg=Grid(5,J,wide=3*J)
        p,y,h,T,pt,yt,P,Y=gg.field(z,B,c,la)
        err1=B[:,None]*(dz[:,:J+1]@gg.C)-P
        err2=B[:,None]*(dz[:,J+1:]@gg.S)-Y
        n=1/p;m=y/p;l=(h+la[:,None])/p
        C=.5*ch[:,None]*(abs(n+l)+np.hypot(n-l,2*m))
        waist=u[0,:J+1]
        # Integrals of p sin and p cos over the first quadrant.
        t=self.k
        a=sum(waist/(1-t*t));b0=sum(waist*(-1.)**np.arange(len(t))/(1-t*t))
        waistC=max(np.max(1/(waist@gg.C)),np.max(abs(geom(0.,v[-1])[2]*(waist@gg.C))))
        return dict(off=max(abs(err1).max(),abs(err2).max()),C=C.max(),waistC=waistC,
                    pmin=p.min(),pmax=p.max(),waist4=waist[2],waist6=waist[3],
                    mismatch=waist[0]-1,gap=abs(a-b0),xw=a,yw=b0,a=v[-1],sigma=v[-2])
out=[];states={}
for N,J in [(32,9),(48,15),(62,21)]:
    g=Grid(N,J)
    setm(0)
    v,w0=g.start()
    plan=[(0.,w0)]
    if word:plan+=[(t,w0) for t in [.2,.4,.6,.8,1.]]
    plan+=[(1.,w) for w in [.48,.52,.56,.60,.64,.68,.72,.76,.8,.84,.88,.92,.96,1.,1.04] if w>w0]
    prev=None;last=None
    for ii,(t,w) in enumerate(plan):
        setm(t)
        seed=v.copy()
        if prev is not None and last[0]==t and last[1]!=w:
            seed=v+(v-prev)*min(1.1,(w-last[1])/.04)
        vt,it,err,ok=g.solve(seed,w)
        row=dict(N=N,J=J,W=w,t=t,it=it,err=err,ok=ok,**g.audit(vt,w))
        print('MASS',json.dumps(row));out.append(row)
        states['w%d_%d'%(N,ii)]=vt
        if not ok:break
        prev=v if last and last[0]==t else None
        last=(t,w);v=vt
pathlib.Path('return.json').write_text(json.dumps(out))
np.savez_compressed('mass.npz',**states)
for name in ['mass.npz','return.json']:
    data=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
