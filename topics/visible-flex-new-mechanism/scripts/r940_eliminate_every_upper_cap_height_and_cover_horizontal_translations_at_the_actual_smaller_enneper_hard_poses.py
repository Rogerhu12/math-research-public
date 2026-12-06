"""Intersect all vertical pose intervals for hard intrinsic chords and true signed ball centers."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from paths import cap

H=2.0048;QMARK=.8352;R=.397;K=np.sqrt(1.000001/.999999)
def loss(val,L):
    a=np.arcsin(np.minimum(1.,abs(val)));v=np.minimum(a,L/(2*R))
    return R*(v-np.sin(a)+np.sin(a-v))

def intervals(lo,hi,low,high):
    use=(low<hi)&(high>lo)&(high>low)
    if not np.any(use):
        return [[lo,hi]] if lo<=hi else []
    # Floating-point necessary screen. Leave a small margin around a putative gap.
    starts=low[use]+1e-9;ends=high[use]-1e-9
    use=starts<ends
    ids=np.argsort(starts[use]);starts=starts[use][ids];ends=ends[use][ids]
    envelopes=np.maximum.accumulate(ends)
    left=np.maximum(lo,np.r_[lo,envelopes]);right=np.minimum(hi,np.r_[starts,hi])
    keep=left<=right
    return np.column_stack((left[keep],right[keep])).tolist()

class Slab:
    def __init__(self,data,t,rotation,step):
        P,N,M=data['positions'],data['normal'],data['labels']
        sa=data['selected'];st=data['targets'][len(sa):]
        # Pick a fixed subcollection per actual source circle, including both weak sectors.
        uniq=np.arange(len(sa))[::step]
        sub=np.arange(len(st))[::step+1]
        self.a=sa[uniq];self.b=st[sub]
        x,Nx=cap(M[self.a,1],M[self.a,2],t,H)
        x=x-np.array([0.,0.,H])
        x=x@rotation.T;Nx=Nx@rotation.T
        y=P[self.b];Ny=N[self.b]
        U=K*data['true_upper'][np.ix_(uniq,len(sa)+sub)]
        dx=x[:,None,:]-y[None,:,:];self.xyz=dx.reshape(-1,3)
        self.path=U.ravel()
        self.dv=(U-loss(Nx[:,None,2],U)-loss(Ny[None,:,2],U)).ravel()
        self.dzlo=np.max(-self.dv-self.xyz[:,2]);self.dzhi=np.min(self.dv-self.xyz[:,2])
        d0=np.linalg.norm(P[self.a,None,:]-y[None,:,:],axis=2)
        radius=2*R*np.sin(np.minimum(np.pi/2,d0/(2*R*K)))
        masks=[];dist=[]
        for s,h,f in ((0,0,0),(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)):
            masks.append((dx+s*R*Nx[:,None,:]-h*R*Ny[None,:,:]).reshape(-1,3))
            dist.append(radius.ravel() if f==0 else np.full(dx.shape[:2],R*f).ravel())
        self.forbid=np.concatenate(masks);self.D=np.concatenate(dist)
    def cut(self,h,ex,depth):
        # Axis-wise box reach (min,max) is tighter than a Euclidean center radius.
        a=np.abs(self.xyz[:,:2]+h)-ex
        dh=np.maximum(0.,a);dh2=(dh*dh).sum(1)
        qq=self.path*self.path-dh2
        if qq.min()< -1e-8:return []
        q=np.sqrt(np.maximum(0.,qq))+1e-8
        lo=max(-2.33,self.dzlo-1e-8,float(np.max(-self.xyz[:,2]-q)))
        hi=min(2.33,self.dzhi+1e-8,float(np.min(-self.xyz[:,2]+q)))
        if lo>hi+1e-8:return []
        hi=max(hi,lo)
        # A smaller forbidden projection excludes only heights invalid throughout the whole horizontal box.
        f=self.forbid
        xs=np.abs(f[:,0]+h[0])+ex
        ys=np.abs(f[:,1]+h[1])+ex
        valid=(xs<self.D)&(ys<self.D)
        z=f[valid,2];v=self.D[valid]**2-xs[valid]**2-ys[valid]**2
        pos=v>1e-12;z=z[pos];rr=np.sqrt(v[pos])
        return intervals(lo,hi,-z-rr,-z+rr)
    def cover(self,depth):
        todo=[(np.zeros(2),2.33,0)];opens=[];cert=0;vis=0
        while todo:
            h,rad,d=todo.pop();height=self.cut(h,rad,d);vis+=1
            if not height:cert+=1;continue
            if d==depth:
                here=self.cut(h,0.,d)
                opens.append([*h,rad,height,here])
                if len(opens)>=12 and any(i[-1] for i in opens):
                    return vis,cert,opens,False
                continue
            rad/=2
            for dx,dy in ((1,1),(1,-1),(-1,1),(-1,-1)):
                todo.append((h+rad*np.array([dx,dy]),rad,d+1))
        return vis,cert,opens,True

def main(path,poses,out):
    out.mkdir(exist_ok=True,parents=True);run=json.loads(poses.read_text())
    with np.load(path) as z:data={k:z[k] for k in z.files}
    records=[]
    for stage in (3,6):
        t=run[stage]['time'];angles=[np.asarray(run[stage]['parameters'][:3])]
        for a in (0,np.pi/4,np.pi/2,.75*np.pi,np.pi):
            for v in ([1,0,0],[0,1,0],[0,0,1],[.7071067811865475,.7071067811865475,0]):
                angles.append(a*np.asarray(v))
        angles=np.unique(np.around(angles,12),axis=0)
        for j,vec in enumerate(angles):
            Q=Rotation.from_rotvec(vec).as_matrix()
            coarse=Slab(data,t,Q,16)
            v,n,boxes,done=coarse.cover(6)
            if boxes:
                fine=Slab(data,t,Q,8)
                vv,nn,new,done=fine.cover(7);v+=vv;n+=nn;boxes=new
            row=dict(stage=stage,rotvec=vec.tolist(),evaluations=v,whole_empty=bool(done and not boxes),
                     undecided_or_feasible=len(boxes),sample_feasible=sum(bool(z[-1]) for z in boxes),
                     complete_traversal=done,boxes=boxes)
            records.append(row)
            print('ALL_TRANSLATIONS_AT_FIXED_ROTATION',json.dumps({k:z for k,z in row.items() if k!='boxes'}),flush=True)
            (out/'true-vertical-intervals.json').write_text(json.dumps(records,allow_nan=False))
if __name__=='__main__':main(*map(Path,sys.argv[1:4]))
