"""Enclose the support gap to finitely many fixed new rolling centers over two complete Fourier rims."""
from fractions import Fraction as F
import numpy as np
from flint import arb
import r938_certify_the_full_tubular_coordinates_of_the_two_wide_fourier_rims as old

def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def vec(c):return [old.ar(old.fl(x)) for x in c]

def grid(co,count):
    # A signed integer matrix gives all Fourier values, including the final mode.
    # First-order variation on each entire cell is paid separately for the three fields.
    den=2**38;n=len(co[0]);k=np.arange(n);pi=arb.pi()
    u=2*np.pi*np.arange(count)/count
    ct=np.rint(den*np.cos(u)).astype(np.int64);st=np.rint(den*np.sin(u)).astype(np.int64)
    for j in range(count):
        a=2*j*pi/count
        if not(abs(a.cos()-old.ar(F(int(ct[j]),den)))<old.ar(F(2,den)) and abs(a.sin()-old.ar(F(int(st[j]),den)))<old.ar(F(2,den))):raise ArithmeticError('Root table failed to enclose the ideal sample')
    ix=np.arange(count)[:,None]*k%count;cs=ct[ix].astype(object);sn=st[ix].astype(object)
    vals=[];errors=[]
    for a,j in ((0,0),(1,0),(0,1)):
        z=co[a]*1j**j;re=np.empty((n,3),dtype=object);im=np.empty_like(re);err=[]
        for m in range(3):
            rr=[old.fl(x)*int(i)**j for i,x in zip(k,z[:,m].real)];ii=[old.fl(x)*int(i)**j for i,x in zip(k,z[:,m].imag)]
            re[:,m]=[(v*den)//1 for v in rr];im[:,m]=[(v*den)//1 for v in ii]
            fixed=F(2*sum(abs(int(w)) for w in np.r_[re[:,m],im[:,m]])+2*n*(den+2),den**2)
            cu=sum(int(i)*(abs(x)+abs(y)) for i,x,y in zip(k,rr,ii))
            err.append(old.ar(fixed)+pi*old.ar(cu)/count)
        vals.append(cs@re-sn@im);errors.append(err)
    for j in range(count):
        yield [[arb(old.ar(F(int(a[j,m]),den**2)),e[m].upper()) for m in range(3)] for a,e in zip(vals,errors)]

def certify(co,C,r,width,counts):
    from r938_insert_rolling_centers_to_clear_certified_spatial_chain_obstacles_in_the_supported_wide_world import symmetry
    Y=[vec(p) for y in C for p in symmetry(y)];out=[]
    for count in counts:
        low=F(10);floor=F(10);blocked=False
        for X,T,U in grid(co,count):
            A=cross(U,T);s=dot(A,A).sqrt()
            if not s>0:blocked=True;break
            p0=dot(A,X)/s-old.ar(r)
            for y in Y:
                m=p0-dot(A,y)/s
                # Use a cheap lower-end float for ranking; the published result
                # is a common rational verified against its interval.
                if not m>old.ar(low):low=min(low,old.outward(m,-1))
        if blocked:out.append(dict(count=count,status='singular interval'));continue
        # Each binary smooth maximum exceeds the ordinary maximum by at most 35 width / 256.
        delta=low-F(2*35,256)*width-width
        reach=delta/F(3) if delta>0 else F(0)
        out.append(dict(count=count,raw_support_margin=str(low),after_two_orbit_merges_and_last_width=str(delta),unit_normal_neighborhood_if_center_separation_below_three=str(reach),pass_gate=bool(delta>0)))
        if delta>0:break
    return out
