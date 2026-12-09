"""Retain the old decided BVH nodes. Continue only its saved leaves and residual DFS stack."""
import hashlib
import json
import sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from flint import arb,ctx
from r940_enclose_the_four_pole_mark_motion_and_diameter_of_the_actual_reflected_77th_world import ExactHeight,BasisEnclosure,fact,hull
from r940_certify_the_actual_77th_lid_by_material_secants_and_enclose_its_horizontal_volume_moment import Jets,ints,charts


class LocalJets(Jets):
    def __init__(self,H,B):
        super().__init__(H,B);self.oldB=B
        K=B.knots;self.knots=[K,K[1:-1],K[2:-2],K[3:-3]];self.polys=[B.C]
        for d in (3,2,1):
            d0=self.polys[-1];k=self.knots[3-d]
            out=np.empty((len(d0)-1,7,3),dtype=object)
            for i in range(len(out)):
                for n in range(7):
                    for ax in range(3):out[i,n,ax]=d*(d0[i+1,n,ax]-d0[i,n,ax])/(k[i+d+1]-k[i+1])
            self.polys.append(out)
        self.third=np.array([[max(z.abs_upper() for z in self.polys[3][:,n,ax]) for ax in range(3)] for n in range(7)],dtype=object)
    def point_c(self,t,order):
        x=float(t);d=3-order;k=self.knots[order];C=self.polys[order]
        j=min(len(C)-1,d+int(x*16))
        row=[C[i].copy() for i in range(j-d,j+1)]
        for l in range(1,d+1):
            for m in reversed(range(l,d+1)):
                i=j-d+m;a=(t-k[i])/(k[i+d+1-l]-k[i])
                row[m]=np.array([[row[m-1][n,ax]+a*(row[m][n,ax]-row[m-1][n,ax]) for ax in range(3)] for n in range(7)],dtype=object)
        return row[d]
    def pc(self,t):
        if t<0 or t>1:
            zero=np.full((7,3),arb(0),dtype=object)
            return zero,zero
        x=fact(max(0.,min(1.,float(t.mid()))));u=t-x
        P,Q,R=[self.point_c(x,k) for k in range(3)]
        val=np.empty((7,3),dtype=object);der=val.copy()
        w=u.abs_upper()
        for n in range(7):
            for i in range(3):
                h=self.third[n,i]
                val[n,i]=P[n,i]+u*(Q[n,i]+u*R[n,i]/2)+arb(0,(h*w**3/6).abs_upper())
                der[n,i]=Q[n,i]+u*R[n,i]+arb(0,(h*w**2/2).abs_upper())
        return val,der
    @lru_cache(maxsize=5000)
    def radial(self,i,N):
        lo=arb(i)/N
        hi=lo if self.rcenter else arb(i+1)/N
        r=hull(lo,hi);h=self.H.h(r);dh=-self.H.wrange(lo,hi)
        a,d,tx,ty=self.B.pose;q=(1-r+h)/self.den;qr=(dh-1)/self.den
        t=(q-self.left)/(self.right-self.left);tr=qr/(self.right-self.left)
        C,D=self.pc(t)
        if hi<=fact('.021') or lo>=fact('.997'):C=np.full((7,3),arb(0),dtype=object);D=C.copy()
        phi=a*d*h;c=phi.cos();s=phi.sin()
        f=(q-fact('.003'))/fact('.994')
        def f0(v):
            if v<=0:return arb(0)
            if v>=1:return arb(1)
            return v**3*(10-15*v+6*v*v)
        F=hull(f0(f.lower()),f0(f.upper()))
        cl=hull(max(arb(0),f.lower()),min(arb(1),f.upper())) if f.upper()>=0 and f.lower()<=1 else arb(0)
        DF=30*cl**2*(1-cl)**2*qr/fact('.994')
        return r,c,s,(1-c)/a+F*tx,s/a+F*ty,dh,C,D,tr,DF
    @lru_cache(maxsize=5000)
    def circle(self,j,M):
        t=2*arb.pi()*(arb(j)/M if self.tcenter else hull(arb(j)/M,arb(j+1)/M))
        return [(n*t).cos() for n in range(7)],[(n*t).sin() for n in range(7)]


