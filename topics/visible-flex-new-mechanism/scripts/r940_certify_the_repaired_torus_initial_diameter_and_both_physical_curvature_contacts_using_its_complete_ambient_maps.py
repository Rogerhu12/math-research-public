"""All initial material pairs and two exact physical contact tests after the focal repair."""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import time
from flint import arb,ctx
import numpy as np
import r940_verify_a_true_focal_violation_of_the_four_step_mark_fixed_torus_with_its_original_rational_core_and_all_normalization_stations as first
A=first.A;dot=first.dot;mv=first.mv;plus=first.plus;minus=first.minus;scale=first.scale
U=10**7;GOAL=94835000  # 9.4835 actual world units.


def ff(x):return F.from_float(float(x))
def upper(a,unit):
    n=math.ceil(float(a)*unit)
    while not a<A(F(n,unit)):n+=1
    return F(n,unit)
def lower(a,unit):
    n=math.floor(float(a)*unit)
    while not a>A(F(n,unit)):n-=1
    return F(n,unit)
def frob(m):return sum(x*x for row in m for x in row).sqrt()
def length(x):return dot(x,x).sqrt()


class Map:
    def __init__(self,world,coef,pos,h):
        self.under=first.RCore(world.m.film,h,world.initial)
        cb=first.blend(coef,h);self.c=cb[:-6]
        basis=np.array([np.eye(3),np.diag([1.,-1.,0.]),np.diag([.5,.5,-1.]),[[0,1,0],[1,0,0],[0,0,0]],
                        [[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]])
        self.lin=[[A(int(i==j))+sum(A(z[i,j])*a for z,a in zip(basis,cb[-6:])) for j in range(3)] for i in range(3)]
        if h==0:m0=F(23330921739831555,10**14)
        elif h==F(1,16):m0=F(23330648524606955,10**14)
        else:raise ArithmeticError('normalization time lacks prior directed enclosure')
        self.s=((A(F(233334319,10**6))+arb(0,2.**-44))/(A(m0)+arb(0,1.e-13))).sqrt()
        self.width=[A(F(31,100)),A(F(72,100))]
        self.inv=[1/(z*z)+arb(0,8e-14) for z in self.width]
        self.n=[];self.p=[]
        for a,b in pos:
            q=self.under.world((ff(a),ff(b)),1);n=first.unit(first.cross(q[1],q[2]));v=scale(self.s,q[0])
            self.p.extend([v,v]);self.n.extend([n,n])
        self.u1=A(F(400,1089))+arb(0,2.**-51);self.u2=A(F(2500,5041))+arb(0,2.**-51)
        self.cache={}
    def world_point(self,x):
        u=self.under;y=mv(u.Aworld,x)
        for c,b,m in u.one:
            q=minus(x,c);g=(-self.u1*dot(q,q)/2).exp();y=plus(y,scale(g,plus(b,scale(m,q))))
        z=y.copy()
        for c,b,m in u.two:
            q=minus(y,c);g=(-self.u2*dot(q,q)/2).exp();z=plus(z,scale(g,mv(m,q)))
        z=scale(self.s,z);out=mv(self.lin,z)
        for i,(c,n,k) in enumerate(zip(self.p,self.n,self.c)):
            q=minus(z,c);g=(-self.inv[i%2]*dot(q,q)/2).exp();v=minus(q,scale(dot(q,n),n))
            out=plus(out,scale(k*g*dot(v,v)/2,n))
        return out
    def coeff_bounds(self):
        I=first.eye(-1);u=self.under
        L1=1+frob(first.ma(u.Aworld,I));M1=arb(0);L2=arb(1);M2=arb(0)
        for c,b,k in u.one:
            L1+=length(b)*self.u1.sqrt()+2*abs(k);M1+=2*length(b)*self.u1+6*abs(k)*self.u1.sqrt()
        for c,b,m in u.two:
            L2+=2*frob(m);M2+=6*frob(m)*self.u2.sqrt()
        L3=1+frob(first.ma(self.lin,I));M3=arb(0)
        for i,k in enumerate(self.c):
            L3+=A(F(12,5))*abs(k)*(self.width[i%2]+arb(0,2.**-50));M3+=5*abs(k)
        return upper(L3*self.s*L2*L1,U),upper(L3*self.s*(M2*L1*L1+L2*M1)+M3*(self.s*L2*L1)**2,U)
    def true_six(self,p):
        W=[scale(self.s,x) for x in self.under.world(p,2)];Y=[mv(self.lin,x) for x in W]
        for i,(c,n,ck) in enumerate(zip(self.p,self.n,self.c)):
            inv=self.inv[i%2];y=minus(W[0],c);ym=minus(y,scale(dot(n,y),n));e=(-inv*dot(y,y)/2).exp();k=dot(ym,ym)/2
            gy=scale(e,minus(ym,scale(k*inv,y)));v=[k*e,dot(gy,W[1]),dot(gy,W[2])]
            for l,(a,b) in enumerate(((1,1),(1,2),(2,2)),3):
                t,z=W[a],W[b];ta=dot(y,t)*inv;tb=dot(y,z)*inv;tt=dot(t,z)
                hb=tt-dot(t,n)*dot(z,n)-dot(ym,t)*tb-dot(ym,z)*ta+k*(ta*tb-tt*inv)
                v.append(e*hb+dot(gy,W[l]))
            Y=[plus(o,scale(ck*w,n)) for o,w in zip(Y,v)]
        return Y
    def corner(self,xyz,den,key):
        if key in self.cache:return self.cache[key]
        v=self.world_point([arb(int(a))/den for a in xyz]);q=[round(float(x)*U) for x in v]
        if any(not (abs(x-arb(i)/U)<arb(1)/U) for x,i in zip(v,q)):raise ArithmeticError('corner projection not sufficiently sharp')
        self.cache[key]=q;return q


def half(a,axis):
    m=np.moveaxis(np.asarray(a,dtype=object),axis,0);v=m.copy();l=[];r=[]
    for k in range(6):
        l.append(v[0]*2**(5-k));r.append(v[-1]*2**(5-k))
        if k<5:v=v[:-1]+v[1:]
    return [np.moveaxis(np.stack(z),0,axis) for z in (l,r[::-1])]


class Cells:
    def __init__(self,mp):
        self.mp=mp;self.l,self.m=mp.coeff_bounds();self.net={};self.packets={};self.children={}
        o=mp.under
        for i in range(96):
            for j in range(32):self.net[0,i,j]=(o.data[i,j].astype(object),o.denom)
    def child(self,key):
        if key in self.children:return self.children[key]
        lev,i,j=key;P,den=self.net[key];keys=[]
        for a,v in enumerate(half(P,0)):
            for b,w in enumerate(half(v,1)):
                q=(lev+1,2*i+a,2*j+b);self.net[q]=(w,1024*den);keys.append(q)
        self.children[key]=keys;return keys
    def price(self,key):
        if key in self.packets:return self.packets[key]
        lev,i,j=key;w,den=self.net[key];nx,ny=96*(2**lev),32*(2**lev)
        four=np.stack([w[a,b] for a,b in ((0,0),(0,5),(5,0),(5,5))])
        A,B,C,D=four;E=0
        for a in range(6):
            for b in range(6):
                lin=(5-a)*(5-b)*A+(5-a)*b*B+a*(5-b)*C+a*b*D
                E=max(E,sum(abs(z) for z in 25*w[a,b]-lin))
        d=max(sum(abs(z) for z in x-y) for x in four for y in four)
        err=self.l*F(int(E),25*den)+self.m*F(int(d),den)**2/2
        # Each displayed corner is within sqrt(3)/U < 2/U of its actual position.
        rad=math.ceil(err*U)+2
        points=np.array([self.mp.corner(x,den,(F((i+a)%nx,nx),F((j+b)%ny,ny))) for x,(a,b) in zip(four,((0,0),(0,1),(1,0),(1,1)))],dtype=np.int64)
        if np.max(abs(points))>=20*U or rad>=15*U:raise ArithmeticError('squared integer range')
        self.packets[key]=(points,rad);return points,rad
    def include(self,keys,pairs):
        q=[self.price(x) for x in keys];corn=np.array([z[0] for z in q]);rad=np.array([z[1] for z in q],dtype=np.int64)
        one=[];low=0
        for l in range(0,len(pairs),24000):
            x=pairs[l:l+24000];i,j=x.T;mx=np.zeros(len(x),dtype=np.int64)
            for a in range(4):
                for b in range(4):
                    d=corn[i,a]-corn[j,b]
                    mx=np.maximum(mx,np.einsum('pi,pi->p',d,d,dtype=np.int64))
            cut=GOAL-rad[i]-rad[j]
            one.append(x[(cut<0)|(mx>cut*cut)]);low=max(low,math.isqrt(int(mx.max()))-4)
        return np.concatenate(one),low


def focal(W):
    a,b,c=dot(W[1],W[1]),dot(W[1],W[2]),dot(W[2],W[2])
    n=first.unit(first.cross(W[1],W[2]));i,j,k=[dot(x,n) for x in W[3:]]
    det=a*c-b*b;tr=(a*k+c*i-2*b*j)/det;q=(i*k-j*j)/det
    de=(tr*tr-4*q).sqrt();vals=[(tr-de)/2,(tr+de)/2]
    return min(lower(1/abs(v),10**10) for v in vals)


def main():
    start=time.monotonic();ctx.prec=128
    checked=json.loads(next(Path('old-directed').rglob('single-directed-focal-and-actual-diameter-certificate.json')).read_text())
    if checked['gap_lower_over_1e11']!=17294756:raise ArithmeticError('wrong certified inputs')
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    summary=json.loads(next(Path('genuine-repair').rglob('actual-focal-repair-and-both-time-endpoint-witnesses.json')).read_text())
    if summary['accepted']!=1:raise ArithmeticError('incorrect repair return')
    r=first.driver.World();m0=Map(r,z['controls'],z['labels'],F(0));m1=Map(r,z['controls'],z['labels'],F(1,16))
    p=tuple(F(k) for k in checked['material'])
    s=summary['independent']['focal_at']
    if s[0]!=0.:raise ArithmeticError('unexpected new focal time')
    previous=focal(m1.true_six(p));worst=focal(m0.true_six(tuple(ff(x) for x in s[1:])))
    cells=Cells(m0);keys=list(cells.net);pairs=np.stack(np.triu_indices(len(keys)),axis=1);tree=[];lo=0
    for level in range(9):
        kept,g=cells.include(keys,pairs);lo=max(lo,g);tree.append([level,len(keys),len(pairs),len(kept),lo])
        print('ACTUAL DIAMETER TREE',tree[-1],flush=True)
        if not len(kept):break
        if level==8:raise ArithmeticError(('unresolved initial pairs',tree))
        active=np.unique(kept);child={i:cells.child(keys[i]) for i in active}
        nkeys=sorted(set(q for v in child.values() for q in v));ind={k:i for i,k in enumerate(nkeys)}
        cp=np.array([[ind[k] for k in child[i]] for i in active]);lookup=np.zeros(len(keys),int);lookup[active]=np.arange(len(active))
        ii=cp[lookup[kept[:,0]]];jj=cp[lookup[kept[:,1]]]
        a=np.broadcast_to(ii[:,:,None],(len(ii),4,4)).ravel();b=np.broadcast_to(jj[:,None,:],(len(ii),4,4)).ravel()
        # Integer pair keys make shared boundaries and self-pairs inexpensive.
        nn=len(nkeys);code=np.unique(np.minimum(a,b)*nn+np.maximum(a,b))
        pairs=np.stack([code//nn,code%nn],axis=1);keys=nkeys
    out=dict(initial_diameter_lower=str(F(lo,U)),initial_diameter_upper=str(F(GOAL,U)),whole_initial_pairs=tree,
        old_contact_full_focal_lower=str(previous),new_critical_point_full_focal_lower=str(worst),
        global_world_derivative_upper=str(cells.l),global_world_hessian_upper=str(cells.m),
        all_genuine_corners=len(m0.cache),repair=48096525913,
        selected_radius=str(F(GOAL,10*U)),selected_contacts_both_clear=10*min(previous,worst)>F(GOAL,U),
        elapsed=time.monotonic()-start)
    Path('all-initial-pairs-and-two-exact-focal-contact-enclosures.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
