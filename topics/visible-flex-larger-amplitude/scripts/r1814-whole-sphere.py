"""Full centrally inverted Jacobi sphere. HIGHER_POWER 0..3.
Use R1806 seed/ and R1810 outer/ as siblings of the working directory.
Put the R1810 program and both imported geometry modules alongside this file.
"""
import os,hashlib
from pathlib import Path
word=int(os.environ["HIGHER_POWER"])
os.environ["HIGHER_POWER"]=str(word//2*2)
s=Path("r1810-world-polar.py").read_text().split("\nact_test()\n")[0]
s=s.replace('Lc=kron(csr_matrix(self.B[ix].reshape(-1,M)),eye(P),format="csr")','Lc=self.maps(ix,3)')
exec(s.replace("P*6,H.shape[0]", "int((A.row-A.col).max())+1,H.shape[0]"))
import warnings
outer=Path("../outer/world-tilted-disk.npz")
assert hashlib.sha256(outer.read_bytes()).hexdigest()=={0:"bf4364cabefa6be461650f4a6c8970ec5d74d4704afade3de8d72f8939c0adb6",2:"e1936364fef869a0ed52d713ff0c8ef7510d3520f6bf4e5828d51e4988c983ee"}[i]
north=np.load(outer)
oldsp=sp;oldM=M;oldedges=edges
nc=20 if i==0 else 28
edges=np.r_[np.arange(nc)*(2/nc),oldedges]
knots=np.r_[np.zeros(5),edges,np.repeat(end,5)]
M=len(knots)-9
sp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False)
# The pole translations use an odd C2 profile saturating after four cells.
length=edges[4]
qstar=-root
orders=np.r_[0,np.arange(1,j+1),np.arange(1,j+1)]
odd=orders%2==1
idx=np.arange(M*P).reshape(M,3,dof)
a0=idx[0,:,0]
Q=eye(M*P,format="lil")
for line in range(3):
    for k in range(dof):
        x,y,z=idx[:3,line,k]
        if odd[k]:
            Q[y,y]=0;Q[y,x]=1.
        else:
            Q[x,x]=0;Q[z,z]=0;Q[z,y]=3.
Q=Q.tocsr()
def blend(J,Z,b):
    a,u,v=[x[:,None,None] for x in b]
    r=J+a*(Z-J)
    r[1]+=u*(Z[0]-J[0])
    r[3]+=v*(Z[0]-J[0])+2*u*(Z[1]-J[1])
    r[4]+=u*(Z[2]-J[2])
    return r
def create(y,q,t):
    X,Y=m.jets(y,q,root)
    initial=X+(1-2*t)*Y
    if t in (0.,1.):return initial
    P=initial.copy()
    ind=y>.65
    if np.any(ind):P[...,2][:,ind,:]=base(y[ind],q,t,X[:,ind],Y[:,ind],m.raw(y[ind]))
    a,b=.73,2.
    v=np.clip((y-a)/(b-a),0,1)
    w=v**3*(10+v*(-15+6*v))
    dw=30*v*v*(1-v)**2/(b-a)
    dd=60*v*(1-v)*(1-2*v)/(b-a)**2
    if word%2:initial=X+m.jets(y,q,root-np.pi*t/2)[1]
    return blend(initial,P,[w,dw,dd])