def dualgrid(f,N,M,unit):
    lo=np.empty((N,M,3),dtype=np.int64);hi=lo.copy();cl=lo.copy();ch=lo.copy()
    dl=np.empty((N,M,2,3),dtype=np.int64);dh=dl.copy()
    f.rcenter=f.tcenter=False
    for i in range(N):
        for j in range(M):
            X,A,B,_=f.boxes(i,N,j,M)
            lo[i,j],hi[i,j]=ints(X,unit);dl[i,j,0],dh[i,j,0]=ints(A,unit);dl[i,j,1],dh[i,j,1]=ints(B,unit)
    f.rcenter=f.tcenter=True;f.radial.cache_clear();f.circle.cache_clear()
    for i in range(N):
        for j in range(M):
            X,_,_,_=f.boxes(2*i+1,2*N,2*j+1,2*M)
            cl[i,j],ch[i,j]=ints(X,unit)
    return lo,hi,cl,ch,dl,dh


def moments(f,N,M):
    f.rcenter=False;f.tcenter=True;f.radial.cache_clear();f.circle.cache_clear()
    total=arb(0)
    for i in range(N):
        for j in range(M):
            _,_,_,v=f.boxes(i,N,j,M);total+=v
    total*=2*arb.pi()/(N*M)
    print('EXACT_ANGULAR_FIRST_VOLUME_MOMENT',N,M,total.lower(),total.upper(),flush=True)
    return total


def second_tree(lo,hi,cl,ch,dl,dh,chart,old):
    N,M=chart.shape;unit=2**20
    nodes=[]
    def build(a,b,c,d):
        idx=len(nodes);nodes.append(None)
        box=lo[a:b,c:d].min(axis=(0,1)),hi[a:b,c:d].max(axis=(0,1));kids=[]
        if b-a+d-c>2:
            if b-a>=d-c:
                k=(a+b)//2;kids=[build(a,k,c,d),build(k,b,c,d)]
            else:
                k=(c+d)//2;kids=[build(a,b,c,k),build(a,b,k,d)]
        nodes[idx]=(a,b,c,d,kids,box);return idx
    root=build(0,N,0,M)
    def children(I,J):
        a,b,c,d,ki,_=nodes[I];i,k,j,l,kj,_=nodes[J]
        if I==J:
            u,v=ki;return [(u,u),(u,v),(v,v)]
        if ki and (not kj or (b-a)*(d-c)>=(k-i)*(l-j)):return [(v,J) for v in ki]
        return [(I,v) for v in kj]
    def inside(I,pt):
        a,b,c,d,_,_=nodes[I];return a<=pt[0]<b and c<=pt[1]<d
    last=old['pairs'][-1];pa=last[:2];pb=last[2:]
    I=J=root;stack=[]
    while nodes[I][4] or nodes[J][4]:
        branch=children(I,J);hits=[k for k,(A,B) in enumerate(branch) if (inside(A,pa) and inside(B,pb)) or (inside(A,pb) and inside(B,pa))]
        if len(hits)!=1:raise ArithmeticError('the saved terminal pair has no unique DFS position')
        k=hits[0];stack.extend(branch[:k]);I,J=branch[k]
    if len(stack)!=int(old['pending']):raise ArithmeticError('the inherited remaining stack does not match')
    deferred=[];far=0;local=0
    while stack:
        I,J=stack.pop();i,k,j,l,ki,A=nodes[I];a,b,c,d,kj,B=nodes[J]
        if np.any(A[0]>B[1]) or np.any(B[0]>A[1]):far+=1;continue
        if max(k,b)*1000<=21*N:local+=1;continue
        if not ki and not kj:deferred.append((i,j,a,c))
        else:stack.extend(children(I,J))
    candidates=np.vstack((old['pairs'],np.asarray(deferred,dtype=np.int32).reshape(-1,4)))
    remains=[];cut=0
    for first in range(0,len(candidates),10000):
        z=candidates[first:first+10000]
        i,j,a,c=z.T
        d=np.maximum(abs(a-i),np.minimum(abs(c-j),M-abs(c-j)))
        wc=np.maximum(chart[i,j],chart[a,c]);keep=(d>wc)
        local+=np.count_nonzero(~keep);z=z[keep]
        if not len(z):continue
        i,j,a,c=z.T
        gone=np.any(np.maximum(lo[i,j],lo[a,c])>np.minimum(hi[i,j],hi[a,c]),axis=1)
        far+=np.count_nonzero(gone);z=z[~gone]
        if not len(z):continue
        i,j,a,c=z.T
        delta=(cl[a,c]+ch[a,c]-cl[i,j]-ch[i,j])/2.
        ti=(dl[i,j]+dh[i,j])/2.;tj=(dl[a,c]+dh[a,c])/2.;avg=(ti+tj)/2
        probes=[delta]
        for ax in (0,1):
            u=avg[:,ax];probes.append(delta-u*((delta*u).sum(axis=1)/np.maximum(1.,(u*u).sum(axis=1)))[:,None])
        probes.extend([np.cross(ti[:,0],ti[:,1]),np.cross(tj[:,0],tj[:,1])])
        good=np.zeros(len(z),dtype=bool)
        for probe in probes:
            dirs=np.rint(128*probe/np.maximum(1.e-20,abs(probe).max(axis=1))[:,None]).astype(np.int64)
            for sign in (1,-1):
                q=sign*dirs
                qp=np.maximum(q,0);qm=np.minimum(q,0)
                diff=(qp*(cl[a,c]-ch[i,j])+qm*(ch[a,c]-cl[i,j])).sum(axis=1)
                def derivative_bound(x,y):
                    low=np.einsum('nk,njk->nj',qp,dl[x,y])+np.einsum('nk,njk->nj',qm,dh[x,y])
                    high=np.einsum('nk,njk->nj',qp,dh[x,y])+np.einsum('nk,njk->nj',qm,dl[x,y])
                    return np.maximum(abs(low),abs(high))
                di=derivative_bound(i,j);da=derivative_bound(a,c)
                # Scale by 14NM. r_max=(i+1)/N, half angle width=pi/M<22/(7M).
                left=diff*(14*N*M)
                right=(di[:,0]+da[:,0])*(7*M)+44*((i+1)*di[:,1]+(a+1)*da[:,1])
                good|=left>right
        cut+=np.count_nonzero(good);remains.extend(z[~good])
    return far,local,cut,np.asarray(remains,dtype=np.int32).reshape(-1,4)

