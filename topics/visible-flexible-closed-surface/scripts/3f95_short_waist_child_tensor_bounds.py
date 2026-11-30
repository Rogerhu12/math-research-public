"""Verified clamped quintic controls, true meridian arclength and whole-cell physical waist tensor."""
import hashlib,importlib.util,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
sp=importlib.util.spec_from_file_location('seed',Path(__file__).with_name('3f95_short_waist_outer_free_family.py'))
S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
I,rat,box=S.I,S.rat,S.box

def sphere(lo,hi):return I(S.D.down(np.asarray(lo)),S.D.up(np.asarray(hi)))
def floorv(x):return I(np.min(x.l,axis=0),np.max(x.h,axis=0))
def stack(z):return I(np.stack([x.l for x in z]),np.stack([x.h for x in z]))
def inv_q(M):
    m=len(M);z=[list(v)+[Q(int(j==i)) for j in range(m)] for i,v in enumerate(M)]
    for j in range(m):
        i=next(k for k in range(j,m) if z[k][j]);z[j],z[i]=z[i],z[j];a=z[j][j];z[j]=[b/a for b in z[j]]
        for k in range(m):
            if k!=j:
                a=z[k][j];z[k]=[b-a*c for b,c in zip(z[k],z[j])]
    return [r[m:] for r in z]
