"""Directed first jets and local secant charts for the actual reflected high-excess lid."""
import hashlib
import json
import sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from flint import arb,ctx
from scipy.ndimage import maximum_filter,minimum_filter
from r940_enclose_the_four_pole_mark_motion_and_diameter_of_the_actual_reflected_77th_world import ExactHeight,BasisEnclosure,fact,hull


class Jets:
    def __init__(self,H,B):
        self.H,self.B=H,B;self.kn=B.knots[1:-1]
        self.D=np.array([[(3*(B.C[i+1,n,ax]-B.C[i,n,ax])/(B.knots[i+4]-B.knots[i+1])) for n in range(7) for ax in range(3)] for i in range(18)],dtype=object).reshape(18,7,3)
        self.max2=np.array([max((2*(self.D[i+1,n,ax]-self.D[i,n,ax])/(self.kn[i+3]-self.kn[i+1])).abs_upper() for i in range(17)) for n in range(7) for ax in range(3)],dtype=object).reshape(7,3)
        self.den=1-fact('.02')+H.h(arb(0))
        self.left=(1-fact('.997')+H.h(fact('.997')))/self.den
        self.right=(1-fact('.021')+H.h(fact('.021')))/self.den
    def cd(self,t):
        if t<0 or t>1:return np.full((7,3),arb(0),dtype=object)
        x=max(0.,min(1.,float(t.mid())));xt=fact(x);j=min(17,2+int(16*x))
        row=[self.D[i].copy() for i in range(j-2,j+1)]
        for level in (1,2):
            for m in reversed(range(level,3)):
                i=j-2+m
                a=(xt-self.kn[i])/(self.kn[i+3-level]-self.kn[i])
                row[m]=np.array([[(1-a)*row[m-1][n,ax]+a*row[m][n,ax] for ax in range(3)] for n in range(7)],dtype=object)
        rad=(t-xt).abs_upper()
        return np.array([[v+arb(0,(rad*self.max2[n,ax]).abs_upper()) for ax,v in enumerate(col)] for n,col in enumerate(row[2])],dtype=object)
    @lru_cache(maxsize=5000)
    def radial(self,i,N):
        lo,hi=arb(i)/N,arb(i+1)/N;r=hull(lo,hi)
        h=self.H.h(r);dh=-self.H.wrange(lo,hi);scale=self.den
        a,d,tx,ty=self.B.pose
        q=(1-r+h)/scale;qr=(dh-1)/scale
        t=(q-self.left)/(self.right-self.left);tr=qr/(self.right-self.left)
        cfs=self.B.at(t);dc=self.cd(t)
        if hi<=fact('.021') or lo>=fact('.997'):
            cfs=np.full((7,3),arb(0),dtype=object);dc=cfs.copy()
        phi=a*d*h;c=phi.cos();s=phi.sin()
        f=(q-fact('.003'))/fact('.994')
        def f0(v):
            if v<=0:return arb(0)
            if v>=1:return arb(1)
            return v**3*(10-15*v+6*v*v)
        F=hull(f0(f.lower()),f0(f.upper()))
        cl=hull(max(arb(0),f.lower()),min(arb(1),f.upper())) if f.upper()>=0 and f.lower()<=1 else arb(0)
        DF=30*cl**2*(1-cl)**2*qr/fact('.994')
        return r,c,s,(1-c)/a+F*tx,s/a+F*ty,dh,cfs,dc,tr,DF
    @lru_cache(maxsize=3000)
    def circle(self,j,M):
        t=2*arb.pi()*hull(arb(j)/M,arb(j+1)/M)
        return [(n*t).cos() for n in range(7)],[(n*t).sin() for n in range(7)]
    def boxes(self,i,N,j,M):
        r,c,s,x0,y0,dh,C,D,tr,ds=self.radial(i,N);ct,st=self.circle(j,M)
        a,d,tx,ty=self.B.pose;ct1=ct[1];st1=st[1]
        X=[x0+r*ct1*c,y0-r*ct1*s,r*st1]
        b=d*(1-a*r*ct1)*dh
        dr=[ct1*c+b*s+ds*tx,-ct1*s+b*c+ds*ty,st1]
        dt=[-st1*c,st1*s,ct1]
        for ax in range(3):
            ang=st if ax==2 else ct
            X[ax]+=sum(C[n,ax]*ang[n] for n in range(7))
            dr[ax]+=tr*sum(D[n,ax]*ang[n] for n in range(7))
            if i:
                deriv=ct if ax==2 else [-z for z in st]
                dt[ax]+=sum(n*C[n,ax]*deriv[n] for n in range(1,7))/r
            elif not all(C[n,ax].is_zero() for n in range(7)):raise ArithmeticError('polar angular derivative')
        nx=dt[1]*dr[2]-dt[2]*dr[1]
        return X,dr,dt,r*X[0]**2*nx/2


def ints(values,unit):
    lo=[int((v.lower()*unit).floor().unique_fmpz()) for v in values]
    hi=[int((v.upper()*unit).ceil().unique_fmpz()) for v in values]
    return lo,hi