def main():
    cfgp,wp,op,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('wrong world')
    old=np.load(op);N=int(old['N']);M=int(old['M'])
    if (N,M,len(old['pairs']),int(old['pending']),len(old['side']))!=(500,160,160001,9,0):raise ValueError('wrong former coverage')
    ctx.prec=112;f=LocalJets(ExactHeight(cfg['height_cells']),BasisEnclosure(wp))
    b=moments(f,cfg['moment_radial_cells'],32)
    f.radial.cache_clear();f.circle.cache_clear()
    lo,hi,cl,ch,dl,dh=dualgrid(f,N,M,2**20)
    if max(abs(cl).max(),abs(ch).max())>=2**24 or max(abs(dl).max(),abs(dh).max())>=2**31:raise ArithmeticError('oriented int64 scaling')
    chart=charts(dl,dh,2**20)
    far,local,cut,rest=second_tree(lo,hi,cl,ch,dl,dh,chart,old)
    print('RETAINED_OLD_TREE_AND_RECONSTRUCTED_NINE_PENDING_NODES',far,local,cut,len(rest),'missing',int((chart<0).sum()),rest[:4].tolist(),flush=True)
    np.savez_compressed(out/'remaining-true-secant-pairs-after-oblique-projection.npz',
                        pairs=rest,N=N,M=M,moment_lower=str(b.lower()),moment_upper=str(b.upper()),pending=0)
    if b>0 and not len(rest):print('COMPLETE_CLOSED_EMBEDDING_AND_SAME_PHASE_UNMARKED_MOTION',flush=True)
if __name__=='__main__':
    main()
