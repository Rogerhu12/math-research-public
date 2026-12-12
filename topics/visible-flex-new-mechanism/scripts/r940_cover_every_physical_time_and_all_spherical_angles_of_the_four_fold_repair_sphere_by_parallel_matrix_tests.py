"""Cover the actual upper and lower parallel surfaces of the repaired degree-ten sphere."""
from collections import OrderedDict
from fractions import Fraction
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from numba import njit
import r940_certify_both_actual_diameters_and_marked_positions_of_the_sphere_after_releasing_its_initial_tenth_degree_profile as end

dy=end.dy
mass=end.mass

def read_box(x):return dy(x[0]).union(dy(x[1]))
def polynomial_range(rec,key,a,b):
    lo,hi=rec['left'],rec['right']
    assert lo<=a<b<=hi
    x=2*(dy(a)+dy(b)-2*dy(lo))/(2*dy(hi-lo))-1
    rad=dy(b-a)/dy(hi-lo)
    c=[read_box(v) for v in rec[key]]
    T=[arb(1),x];D=[arb(0),arb(1)]
    for i in range(2,len(c)):
        T.append(2*x*T[-1]-T[-2]);D.append(2*T[-2]+2*x*D[-1]-D[-2])
    val=sum(k*v for k,v in zip(c,T));slope=sum(k*v for k,v in zip(c,D))
    second=sum(abs(v)*(k*k)*(k*k-1)/3 for k,v in enumerate(c))
    err=abs(slope)*rad+rad*rad*second/2+dy(rec['tail'+key])
    return val+arb(0,1)*err.upper()
def offsets(rec,a,b,ref,base,R):
    m=polynomial_range(rec,'M',a,b);e=polynomial_range(rec,'E',a,b)
    if not e>0:return None
    k=(e/ref).sqrt()
    lo=(base-R)*k-m/(4*arb.pi());hi=(base+R)*k-m/(4*arb.pi())
    return float(lo.lower())-2e-11,float(hi.upper())+2e-11

def subweights(l,h):
    def split(V,t):
        a=[V[0]];b=[V[-1]]
        while len(V)>1:
            V=[[(1-t)*x+t*y for x,y in zip(p,q)] for p,q in zip(V,V[1:])]
            a.append(V[0]);b.append(V[-1])
        return a,b[::-1]
    V=[[Fraction(int(i==j)) for j in range(6)] for i in range(6)]
    V=split(V,h)[0]
    if l:V=split(V,l/h)[1]
    assert all(sum(v)==1 and min(v)>=0 for v in V)
    return np.array(V,dtype=float)