def charts(dl,dh,unit):
    # All final comparisons use int64 interval endpoints and a dyadic projection matrix.
    U=(dl+dh)/(2.*unit)
    Q=np.linalg.pinv(U.swapaxes(-1,-2),rcond=1.e-9)
    Q=np.rint(Q*2**16).astype(np.int64)
    if np.max(abs(Q))>2**24 or np.max(abs(dl))+np.max(abs(dh))>2**31:raise ArithmeticError('integer products')
    out=np.full(dl.shape[:2],-1,dtype=np.int8)
    for width in (0,1,2,4,8,12):
        k=2*width+1;size=(k,k,1,1);mode=('nearest','wrap','nearest','nearest')
        ll=minimum_filter(dl,size=size,mode=mode);hh=maximum_filter(dh,size=size,mode=mode)
        plus=np.maximum(Q,0);minus=np.minimum(Q,0)
        def dot(A,B):return np.einsum('...ik,...jk->...ij',A,B)
        low=dot(plus,ll)+dot(minus,hh);high=dot(plus,hh)+dot(minus,ll)
        ab=np.maximum(abs(low),abs(high))
        ok=(low[:,:,0,0]>ab[:,:,1,0])&(low[:,:,1,1]>ab[:,:,0,1])
        out[ok]=width
    return out


def check_pairs(lo,hi,chart,N,M,limit):
    # BVH on parameter cells, storing outward integer coordinate boxes.
    tree=[]
    def build(a,b,c,d):
        bounds=(lo[a:b,c:d].min(axis=(0,1)),hi[a:b,c:d].max(axis=(0,1)))
        idx=len(tree);tree.append(None);kids=[]
        if b-a+d-c>2:
            if b-a>=d-c:
                j=(a+b)//2;kids=[build(a,j,c,d),build(j,b,c,d)]
            else:
                j=(c+d)//2;kids=[build(a,b,c,j),build(a,b,j,d)]
        tree[idx]=(bounds,a,b,c,d,kids);return idx
    root=build(0,N,0,M);todo=[(root,root)];unres=[];local=far=0
    while todo:
        I,J=todo.pop();B,i,k,j,l,ki=tree[I];C,a,b,c,d,kj=tree[J]
        if np.any(B[0]>C[1]) or np.any(C[0]>B[1]):far+=1;continue
        if max(k,b)*1000<=21*N:local+=1;continue
        if not ki and not kj:
            dd=min(abs(c-j),M-abs(c-j))
            if max(abs(a-i),dd)<=max(chart[i,j],chart[a,c]) and max(chart[i,j],chart[a,c])>=0:
                local+=1;continue
            unres.append((i,j,a,c))
            if len(unres)>limit:break
        elif I==J:
            u,v=ki;todo.extend([(u,u),(u,v),(v,v)])
        elif ki and (not kj or (k-i)*(l-j)>=(b-a)*(d-c)):
            todo.extend((child,J) for child in ki)
        else:todo.extend((I,child) for child in kj)
    return far,local,unres,len(todo)

def main():
    cfgp,wp,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('parent SHA')
    ctx.prec=112;N,M=cfg['radial_cells'],cfg['angle_cells'];unit=2**20
    H=ExactHeight(cfg['height_cells']);B=BasisEnclosure(wp);f=Jets(H,B)
    lo=np.empty((N,M,3),dtype=np.int64);hi=lo.copy()
    dl=np.empty((N,M,2,3),dtype=np.int64);dh=dl.copy()
    moment=arb(0);side=[];vertical=arb(2)
    for i in range(N):
        rad,c,ss,x0,y0,_,cf,_,_,_=f.radial(i,N)
        ex=x0.abs_upper()+rad.abs_upper()*(c-1).abs_upper()+sum(abs(z).upper() for z in cf[:,0])
        ez=sum(abs(z).upper() for z in cf[:,2])
        inside=rad.upper()+(ex**2+ez**2).sqrt()<1
        flat=i*500>=499*N
        for j in range(M):
            X,dr,dt,mom=f.boxes(i,N,j,M);moment+=mom
            lo[i,j],hi[i,j]=ints(X,unit)
            dl[i,j,0],dh[i,j,0]=ints(dr,unit);dl[i,j,1],dh[i,j,1]=ints(dt,unit)
            vertical=min(vertical,X[1].lower())
            if not(inside or flat or X[1]>0 or X[0]**2+X[2]**2<1):side.append((i,j))
    moment*=2*arb.pi()/(N*M)
    ch=charts(dl,dh,unit)
    far,local,pairs,pending=check_pairs(lo,hi,ch,N,M,cfg['max_unresolved'])
    print('DIRECTED_HORIZONTAL_FIRST_MOMENT',moment,'Umin',vertical,'side_unresolved',len(side),flush=True)
    print('ALL_MATERIAL_SECANT_TREE',N,M,far,local,len(pairs),pending,'missing_local_charts',int((ch<0).sum()),flush=True)
    print('FIRST_REMAINING_PAIRS_AND_SIDE',pairs[:6],side[:6],flush=True)
    np.savez_compressed(out/'actual-reflected-positive-moment-and-remaining-secant-addresses.npz',
       pairs=np.asarray(pairs,dtype=np.int32),side=np.asarray(side,dtype=np.int32),pending=pending,N=N,M=M,
       certified_moment=str(moment),vertical_lower=str(vertical),missing_local=(ch<0).sum())
    if moment>0 and vertical>fact('-.405') and not len(side) and not len(pairs) and not pending:
        print('ALL_REGISTERED_DISKS_AND_SURFACES_EMBEDDED_WITH_STRICT_UNMARKED_MOVEMENT',flush=True)

if __name__=='__main__':
    main()
