"""Certify the actual mixed radial metric and measure the complete return on the four retained physical meridians."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
from joined_material import member
from true_radial_curvature import interval,low,high
from physical_cauchy_cap import field
from scipy.interpolate import BSpline
from scipy.integrate import simpson


def exact(x):
    q=F(x)
    return arb(q.numerator)/q.denominator


def polynomials(coeff):
    c=[F(0)]*2+[F.from_float(float(v)) for v in coeff]+[F(0)]*3
    knots=[F(0)]*3+[F(i,16) for i in range(17)]+[F(1)]*3
    pieces=[]
    for j in range(16):
        a=F(j,16);mid=a+F(1,32)
        level=[[F(int(l<=mid<h))] for l,h in zip(knots,knots[1:])]
        for d in range(1,4):
            nxt=[]
            for i in range(len(level)-1):
                out=[F(0)]*(d+1)
                den=knots[i+d]-knots[i]
                if den:
                    for k,v in enumerate(level[i]):
                        out[k]+=(a-knots[i])*v/den;out[k+1]+=v/den
                den=knots[i+d+1]-knots[i+1]
                if den:
                    for k,v in enumerate(level[i+1]):
                        out[k]+=(knots[i+d+1]-a)*v/den;out[k+1]-=v/den
                nxt.append(out)
            level=nxt
        pieces.append([sum(c[i]*z[k] for i,z in enumerate(level)) for k in range(4)])
    return pieces


def proof(vals,co):
    ctx.prec=192
    c,R,J,L,lam=[exact(float(v)) for v in vals]
    A=2*c/3;B=c/5;sq=(4*B-A*A).sqrt();q1=1-A+B
    j1=((2*B-A)/sq).atan()*2/sq
    def base(t):
        s=t*t;q=1-A*s+B*s*s
        z=(2*B*s-A)/sq
        I=((q/q1).log()+A*(j1-z.atan()*2/sq))/4
        x=s*(-2*I).exp()
        l0=(L*q)**2*(2*I).exp();k0=4*c*(1-s)/(L**2*q)
        return x,l0,k0,q,I
    P=polynomials(co);pieces=[[exact(z) for z in row] for row in P]
    # On the last spline interval b=C(1-x)^3 exactly.
    C=-P[-1][3]
    ref=[C*(1-F(15,16))**3,-3*C*(1-F(15,16))**2,3*C*(1-F(15,16)),-C]
    if P[-1]!=ref:raise ArithmeticError('terminal radial spline Taylor coefficients')
    C=exact(C);neg=arb(0);length=arb(0);ext=[10.,-10.];strict_upper=-1e20
    total=32768;count=0;outer_count=0;strict_budget=arb(109)/100
    for i in range(total):
        l=F(i,total);h=F(i+1,total);t=interval(l,h);dt=exact(h-l)
        x,lam2,k0,q,I=base(t)
        first=max(0,int(np.floor(16*low(x)))-1);last=min(15,int(np.floor(16*high(x)))+1)
        negup=arb(0);lenlo=1e20;lenhi=-1e20
        for j in range(first,last+1):
            lo=F(j,16);hi=F(j+1,16)
            if x<exact(lo) or x>exact(hi):continue
            a,b,cc,d=pieces[j];s=x-exact(lo)
            bv=a+s*(b+s*(cc+s*d));bx=b+s*(2*cc+3*d*s);bxx=2*cc+6*d*s
            num=k0-2*(bx+x*bxx)/lam2
            K=(-bv).exp()*num
            ext=[min(ext[0],low(K)),max(ext[1],high(K))]
            if not -strict_budget<K or not K<strict_budget:raise ArithmeticError(('curvature',i,j,low(K),high(K)))
            if x>arb(1)/2 or lo>=F(1,2):
                if j==15 and l>F(99,100):
                    y=interval(l,F(1));xy,l02,k02,qy,Iy=base(y)
                    dx=2*y*(-2*Iy).exp()/qy
                    # (1-x)/(1-t) is the average of dx/dt all the way to the endpoint.
                    upper=4*c*(1+t)/(L**2*q)-6*C*dx*(3*x-1)/lam2
                    if not upper<0:raise ArithmeticError(('outer terminal slope',i,high(upper)))
                elif not num<0:raise ArithmeticError(('outer return',i,j,low(x),high(x),high(num)))
                strict_upper=max(strict_upper,high(K));outer_count+=1
            if low(num)<0:
                if not l:raise ArithmeticError('first polar cell has nonpositive curvature')
                value=(-t.log()+I)*(-num)*L**2*t*q
                if high(value)>high(negup):negup=value.upper()
            le=L*(bv/2).exp()
            lenlo=min(lenlo,low(le));lenhi=max(lenhi,high(le));count+=1
        if lenhi<lenlo:raise ArithmeticError(('missing true span',i))
        # low/high are outward binary bounds. Reinsert them as exact dyadics.
        length+=interval(F.from_float(lenlo),F.from_float(lenhi))*dt
        neg+=negup*dt
    Acoeff=2*(arb(1).exp()-1)
    if not Acoeff*neg<arb(7)/10:raise ArithmeticError(('negative Dirichlet potential',high(neg)))
    return dict(radial_cells=total,nonempty_knot_subcells=count,negative_outer_cells=outer_count,
                K_lower=ext[0],K_upper=ext[1],Tminus_upper=high(neg),M_half_norm_upper=high(Acoeff*neg),
                length=[low(length),high(length)],strict_outer='for 1/2 <= |z|^2 < 1',
                radius_factor_squared_upper=high(exact(F(941,1000))**2*strict_budget))


def axis(C,co,scale,parts,mm,phis,rho):
    nn=C.shape[1];deg=np.arange(nn)
    # These four phases are exactly the Gaussian integers for each Fourier mode.
    roots=np.array([1,1j,-1,-1j])
    em=roots[(phis*deg)%4];c=(C*em[None,:,None]).real
    c[:,1:-1]*=2
    n=np.arange(mm+1)[:,None];ctrl=(co*scale[...,None]*roots[(phis*n)%4][...,None]).real
    ctrl[1:]*=2
    knots=np.r_[np.zeros(3),np.linspace(0,1,parts+1),np.ones(3)]
    sp=BSpline(knots,np.eye(len(knots)-4),3)
    vel=[];acc=[];positions=[]
    for batch in np.array_split(rho,64):
        x=batch[:,None]**2;v=1-x
        rn=batch[:,None]**deg;y=rn
        p=sum(c[j][None,:,:]*v[:,:,None]**j for j in range(5))
        bp=sum(j*c[j][None,:,:]*v[:,:,None]**(j-1) for j in range(1,5))
        cp=sum(j*(j-1)*c[j][None,:,:]*v[:,:,None]**(j-2) for j in range(2,5))
        pos=np.einsum('ij,ijk->ik',rn,p)
        V=np.einsum('ij,ijk->ik',rn,deg[None,:,None]*p-2*x[:,:,None]*bp)
        VV=np.einsum('ij,ijk->ik',rn,(deg*(deg-1))[None,:,None]*p-(4*deg+2)[None,:,None]*x[:,:,None]*bp+4*x[:,:,None]**2*cp)
        bb,dd,ee=[sp(x[:,0],k)[:,:-3] for k in range(3)]
        rn=batch[:,None,None]**n;xxx=x[:,:,None]
        Ds=(rn*bb[:,None,:],rn*(n*bb[:,None,:]+2*xxx*dd[:,None,:]),
            rn*(n*(n-1)*bb[:,None,:]+(4*n+2)*xxx*dd[:,None,:]+4*xxx**2*ee[:,None,:]))
        for b in Ds:
            b[:,0,:2]=0.;b[:,1,:1]=0.;b[:,2,:1]=0.
        pos+=np.einsum('rmj,mjd->rd',Ds[0],ctrl)
        V+=np.einsum('rmj,mjd->rd',Ds[1],ctrl)
        VV+=np.einsum('rmj,mjd->rd',Ds[2],ctrl)
        positions.append(pos);vel.append(V/batch[:,None]);acc.append(VV/batch[:,None]**2)
    P,V,A=map(np.concatenate,(positions,vel,acc));j=0 if phis%2==0 else 2
    sign=np.sign(P[-1,j]-P[0,j]);bx=V[:,j]*sign;ax=A[:,j]*sign
    speed=np.linalg.norm(V,axis=1)
    heading=np.unwrap(np.arctan2(-bx,-V[:,1]))
    reverse=-(V[:,1]*ax-bx*A[:,1])/(V[:,1]**2+bx**2)
    return dict(length=float(simpson(speed,x=rho)+rho[0]*speed[0]),
            projected_reverse_turn=float(simpson(np.maximum(reverse,0),x=rho)),
            off_plane=float(abs(P[:,2-j]).max()),rim_heading=float(heading[-1]),polar_heading=float(heading[0]),
            min_speed=float(speed.min()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    saved=member(root/str(cfg['parent_archive']),cfg['parent_member'])
    with np.load(saved) as z:
        vals=z['arc_constants'];co=z['mixed_log_density_coefficients']
        cert=proof(vals,co)
        grid=np.unique(np.r_[np.linspace(.00001,1,3073),np.sqrt(np.arange(1,17)/16)])
        arcs=[axis(z['parent_fourier'],z['added_bspline'],z['scale'],int(z['parts']),int(z['mmax']),j,grid) for j in range(4)]
    print('DIRECTED_COMPLETE_MIXED_GAUSS_CURVATURE_AND_GREEN_POTENTIAL',json.dumps(cert),flush=True)
    print('FOUR_PIECEWISE_POLYNOMIAL_PHYSICAL_MERIDIANS',json.dumps(arcs),flush=True)
    (out/'new-mixed-target-directed-certificate-and-physical-axis-prices.json').write_text(json.dumps(dict(cert=cert,arcs=arcs)))


if __name__=='__main__':main()