def six_weights(span,k,n,multiplicity=1):
    # Left and right endpoints use the same polynomial branch of the indexed quintic span.
    knots=sorted([Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5+[Q(1,2)]*(multiplicity-1))
    j=5+span+(multiplicity-1 if 2*span>=n else 0);I6=[[Q(int(a==b)) for b in range(6)] for a in range(6)]
    per=[]
    for node in range(6):
        t=Q(5*span+node,5*n);p=[v[:] for v in I6]
        for level in range(1,6):
            for ix in range(5,level-1,-1):
                i=j-5+ix;den=knots[i+6-level]-knots[i]
                x=(t-knots[i])/den if den else 0
                p[ix]=[l*(1-x)+r*x for l,r in zip(p[ix-1],p[ix])]
        per.append(p[5])
    return [[sum(k[i][z]*per[z][d] for z in range(6)) for d in range(6)] for i in range(6)]

class Arc:
    def __init__(self,count):
        # The true root-dependent integral is used, including both turning windows.
        self.nodes=sorted({Q(i,count) for i in range(count+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(1)})
        self.idx={v:i for i,v in enumerate(self.nodes)};zl=[];zh=[]
        for j in range(0,len(self.nodes)-1,1024):
            sub=list(zip(self.nodes[j:j+1024],self.nodes[j+1:j+1025]))
            for group,early in [([q for q in sub if q[1]<=S.d],True),([q for q in sub if q[0]>=S.d],False)]:
                if not group:continue
                v=S.rows([box(l,h) for l,h in group]);phys=S.physical(v,I(0),I(0),True,early)
                speed=(phys[1].square()+phys[4].square()).sqrt()
                step=S.rows([rat(h-l) for l,h in group])
                mid=S.rows([rat((l+h)/2) for l,h in group])
                center=S.physical(mid,I(0),I(0),True,early)
                vm=(center[1].square()+center[4].square()).sqrt()
                # The composite midpoint error uses the actual third positional derivatives.
                w=(2-v.square()).sqrt();y=v*w;yv=2*(1-v.square())/w
                yvv=-4*v/w+2*v*(1-v.square())/S.powi(w,3)
                yvvv=I(-4)/w-4*v.square()/S.powi(w,3)+2*(1-3*v.square())/S.powi(w,3)+6*v.square()*(1-v.square())/S.powi(w,5)
                b=box(S.F.lo,S.F.hi)
                r3=(rat(S.a)+6*b*S.powi(y,5))*yvvv+90*b*S.powi(y,4)*yv*yvv+120*b*S.powi(y,3)*S.powi(yv,3)
                x=v/rat(S.d)
                z3=-rat(60*S.c/S.d)*x.square()*(1-x).square() if early else I(0)
                v2=(phys[2].square()+phys[5].square()+phys[1]*r3+phys[4]*z3)/speed-(phys[1]*phys[2]+phys[4]*phys[5]).square()/S.powi(speed,3)
                bound=I(np.maximum(np.abs(v2.l),np.abs(v2.h)))*S.powi(step,3)/24
                m=vm*step+I(-bound.h,bound.h);q=speed*step
                s=I(np.maximum(q.l,m.l),np.minimum(q.h,m.h))
                if np.any(s.l>s.h):raise ArithmeticError('incompatible true meridian integrals')
                zl.extend(s.l.ravel());zh.extend(s.h.ravel())
        # The simple accumulation error is bounded by gamma_n sum |terms|, all summands nonnegative.
        n=len(zl);gamma=rat(Q(2*n,2**52))
        self.lo=np.maximum(0,S.D.down(np.r_[0,np.cumsum(zl)]*(1-gamma.h)))
        self.hi=S.D.up(np.r_[0,np.cumsum(zh)]*(1+gamma.h))
        self.A=I(self.lo[-1],self.hi[-1]);self.L=2*(self.A+rat(Q(1,10)))
        if len(self.lo)!=len(self.nodes):raise ArithmeticError('empty arclength tile')
    def at(self,l,h):return I(self.lo[self.idx[l]],self.hi[self.idx[h]])

class Coeff:
    def __init__(self,path,rad):
        raw=np.load(path);c=raw['c']
        if c.dtype!=np.float64 or not np.isfinite(c).all() or float(raw['eps'])!=1/400:raise ValueError('unexpected physical packet')
        self.ks=raw['ks'];self.n=int(raw['spans']);self.arc=Arc(rad);self.sha=hashlib.sha256(c.tobytes()).hexdigest()
        if np.any(self.ks!=np.arange(1,len(self.ks)+1)) or len(raw['roots'])!=2 or not float(S.F.lo)<raw['roots'][0]<float(S.F.hi) or raw['roots'][1]!=.2:raise ValueError('foreign outer waist')
        self.mult=int(raw['equator_multiplicity']) if 'equator_multiplicity' in raw else 1
        if self.mult not in (1,3) or self.mult==3 and self.n%2:raise ValueError('invalid equatorial knot sequence')
        tensor=np.pad(c.reshape(self.n+self.mult-2,1+2*len(self.ks),3),((3,3),(0,0),(0,0)))
        nodes=[Q(j,5) for j in range(6)];inv=inv_q([[math.comb(5,i)*v**i*(1-v)**(5-i) for i in range(6)] for v in nodes])
        self.bez=[]
        for j in range(self.n):
            W=six_weights(j,inv,self.n,self.mult);left=j+(self.mult-1 if 2*j>=self.n else 0)
            ctrl=stack([sum(rat(w)*I(z) for w,z in zip(row,tensor[left:left+6],strict=True)) for row in W])
            D1=(ctrl[1:]-ctrl[:-1])*(5*self.n);D2=(D1[1:]-D1[:-1])*(4*self.n);D3=(D2[1:]-D2[:-1])*(3*self.n)
            self.bez.append(([ctrl,D1,D2],[floorv(D1),floorv(D2),floorv(D3)]))
    def cell(self,q):
        l=max(0,int(np.floor(q.l*self.n))-1);h=min(self.n-1,int(np.floor(q.h*self.n))+1);out=[]
        for j in range(l,h+1):
            x=q*self.n-j
            lo=max(0.,float(x.l));hi=min(1.,float(x.h))
            if lo>hi:continue
            mid=(lo+hi)/2;dw=I(S.D.up(max(hi-mid,mid-lo)))/self.n
            for i,(c,der) in enumerate(zip(*self.bez[j])):
                z=c
                while len(z.l)>1:z=(I(1)-mid)*z[:-1]+I(mid)*z[1:]
                v=z[0]+I(-dw.h,dw.h)*der
                if len(out)<=i:out.append(v)
                else:out[i]=I(np.minimum(out[i].l,v.l),np.maximum(out[i].h,v.h))
        if len(out)!=3:raise ArithmeticError(('uncovered spline parameter',q.l,q.h))
        return out
    def params(self,sub,phys,upper,flat):
        v=S.rows([box(l,h) for l,h in sub])
        if flat:
            q=(rat(Q(1,10))*v)/self.arc.L
            if upper:q=1-q
            qp=I((1 if not upper else -1))*rat(Q(1,10))/self.arc.L;qpp=I(0)
        else:
            q=stack([self.arc.at(l,h) for l,h in sub])
            q=(q+rat(Q(1,10)))/self.arc.L;q=I(q.l[:,None],q.h[:,None])
            if upper:q=1-q
            vel=(phys[1].square()+phys[4].square()).sqrt()
            sign=-1 if upper else 1;qp=sign*vel/self.arc.L;qpp=sign*(phys[1]*phys[2]+phys[4]*phys[5])/(vel*self.arc.L)
        enc=[self.cell(I(x,y)) for x,y in zip(q.l.ravel(),q.h.ravel())];b,bs,bss=[stack(v) for v in zip(*enc)]
        expand=lambda a:I(np.asarray(a.l)[...,None],np.asarray(a.h)[...,None])
        qp=expand(qp);qpp=expand(qpp)
        return b,bs*qp,bss*qp.square()+bs*qpp
def angle_table(n,ks,half,phase):
    def trig(k,cos):
        tab=S.D.trig_table(n,k,cos)
        return tab*((-1)**(k*half))
    def shift(k):
        # phase=1 uses u-pi/3. Circumferential Cartesian tensor axes are then rotated by pi/3.
        j=(phase*k)%6
        c=[I(1),rat(Q(1,2)),rat(Q(-1,2)),I(-1),rat(Q(-1,2)),rat(Q(1,2))][j]
        h=I(3).sqrt()/2;s=[I(0),h,h,I(0),-h,-h][j]
        C,T=trig(k,True),trig(k,False)
        return C*c+T*s,T*c-C*s
    cs=[shift(k) for k in ks];ct,st=shift(1)
    def period(b):
        zero=I(np.full(n,int(b==0)))
        co=[];si=[]
        for k,(c,s) in zip(ks,cs):
            c,s=((c,s),(-s,c),(-c,-s))[b];co.append((c*k**b)[0]);si.append((s*k**b)[0])
        return stack([zero]+co+si)
    return ct,st,[period(b) for b in range(3)]

def series(c,phi):
    # Midpoint product plus uniform rounding and radii; no unverified library trigonometry.
    c0=(c.l+c.h)/2;p0=(phi.l+phi.h)/2
    cr=S.D.up(np.maximum(c.h-c0,c0-c.l));pr=S.D.up(np.maximum(phi.h-p0,p0-phi.l))
    out=[]
    gamma=2.**-44*len(phi.l)
    for j in range(3):
        m=c0[:,:,j]@p0
        a=np.abs(c0[:,:,j])@np.abs(p0);b=cr[:,:,j]@np.abs(p0)+np.maximum(np.abs(c.l[:,:,j]),np.abs(c.h[:,:,j]))@pr
        err=S.D.up((a+b)*gamma+b+np.finfo(float).tiny)
        out.append(I(S.D.down(m-err),S.D.up(m+err)))
    return out
def jets(parameters,at,position=False):
    c,s,phi=at
    vals=[]
    for a,b in ([(0,0)] if position else [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
        x,y,z=series(parameters[a],phi[b]);vals.append((x*c+y*s,-x*s+y*c,z))
    return vals
