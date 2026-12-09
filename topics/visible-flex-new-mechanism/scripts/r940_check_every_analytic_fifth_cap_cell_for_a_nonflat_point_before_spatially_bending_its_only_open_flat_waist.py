"""Verify that the complete actual fifth sphere has no open flat patch outside its ordinary cylindrical waist."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=160
def q(x):
    n,d=float(x).as_integer_ratio();return arb(n)/d
def low(x):
    a=float(x.lower())
    while q(a)>x.lower():a=np.nextafter(a,-np.inf)
    return a
def weights(t,step,j):
    polys=((1,0,0,-10,15,-6),(0,0,0,10,-15,6),(0,1,0,-6,8,-3),(0,0,0,-4,7,-3),(0,0,.5,-1.5,1.5,-.5),(0,0,0,.5,-1,.5))
    out=[]
    for poly,p in zip(polys,(0,0,1,1,2,2)):
        for i in range(j):poly=[k*a for k,a in enumerate(poly)][1:]
        v=arb(0)
        for a in reversed(poly):v=v*t+q(a)
        out.append(v*step**(p-j))
    return out
def cheb(c,x):
    t0=arb(1);t1=x;v=c[0]+c[1]*x
    for a in c[2:]:t0,t1=t1,2*x*t1-t0;v+=a*t1
    return v
def dcoef(c,n):
    a=[arb(0)]*(len(c)+1)
    for j in range(len(c)-1,0,-1):a[j-1]=a[j+1]+2*j*c[j]
    a[0]/=2;return [v*2*n for v in a[:len(c)-1]]
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);p,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(p.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('wrong finite sphere')
    z=np.load(p);H=z['H'];Z=z['Z'];m=z['mass'];f=z['horizontal_modes'];n=len(m);k=2*np.arange(1,Z.shape[-1])
    st=json.loads((p.parent/'certified-frozen-mass.json').read_text());em=q(st['complete_mass_absolute_error']);M=q(st['disk_absolute_mass_upper'])
    half=arb(1)/(2*n);R=arb(1)/160;v=half/R;tail=M*v**41/(1-v);ep=M/R*v**40*(41-40*v)/(1-v)**2+1600/half*(tail+em)
    def zsum(x,coef):
        return [[sum(q(t)*int(a) for t,a in zip(row,coef)) for row in node] for node in x]
    h=zsum(H,np.ones_like(f));ct=zsum(H,f);cu=zsum(H,1-f**2);b=zsum(Z[:,:,1:],np.ones_like(k));bu=zsum(Z[:,:,1:],-k*k)
    z0=[[q(c) for c in node] for node in Z[:,:,0]]
    e0=sum(abs(q(v)*int(a)) for a,v in zip(f,H[0,0]));e1=sum(abs(q(v)*int(a)**2) for a,v in zip(f,H[0,0]))
    kmin=(1-e0-e1-e0*e1)/(1+e0)**3
    if not kmin>0:raise ArithmeticError('waist curvature needs angular subdivision')
    rows=[];remain=[]
    for j in range(n):
        c=[q(a) for a in m[j]];dy=dcoef(c,n);ok=False
        for a in (4,3,5,1,7):
            t=arb(a)/8;y=(arb(j)+t)/n;s=1-y**4;wts=[weights(t,arb(1)/n,i) for i in range(3)]
            def ev(z,der=0):
                z0,z1=z[j],z[j+1];x=(z0[0],z1[0],z0[1],z1[1],z0[2],z1[2])
                return sum(a*b for a,b in zip(x,wts[der]))
            mf=cheb(c,2*t-1)+arb(0,em.upper());my=cheb(dy,2*t-1)+arb(0,ep.upper())
            A=1+ev(h);Ay=ev(h,1);Ayy=ev(h,2);At=1+ev(ct)
            val=ev(z0)+s*ev(b);vy=ev(z0,1)-4*y**3*ev(b)+s*ev(b,1)
            vyy=ev(z0,2)-12*y*y*ev(b)-8*y**3*ev(b,1)+s*ev(b,2)
            U=7*val+y*vy;Uy=8*vy+y*vyy;w=mf+y**6*U/2;wy=my+3*y**5*U+y**6*Uy/2
            l=-y**3*A+s*Ay/2;ly=-3*y*y*A-3*y**3*Ay+s*Ayy/2;d=y**6+s*mf**2
            aa=s*w*ly+2*y**3*w*l-s*l*wy
            bb=w*(d*ev(cu)-s*(mf**2*A+y**3*Ay/2))-l*(d*y**7*ev(bu)-y**3*w)
            if (aa>0 or aa<0) and (bb>0 or bb<0) and (At>0 or At<0):
                rows.append([j,a,1 if aa*bb>0 else -1,low(abs(aa)),low(abs(bb))]);ok=True;break
        if not ok:remain.append(j)
    stat=dict(checked=n,proved=len(rows),unresolved=remain,strict_waist_curvature_lower=low(kmin),positive=sum(r[2]>0 for r in rows),negative=sum(r[2]<0 for r in rows),minimum_nonzero_product_factor_bounds=[min(r[k] for r in rows) for k in (3,4)])
    (out/'all-fifth-latitude-cells-have-nonflat-points.json').write_text(json.dumps(dict(summary=stat,rows=rows),separators=(',',':'),allow_nan=False));print('ACTUAL FLAT LOCUS COVER',json.dumps(stat,separators=(',',':')),flush=True)
if __name__=='__main__':main()