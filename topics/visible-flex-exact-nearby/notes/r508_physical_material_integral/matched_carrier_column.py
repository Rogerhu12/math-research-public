"""A signed, rational affine-to-affine inverse-polynomial column on one material slab.

The frequency is an integer parameter. Relative Fourier slots and time
polynomial coefficients are independent of it. An optional prime field
allows exact integrity checks of the higher inverse polynomials.
"""
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys

from matched_compact_condensation import cells, load_zip


class Field:
    def __init__(self,prime):
        self.prime=prime
    def q(self,x):
        x=Q(x)
        return x if not self.prime else x.numerator*pow(x.denominator,-1,self.prime)%self.prime
    def trim(self,x):
        if self.prime:x=[u%self.prime for u in x]
        while x and not x[-1]:x.pop()
        return x
    def quotient(self,x,y):
        return x/y if not self.prime else x*pow(y,-1,self.prime)%self.prime


class Slab:
    def __init__(self,buf,run,row,target,width,prime=0):
        self.F=Field(prime);f=self.F.q
        ref=next(z for z in cells(buf) if z[0]==run[1])
        _,left,right,_,blocks=ref
        a,b=Q(run[2]),Q(run[3])
        t=min(run[4]-1,int((target-a)*run[4]/(b-a)))
        self.a=a+(b-a)*t/run[4]
        self.b=a+(b-a)*(t+1)/run[4]
        h=self.b-self.a
        start=(2*self.a-left-right)/(right-left)
        slope=2*h/(right-left)
        self.h=f(h);self.width=width
        self.n=2*width+1
        self.lo=f(Q(row[3])-Q(run[6]))
        self.hi=f(Q(row[4])+Q(run[6]))
        self.coeff=[]
        for k in range(min(2*width,708)+1):
            terms=[]
            for channel in range(4):
                poly=[Q(0)]*4
                for degree in range(4):
                    a=blocks[4*channel+degree]
                    if k<len(a):
                        for d in range(degree+1):
                            poly[d]+=Q(float(a[k]))*math.comb(degree,d)*start**(degree-d)*slope**d
                terms.append([f(x) for x in poly])
            self.coeff.append(terms)
        self.inv=[f(Q(1,i)) for i in range(1,375)]

    def integral(self,x):
        return [0]+[y*self.inv[i] for i,y in enumerate(x)]
    def mean(self,x):
        return sum(y*self.inv[i] for i,y in enumerate(x))
    def combine(self,*pairs):
        out=[]
        for i in range(self.n):
            a=[0]*max([len(v[i]) for _,v in pairs]+[0])
            for k,v in pairs:
                for n,y in enumerate(v[i]):a[n]+=k*y
            out.append(self.F.trim(a))
        return out
    def forms(self,y,j):
        f=[[] for _ in y];g=[[] for _ in y];h=self.h
        def axpy(out,c,z,scale):
            if not scale or not z:return
            if len(out)<len(z)+3:out.extend([0]*(len(z)+3-len(out)))
            for k,x in enumerate(c):
                if not x:continue
                v=scale*x
                for p,u in enumerate(z):out[k+p]+=v*u
        for n,yn in enumerate(y):
            if not yn:continue
            yp=[k*u for k,u in enumerate(yn) if k]
            kn=3*(j+n-self.width)
            for m in range(max(0,n-len(self.coeff)+1),min(self.n,n+len(self.coeff))):
                k=m-n
                D,S,G,V=self.coeff[abs(k)]
                side=(k>0)-(k<0);km=3*(j+m-self.width)
                # The stored even entries are the positive Fourier entries.
                # The stored odd entry is minus the imaginary part at k>0.
                axpy(f[m],D,yp,-1)
                axpy(f[m],S,yn,-h*side*kn)
                axpy(g[m],S,yp,h*side*km)
                axpy(g[m],G,yn,-h*h*km*kn)
                axpy(g[m],V,yn,-h*h)
        return [self.F.trim(x) for x in f],[self.F.trim(x) for x in g]
    def bubble(self,y,j):
        f,g=self.forms(y,j)
        intg=[self.integral(x) for x in g]
        derivative=self.combine((1,f),(-1,intg))
        for x in derivative:
            if x:x[0]-=self.mean(x)
        return [self.F.trim(self.integral(x)) for x in derivative]
    def column(self,j,steps,side):
        if not 1<=steps<=64:raise ValueError('inverse order')
        orig=[[] for _ in range(self.n)]
        orig[self.width]=[1,-1] if side==0 else [0,1]
        rhs=self.bubble(orig,j)
        a,b=self.lo,self.hi
        scale=self.F.quotient(self.F.q(2),b-a)
        z=self.F.quotient(b+a,b-a)
        tm,t=1,z
        prev=[[] for _ in rhs]
        curr=self.combine((self.F.quotient(scale,z),rhs))
        for k in range(1,steps):
            tn=2*z*t-tm
            if self.F.prime:tn%=self.F.prime
            u=self.F.quotient(2*t,tn)
            beta=self.F.quotient(tm,tn)
            nex=self.combine((u*z,curr),(-u*scale,self.bubble(curr,j)),(u*scale,rhs),(-beta,prev))
            tm,t,prev,curr=t,tn,curr,nex
        f,g=self.forms(self.combine((1,orig),(-1,curr)),j)
        ans=[]
        for a,b in zip(f,g):
            m=self.mean(a);v=self.mean(b);w=self.mean([0]+b)
            ans.extend([m*-1+v-w,m+w])
        return self.F.trim(ans)+[0]*(2*self.n-len(self.F.trim(ans.copy())))


def select(root,width,prime=0):
    runs=json.loads((root/'compact-runs.json').read_text())
    rows=json.loads((root/'physical-boxes.json').read_text())
    target=Q('5.244888502563817')
    row=next(r for r in runs if Q(r[2])<=target<Q(r[3]))
    return Slab(load_zip(root/row[0]),row,rows[row[5]],target,width,prime)


def validate(root):
    prime=2147483647
    # The fourth residual has an inverse polynomial of degree three:
    # the two endpoint couplings add four frequency powers.
    exact=select(root,1)
    j0=4119;steps=4
    sample=[exact.column(j0,steps,k) for k in (0,1)]
    mod=select(root,1,prime)
    centers=[mod.column(j,steps,0) for j in range(12)]
    # Successive differences of a vector polynomial vanish above its degree.
    diff=centers
    heads=[]
    for k in range(11):
        heads.append(diff[0])
        diff=[[(y-x)%prime for x,y in zip(a,b)] for a,b in zip(diff,diff[1:])]
    if any(diff[0]):raise ValueError('non-polynomial center')
    target=mod.column(j0,steps,0)
    recovered=[sum(math.comb(j0,k)*head[i] for k,head in enumerate(heads))%prime for i in range(2*mod.n)]
    if recovered!=target:raise ValueError('carrier interpolation failed')
    if target!=[mod.F.q(x) for x in sample[0]]:raise ValueError('rational/modular mismatch')
    # A complete order-64 center on three relative material harmonics.
    full=mod.column(j0,64,0)
    def intervals(vec):
        return [[math.nextafter(float(x),-math.inf),math.nextafter(float(x),math.inf)] for x in vec]
    return dict(panel=[float(exact.a),float(exact.b)],carrier=j0,offsets=[-1,0,1],
                normalized='width times positive-radial-form Schur',order4=list(map(intervals,sample)),
                modulus=prime,order64_exact_mod_p=full)

if __name__=='__main__':
    value=validate(Path(sys.argv[1]));s=json.dumps(value)
    Path(sys.argv[2]).write_text(s+'\n')
    print(s)
