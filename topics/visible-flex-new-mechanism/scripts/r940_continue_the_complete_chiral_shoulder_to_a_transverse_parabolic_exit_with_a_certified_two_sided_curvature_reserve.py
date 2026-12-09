"""Certified negative-to-parabolic continuation from the open chiral shoulder and its actual terminal port."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx

ctx.prec=192
Q=lambda a,b:arb(a)/b
U=lambda x:math.nextafter(float(arb(x).upper()),math.inf)
D=lambda x:math.nextafter(float(arb(x).lower()),-math.inf)


def constants(source,cfg):
    assert source["J_bounds"][1]<1.01810 and source["Jprime"][1]<.13424
    assert source["inner_support"]>.03680 and source["diam"]<2.827
    ell=Q(141,500);width=Q(*cfg["width"])
    d=Q(70281,100000)
    a=1/Q(3143,1000)
    J=Q(101810,100000);Jp=Q(13424,100000)
    b=J/(Q(241,1000)**2-Jp**2).sqrt()
    first=Q(141,1)/Q(241,1000)**3*(J.log()*(1+4*d*d*b*b)).exp()
    Z=d*b+Q(1,1000)
    h=Q(14,100)
    # On the taper the possible positive part of the log-slope derivative
    # is no greater than that of the unchanged endpoint background.
    slope=Q(1,10**10)
    assert 125/((125*ell).exp()-1)<slope
    assert width*(h*Z*(1+Z*Z)+slope*Z)<Q(1,1000)
    # J grows by at most .14*width by the positive comparison equation.
    assert Jp+d*d*Q(102,100)*width<h and J+h*width<Q(102,100)
    dy=d*first*((h*(1+4*Z*Z)+slope)*width).exp()
    dp=(dy+h*(b+Q(1,20))*(1+2*Z*Z))*width
    dq=(d*dy+h*Z*(1+2*Z*Z))*width
    assert dp<Q(1,20) and a>dp
    # At fixed incoming p the convex hull of the initial r,s rectangle gives
    # |q| <= d min(p-a,b-p). Quadratic-over-linear is convex on each side.
    positive=arb(0)
    for point,height in ((a,0),((a+b)/2,d*(b-a)/2),(b,0)):
        positive=positive.max((1+(height+dq)**2)/(point-dp))
    negative=d*d*(b+dp)
    absS=positive.max(negative)
    radius=Q(71,250)
    assert radius*absS<1
    support=Q(3680,100000)-width*(1+absS*(Q(142,100)+2*radius))
    diam=Q(2827,1000)+2*width
    # Ordinary Euclidean support is also positive for the squared-distance problem.
    eus=Q(32387,100000)-(Q(1,40)+ell)-width*(1+absS*Q(142,100))
    assert support>0 and eus>0 and diam<Q(284,100)
    return dict(initial_mass_derivative=U(first),terminal_gradient_bound=U(dy),delta_p=U(dp),delta_q=U(dq),
                positive=U(positive),negative_abs=U(negative),focal=U(radius*absS),
                support=D(support),euclidean_support=D(eus),diameter=U(diam))


def tangent_u(x):
    fr=1j*np.arange(len(x)//2+1);fr[-1]=0
    return np.fft.irfft(fr*np.fft.rfft(x),n=len(x))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    cert=next(root.rglob("whole-periodic-geometric-enclosure.json"));old=json.loads(cert.read_text())
    proof=constants(old,cfg)
    fi=next(root.rglob("actual-long-negative-chiral-terminal-and-its-free-waist-response.npz"))
    if hashlib.sha256(fi.read_bytes()).hexdigest()!=cfg["terminal_sha"]:raise ArithmeticError("terminal identity")
    a=np.load(fi);w=cfg["width"][0]/cfg["width"][1];dt=w/cfg["steps"]
    ell=.282;u=a["u"];k,m,n=a["terminal_II"].T
    X=a["terminal_six"][:,0];T,V,N=a["terminal_frame"].transpose(1,0,2)
    initial=np.c_[1/k,m/k,X,T,V,N];initial_J=a["terminal_radial"]
    def step(s):
        if s<=.25:return 0.
        if s>=.75:return 1.
        t=2*(s-.25)
        e=np.exp(-1/t);f=np.exp(-1/(1-t))
        return e/(e+f)
    def K(s):
        z=step(s);bg=.7*(-np.expm1(-125*(ell+s*w)))
        return -bg*bg*((1-z)+z*w*cfg["exit_slope"]*(1-s))
    def rhs(s,y,jr):
        p,q=y[:,:2].T;J,Jp=jr;kv=K(s);h=Jp/J
        pu=tangent_u(p);qu=tangent_u(q);m=q/p;n=q*q/p+kv*p
        T,V,N=y[:,5:8],y[:,8:11],y[:,11:14]
        z=np.empty_like(y)
        z[:,0]=(q*pu-p*qu)/J+h*p*(1-q*q-kv*p*p)
        z[:,1]=(q*qu+kv*p*pu)/J-h*q*(1+q*q+kv*p*p)
        z[:,2:5]=V;z[:,5:8]=m[:,None]*N;z[:,8:11]=n[:,None]*N;z[:,11:14]=-m[:,None]*T-n[:,None]*V
        return z,np.array([Jp,-kv*J])
    def solve(count):
        h=w/count;y=initial.copy();jr=initial_J.copy()
        for i in range(count):
            s=i/count
            a,b=rhs(s,y,jr);c,d=rhs(s+.5/count,y+.5*h*a,jr+.5*h*b)
            e,f=rhs(s+.5/count,y+.5*h*c,jr+.5*h*d);g,j=rhs(s+1/count,y+h*e,jr+h*f)
            y+=h*(a+2*c+2*e+g)/6;jr+=h*(b+2*d+2*f+j)/6
        return y,jr
    ff,jr=solve(cfg["steps"]);cc,jrc=solve(cfg["steps"]//2)
    p,q=ff[:,:2].T;X=ff[:,2:5];T,V,N=ff[:,5:8],ff[:,8:11],ff[:,11:14]
    k=1/p;m=q/p;n=q*q/p
    F_u=np.column_stack([tangent_u(x) for x in X.T])
    F_uu=np.column_stack([tangent_u(x) for x in F_u.T])
    V_u=np.column_stack([tangent_u(x) for x in V.T])
    six=np.stack((X,V,F_u,n[:,None]*N,V_u,F_uu),axis=1)
    report={"proof":proof,"width":w,"slope":cfg["exit_slope"],"J":jr.tolist(),"rank_one_upper_sample":float(np.max(k+n)),
        "step_comparison":float(np.max(abs(ff-cc))),"inherited_angular_tangent_defect":float(np.max(abs(F_u-jr[0]*T))),
        "inherited_angular_second_defect":float(np.max(abs(F_uu-(jr[0]**2*k[:,None]*N-jr[0]*jr[1]*V)))),
        "terminal_cauchy":cfg["terminal_sha"],"gauss_max":float(np.max(abs(k*n-m*m)))}
    np.savez_compressed(out/"actual-chiral-parabolic-port-for-the-positive-disk.npz",u=u,terminal_six=six,
        terminal_frame=np.stack((T,V,N),axis=1),terminal_II=np.c_[k,m,n],terminal_radial=jr,
        K_value=0.,K_derivative=cfg["exit_slope"]*(.7*(-np.expm1(-125*(ell+w))))**2,
        squared_distance_dirichlet=.5*np.sum(X*X,axis=1),squared_distance_neumann=np.sum(X*V,axis=1),
        incoming=np.array(cfg["terminal_sha"]),width=w)
    (out/"parabolic-exit-continuous-bounds-and-sampled-port.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":main()