class Whole(Graph):
    def __init__(self,y,nq,train=False):
        with np.errstate(invalid="ignore",divide="ignore"):
            super().__init__(y,nq,False)
        s=np.clip(y/length,0,1)
        self.H=np.array([(15*s-10*s**3+3*s**5)/8,15*(1-s*s)**2/(8*length),
                      -7.5*s*(1-s*s)/length**2])
        self.scale=.00035
        if train:self.L=self.maps(np.arange(len(y)),2)
    def maps(self,ix,k):
        L=kron(csr_matrix(self.B[ix,:k].reshape(-1,M)),eye(P),format="csr")@Q
        a,b,_=self.rad
        h1=self.H[1,:,None]/a
        h2=(self.H[2,:,None]-2*b*h1)/a
        H=np.stack([0*h1,h1,h2],1)[ix,:k].reshape(-1,3)
        ind,c=np.nonzero(H)
        extra=csr_matrix((H[ind,c],(ind*P+a0[c],a0[c])),shape=L.shape)
        return L+extra
    def set(self,t):
        self.ref=create(self.y,self.q,t)
        self.p0=create(np.array([0.]),np.array([qstar]),t)[0,0,0]
        X,Y=m.jets(np.array([0.]),np.array([qstar]),root)
        X,Y=X[0,0,0],Y[0,0,0]
        self.target=(1-t)*np.linalg.norm(X+Y)+t*np.linalg.norm(X-Y)
        U=np.exp(1j*qstar*np.arange(1,j+1))
        self.W=np.r_[1.,U.real,U.imag]*odd
    def xyz(self,v):
        X=super().xyz((Q@v.ravel()).reshape(M,3,dof))
        X[[0,1,3]]+=self.H[:,:,None,None]*v[0,:,0]
        return X
    def length(self,v):
        p=self.p0+v[0]@self.W
        z=np.linalg.norm(p)
        J=np.zeros_like(v)
        J[0]=(p/z)[:,None]*self.W
        return 12*(z-self.target),12*J.ravel()
    def objective(self,v,jac=True):
        r,g=self.length(v)
        if not jac:return self.evaluate(v)[0]+r*r
        loss,d,H=self.evaluate(v,True)
        A=csr_matrix(g[None])
        return loss+r*r,d+r*g,H+A.T@A
    def measure(self,v):
        vals,rim,norms,forms=self.evaluate(v,check=True)
        X,U,V,B,C,D=self.xyz(v)
        E,F,G=dot(U,U),dot(U,V),dot(V,V)
        det=E*G-F*F
        N=np.cross(V,U)/np.sqrt(det)[...,None]
        T=np.array([1.,1.,.5])
        sup=dot(N,(X-.32*N)*T)
        maxlen=np.sqrt(dot(X,X)).max()
        area=np.sqrt(det/self.det)
        minus=np.roll(rim,self.nq//2,axis=1)
        parity=np.max(abs(rim+np.array([1,-1,1,1,-1,1])[:,None,None]*minus))
        r,_=self.length(v)
        err=np.maximum.reduce([abs(E/self.g1-1),abs((F-self.g2)/np.sqrt(self.g1*self.g3)),abs(G/self.g3-1)])
        return np.r_[vals,r/12,self.target+r/12,sup.min(),maxlen,area.min(),parity,
             err[self.y>=2.].max(),err[(self.y>=.50)&(self.y<2.)].max()],rim
def startval(v):
    # Smooth continuation of the earlier cap coefficients with a flat inner cutoff.
    grid=rows(5)
    y=np.maximum(2.,grid)
    A=oldsp(y)
    a=(A@v.reshape(oldM,P)).reshape(-1,3,dof)
    d=grid-2.
    below=d<0
    for k in [1,2]:
        z=(oldsp(2.,k)@v.reshape(oldM,P)).reshape(3,dof)
        a[below]+=z*(d[below]**k/(1 if k==1 else 2))[:,None,None]
    x=np.clip(1+d/.32,0.,1.)
    a*=((10+x*(-15+6*x))*x**3)[:,None,None]
    arr=np.linalg.lstsq(sp(grid),a.reshape(len(x),P),rcond=1.e-14)[0].reshape(M,3,dof)
    arr[:3]=0.
    return arr
def derivative_check():
    R=Whole(np.array([0.,.041,.153,.36,.96,1.12,1.98,2.57,5.51]),30,True)
    R.set(.375)
    gen=np.random.default_rng(1814)
    z=gen.normal(size=(M,3,dof))*.0003
    h=gen.normal(size=z.shape);h/=np.linalg.norm(h)
    eps0=1.e-7
    val,grad,H=R.objective(z)
    d1=(R.objective(z+eps0*h,False)-R.objective(z-eps0*h,False))/(2*eps0)
    d2=2*h.ravel()@grad
    print("SLOPE",word,d1,d2,abs(d1-d2),flush=True)
    assert abs(d1-d2)<3.e-6*max(1.,abs(d2))
    band(H)
derivative_check()
fit=Whole(rows(3),na,True)
test=Whole(np.r_[rows(7),np.linspace(8.54,14.98,56)],144)
states=[];readings=[];seams=[];history=[]
frames=north["frames"]
for idx,frame in enumerate(frames):
    t=frame/8;fit.set(t);test.set(t)
    v=startval(north["states"][idx])
    before=test.measure(v)[0]
    print("INITIAL",word,frame,*before,flush=True)
    lam=.001
    step=-1
    if frame not in (0,8):
        for step in range(58):
            loss,rhs,Hs=fit.objective(v)
            H0=band(Hs);ini=H0[0].copy()
            diag=np.maximum(1.e-13,ini)
            for trial in range(15):
                H0[0]=ini+diag*lam
                try:dv=solveh_banded(H0,-rhs,lower=True,check_finite=False)
                except np.linalg.LinAlgError:lam*=5;continue
                dv/=max(1.,abs(dv).max()/1.5)
                vn=v+dv.reshape(v.shape)
                new=fit.objective(vn,False)
                rate=(loss-new)/max(1.e-32,-2*rhs@dv-dv@(Hs@dv))
                if rate>1.e-4:
                    lam=max(2.e-13,lam*(.3 if rate>.72 else 2.2 if rate<.27 else .98))
                    history.append([frame,step,loss,new,lam])
                    v=vn;break
                lam*=4
            else:break
            if loss-new<max(1.e-27,loss*3.e-11):break
    train=fit.measure(v)[0]
    vals,rim=test.measure(v)
    row=np.r_[frame,step,abs(v).max(),before[3],train[3],vals]
    print("WHOLE",word,*row,flush=True)
    states.append(v);seams.append(rim);readings.append(row)
file="centrally-inverted-globe.npz"
np.savez_compressed(file,case=word,frames=frames,knots=knots,states=states,readings=readings,
                    seams=seams,history=history)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
