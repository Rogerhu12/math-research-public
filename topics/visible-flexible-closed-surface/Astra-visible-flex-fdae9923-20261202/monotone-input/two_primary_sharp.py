"""Directed all-phase diameter and material estimates for the two independently moving cuffs."""
import argparse
import hashlib
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np
from mpmath import iv
from two_primary_cuffs import Family,PAR
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'resonant-torus'))
from finite_window_tube_interval import I,dyad,pack,hi,lo,norm2
from forced_field_tube import correction_coefficients

def meridian(n):
    iv.dps=35
    M=iv.mpf
    def exact(x):
        u=F(float(x))
        return M(u.numerator)/u.denominator
    B,B2,d,k=[exact(x) for x in PAR]
    pi=iv.pi
    def derivatives(y,left):
        v=2*pi*y if left else pi*(2*y-1)
        s,c=iv.sin(v),iv.cos(v)
        ph=pi*y**2*(3-2*y)
        pp=6*pi*y*(1-y)
        pp2=6*pi*(1-2*y)
        factor=M(1)
        faclog=M(0)
        if left:
            factor=iv.exp(s**2*(B+B2*c**2))
            faclog=4*pi*s*c*(B+B2*c**2-B2*s**2)
        else:
            ph+=(d+k*c+c*c)*s**3
            pp+=2*pi*s**2*(3*c*(d+k*c+c*c)-s**2*(k+2*c))
            pp2+=(2*pi)**2*(d*(6*s*c**2-3*s**3)+k*(6*s*c**3-10*s**3*c)+6*s*c**4-17*s**3*c*c+2*s**5)
        h=iv.sqrt(pp**2+M(1)/4)
        ell=(M(3)/5+h/10)*factor
        lp=pp*pp2*factor/(10*h)+ell*faclog
        sf,cf=iv.sin(ph),iv.cos(ph)
        return ell*sf,ell*cf,lp*sf+ell*cf*pp,lp*cf-ell*sf*pp
    r,z=M(17)/100,M(20)/100
    cols=[]
    for i in range(n):
        left=i<n//2
        dt=M([0,1])/n
        dr,dz,drr,dzz=derivatives(M([i,i+1])/n,left)
        cols.append((r+dt*dr,z+dt*dz,dr,dz,drr,dzz))
        for j in range(2):
            a,b=derivatives(M([2*i+j,2*i+j+1])/(2*n),left)[:2]
            r+=a/(2*n)
            z+=b/(2*n)
    return [pack(v)[:,None] for v in zip(*cols)]



def ab(a):
    return I(0.,np.maximum(abs(a.a),abs(a.b)))

def diameter(n,start=None):
    fam=Family();sp=fam.sp
    sha=hashlib.sha256(sp.c.astype('<f8').tobytes()).hexdigest()
    assert sha=='57bbf4a5ab996e8ad28a64a469e607eea117baf259dc01796db8544f66ca42ef'
    phys=meridian(n)
    b=correction_coefficients({'knots':sp.t,'coeff':sp.c},n,False)
    r,z=phys[:2]
    rim=[dyad(F(17,100)),r[-1]]
    A=[]
    tangent=[];disk=[]
    for i,rr in zip([0,-1],rim):
        am=[dyad(F(float(a))) for a in sp.c[i,[0,3]]]
        A.append(am)
        tau=[ab(x)*dyad(F(m*m-1,m))/rr for m,x in zip((3,12),am)]
        tangent.append(tau)
        # World derivative of C-C_linear is i R exp(iu)(exp(if)-1-if).
        # The rounded B=-A/m may differ slightly from exact rational division.
        bt=[ab(dyad(F(float(sp.c[i,3*j+1])))+am[j]*dyad(F(1,m))) for j,m in enumerate((3,12))]
        k=pack([2*iv.pi/(3*iv.sqrt(3))])[0]
        disk.append(rr*k*(tau[0]+tau[1]).sq()*.5+bt[0]+bt[1])
    pextra=I(np.zeros((n,1)))
    lo_y=np.arange(n)[:,None]/n
    hi_y=(np.arange(n)[:,None]+1)/n
    for active,d in zip((lo_y<=.35+1e-14,hi_y>=.7-1e-14),disk):
        pextra=pextra+I(np.where(active,d.b,0.))
    # Joint convex hull of the nonnegative time and radial B-splines.
    extra=dyad(F(0))
    radial_jets=[I(np.zeros((n,1))) for _ in range(3)]
    if start:
        raw=np.load(start);ctrl=raw['coeff']
        modes=int(raw['modes'])
        assert ctrl.shape[2]==3+6*modes
        sums=[]
        for j in range(3):
            ids=[j]+[3+6*m+2*j+k for m in range(modes) for k in (0,1)]
            vals=I(abs(ctrl[:,:,ids[0]]))
            for k in ids[1:]:vals=vals+I(abs(ctrl[:,:,k]))
            sums.append(vals)
        extra=I(float(norm2(sums).sqrt().b.max()))
        spans=int(raw["spans"])
        knots=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)]
        for component,values in enumerate(sums):
            upper=np.zeros((n,1))
            for j,x in enumerate(values.b.max(0)):
                active=(lo_y<=hi(knots[j+9])) & (hi_y>=lo(knots[j+3]))
                upper=np.maximum(upper,np.where(active,x,0.))
            radial_jets[component]=I(upper)
    xyz=[r+ab(b[0][:,0,None])+ab(b[0][:,3,None]),
         ab(b[0][:,1,None])+ab(b[0][:,4,None]),
         ab(z)+ab(b[0][:,2,None])+ab(b[0][:,5,None])]
    Dsimple=2*(norm2(xyz).sqrt()+pextra+extra)
    D=2*(norm2([v+w for v,w in zip(xyz,radial_jets)]).sqrt()+pextra)
    print("global control bound comparison",float(Dsimple.b.max()),flush=True)
    # The two endpoint tangent angles evaluated on u=0 and u=pi/3 are f and -f.
    # Integrated centered C3 difference: sin(f)=f+O(f^3/6), with
    # integral average |f|^3 <= (<|sin|^3>^(1/3) sum |lambda|)^3.
    # Here <|sin|^3> =4/(3*pi) on this whole two-pi/three sector.
    avg=pack([4/(3*iv.pi)])[0]
    am=A[-1];la=tangent[-1]
    linear=2*(am[0]+am[1])
    rem=2*rim[-1]*kfactor()*(la[0]+la[1])*(la[0]+la[1]).sq()*avg*dyad(F(1,6))
    lower=F(float(np.min((linear-rem).a)));upper=F(float(np.max(D.b)))
    print('directed geometry physical spline',sha,'radius outer',rim[-1].a,rim[-1].b,
          'directrix disk',[(float(v.b.max())) for v in disk],'space-time displacement upper',float(extra.b),
          'D upper dyadic',upper,'D',float(upper),'material lower dyadic',lower,'material',float(lower),
          'ratio',float(lower/upper),flush=True)
    assert lower>0 and 20*lower>upper
    # The true linear coefficient at u=0 and pi/3 is radial. Strictly positive
    # sampled radii are not needed: the exact radius is positive by the following uniform lower.
    assert min(float(rr.a.min()-sum(float(ab(v).b.max()) for v in a)-d.b.max()) for rr,a,d in zip(rim,A,disk))>0

def kfactor():
    return pack([2*iv.pi/(3*iv.sqrt(3))])[0]

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--radial',type=int,default=4096);p.add_argument('--start')
    args=p.parse_args();diameter(args.radial,args.start)
