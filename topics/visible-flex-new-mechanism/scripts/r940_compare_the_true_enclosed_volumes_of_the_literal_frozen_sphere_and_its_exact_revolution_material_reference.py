"""A signed volume difference on the exact material, including the regular poles and the whole cylinder."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb
from r940_enclose_all_three_Gram_entries_of_the_literally_closed_frozen_cap_on_every_Fourier_and_Hermite_material_point import ex,out,low,lookup,angular,midpoint,I,det,evaluate,decode,material_layout
from r940_enclose_the_principal_curvature_of_the_literal_frozen_cap_and_its_whole_spherical_normal_tube import derivative_coefficients,mass

def weights(n):
    a=[]
    for j in range(n+1):
        v=arb(1)
        for t in range(1,n//2):
            v-=2*(2*arb.pi()*j*t/n).cos()/(4*t*t-1)
        v-=(arb.pi()*j).cos()/(n*n-1)
        v=v/n
        if j in (0,n):v/=2
        if not v>0:raise ArithmeticError("positive Clenshaw-Curtis weights")
        a.append(v)
    return a

def isum(x):
    n=x.a.size
    if n>=10**6:raise ValueError("arithmetic allowance")
    a=float(np.sum(x.a));rr=float(np.sum(np.broadcast_to(x.r,x.a.shape)))
    sr=float(np.sum(abs(x.a)))
    rad=(rr+(n+2)*3e-16*(sr+rr)+1e-280)*(1+3e-10)
    return ex(a)+arb(0,ex(rad))

def audit(path):
    z=np.load(path);rec=json.loads((path.parent/'certified-frozen-mass.json').read_text())
    P,K,gd,sd,nt=material_layout(path,z,rec);H=z['H'];Z=z['Z'];co=z['mass'];km=z['horizontal_modes']
    nt=max(256,1<<int(sd).bit_length());nr=64
    # Uniform angular averaging only needs >sd nodes, but the independent absolute interpolation allowance for da requires finer spacing.
    nt=max(nt,1<<(max(1,4*int(gd))-1).bit_length())
    co0,si=lookup(nt);e=(I(co0[None,:],3e-16),I(si[None,:],3e-16));et=(-e[1],e[0]);a=2*np.arange(1,K+1)
    hs=(angular(H,km,co0,nt),angular(H,km,si,nt))
    ht=(angular(H,km,si,nt,-1),angular(H,km,co0,nt,1));bb=angular(Z[:,:,1:],a,co0,nt)
    v0=(Z[:,:,:1],np.zeros_like(Z[:,:,:1]));M,Mr,uu,cm=decode(P,nr,40)
    qw=[midpoint(q) for q in weights(nr)];wc=I(np.array([v for v,e0 in qw])[:,None],np.array([e0 for v,e0 in qw])[:,None])
    fac=1/((1-(arb.pi()*10/(2*nr))**2/2)*(1-(arb.pi()*int(gd)/nt)**2/2))
    em=rec['complete_mass_absolute_error'];R=arb(1)/160;half=arb(1)/(2*P);q=half/R;L=ex(rec.get('disk_absolute_mass_upper',1.e15))
    tay=L*q**41/(1-q);ep=L/R*q**40*(41-40*q)/(1-q)**2+(1600/half)*(tay+ex(em))
    volume=arb(0);area_upper=arb.pi()/10;hlo=arb(1)/40;hhi=arb(1)/40;dmax=arb(0);kmax=arb(0);support=arb(2);angular_factor=2*arb.pi()/nt
    for j in range(P):
        yl=arb(j)/P;yu=arb(j+1)/P
        yp=[midpoint((j+t)/P) for t in uu];y=I(np.array([t for t,e0 in yp])[:,None],np.array([e0 for t,e0 in yp])[:,None])
        y2=y*y;y3=y2*y;y4=y2*y2;y7=y4*y3;s=1-y4
        yh=yl.union(yu);sc=1-yh**4
        m=mass([ex(v) for v in co[j]],cm,0.)
        ev=lambda a,order=0:evaluate(a,j,M[order],Mr[order])
        h=tuple(ev(x) for x in hs);hy=tuple(ev(x,1) for x in hs);htt=tuple(ev(x) for x in ht);at=tuple(a+b for a,b in zip(et,htt))
        da=det(e,htt)+det(h,et)+det(h,htt)
        if j==0:
            row=I(da.a[0],np.broadcast_to(da.r,da.a.shape)[0])
            volume+=angular_factor*isum(row)/40
        height=ev(v0)+s*ev(bb)
        density=2*m*s*da+2*y7*height*(2*y3*(1+da)-s*det(hy,at))
        # 2*s*delta_m*da is the only nonpolynomial quadrature remainder.
        remainder=4*arb.pi()*ex(em)*fac*ex(da.absmax())/P
        volume+=angular_factor*isum(wc*density)/P+arb(0,remainder.upper())
        c=[ex(v) for v in co[j]];me=c[0]+arb(0,(sum(abs(v) for v in c[1:])+ex(em)).upper())
        my=derivative_coefficients(co[j],P);mye=my[0]+arb(0,(sum(abs(v) for v in my[1:])+ep).upper())
        if not me>0:raise ArithmeticError("positive revolution mass")
        de=(yl**6+(1-yu**4)*me.lower()**2).union(yu**6+(1-yl**4)*me.upper()**2);den=de.sqrt()
        kmax=max(kmax,abs(me/den).upper(),abs((sc*yh**3*mye-3*sc*me*yh**2-2*yh**6*me)/(2*de*den)).upper())
        hh=hlo.union(hhi+2*me.upper()/P);hlo+=2*me.lower()/P;hhi+=2*me.upper()/P
        support=min(support,((sc*me+hh*yh**3)/den).lower())
        area_upper+=8*arb.pi()*den.upper()/P;dmax=max(dmax,(2*(sc+hh*hh).sqrt()).upper())
    reach=min(support,1/kmax);st=dict(volume_difference=[low(volume),out(volume)],revolution_reach_lower=low(reach),revolution_diameter_upper=out(dmax),revolution_support_lower=low(support),revolution_absolute_curvature_upper=out(kmax),revolution_area_upper=out(area_upper),mass_error=em,mass_derivative_error=out(ep),cells=P,quadrature=[nr+1,nt],coefficient_sha256=rec['real_coefficients_sha256'])
    return st

if __name__=='__main__':
    par,outdir=map(Path,sys.argv[1:3]);outdir.mkdir(exist_ok=True);path,=par.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    st=audit(path);(outdir/'two-whole-volumes.json').write_text(json.dumps(st,separators=(',',':'),allow_nan=False));print('TWO TRUE ENCLOSED VOLUMES AND REFERENCE TUBE',json.dumps(st,separators=(',',':')),flush=True)