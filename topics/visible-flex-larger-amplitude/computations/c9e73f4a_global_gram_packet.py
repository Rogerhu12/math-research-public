"""Directed factorized material and fixed-metric packet, on a common native partition."""
import argparse,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
from math import comb
from bisect import bisect_right
import numpy as np
from c9e73f4a_axial_material import AxialNative,WIDE,FROZEN
from c9e73f4a_refined_packet import HARD
from c9e73f4a_material_chart_bound import asq
from c9e73f4a_material_interval import iv,I
from c9e73f4a_core_metric_bound import poly,add,mul,gate,spline_piece
from c9e73f4a_mobile_embedding import inputs,Spline
from c9e73f4a_cartesian_packet import coordinates

def L(q):return [iv(a) for a in q]
def plus(p,q):
    return [(p[j] if j<len(p) else 0)+(q[j] if j<len(q) else 0) for j in range(max(len(p),len(q)))]
def times(p,q):
    h=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):h[i+j]=h[i+j]+a*b
    return h
def neg(p):return [-v for v in p]
def expand(v,count,start=0):
    lo=np.zeros(count);hi=lo.copy();k=np.atleast_1d(v.lo).size
    lo[start:start+k]=v.lo;hi[start:start+k]=v.hi;return I(lo,hi)
def restrict(f,l,r):
    j=min(len(f.edges)-2,bisect_right(f.edges,l)-1)
    if j<0 or r>f.edges[j+1]:raise ValueError('unpartitioned radial factor')
    h=f.edges[j+1]-f.edges[j];a=(l-f.edges[j])/h;b=(r-l)/h
    c=f.coeffs(j);n=c.lo.shape[0]
    return [sum(c[k]*iv(Q(comb(k,i))*a**(k-i)*b**i) for k in range(i,n)) for i in range(n)]

def angular_coefficients(N,l,r):
    x=poly(l,r-l);gw=gate(l,r,N.w,4*N.w);gate1=L(add(poly(Q(1)),-gw))
    hi=Q(.09);chi=poly(Q(0))
    if l<hi:
        t=x/hi;b=add(poly(Q(1)),-mul(t,t));chi=mul(mul(b,b),b)
    raw=restrict(N.gu,l,r);out=[];nw=len(N.k)
    for j in (0,1):
        g=[c[j] for c in raw]
        for q,side,jets in ((Q(0),1,N.terminal[0]),(Q(1),-1,N.terminal[1])):
            v=add(x,poly(-q))
            for n in ((0,1,2) if q==1 else ((0,2) if j==0 else (1,))):
                width=Q((.18,.045,.0035)[n])
                if side==1:G=gate(l-q,r-q,Q(0),width)
                else:
                    # The right gate polynomial, originally in 1-s, is
                    # evaluated in the common increasing material coordinate s.
                    b=gate(q-r,q-l,Q(0),width)
                    G=poly(*[sum(b[k]*comb(k,i)*(-1)**i for k in range(i,len(b))) for i in range(len(b))])
                f=poly(Q(1))
                for _ in range(n):f=mul(f,v)
                z=jets[n][j]*(I(.5) if n==2 else I(1.))
                g=plus(g,[-iv(a)*z for a in mul(G,f)])
        b=[expand(v,nw,j) for v in restrict(N.corr[j],l,r)]
        fix=mul(x,chi) if j==0 else chi
        out.append(times(gate1,plus(plus(g,b),[-iv(a)*N.trace[j] for a in fix])))
    return out

def delta(N,l,r):
    d=N.delta;size=65
    if r<=d.q[0]:return [I(np.zeros(size))]
    out=[expand(v,size) for v in restrict(d.F,l,r)]
    for f,ang in d.fix:
        if r>f.edges[0] and l<f.edges[-1]:
            out=plus(out,[expand(v*ang,size) for v in restrict(f,l,r)])
    return out
def bump(N,l,r):
    s=poly(l,r-l);p=[I(np.zeros(2))]
    for a,b,w in N.bands:
        if r<=a or l>=b:continue
        x=add(2*s,poly(-a-b))/(b-a);v=add(poly(Q(1)),-mul(x,x));g=mul(mul(v,v),v)
        p=plus(p,[iv(v)*w for v in g])
    return p

