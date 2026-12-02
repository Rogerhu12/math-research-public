"""Outward full-circle Wiener residual of the actual material two-jet on the interior cut of the analytic cone."""
import argparse
import functools
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import wiener_port as W
from project_inner_cone_port import parameters,source
from arc_port_jet import sha


def interval(x):
    def rat(v):
        s,m,e,_=v
        return (-1 if s else 1)*int(m)*Q(2)**int(e)
    lo,hi=map(rat,x._mpi_)
    q=W.scalar((lo+hi)/2);q.err+=(hi-lo)/2
    return q


def imaginary(a):
    return W.Ball([-v for v in a.i],a.r,a.err)


def conjugate(a):
    return W.Ball(a.r[::-1],[-v for v in reversed(a.i)],a.err)


def even(a):
    v=[(a.r[j]+a.r[-1-j]+1)//2 for j in range(len(a.r))]
    m=W.Ball(v,[0]*len(v))
    return W.Ball(m.r,m.i,a.err+(a.center()-m).norm)


def shift(k):
    r=[0]*(2*W.N+1);r[W.N+k]=W.S
    return W.Ball(r,[0]*len(r))


def exp_i(a):
    # Complex-valued pointwise exponential with the Taylor remainder in the original weighted algebra.
    x=imaginary(a);ans=W.scalar(1);term=ans
    for n in range(1,101):
        term=(term*x).scale(Q(1,n));ans=ans+term
        if n+2>x.norm:
            tail=x.norm**(n+1)/math.factorial(n+1)/(1-x.norm/(n+2))
            if tail<Q(1,10**41):
                ans.err+=tail
                return ans
    raise ArithmeticError("Increase the exponential expansion order for this phase")


def cs(z):
    zbar=conjugate(z)
    return (z+zbar).scale(Q(1,2)),imaginary(zbar-z).scale(Q(1,2))


def inverse_warp(f,e):
    n=1
    while n<8*W.N:n*=2
    js=np.arange(-W.N,W.N+1);a=np.zeros(n,dtype=complex)
    a[js%n]=np.array([complex(float(Q(x,W.S)),float(Q(y,W.S))) for x,y in zip(f.r,f.i)])
    given=(np.fft.ifft(a)*n).real
    x=np.arange(n)*2*np.pi/n
    u=given.copy()
    for _ in range(8):
        u-=(u-given-float(e)*np.sin(2*(x+u))/2)/(1-float(e)*np.cos(2*(x+u)))
    coeff=np.fft.fft(u)/n
    zz=[W.roundq(Q(float(coeff[j%n].imag))*W.S) if j>0 else 0 for j in js]
    for j in range(W.N):zz[j]=-zz[-1-j]
    y=W.Ball([0]*len(zz),zz)
    for _ in range(3):
        z2=shift(2)*exp_i(2*y);c,s=cs(z2)
        rr=y-f-s.scale(e/2);den=even(1-c.scale(e))
        y=(y-rr*W.inv(den)).center()
    z2=shift(2)*exp_i(2*y);c,s=cs(z2);rr=(y-f-s.scale(e/2)).norm
    # For ||v|| <= eta, the derivative of the fixed point differs from e*cos(2(x+y)) by
    # at most |e|*||exp(2i(x+y))||*(exp(2eta)-1), bounded by its geometric majorant.
    eta=max(Q(1,10**40),2*rr)
    for _ in range(24):
        if 2*eta>=1:break
        lips=abs(e)*(c.norm+(c.norm+s.norm)*2*eta/(1-2*eta))
        if lips<1 and rr+lips*eta<=eta:
            return W.Ball(y.r,y.i,eta),rr,lips
        eta*=2
    raise ArithmeticError("The full angular inverse has no validated small contraction ball at this cutoff")


def raw_jet(d,R,W0,rad,warp):
    co,odd,evenm=source(d);evenm=np.r_[0,evenm];parts=np.split(co,[len(odd),2*len(odd)])
    one=W.scalar(1);R=Q(R);E=W.scalar(1+Q(W0)**2);EI=W.inv(E,True);S=E*EI
    raw=lambda n:[W.realpoly(k,c,j==1,n) for j,(k,c) in enumerate(zip((odd,odd,evenm),parts))]
    X,p,q,j,f=[raw(n) for n in range(5)]
    dot,cross,times,plus=W.dot,W.cross,W.times,W.plus
    P=even(dot(p,p));hi=W.inv(P,True);speed=P*hi;mu=W.center_mean(speed);mui=W.inv(mu)
    initial_phase=even(speed*mui-1).primitive()
    D=cross(p,q);Dt=cross(p,j);Dtt=plus(cross(q,j),cross(p,f))
    H=even(dot(D,D));Hi=W.inv(H);Di=W.inv(H,True);Pt=2*dot(p,q);Ptt=2*(dot(q,q)+dot(p,j))
    Ht=2*dot(D,Dt);Htt=2*(dot(Dt,Dt)+dot(D,Dtt))
    tr=dot(D,j);tr1=dot(D,f);A=3*Pt*H-P*Ht;At=3*Ptt*H+2*Pt*Ht-P*Htt
    Em=E*mu*mu;Q0=even(Em*H-P*P*P);Qt=Em*Ht-3*P*P*Pt
    qi=W.inv(Q0);qs=W.inv(Q0,True)
    G=tr*qs-(A*qi).scale(Q(1,2))
    Gt=tr1*qs-(tr*Qt*qs*qi).scale(Q(1,2))+(A*Qt*qi*qi-At*qi).scale(Q(1,2))
    fac=-(S*mu*P*speed*Hi);b=fac*G
    bx=fac*(Gt+G*((Pt*hi*hi).scale(Q(3,2))-Ht*Hi));bt=mu*hi*bx
    r,rs,rss=map(interval,rad);e,ep,epp=warp;ri=W.inv(even(r));a=ri.scale(R);b2=even(b*b)
    inner=even(1+b2*(1-a*a));invroot=W.inv(inner,True)
    db=(1-a*invroot)*W.inv(even(1+b2))
    angle=even(db*bx).primitive()
    J=even(1+S*db*bt);Ji=W.inv(J)
    t=(r*r-R*R)*W.inv(even(R+r*inner*invroot))
    c=(R+t)*ri;s=b*t*ri
    T=times(hi,p);B=times(Di,D);nc=cross(B,T);kap=even(H*Di*hi*hi*hi);ki=W.inv(kap)
    aa=-(mui*ki);dd=even(E-aa*aa);bb=-(dd*W.inv(dd,True));C=mu*kap*bb*EI
    A0=plus(times(aa*EI,nc),times(bb*EI,B));normal=plus(times(bb*EI,nc),times(-aa*EI,B))
    ctr=[W.scalar(0),W.scalar(0),W.scalar(parts[2][0])]
    yy=plus([cc+(v-cc)*mui.scale(R) for cc,v in zip(ctr,X)],times(t*S,plus(A0,times(b,T))))
    yr=times(S,plus(times(c,A0),times(s,T)));yp=times(r,plus(times(-s,A0),times(c,T)))
    u0=even(c+b*s);v0=b*c-s
    yrr=times(C*E*v0*v0*ri*Ji*W.inv(u0),normal)
    yrp=plus(times(ri,yp),times(-C*S*v0*Ji,normal))
    ypp=plus(times(-r*EI*EI,yr),times(C*r*u0*Ji,normal))
    inv,defect,lips=inverse_warp(initial_phase+S*angle,e)
    z=shift(1)*exp_i(inv);c2,s2=cs(z*z);pp=1-c2.scale(e)
    ps=s2.scale(-ep/2);pss=s2.scale(-epp/2)
    ys=plus(times(rs,yr),times(ps,yp))
    yss=plus(plus(times(rs*rs,yrr),times(2*rs*ps,yrp)),plus(times(ps*ps,ypp),plus(times(rss,yr),times(pss,yp))))
    # v=d raw-xi/d final-chart-psi, where theta0_xi=speed/mu and phi_theta0=J.
    vel=even(pp*mu*hi*Ji)
    return [yy,ys,yss],z,vel,dict(inverse_warp_residual=W.signed(defect),inverse_warp_lipschitz=W.signed(lips),
         inverse_warp_error=W.signed(inv.err),material_inverse_derivative=W.signed(vel.norm),initial_ruling_shift=W.signed(angle.norm))


def bound(a,k):
    return Q(sum(abs(i-W.N)**k*(abs(v)+abs(w)) for i,(v,w) in enumerate(zip(a.r,a.i))),W.S)+W.K**k*a.err


def mean_product(a,b):
    # Constant Fourier coefficient of the product of both exact dyadic centers.
    return Q(sum(x*u-y*v for x,y,u,v in zip(a.r,a.i,reversed(b.r),reversed(b.i))),W.S*W.S)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("raw","fixed","physical","out"):p.add_argument("--"+key,type=Path,required=True)
    choice=p.add_mutually_exclusive_group(required=True)
    choice.add_argument("--port",type=Path);choice.add_argument("--derive",type=int)
    p.add_argument("--s",type=float,default=1.5949426040405668);p.add_argument("--limit",type=int,default=1024)
    args=p.parse_args();W.N=args.limit
    d,R,W0,rad,warp=parameters(args.raw,args.fixed,args.physical,args.s)
    if args.port:
        meta=json.loads(args.port.with_suffix(".json").read_bytes())
        assert sha(args.port)==meta["arrays"] and sha(args.raw)==meta["raw"] and sha(args.fixed)==meta["fixed"] and sha(args.physical)==meta["physical"]
        with np.load(args.port) as f:co=f["jets"];oo=f["odd"];ee=np.r_[0,f["even"]];assert f["inner_end"].item()==args.s
    else:
        assert args.derive%2==1
        oo=np.arange(1,args.derive+1,2);ee=np.arange(0,args.derive+2,2);co=np.zeros((3,2*len(oo)+len(ee)))
    assert int(ee[-1])<W.N
    fields,z,vel,rec=raw_jet(d,R,W0,rad,warp)
    partial=args.out.with_suffix('.partial.json')
    partial.write_text(json.dumps(dict(stage='validated material inverse',**rec),indent=2)+'\n')
    print('validated material inverse',rec,flush=True)
    @functools.lru_cache(None)
    def power(j):
        if j==0:return W.scalar(1)
        if j==1:return z
        return power(j//2)*power(j-j//2)
    if args.derive:
        # These numbers define the signed finite port as binary words. Full residual below
        # certifies each resulting field irrespective of the projection-center accuracy.
        jac=W.inv(vel)
        weighted=[[v*jac for v in row] for row in fields]
        for j in range(3):
            pos=0
            for ax,fr in enumerate((oo,oo,ee)):
                for k in fr:
                    c,s=cs(power(int(k)))
                    co[j,pos]=float(mean_product(weighted[j][ax],s if ax==1 else c)*(2 if k else 1))
                    pos+=1
        file=args.out.with_suffix(".npz");tmp=file.with_suffix(".partial")
        with tmp.open("wb") as dst:np.savez_compressed(dst,jets=co,odd=oo,even=ee[1:],inner_end=args.s)
        tmp.replace(file)
    out=[]
    for vec,cv in zip(fields,co):
        row=[]
        for ax,(fr,vals) in enumerate(zip((oo,oo,ee),np.split(cv,[len(oo),2*len(oo)]))):
            finite=W.scalar(0)
            for k,x in zip(fr,vals):
                c,s=cs(power(int(k)))
                finite=finite+(s if ax==1 else c).scale(Q(float(x)))
            diff=vec[ax]-finite
            row.append([bound(diff,0),vel.norm*bound(diff,1),vel.norm**2*bound(diff,2)+vel.norm*bound(vel,1)*bound(diff,1)])
        out.append([W.signed(sum(r[k] for r in row)) for k in range(3)])
        partial.write_text(json.dumps(dict(stage='measured physical jets',completed=out,**rec),indent=2)+'\n')
        print('radial jet',len(out)-1,out[-1],flush=True)
    coarse=[];witness=[]
    for b,cv in enumerate(co):
        diffs=[];largest=(Q(0),0,0)
        for ax,(fr,vals) in enumerate(zip((oo,oo,ee),np.split(cv,[len(oo),2*len(oo)]))):
            for k,x in zip(fr,vals):
                if k<=(176 if ax==2 else 175):continue
                value=abs(Q(float(x)));diffs.append((int(k),value))
                if value>largest[0]:largest=(value,int(k),ax)
        coarse.append([W.signed(Q(out[b][j])+sum(k**j*v for k,v in diffs)) for j in range(3)])
        # Every 175/176-mode candidate has zero coefficient at this mode, and
        # the complex Fourier coefficient of any scalar function is at most its sup norm.
        bound0=max(Q(0),largest[0]/2-Q(out[b][0]))
        witness.append(dict(component=largest[2],mode=largest[1],unavoidable_uniform_error_lower=
            max(0.0,math.nextafter(float(bound0),-math.inf))))
    path=args.port or args.out.with_suffix(".npz")
    rec.update(source=sha(Path(__file__)),algebra_source=sha(Path(W.__file__)),raw=sha(args.raw),fixed=sha(args.fixed),
        physical=sha(args.physical),arrays=sha(path),material_end=args.s,limit=W.N,frequency=int(ee[-1]),
        finite_model="Shared Cartesian s^0,s^1,s^2 material jets on the true analytic interior cone cut.",
        boundary_L1_by_radial_and_angular_order=out,truncated_175_upper=coarse,all_175_projection_lower=witness)
    args.out.write_text(json.dumps(rec,indent=2,allow_nan=False)+"\n");print(out,flush=True)

if __name__=="__main__":
    main()
