"""Enclose three meridional two-jets at one actual material point, including the inverse shear, nineteen comparison layers and the physical spline return."""
from pathlib import Path
from math import comb
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh
from coordinate_accepted_torus import inverse_map,shear
from harmonic_world import pull
from verify_genuine_eight_steps import Field
from canonical_joint_normal import B,report
from affine_prior import D


def a(x):
    if isinstance(x,arb):return x
    if isinstance(x,(int,np.integer)):return arb(int(x))
    n,d=float(x).as_integer_ratio();return arb(n)/d


class J:
    def __init__(self,x,d=0,h=0):self.x=a(x);self.d=a(d);self.h=a(h)
    def __add__(self,v):
        if not isinstance(v,J):v=J(v)
        return J(self.x+v.x,self.d+v.d,self.h+v.h)
    __radd__=__add__
    def __neg__(self):return J(-self.x,-self.d,-self.h)
    def __sub__(self,v):return self+-asjet(v)
    def __rsub__(self,v):return -self+v
    def __mul__(self,v):
        v=asjet(v)
        return J(self.x*v.x,self.d*v.x+self.x*v.d,self.h*v.x+2*self.d*v.d+self.x*v.h)
    __rmul__=__mul__
    def scalar(self,F,F1,F2):return J(F,F1*self.d,F2*self.d*self.d+F1*self.h)
    def inv(self):
        r=1/self.x
        return self.scalar(r,-r*r,2*r*r*r)
    def __truediv__(self,v):return self*asjet(v).inv()
    def cos(self):return self.scalar(self.x.cos(),-self.x.sin(),-self.x.cos())
    def sin(self):return self.scalar(self.x.sin(),self.x.cos(),-self.x.sin())
    def pos5(self):
        if self.x<=0:return J(0)
        x=self.x if self.x>=0 else arb(0).union(self.x.abs_upper())
        q=x*x;qq=q*q
        return self.scalar(qq*x,5*qq,20*q*x)


def asjet(v):return v if isinstance(v,J) else J(v)
def dot(x,y):return sum((asjet(xx)*asjet(yy) for xx,yy in zip(x,y)),J(0))
def cross(x,y):return [x[(j+1)%3]*y[(j+2)%3]-x[(j+2)%3]*y[(j+1)%3] for j in range(3)]
def adot(x,y):return sum((u*v for u,v in zip(x,y)),a(0))


def basis(x,n):
    v=x*n;i=int(np.floor(float(v.x.mid())))
    if not abs(v.x-i)<2:raise ArithmeticError('station interval')
    out=[]
    for j in range(i-4,i+6):
        s=sum((((v-j+3-k).pos5())*((-1)**k*comb(6,k)) for k in range(7)),J(0))
        out.append((j%n,s/120))
    return out


def spline(z,P):
    tx,ty=basis(z[0],P.shape[0]),basis(z[1],P.shape[1])
    v=[J(0) for _ in range(P.shape[2])]
    for i,b in tx:
        for j,c in ty:
            w=b*c
            for k in range(len(v)):v[k]+=w*a(P[i,j,k])
    return v


def mob(X,b):
    q=dot(X,X);d=J(1)-2*dot(X,b)+q*dot(b,b)
    return [(x-q*y)/d for x,y in zip(X,b)]


def returned(X,c):
    b=list(map(a,B));Z=mob(X,[-x for x in b])
    L=[[a(int(i==j))+sum(a(c[k])*a(D[k,i,j]) for k in range(5)) for j in range(3)] for i in range(3)]
    return [v*a(c[5]).exp() for v in mob([dot(row,Z) for row in L],b)]


def offset(z,c):
    f=[(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)]
    q=J(c[0]);tau=2*arb.pi()
    for j,(u,v) in enumerate(f):
        t=(u*z[0]+v*z[1])*tau
        q+=(t.sin()*a(c[2*j+1])+t.cos()*a(c[2*j+2]))/(tau*a(u*u+v*v).sqrt())
    return q


def inverse_one(other,target,ax,c,seed):
    def f(q,o,t):
        z=[o,o];z[ax]=q
        return q+offset(z,c)-t
    m=a(seed);b=a(1)/2**19;lo,hi=m-b,m+b
    def fun(x):return f(J(x),J(other.x),J(target.x)).x
    if not (fun(lo)<0 and fun(hi)>0):raise ArithmeticError('wrong material lift')
    for i in range(190):
        q=(lo+hi)/2;y=fun(q)
        if y<0:lo=q
        elif y>0:hi=q
        else:break
    root=lo.union(hi);fs=f(J(root,1,0),J(other.x),J(target.x)).d
    if not fs>0:raise ArithmeticError('nonregular shear')
    du=-f(J(root),other,target).d/fs
    return J(root,du,-f(J(root,du),other,target).h/fs)


