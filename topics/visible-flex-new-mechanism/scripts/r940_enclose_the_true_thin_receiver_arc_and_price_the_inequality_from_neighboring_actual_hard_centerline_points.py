"""Narrow only the true arc source bank. Finite differences below constrain true closest contacts through neighboring actual hard centerline points."""
import sys,math
from pathlib import Path
import numpy as np
import separator as s
from mounted import rat,sq,n2,dot,v,sc,un,cross
Q=10**7
R=rat(49,100);B=2*R;rho=s.a+R;h=rat(11,1000)
eta=rat(557,10**6)
assert eta*eta>3*(rho*rat(12,10**5))**2
du=rho*h
err=(B*eta+(du+eta)**2/2+B*rho*h*h/2)/(B*du)
assert err<rat(41,1000)
def midpoint(z):
    lo=np.array([math.floor(float(x.lower())*Q)-2 for x in z],dtype=np.int64)
    hi=np.array([math.ceil(float(x.upper())*Q)+2 for x in z],dtype=np.int64)
    p=(lo+hi)//2
    return p.tolist(),1+math.isqrt(sum(int(x)**2 for x in np.maximum(hi-p,p-lo)))
def main():
    inp,out=map(Path,sys.argv[1:]);raw=np.loadtxt(inp,dtype=np.int64);rows=raw[raw[:,8]!=20].tolist()
    N=8192;normal=un(cross(s.D,s.W));V=cross(normal,s.D);pad=rat(12,10**5);w=rat(1,10**7)
    for i in range(N):
        a=s.ang*rat(2*i+1,2*N); half=s.ang/(2*N)
        n=v(sc(s.D,a.cos()),V,a.sin());u=v(sc(s.D,-a.sin()),V,a.cos());
        p,e=midpoint(v(s.C,n,rho));t,te=midpoint(u)
        e+=2+math.ceil(float((rho*half+eta).upper())*Q)
        te+=2+math.ceil(float((half+err).upper())*Q)
        first=not(a-half>=h);last=not(a+half<=s.ang-h)
        if first or last:
            rr=[*p,e,0,0,0,Q,20,0,i,i+1,*([int(x)*(-1 if last else 1) for x in t]),te,1]
        else:rr=[*p,e,*t,te,20,1,i,i+1,0,0,0,Q,0]
        rows.append(rr)
    np.savetxt(out,np.array(rows,dtype=np.int64),fmt='%d')
    print('all new arc intervals',N,'physical transverse radius',str(eta),'tangent defect',str(err),'preserved actual edge rows',len(rows)-N)
if __name__=='__main__':main()
