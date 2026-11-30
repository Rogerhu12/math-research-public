"""Continuous marked whole-sphere Gram for the actual unequal-pair native family."""
import argparse,importlib.util,json,subprocess
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('geom',HERE/'3f95_strong_unequal_packet_geometry.py');N=importlib.util.module_from_spec(s);s.loader.exec_module(N)
S=N.S;C=S.C;P=S.P;J=S.J
def transform(degree):
    z=[Q(j*j,j*j+(degree-j)**2) for j in range(degree+1)]
    a=[[comb(degree,j)*v**j*(1-v)**(degree-j) for j in range(degree+1)]+[Q(i==j) for j in range(degree+1)] for i,v in enumerate(z)]
    for j in range(degree+1):
        w=a[j][j];a[j]=[v/w for v in a[j]]
        for i in range(degree+1):
            if i!=j:
                w=a[i][j];a[i]=[v-w*h for v,h in zip(a[i],a[j])]
    return z,[v[degree+1:] for v in a]
def bern(deg,edges,sub,fn):
    node,inv=transform(deg);raw=[]
    for a,b in zip(edges,edges[1:]):
        for j in range(sub):
            vals=[fn(a+(b-a)*(j+v)/sub) for v in node]
            raw+= [[sum(c*v[i] for c,v in zip(row,vals)) for i in range(len(vals[0]))] for row in inv]
    return raw
def coeffs():
    ps=C.pieces();tot=C.integrals(Q(0),ps);r=N.R;k0=N.T*N.W
    phases=[(Q(1),Q(0)),(Q(0),Q(-1)),(Q(0),r),(-r,Q(0))]
    def xcoord(s):
        a,p,b=S.jets(s)[:3];return [a*b+p*p,-a*b/2]
    def ycoord(u):
        ar=ai=dr=Q(0)
        for k,(v,w) in enumerate(phases):
            if u>=k+1:continue
            p,q,e=tot if u<=k else C.integrals(u-k,ps)
            ar-=v*k0*p;ai-=w*k0*p;dr+=(v*v-w*w)*(q*(k-u)+e)*k0*k0
        return [dr,ar*ar-ai*ai,2*ar*ai]
    xe=sorted(set(Q(j,8) for j in range(9))|{Q('.04'),Q('.46'),Q('.54'),Q('.96')})
    ye=sorted({Q(k)+v for k in range(4) for a,l,p in ps for v in (a,a+l)})
    return xcoord,ycoord,xe,ye
def close(o):
    x,y,xe,ye=coeffs()
    xx=bern(12,xe,o.sub,x);yy=bern(10,ye,o.sub,y)
    # Only two complex entries of the real, second-order E harmonic vary.
    # Transform each vector factor exactly. The following floating work is
    # only to maximize four bounded products; its absolute error is paid below.
    for rows,lim in ((xx,Q(1000)),(yy,Q(1,10**5))):
        if max(abs(v) for row in rows for v in row)>lim:raise ArithmeticError('floating product range')
    a=np.array(xx,float);b=np.array(yy,float)
    p=a[:,0,None]*b[:,0]+a[:,1,None]*b[:,1];q=a[:,1,None]*b[:,2]
    peak=float(np.max(np.hypot(p,q)))
    # Each unrounded factor |x_i|<=1000, |y_i|<=1e-5, three products:
    # float conversion, products and a sum incur <3e-17 in the Euclidean norm.
    control=Q.from_float(peak)+Q(1,10**15)
    f=json.loads(subprocess.check_output(['node',str(HERE/'3f95_strong_unequal_packet_fourth.cjs')],text=True));d=Q(f['scale'])
    r=[(Q(a)+Q(b))/d for a,b in zip(f['quartic'],f['tail'])]
    n=N.native();lo=min(1,(1-n['dx'])**2)-n['dx']*n['dy']
    if not (n['a1']<Q('5.39') and n['a2']<169 and lo>0):raise ArithmeticError('analytic remainder budget')
    up=max(control+r[0]+r[1],r[2]+r[1])/lo
    return dict(seed=J.filehash(N.M.__file__),grid=[len(xx)//13,len(yy)//11],degree=[12,10],norm_floor=float(lo),
                second=float(control),remainder=list(map(float,r)),units=P.D,whole_upper=P.I(up).h,approx=float(up))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--sub',type=int,default=3);o=p.parse_args();print(json.dumps(close(o)),flush=True)