def layer(z,k,c):
    nv=len(k);u=[J(c[0,j]) for j in range(2)]
    for i,(l,m) in enumerate(k):
        p=(int(l)*z[0]+int(m)*z[1])*(2*arb.pi())
        si,co=p.sin(),p.cos()
        for j in (0,1):u[j]+=co*a(c[1+i,j])+si*a(c[1+nv+i,j])
    return [z[j]+u[j] for j in (0,1)]


class Witness:
    def __init__(self,p):
        self.model=Field(p);self.end=self.model.F.coefficients(1.)
        record=np.load(p/'actual-new-eight-step-torus-missed-feet-and-measured-extrema.npz')['data']
        z=record[np.argmax(record[:,1]),4:6][None,:]
        y=self.model.charts(z)[0];seq=self.end['material_shear'].reshape(2,13)
        q,_J,_H=shear(y,seq);x,_=pull(self.end['chart'],q-self.end['shift'])
        self.raw=x[0];self.y=y[0]
        # The dyadic input raw point below defines the witness independently of the floating search.
        self.model.F.cached.clear()
        self.patch=None
        name=p/'physical-terminal-focal-patch-for-the-eight-step-torus.npz'
        if name.exists():self.patch=dict(np.load(name))

    def evaluate(self,u,patched):
        e=self.end;X=[J(x,d) for x,d in zip(self.raw,u)]
        Q=[x+b+s for x,b,s in zip(X,spline(X,e['chart']),e['shift'])]
        Y=mob(spline(X,e['core']),list(map(a,e['first_mobius'])))
        Y=[y+v for y,v in zip(Y,spline(X,e['normal_field']))];Y=[dot(Y,e['right_matrix'][:,j]) for j in range(3)]
        Y=returned([y+v for y,v in zip(Y,spline(Q,e['outer']))],e['parent_return'])
        d=spline(Q,self.model.F.direction['xyz'][-1])
        Y=returned([y+v*a(self.model.F.h) for y,v in zip(Y,d)],e['return'])
        c=e['material_shear'].reshape(2,13)
        y1=inverse_one(Q[0],Q[1],1,c[1],self.y[1])
        y0=inverse_one(y1,Q[0],0,c[0],self.y[0])
        z=[y0,y1]
        for k,cc in self.model.layers:z=layer(z,k,cc)
        Y=[v+dv for v,dv in zip(Y,spline(z,self.model.P[-1]))]
        if patched:
            for xy,r,alpha,N in zip(self.patch['centers'],self.patch['widths'],self.patch['coefficients'],self.patch['normals']):
                ds=[z[j]-a(xy[j]) for j in range(2)]
                for j,w in enumerate(ds):
                    nn=int(np.floor(float(w.x.mid())+.5));ds[j]=w-nn
                    if not abs(ds[j].x)<a(.5):raise ArithmeticError('periodic support choice')
                b=J(1)-dot(ds,ds)/(a(r)*a(r))
                if b.x<=0:continue
                if not b.x>0:raise ArithmeticError('patch seam')
                w=b*b;w=w*w*a(alpha)
                Y=[y+w*a(v) for y,v in zip(Y,N)]
        return Y,z

    def certificate(self,patched):
        j=[];z=[]
        for u in ([1,0],[0,1],[1,1]):
            y,z=self.evaluate(u,patched);j.append(y)
        t=[[y.d for y in s] for s in j[:2]]
        n=cross(*t);n2=adot(n,n);H=[[y.h for y in s] for s in j];mixed=[(a1-b-c)/2 for a1,b,c in zip(H[2],H[0],H[1])]
        E,F,G=adot(t[0],t[0]),adot(t[0],t[1]),adot(t[1],t[1]);root=n2.sqrt()
        e,f,g=adot(n,H[0])/root,adot(n,mixed)/root,adot(n,H[1])/root
        den=E*G-F*F;kmean=(e*G-2*f*F+g*E)/(2*den);K=(e*g-f*f)/den
        diff=(kmean*kmean-K).sqrt();k0=kmean-diff;k1=kmean+diff
        rlo=a(263483209)/10**9;rhi=a(263486453)/10**9
        return dict(raw=self.raw.tolist(),material=[str(v.x) for v in z],scaled_at_strict_lower_required_radius=[str(rlo*k0),str(rlo*k1)],
            scaled_at_strict_upper_required_radius=[str(rhi*k0),str(rhi*k1)],counter=bool(k0*rlo< -1 or k1*rlo>1),
            inside_at_this_point=bool(k0*rhi> -1 and k1*rhi<1),normal_squared=str(n2))


def main():
    from flint import ctx
    ctx.prec=240
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    w=Witness(p);rows=[w.certificate(False)]
    if w.patch is not None:rows.append(w.certificate(True))
    report(out,'directed-principal-curvatures-at-the-actual-eight-step-torus-terminal-material-witness.json',rows)
    print('directed physical torus terminal two-jet and principal curvatures',rows,flush=True)


if __name__=='__main__':main()