def number(f,z):
    f.write(f'{float(z.lo):.17g} {float(z.hi):.17g}\n')
def table(f,p,stride=2):
    lo=np.stack([np.atleast_1d(a.lo) for a in p]);hi=np.stack([np.atleast_1d(a.hi) for a in p])
    ids=np.flatnonzero(np.any((lo!=0)|(hi!=0),axis=0));f.write(f'{len(ids)}\n')
    for i in ids:
        f.write(f'{stride*i} {len(p)-1}\n')
        for a,b in zip(lo[:,i],hi[:,i]):f.write(f'{a:.17g} {b:.17g}\n')
def material(f,N,l,r):
    s=angular_coefficients(N,l,r)
    for v in s:table(f,v)
    for j in (0,1):table(f,[c[j] for c in restrict(N.comp,l,r)])
    table(f,delta(N,l,r))
    active=any(l<b and r>a for a,b,_ in N.bands)
    for j in (0,1):table(f,[c[j] for c in restrict(N.new_c,l,r)] if active else [I(0.)])
    table(f,bump(N,l,r))
    if l>=Q(.17):f.write('0\n')
    else:table(f,L(gate(l,r,N.w,Q(.17))),1)

def reference(f,ch,c):
    n=ch.nr;kv=list(map(Q,ch.R.t));C=asq(ch.R.c)
    R=Spline(kv,C@asq(c[-2*n:-n]));A=Spline(kv,C@asq(c[-n:]))
    vf,full,base,cut,L0,rho,r0=map(Q,(ch.hard,ch.transition,ch.flat,.91,ch.L,ch.rho,ch.fixed_radius))
    edges=sorted(set(kv+[vf,full,base,cut]));f.write(f'{len(edges)-1}\n')
    for l,r in zip(edges,edges[1:]):
        h=gate(l,r,vf,full);hh=add(poly(Q(1)),-h);s=gate(l,r,base,cut);ss=add(poly(Q(1)),-s)
        lin=poly(rho+L0*(1-l),-L0*(r-l))
        R0=add(r0*h,mul(hh,add(add(r0*s,mul(ss,lin)),spline_piece(R,l,r))))
        A0=add(poly(L0),mul(hh,spline_piece(A,l,r)))
        for v in (l,r,r-l):number(f,iv(v))
        for v in (R0,A0):table(f,L(v),1)
def world_grid(z,N):
    s,_,_,edges,_,_=inputs(z.source,z.warm);bs,_,parent,_=coordinates(z.cartesian)
    if parent!=WIDE:raise ValueError('wrong physical Fourier parent')
    d=N.factor
    for q in d.fix:edges+=list(q[0].edges)
    scale=Q(s['meridian_scale']);cap=s['cylindrical_cap'];width=Q(cap['width']);rho=Q(s['flat_radius'])
    return sorted(set(edges+d.q+[b for _,b,_ in N.pcs]+[x for a,b in bs for x in (a,b)]+
        [1-width/scale,1-width/(4*scale),1-rho/(8*scale)]))

