"""Exact rational quaternion centers, integer angular uncertainty, and continuous translation-box exclusion."""
import ctypes,itertools,json,sys,time
from pathlib import Path
from math import isqrt
import numpy as np

U=1000000
R=397000
arr=np.ctypeslib.ndpointer(dtype=np.int64,flags='C_CONTIGUOUS')
fn=ctypes.CDLL(str(Path('shell.so').resolve())).cover
fn.argtypes=[arr,ctypes.c_int,arr,ctypes.c_int,ctypes.c_int64,ctypes.c_int64,ctypes.c_int,arr]
fn.restype=ctypes.c_int
def ceildiv(a,b):return (a+b-1)//b
def sqrtup(n):
    v=isqrt(n)
    return v+(v*v<n)
def normup(V):
    return np.array([sqrtup(int(i))+10 for i in np.sum(V*V,axis=-1)],dtype=np.int64)
def quat(face,box,d):
    side=1<<d
    v=[2*i+1-side for i in box];v.insert(face,side)
    x,y,z,w=v;den=sum(s*s for s in v)
    A=np.array([[den-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
                [2*(x*y+z*w),den-2*(x*x+z*z),2*(y*z-x*w)],
                [2*(x*z-y*w),2*(y*z+x*w),den-2*(x*x+y*y)]],dtype=np.int64)
    assert np.all(A.T@A==np.eye(3,dtype=np.int64)*den**2)
    d2=0
    for sig in itertools.product((-1,1),repeat=3):
        sig=list(sig);sig.insert(face,0);c=[s+t for s,t in zip(v,sig)]
        dot=sum(s*t for s,t in zip(v,c));S=den*sum(t*t for t in c)
        d2=max(d2,4*U**2 if dot<=0 else ceildiv(4*U**2*(S-dot*dot),S))
    return A,den,sqrtup(d2)
def pack(C,r):
    data=np.empty((C.size//3,4),dtype=np.int64);data[:,:3]=C.reshape(-1,3)
    data[:,3]=np.broadcast_to(r,C.shape[:2]).ravel()
    return data
class Fixture:
    def __init__(self,data,sa,st):
        x=data['upper'][::sa];n=data['normal'][::sa];y=data['lower'][::st];m=data['lower_normal'][::st]
        self.xx=[x+(s*R*n)//U for s in (-1,0,1)]
        self.yy=[y+(s*R*m)//U for s in (-1,0,1)]
        self.n=n;self.m=m;self.loss=data['loss'];self.pole_radius=1614004
        self.norms=[normup(p) for p in self.xx]
        self.dist=ceildiv(data['distance'][::sa,::st]*1000002,1000000)
    def test(self,A,den,dq,depth):
        rot=[(p@A.T)//den for p in self.xx];n=(self.n@A.T)//den
        def loss(v):
            b=np.clip(v,0,U)*(len(self.loss)-1)//U
            return self.loss[b]
        # Each exact source or lower position/normal component differs by <2 units from its input integer.
        # Two signed centers and a rounded exact rotation add <20 units in Euclidean norm.
        err=[20+ceildiv(dq*z,U) for z in self.norms]
        C=self.yy[1][None,:,:]-rot[1][:,None,:]
        upper=pack(C,self.dist+err[1][:,None])
        # At pi/4 the two opposite short initial labels have terminal midpoint equal to the true pole.
        # Their fixed lid partners are opposite, so |pole| <= 1.000002 * 1.614.
        upper=np.vstack((np.array([[0,0,0,self.pole_radius]],dtype=np.int64),upper))
        v=self.dist-loss(abs(n[:,None,2])-dq-8)-loss(abs(self.m[None,:,2])-2)+err[1][:,None]
        lo=int(np.max(C[:,:,2]-v));hi=int(np.min(C[:,:,2]+v))
        if lo>hi:return True,1
        balls=[]
        for s,j,k in ((0,0,2),(-1,1,2),(1,-1,2),(-1,0,1),(1,0,1),(0,-1,1),(0,1,1)):
            Z=self.yy[j+1][None,:,:]-rot[s+1][:,None,:]
            balls.append(pack(Z,k*R-err[s+1][:,None]))
        stat=np.zeros(4,dtype=np.int64)
        ok=fn(upper,len(upper),np.vstack(balls),sum(map(len,balls)),lo,hi,depth,stat)
        return bool(ok),int(stat[0])
def main(src,face,out,level,old=None):
    out.mkdir(parents=True,exist_ok=True)
    with np.load(src) as data:fixtures=[Fixture(data,*v) for v in ((3,5),(2,3),(1,1))]
    if old is None:work=[[0,0,0]];start=0
    else:
        prev=json.loads(old.read_text());assert prev['face']==face
        start=prev['depth']+1
        work=[tuple(2*x+s for x,s in zip(node,sig)) for node in prev['remaining']
              for sig in itertools.product((0,1),repeat=3)]
    rows=[];leaves=[];cnt=0;tic=time.time()
    for d in range(start,level+1):
        todo=[];done=0
        for node in work:
            A,den,delta=quat(face,node,d);ok=False
            if delta<650000:
                ok,c=fixtures[0].test(A,den,delta,5);cnt+=c
                if not ok and delta<175000:ok,c=fixtures[1].test(A,den,delta,7);cnt+=c
                if not ok and d>=5:ok,c=fixtures[2].test(A,den,delta,8);cnt+=c
            if ok:done+=1;leaves.append([d,*node]);continue
            todo.append(node)
        rows.append(dict(depth=d,parent_boxes=len(work),closed=done,open=len(todo),translation_boxes=cnt,elapsed=time.time()-tic))
        record=dict(face=face,depth=d,rows=rows,remaining=todo,discharged=leaves)
        (out/'certificate.json').write_text(json.dumps(record,separators=(',',':')))
        print('EXACT_PROPER_ROTATION_PARTITION',face,json.dumps(rows[-1]),flush=True)
        if not todo:break
        work=[tuple(2*x+s for x,s in zip(node,sig)) for node in todo for sig in itertools.product((0,1),repeat=3)]
if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]),int(sys.argv[4]),*(Path(x) for x in sys.argv[5:]))
