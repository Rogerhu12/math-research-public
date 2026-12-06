"""Four closed quaternion faces, reflected by sign only, and all three translation coordinates."""
import json,sys,ctypes,itertools,time
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from paths import cap

Q=.8352;H=2.0048;R=.397;K=1.000002;UNIT=1000000
WIRE=ctypes.CDLL(str(Path('shell.so').resolve())).cover
arr=np.ctypeslib.ndpointer(dtype=np.int64,flags='C_CONTIGUOUS')
WIRE.argtypes=[arr,ctypes.c_int,arr,ctypes.c_int,ctypes.c_int64,ctypes.c_int64,ctypes.c_int,arr]
WIRE.restype=ctypes.c_int

class Fixture:
    def __init__(self,data,sa,st):
        self.a=data['selected'][::sa]
        original=data['selected'];targets=data['targets'][len(original):]
        self.b=targets[::st]
        meta=data['labels'][self.a]
        self.x,self.n=cap(meta[:,1],meta[:,2],np.pi/4,H);self.x[:,2]-=H
        self.y=data['positions'][self.b];self.m=data['normal'][self.b]
        self.U=K*data['true_upper'][::sa,len(original)::st]
        self.xx=np.linalg.norm(self.x,axis=1)
        self.sources=[self.x+s*R*self.n for s in (-1,0,1)]
        self.sizes=[np.linalg.norm(x,axis=1) for x in self.sources]
        self.dest=[self.y+s*R*self.m for s in (-1,0,1)]
        d0=np.linalg.norm(data['positions'][self.a,None,:]-self.y[None,:,:],axis=2)
        assert np.min(d0)>np.pi*R*K
    @staticmethod
    def ball(center,radii,upper):
        shape=center.shape[:2];z=np.empty((np.prod(shape),4),dtype=np.int64)
        z[:,:3]=np.rint(center.reshape(-1,3)*UNIT).astype(np.int64)
        d=np.broadcast_to(radii,shape).ravel()*UNIT
        z[:,3]=np.ceil(d+3).astype(np.int64) if upper else np.floor(d-3).astype(np.int64)
        return z
    def test(self,M,delta,depth):
        rotated=[x@M.T for x in self.sources]
        n=self.n@M.T
        centers=self.y[None,:,:]-rotated[1][:,None,:]
        # Roundoff and physical reconstruction allowances always weaken these necessary inequalities.
        pad=.0003
        up=self.ball(centers,self.U+delta*self.xx[:,None]+pad,True)
        def loss(nv):
            q=np.arcsin(np.clip(nv,0,1))
            c=np.minimum(q,self.U/(2*R))
            return R*(c-np.sin(q)+np.sin(q-c))
        v=self.U-loss(np.maximum(0,abs(n[:,None,2])-delta-1e-5))-loss(np.maximum(0,abs(self.m[None,:,2])-1e-5))
        v+=delta*self.xx[:,None]+pad
        lo=int(np.floor(UNIT*np.max(centers[:,:,2]-v)))-3
        hi=int(np.ceil(UNIT*np.min(centers[:,:,2]+v)))+3
        if lo>hi:return True,1
        arrs=[]
        for s,j,k in ((0,0,2),(-1,1,2),(1,-1,2),(-1,0,1),(1,0,1),(0,-1,1),(0,1,1)):
            Z=self.dest[j+1][None,:,:]-rotated[s+1][:,None,:]
            rr=k*R-delta*self.sizes[s+1][:,None]-pad
            arrs.append(self.ball(Z,rr,False))
        forbid=np.ascontiguousarray(np.vstack(arrs));stat=np.zeros(4,dtype=np.int64)
        ok=WIRE(up,len(up),forbid,len(forbid),lo,hi,depth,stat)
        return bool(ok),int(stat[0])

def quaternion(face,mid,half):
    q=np.insert(mid,face,1.);q=q/np.linalg.norm(q)
    corners=np.array([np.insert(mid+half*np.array(s),face,1.) for s in itertools.product((-1.,1.),repeat=3)])
    dots=(corners@q)/np.linalg.norm(corners,axis=1)
    # The solid cone q.v >= min(dots)|v| is convex. The four cube charts cover SO(3).
    c=max(0.,min(1.,dots.min()-2e-14))
    return Rotation.from_quat(q).as_matrix(),2*np.sqrt(1-c*c)+1e-10

def solve(data,face,out,level):
    coarse=Fixture(data,3,5);fine=Fixture(data,2,3)
    work=[(0,0,0)];rows=[];nworld=0;remaining=[];start=time.time()
    for d in range(level+1):
        todo=[];done=0;half=2.**(-d)
        for i,j,k in work:
            mid=-1+half*(1+2*np.array([i,j,k]))
            M,dq=quaternion(face,mid,half)
            ok=False
            if dq<.65:
                ok,cost=coarse.test(M,dq,5);nworld+=cost
                if not ok and dq<.17:
                    ok,cost=fine.test(M,dq,7);nworld+=cost
            if ok:done+=1;continue
            todo.append([i,j,k])
        rows.append(dict(depth=d,input=len(work),discharged=done,remaining=len(todo),cumulative_translation_boxes=nworld,
                         elapsed=time.time()-start))
        print('WHOLE_ROTATION_CHART_LAYER',face,json.dumps(rows[-1]),flush=True)
        remaining=todo
        (out/'layers.json').write_text(json.dumps(dict(face=face,rows=rows,depth=d,remaining=remaining)))
        if not todo:break
        work=[(2*i+a,2*j+b,2*k+c) for i,j,k in todo for a,b,c in itertools.product((0,1),repeat=3)]
    return rows
if __name__=='__main__':
    out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    with np.load(sys.argv[1]) as z:data={k:z[k] for k in z.files}
    solve(data,int(sys.argv[2]),out,int(sys.argv[4]))