def point_tests(z,N,cuts,out):
    from c9e73f4a_axial_columns import Bank
    g,ch,c=N.float_model;bs,coeff,parent,scale=coordinates(z.cartesian)
    co=np.asarray(coeff*scale,float);samples=[]
    for t0 in (0.,1.5e-7,.000000377,.000041,.0042,.012220684025006652,.044,.086,.125,.162,.18257575757575756,.2,.2284090909090909,.25390178571428573,.34,.475,.6285714285714286,.739,.82,.957,.9987,1.):
        k=min(len(cuts)-2,bisect_right(cuts,Q(t0))-1);s=float((Q(t0)-cuts[k])/(cuts[k+1]-cuts[k]))
        t=np.array([float(cuts[k]+Q(s)*(cuts[k+1]-cuts[k]))]);cells=np.array([0,20,53,128,241,255]);x=cells+.375
        u=x*np.pi/512;B=Bank(g,ch,t,u,N.ax,N.floating);P=np.array(B.fields(c))
        y,vt,vu,theta,qt,qu=P;R,_,A,*_=ch.reference(y,ch.fixed_radius,c,False)
        world=g.world_jets(t,u);S=world[1][:,0];U=world[2][:,0]
        for j,(ll,rr) in enumerate(bs):
            l,r=map(float,(ll,rr))
            if not l<t[0]<r:continue
            a=(2*t[0]-l-r)/(r-l);q=1-a*a;b=q**3;d=-12*a*q*q/(r-l)
            for axis,coef in enumerate(co[:,j]):
                f=2*np.arange(co.shape[-1])+(axis!=0);p=f[:,None]*u
                h=np.sin(p) if axis==1 else np.cos(p);hu=f[:,None]*(np.cos(p) if axis==1 else -np.sin(p))
                S[axis]+=d*(coef@h);U[axis]+=b*(coef@hu)
        T=np.stack(((A*vt)**2+(R*qt)**2,A*A*vt*vu+R*R*qt*qu,(A*vu)**2+(R*qu)**2))
        G=np.stack(((S*S).sum(0),(S*U).sum(0),(U*U).sum(0)))
        v=np.vstack((P,G,T))
        for n,j in enumerate(cells):samples.append(dict(piece=k,a=int(j),s=s,u=float(x[n]),values=v[:,n].tolist()))
    out.write_text(json.dumps(samples)+'\n')
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','collar','state','anchor','frozen','guide','harmonic','carrier','metadata','addition','cartesian','arc','out'):
        p.add_argument(k,type=Path)
    p.add_argument('--probes',type=Path)
    z=p.parse_args();z.state_sha=WIDE
    with np.load(z.addition,allow_pickle=False) as dd:
        if str(dd['source'])!=WIDE or str(dd['fixed'])!=FROZEN:raise ValueError('wrong material anchor')
        N=AxialNative(z,dd,256)
    g,ch,c=N.float_model;world=world_grid(z,N);cuts=sorted(set(N.cuts+world))
    if z.probes:point_tests(z,N,cuts,z.probes)
    a=json.loads(z.arc.read_text());arc=np.array(a['midpoint_f0_to_f5_and_cell_f6'])
    if a.get('source_sha256')!=HARD or a.get('quadrant_cells')!=256 or a.get('coordinate')!='native radians u':raise ValueError('arclength provenance')
    if arc.shape!=(256,7,2) or not np.isfinite(arc).all() or np.any(arc[:,:,0]>arc[:,:,1]):raise ValueError('invalid true arclength')
    with z.out.open('w') as f:
        f.write(f'VISIBLEGRAM1 {len(world)-1} {len(cuts)-1} 256\n')
        number(f,iv(Q(ch.L)))
        for l,r in zip(world,world[1:]):
            number(f,iv(l));number(f,iv(r))
        for row in arc:
            for l,r in row:f.write(f'{l:.17g} {r:.17g}\n')
        reference(f,ch,c)
        for l,r in zip(cuts,cuts[1:]):
            j=bisect_right(world,l)-1;w=world[j+1]-world[j]
            if not world[j]<=l<r<=world[j+1]:raise ValueError('wrong joint partition')
            f.write(f'{j}\n')
            for v in (l,r-l,(l-world[j])/w,(r-l)/w):number(f,iv(v))
            material(f,N,l,r)
    with z.out.open('rb') as output:packet_sha=hashlib.file_digest(output,'sha256').hexdigest()
    print(json.dumps(dict(material_sha256=hashlib.sha256(z.addition.read_bytes()).hexdigest(),shape_sha256=hashlib.sha256(z.cartesian.read_bytes()).hexdigest(),
        arc_sha256=hashlib.sha256(z.arc.read_bytes()).hexdigest(),pieces=len(cuts)-1,world_pieces=len(world)-1,
        sha256=packet_sha,bytes=z.out.stat().st_size)),flush=True)
if __name__=='__main__':main()
