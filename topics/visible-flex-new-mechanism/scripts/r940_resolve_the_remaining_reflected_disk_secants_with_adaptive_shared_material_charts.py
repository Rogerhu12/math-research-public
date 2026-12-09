"""Subdivide only undecided material-pair rectangles of the returned directed disk proof."""
import hashlib
import json
import sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from flint import ctx
from r940_tighten_the_returned_reflected_lid_secants_by_local_cubic_jets_and_oblique_exact_separations import LocalJets,ExactHeight,BasisEnclosure,ints

U=2**20

class PairProof:
    def __init__(self,H,B):
        self.f=LocalJets(H,B)
        self.c=LocalJets(H,B)
        self.f.rcenter=self.f.tcenter=False
        self.c.rcenter=self.c.tcenter=True
    @lru_cache(maxsize=600000)
    def box(self,i,j,d):
        N,M=500<<d,160<<d
        x,a,b,_=self.f.boxes(i,N,j%M,M)
        mid,_,_,_=self.c.boxes(2*i+1,2*N,2*(j%M)+1,2*M)
        l,h=ints(x,U);cl,ch=ints(mid,U)
        al,ah=ints(a,U);bl,bh=ints(b,U)
        return tuple(map(np.asarray,(l,h,cl,ch,[al,bl],[ah,bh])))
    def graph(self,i,j,a,c,d):
        M=160<<d
        t=(c-j+M//2)%M-M//2
        if abs(t)>5 or abs(a-i)>6:return False
        jl=j+min(0,t);jh=j+max(0,t)
        ll,hh=self.region(min(i,a),max(i,a),jl,jh,d)
        tang=(ll+hh)/(2.*U)
        if np.linalg.norm(tang[0])==0 or np.linalg.norm(tang[1])==0:return False
        Q=np.linalg.pinv(tang.T)
        Q=np.rint(65536*Q/max(1.,abs(Q).max())).astype(np.int64)
        pos=np.maximum(Q,0);neg=np.minimum(Q,0)
        L=pos@ll.T+neg@hh.T;H=pos@hh.T+neg@ll.T
        return L[0,0]>max(abs(L[1,0]),abs(H[1,0])) and L[1,1]>max(abs(L[0,1]),abs(H[0,1]))
    @lru_cache(maxsize=500000)
    def region(self,lo,hi,left,right,d):
        cells=[self.box(i,j%(160<<d),d) for i in range(lo,hi+1) for j in range(left,right+1)]
        return np.min([v[4] for v in cells],axis=0),np.max([v[5] for v in cells],axis=0)
    def test(self,p,d):
        i,j,a,c=map(int,p);N,M=500<<d,160<<d
        b=self.box(i,j,d);z=self.box(a,c,d)
        if np.any(np.maximum(b[0],z[0])>np.minimum(b[1],z[1])):return 1
        if self.graph(i,j,a,c,d):return 2
        delta=(z[2]+z[3]-b[2]-b[3])/2.
        A=(b[4]+b[5]+z[4]+z[5])/4.
        dirs=[delta,np.cross(A[0],A[1])]
        for v in A:
            dirs.append(delta-v*(delta@v)/max(1.,v@v))
        for v in dirs:
            q=np.rint(128*v/max(1.e-100,abs(v).max())).astype(np.int64)
            pos=np.maximum(q,0);neg=np.minimum(q,0)
            difflo=int(pos@(z[2]-b[3])+neg@(z[3]-b[2]))
            diffhi=int(pos@(z[3]-b[2])+neg@(z[2]-b[3]))
            gap=max(difflo,-diffhi)
            if gap<=0:continue
            def deviation(cell,index):
                ll=cell[4]@pos+cell[5]@neg
                hh=cell[5]@pos+cell[4]@neg
                u=np.maximum(abs(ll),abs(hh))
                return 7*M*int(u[0])+44*(index+1)*int(u[1])
            if 14*N*M*gap>deviation(b,i)+deviation(z,a):return 3
        return 0

def next_level(p):
    i,j,a,c=map(int,p)
    aa=[(2*i+x,2*j+y) for x in range(2) for y in range(2)]
    bb=[(2*a+x,2*c+y) for x in range(2) for y in range(2)]
    return [(*v,*w) for k,v in enumerate(aa) for l,w in enumerate(bb) if (i,j)!=(a,c) or k<=l]

def main():
    cfgp,wp,op,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('world mismatch')
    old=np.load(op);pairs=old['pairs'];d=int(old['depth']) if 'depth' in old else 0
    if len(pairs)!=cfg['expected_pairs'] or d!=cfg['start_depth']:raise ValueError('input coverage mismatch')
    ctx.prec=112;P=PairProof(ExactHeight(cfg['height_cells']),BasisEnclosure(wp))
    for k in range(cfg['rounds']):
        todo=pairs if k==0 else (z for p in pairs for z in next_level(p))
        if k:d+=1
        counts=[0]*4;remain=[]
        for p in todo:
            result=P.test(p,d);counts[result]+=1
            if result==0:remain.append(p)
        pairs=np.asarray(remain,dtype=np.int64).reshape(-1,4)
        print('TRUE_ADAPTIVE_REMAINDERS',d,counts,pairs[:4].tolist(),flush=True)
        np.savez_compressed(out/'remaining-adaptive-material-secant-rectangles.npz',pairs=pairs,depth=d,world_sha=cfg['world_sha'])
        if not len(pairs):print('ALL_MATERIAL_SECANTS_OF_THE_REFLECTED_WORLD_RESOLVED',flush=True);break
        P.box.cache_clear();P.region.cache_clear()
if __name__=='__main__':
    main()
