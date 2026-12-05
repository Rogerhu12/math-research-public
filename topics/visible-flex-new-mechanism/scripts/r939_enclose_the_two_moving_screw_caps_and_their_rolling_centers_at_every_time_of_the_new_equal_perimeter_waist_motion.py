"""Enclose every time and material point of the new screw-cap motion, including its two rolling centers and terminal radius."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx

def ar(x):
    z=Q(x);return arb(int(z.numerator))/int(z.denominator)
def interval(l,h):return ar(l).union(ar(h))
def hi(x):return math.nextafter(float(x.upper()),math.inf)
def lo(x):return math.nextafter(float(x.lower()),-math.inf)
def sq(x):return (abs(x))**2

S=Q(float(1.10));CUT=Q(832,1000);R=Q(29628,100000);BASE=Q(float(.01))

class Time:
    def __init__(self,t,q):
        self.t=t;self.S=ar(S);self.h=ar(float(.69))+t*(ar(q['h'])-ar(float(.69)))
        self.l=t*ar(q['pitch'])/self.S
        self.u=t*ar(q['q'][8]);self.v=t*ar(q['q'][9]);self.a=(1-sq(self.u)-sq(self.v)).sqrt()
        self.ia=1/(1+self.a);self.etu=abs(self.v).upper().asin()+ar(CUT)
        if not(self.etu<arb.pi()/2):raise ArithmeticError('The disk crosses the screw chart axis')
        self.sd=self.etu.sin();dm=sq(self.etu.cos());H=sq(self.h)
        C=self.S*ar(Q(17,10))-1/(self.S*ar(Q(17,10)))
        self.curv=H*sq(C)*(dm-sq(self.l)-H*dm*(1-dm))-sq(1-H)-4*H*sq(self.l)
        self.reg=dm-sq(self.l)-H*dm*(1-dm)
        self.rot=[]
        for j in (4,3,5):
            angle=t*ar(q['q'][j]);self.rot.append((angle.cos(),angle.sin()))
        self.P=[t*ar(q['q'][0]),t*ar(q['q'][1]),ar(float(1.44))+t*(ar(q['q'][2])-ar(float(1.44)))]
        if not(self.etu<ar(Q(999,1000))):raise ArithmeticError('Extend the meridian table to this latitude')
        self.D=512;self.zz=[arb(0)];self.bb=[arb(0)]
        end=min(self.D-1,max(0,math.ceil(hi(self.etu)*self.D)+1))
        for i in range(end+1):
            d=sq(interval(Q(i,self.D),Q(i+1,self.D)).cos());g=(1-sq(self.l)/d-H*(1-d)).sqrt()
            if not(g>0):raise ArithmeticError('The screw primitive left its positive branch')
            self.zz.append(self.zz[-1]+self.S*g/self.D)
            self.bb.append(self.bb[-1]-self.l*g/(self.h*(d-sq(self.l))*self.D))
        self.pole=self.local(arb(0),arb(0),arb(1))[0]

    def mat(self,x,y,z):
        v,u,k=self.v,self.u,self.ia
        return x-u*y-u*(u*x+v*z)*k,u*x+self.a*y+v*z,z-v*y-v*(u*x+v*z)*k

    def lift(self,eta,table):
        n=self.D
        def positive(x):
            i=min(len(table)-1,max(0,math.floor(lo(x)*n)))
            j=min(len(table)-1,max(0,math.ceil(hi(x)*n)))
            return table[i].union(table[j])
        if eta>=0:return positive(eta)
        if eta<=0:return -positive(-eta)
        return positive(abs(eta).upper()).union(-positive(abs(eta).upper())).union(arb(0))

    def local(self,x,y,z):
        x,y,z=self.mat(x,y,z)
        y=y.intersection((-self.sd).union(self.sd))
        if not(z>0):raise ArithmeticError('The selected positive material hemisphere was lost')
        eta=-y.asin();v=(x/z).atan();cs=eta.cos()
        r=self.S*self.h*(sq(cs)-sq(self.l)).sqrt()
        r1=-self.S*self.h*eta.sin()*cs/(sq(cs)-sq(self.l)).sqrt()
        j=(1-sq(r1/self.S)).sqrt()
        az=v/self.h+self.lift(eta,self.bb);si,co=az.sin(),az.cos()
        X=[self.lift(eta,self.zz)+self.S*self.l*v,r*si,r*co-self.S*self.h*(1-sq(self.l)).sqrt()]
        a=self.l*r1/(self.S*cs)
        N=[-r*r1/(self.h*self.S*self.S*cs),j*si+a*co,j*co-a*si]
        return X,N

    def orient(self,v):
        (cx,sx),(cy,sy),(cz,sz)=self.rot;x,y,z=v
        x,y=cz*x-sz*y,sz*x+cz*y
        x,z=cy*x+sy*z,-sy*x+cy*z
        y,z=cx*y-sx*z,sx*y+cx*z
        return [x,y,z]

    def read(self,q,u):
        s=q.sin();X,N=self.local(s*u.sin(),-s*u.cos(),q.cos())
        X=[b+c for b,c in zip(self.orient([x-y for x,y in zip(X,self.pole)]),self.P)]
        nz=self.orient(N)[2];return X[2],X[2]-ar(R)*abs(nz),sum(sq(x) for x in X).sqrt()


def main(a,c):
    start=time.perf_counter();ctx.prec=144
    q=c['whole_pitched_motion']['fit'];D=c['whole_pitched_motion']
    required_z=ar(BASE+D.get('vertical_clearance_radii',1)*R)
    T,M,N=D['initial_grid'];cache={};stats=[];accept=0
    def graph(j,n):
        key=(Q(j,n),Q(j+1,n))
        if key not in cache:cache[key]=Time(interval(*key),q)
        return cache[key]
    # Each pending subcell is split only when its actual directed vertical test is inconclusive.
    cells=[(i,T,j,M,k,N) for i in range(T) for j in range(M) for k in range(N)]
    minz=10.;mincenter=10.;curve=1.e4;unresolved=[];calls=0;mass=Q(0)
    for dep in range(D['levels']+1):
        nextcells=[]
        for i,n,j,m,k,l in cells:
            o=graph(i,n);z,center,radius=o.read(interval(Q(j,m),Q(j+1,m))*ar(CUT),
                                                2*arb.pi()*interval(Q(k,l),Q(k+1,l)))
            calls+=1
            if o.curv>0 and o.reg>0 and z>required_z and center>ar(R+BASE):
                accept+=1;mass+=Q(1,n*m*l);curve=min(curve,lo(o.curv));minz=min(minz,lo(z));mincenter=min(mincenter,lo(center));continue
            if dep==D['levels']:
                unresolved.append([i,n,j,m,k,l,lo(z),hi(z),lo(center),hi(center),lo(o.curv)]);continue
            for di in range(2):
                for dj in range(2):
                    for dk in range(2):nextcells.append((2*i+di,2*n,2*j+dj,2*m,2*k+dk,2*l))
        stats.append(dict(depth=dep,passed_mass=str(mass),remaining=len(nextcells),unresolved=len(unresolved)))
        cells=nextcells
        if not cells:break
    t=Time(arb(1),q);upper=0.;zshort=100.;centerlo=100.;endpoint=[]
    for j in range(40):
        row=[]
        for k in range(144):
            z,zc,rad=t.read(ar(CUT)*interval(Q(j,40),Q(j+1,40)),2*arb.pi()*interval(Q(k,144),Q(k+1,144)))
            row.append([hi(rad),lo(z),lo(zc)])
        endpoint.append(row);upper=max(upper,max(x[0] for x in row));zshort=min(zshort,min(x[1] for x in row));centerlo=min(centerlo,min(x[2] for x in row))
    P=interval(*[float(x) for x in D['circumference']])/(2*arb.pi());waist=arb(0)
    for i in range(1024):
        ph=2*arb.pi()*interval(Q(i,1024),Q(i+1,1024))
        h=P-sum(2*(P-ar(Q(31,100)))*ar(Q(7-k,7))*(2*k*ph).cos()/(4*k*k-1) for k in range(1,7))
        waist=waist.max(h)
    wc=(waist**2+ar(BASE)**2).sqrt()
    detail=dict(complete=not unresolved,required_cap_z_upper=hi(required_z),volume_fraction=str(mass),stages=stats,calls=calls,positive_boxes=accept,
                time_tables=len(cache),signed_curvature_margin=curve,cap_z_lower=minz,cap_center_z_lower=mincenter,
                endpoint_cap_norm_upper=upper,endpoint_cap_z_lower=zshort,endpoint_cap_center_lower=centerlo,
                complete_terminal_waist_norm_upper=hi(wc))
    fp=a.out/'all-unresolved-and-terminal-box-bounds.json'
    fp.write_text(json.dumps(dict(unresolved=unresolved,endpoint=endpoint),separators=(',',':')))
    detail.update(seconds=time.perf_counter()-start,remaining=len(unresolved),first_unresolved=unresolved[:3])
    (a.out/'summary.json').write_text(json.dumps(detail,allow_nan=False)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