class Sphere:
    def __init__(self,B,n,cache_bytes):
        self.B=B;self.rules={};self.cache=OrderedDict();self.size=0;self.limit=cache_bytes
        self.M=np.max([end.geomlimits(row,n)[1] for row in B],axis=0)+2e-9
    def nodes(self,n,indices):
        if n not in self.rules:self.rules[n]=end.kernel(2*n,False,False)
        k=self.rules[n];width=2*n;rows,inv=np.unique(indices//width,return_inverse=True);cols=indices%width
        answer=np.empty((len(indices),6,6))
        for i,row in enumerate(rows):
            key=n,int(row)
            if key not in self.cache:
                a=np.einsum('i,tijf->jtf',k[row],self.B,optimize=True).reshape(32,36)
                v=(k@a).reshape(width,6,6)
                while self.cache and self.size+v.nbytes>self.limit:
                    _,q=self.cache.popitem(last=False);self.size-=q.nbytes
                self.cache[key]=v;self.size+=v.nbytes
            self.cache.move_to_end(key);sel=inv==i
            answer[sel]=self.cache[key][cols[sel]]
        return answer

@njit
def unresolved(ids,sites,mapper,M,n,lower,upper):
    flags=np.zeros(len(ids),np.uint8);h=np.pi/n
    for i in range(len(ids)):
        x=np.empty((6,2))
        for k in range(6):
            lo=1e40;hi=-1e40
            for q in range(4):
                z=sites[mapper[i,q],:,k]
                lo=min(lo,np.min(z));hi=max(hi,np.max(z))
            er=25*h*h*M[k]+2e-9
            x[k,0]=lo-er;x[k,1]=hi+er
        u,p,q,A,B,C=x
        if u[0]<=.05:flags[i]=1;continue
        sq=mass.add(mass.add(mass.sq(u),mass.sq(p)),mass.sq(q));w=mass.outward(np.sqrt(sq[0]),np.sqrt(sq[1]))
        if 1/w[1]+lower<1e-10:flags[i]=1;continue
        vw=mass.mul(u,mass.outward(1/w[1],1/w[0]));uu=mass.outward(1/u[1]**2,1/u[0]**2)
        a=mass.add((1.,1.),mass.mul(mass.sq(p),uu));b=mass.mul(mass.mul(p,q),uu);c=mass.add((1.,1.),mass.mul(mass.sq(q),uu))
        for lam in (lower,upper):
            v=mass.scale(vw,lam);aa=mass.add(a,mass.mul(v,A));bb=mass.add(b,mass.mul(v,B));cc=mass.add(c,mass.mul(v,C))
            if aa[0]<=0 or cc[0]<=0 or mass.sub(mass.mul(aa,cc),mass.sq(bb))[0]<=0:
                flags[i]=1;break
    return flags

def check(S,a,b,ids,n,rec,block,ref,base,R):
    w=offsets(rec,a,b,ref,base,R)
    if w is None:return ids
    weights=subweights(Fraction(a)*8-block,Fraction(b)*8-block)
    remaining=[];width=2*n
    for i in range(0,len(ids),8192):
        sel=ids[i:i+8192];row,col=np.divmod(sel,width)
        cols=np.stack((sel,row*width+(col+1)%width,sel+width,(row+1)*width+(col+1)%width),axis=1)
        idx,mapping=np.unique(cols,return_inverse=True);zs=S.nodes(n,idx)
        v=np.einsum('ij,pjk->pik',weights,zs,optimize=True)
        bad=unresolved(sel,v,mapping.reshape(-1,4),S.M,n,*w)
        remaining.append(sel[bad!=0])
    return np.concatenate(remaining)
def children(ids,n):
    v,j=np.divmod(ids,2*n);first=8*n*v+2*j
    return np.sort(np.r_[first,first+1,first+4*n,first+4*n+1])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    rec=json.loads(next(root.rglob('complete-time-Chebyshev-enclosures-of-the-two-physical-Steiner-invariants.json')).read_text())
    fld=np.load(next(root.rglob('degree-five-Bernstein-time-controls-of-the-returned-physical-sphere.npz')))['fields']
    ep=json.loads(next(root.rglob('actual-directed-final-sphere-and-material-labels-after-four-contact-repairs.json')).read_text())
    R=arb(cfg['radius']);assert R>dy(ep['initial'][1])/10 and all(ep['mark_passes'])
    ref=read_box(rec['reference']);base=read_box(rec['base'])
    bh=[];ranges=[];attempted=0;S=None;block=-1;tested=0
    def save():
        np.savez_compressed(out/'actual-degree-ten-spacetime-parallel-matrix-unresolved-ranges.npz',history=bh,ranges=ranges)
    def solve(a,b,ids,n,depth):
        nonlocal attempted,tested
        attempted+=1;tested+=len(ids)
        bad=check(S,a,b,ids,n,cur,block,ref,base,R)
        if len(bad) and depth<cfg['depth']:
            kids=children(bad,n);mid=(a+b)/2;solve(a,mid,kids,2*n,depth+1);solve(mid,b,kids,2*n,depth+1);return
        bh.append((a,b,n,len(bad)))
        if len(bad):
            splits=np.r_[0,np.flatnonzero(np.diff(bad)>1)+1,len(bad)]
            ranges.extend((a,b,n,int(bad[j]),int(k-j)) for j,k in zip(splits,splits[1:]))
    for cur in rec['ranges']:
        j=int(8*cur['left'])
        if j!=block:block=j;S=Sphere(fld[j],cfg['initial_angular'],cfg['cache_mb']*1024**2)
        l,h=cur['left'],cur['right'];assert j/8<=l<h<=(j+1)/8
        m=max(1,round((h-l)*cfg['minimum_start_times']))
        assert m&(m-1)==0
        n=cfg['initial_angular'];ids=np.arange(2*n*n)
        for i in range(m):solve(l+i*(h-l)/m,l+(i+1)*(h-l)/m,ids,n,0)
        save();print('CONTINUOUS PARALLEL MATRIX COVER',l,h,attempted,tested,len(bh),sum(int(z[3]) for z in bh),flush=True)
    assert bh[0][0]==0 and bh[-1][1]==1 and all(p[1]==q[0] for p,q in zip(bh,bh[1:]))
    print('FULL FOUR-STEP SPHERE NORMAL TUBE',len(bh),sum(int(z[3]) for z in bh),str(R),tested,flush=True)
if __name__=='__main__':main()
