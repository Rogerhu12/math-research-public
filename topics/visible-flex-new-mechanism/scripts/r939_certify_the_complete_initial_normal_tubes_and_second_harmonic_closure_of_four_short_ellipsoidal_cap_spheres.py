"""Directed entire meridian bounds for actual binary inputs and a nearby true closure root."""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from flint import arb,ctx


def binary(x):
    num,den=float(x).as_integer_ratio()
    return arb(num)/den


def rational(x):
    f=Fraction(str(x))
    return arb(f.numerator)/f.denominator


class Reference:
    def __init__(self,waist,aspect,center,width):
        self.a=waist;self.lam=aspect;self.x=center;self.e=width
        z=center-width;v=center+width;delta=2*width
        self.L=delta;self.z=z;self.v=v
        self.zc=(1+(aspect*waist)**2)*center
        self.S=waist*(1+(1+(aspect*waist)**2)*center**2).sqrt()
        self.H=aspect*self.S
        self.base=(1+z*z).sqrt()
        lo=waist*self.base
        hi=(self.S**2-((v-self.zc)/aspect)**2).sqrt()
        A=waist*z/self.base;B=waist/self.base**3
        C=(self.zc-v)/(aspect**2*hi);D=-self.S**2/(aspect**2*hi**3)
        c=[lo,lo+delta*A/5,lo+2*delta*A/5+delta**2*B/20,
           hi-2*delta*C/5+delta**2*D/20,hi-delta*C/5,hi]
        self.c=[c]
        for deg in (5,4,3,2,1):
            k=self.c[-1]
            self.c.append([deg*(b-a) for a,b in zip(k,k[1:])])

    @staticmethod
    def value(c,t):
        x=list(c)
        while len(x)>1:
            x=[a+t*(b-a) for a,b in zip(x,x[1:])]
        return x[0]

    @staticmethod
    def split(c):
        rows=[c]
        while len(rows[-1])>1:
            p=rows[-1];rows.append([(a+b)/2 for a,b in zip(p,p[1:])])
        return [r[0] for r in rows],[r[-1] for r in rows[::-1]]

    def geometry(self,depth):
        L=self.L;K=max(self.a.upper(),(1/self.a).upper(),
                       (self.lam/self.S).upper(),(1/(self.lam**2*self.S)).upper())
        maxR=0;minR=None
        def visit(node,n):
            nonlocal K,maxR,minR
            if n:
                halves=[self.split(c) for c in node]
                for side in zip(*halves):
                    visit(side,n-1)
                return
            lo,hi= min(x.lower() for x in node[0]),max(x.upper() for x in node[0])
            p=min(x.lower() for x in node[1]).union(max(x.upper() for x in node[1]))/L
            d=max(abs(x).upper() for x in node[2])/L**2
            den=(1+abs(p).lower()**2).sqrt()
            K=max(K,(1/(lo*den)).upper(),(d/den**3).upper())
            maxR=max(hi,maxR)
            minR=lo if minR is None else min(lo,minR)
        visit(self.c[:3],depth)
        # The ellipsoid has H < S. Maximize its squared distance to the origin
        # over real polar cosine and retain the conservative unrestricted maximum.
        ellipse_sq=self.S**2+self.zc**2+self.zc**2*self.H**2/(self.S**2-self.H**2)
        D=2*max(ellipse_sq.sqrt().upper(),(maxR**2+self.v**2).sqrt().upper(),
                ((self.a*self.base)**2+self.z**2).sqrt().upper())
        return K,D,minR

    def mismatch(self,n,N):
        L=self.L
        def jet(t,k):
            q=[self.value(self.c[j],t)/math.factorial(j) for j in range(k+2)]
            inv=[1/q[0]]
            for i in range(1,k+1):
                inv.append(-sum(q[j]*inv[i-j] for j in range(1,i+1))/q[0])
            dr=[(j+1)*q[j+1] for j in range(k+1)]
            def mul(a,b):
                return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(k+1)]
            d=mul(dr,inv);u=mul(dr,d)
            return [((1-n*n)*d[i],-n*n*L*inv[i],-(1-n*n)*u[i]/L,n*n*d[i]) for i in range(k+1)]
        def terms(A,y,k):
            row=[y]
            for i in range(k):
                y0=arb(0);y1=arb(0)
                for j in range(i+1):
                    a,b,c,d=A[j];v,h=row[i-j]
                    y0+=a*v+b*h;y1+=c*v+d*h
                row.append((y0/(i+1),y1/(i+1)))
            return row
        co=arb(1);si=arb(0)
        for _ in range(n):
            co,si=(co-self.z*si)/self.base,(si+self.z*co)/self.base
        y=(self.base*co,self.a*(-self.z*co+si/n))
        step=arb(1)/N
        for j in range(N):
            t=j*step;box=t.union((j+1)*step)
            at=terms(jet(t,3),y,4);A=jet(box,4)
            lips=max((abs(A[0][0])+abs(A[0][1])).upper(),(abs(A[0][2])+abs(A[0][3])).upper())
            cap=(step*lips).exp()*max(abs(v).upper() for v in y)
            common=(-cap).union(cap);rem=terms(A,(common,common),5)[5]
            y=tuple(sum(a[k]*step**i for i,a in enumerate(at))+rem[k]*step**5 for k in (0,1))
        end=self.c[0][-1]
        return (1+n*(self.v-self.zc)/self.H)*y[0]-n*self.lam*end/self.S*y[1]


def run(cfg,out):
    ctx.prec=160;out.mkdir(exist_ok=True,parents=True)
    ans=[]
    for rec in cfg['spheres']:
        aspect,tau,center=map(binary,(rec['aspect'],rec['tau'],rec['seam']))
        delta=binary(cfg['width']);rad=rational(cfg['seam_half_window'])
        box=(center-rad).union(center+rad)
        o=Reference(tau,aspect,box,delta)
        K,D,minR=o.geometry(cfg['subdivisions'])
        r=(1/K).lower();margin=(r-D/10).lower()
        left=Reference(tau,aspect,center-rad,delta).mismatch(2,cfg['order'])
        right=Reference(tau,aspect,center+rad,delta).mismatch(2,cfg['order'])
        # A failure to prove separation of a higher mode must not delete an
        # independently certified whole-geometry result.
        row=dict(reference=rec,exact_seam_bracket=str(box),K=str(K),D=str(D),reach=str(r),
                 thickness_margin=str(margin),strict_geometry=bool(minR>0 and margin>0),
                 angular_two_left=str(left),angular_two_right=str(right),
                 true_closed_second_harmonic=bool(left*right<0),higher={})
        ans.append(row)
        def save():
            (out/'continuation.json').write_text(json.dumps(ans,indent=2)+'\n')
        save()
        for n in cfg['higher_orders']:
            val=o.mismatch(n,cfg['order'])
            row['higher'][str(n)]=dict(interval=str(val),separated_from_zero=bool(abs(val).lower()>0))
            save()
        print('DIRECTED_ENTIRE_ELLIPSOID_CAPPED_SPHERE',json.dumps(row),flush=True)
if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
