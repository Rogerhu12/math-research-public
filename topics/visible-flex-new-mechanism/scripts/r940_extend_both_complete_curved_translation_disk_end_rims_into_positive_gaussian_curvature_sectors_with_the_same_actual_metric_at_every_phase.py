"""Both native curved end rims continued into real, common positively curved sectors."""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as hard
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band

Q=band.Q
r=Q(F(991,1000))
P=(Q(.99)*Q(3.2)).tanh()
PM=(Q(.99)*Q(3.21)).tanh()
QM=Q(.004)/Q(.3)*(Q(.3)*Q(.86)).tanh()
M_MIN=(1-P*P).sqrt()
LAMBDA_MIN=Q(F(1,50))
W=Q(.15)
GL_X,GL_W=np.polynomial.legendre.leggauss(24)


def switches(s):
    t=np.clip((s-.05)/.20,0,1)
    k=.06*t**3*(10-15*t+6*t*t)
    kd=.06/.20*30*t*t*(1-t)**2
    primitive=.06*(.20*t**4*(2.5-3*t+t*t)+np.maximum(s-.25,0))
    return k,kd,primitive


def ribbon(lam,s,y,mirror=False):
    s,y=np.broadcast_arrays(np.asarray(s,float),np.asarray(y,float));s=s.ravel();y=y.ravel()
    if np.any((s<0)|(s>1)|(abs(y)>.999)):raise ValueError('physical sector')
    p=math.tanh(.99*3.2);si=lam*p;co=math.sqrt(1-si*si);m=co/lam
    u=np.array([co,0,si]);n=np.array([-si,0,co])
    ax,az,*_=hard.planar_generator(np.array([3.27]),3.2,.99,lam)
    C=np.broadcast_to(np.array([ax[0],0,az[0]])+.15*u,(len(s),3)).copy()
    for left,right in ((0,.05),(.05,.25),(.25,1)):
        d=np.clip(s-left,0,right-left)/2
        angle=switches(left+d[:,None]*(1+GL_X))[2]/m
        C+=d[:,None]*((np.cos(angle)@GL_W)[:,None]*u+(np.sin(angle)@GL_W)[:,None]*n)
    k,kd,ph=switches(s);phi=ph/m
    T=np.cos(phi)[:,None]*u+np.sin(phi)[:,None]*n
    N=-np.sin(phi)[:,None]*u+np.cos(phi)[:,None]*n
    by,_,db,_,ddb,_=hard.planar_generator(y,.85,.3,.004/(.3*lam))
    _,fy,_,q,_,qp=hard.planar_generator(y,.85,.3,.004/.3)
    ey=np.array([0,1.,0]);w=1-k*fy
    V=np.stack((C+by[:,None]*ey+(m*fy)[:,None]*N,w[:,None]*T,
                db[:,None]*ey+(m*q)[:,None]*N,
                -(kd*fy)[:,None]*T+(w*k/m)[:,None]*N,
                -(k*q)[:,None]*T,ddb[:,None]*ey+(m*qp)[:,None]*N))
    if mirror:V[:,:,2]*=-1;V[0,:,2]-=2.03
    return V


def phi_int(s):
    if s<=F(1,20):return Q(0)
    if s>=F(1,4):return Q(F(3,50))*(Q(s)-Q(F(3,20)))
    t=(Q(s)-Q(F(1,20)))/Q(F(1,5))
    return Q(F(3,250))*t**4*(Q(F(5,2))-3*t+t*t)


def ranges(lo,hi,steps):
    d=band.data(lo,hi);lam=d['lam']
    # Sharp positive lower bound of m and the upper angle are monotone in lambda.
    mlo=(1/Q(hi)**2-P*P).sqrt()
    mhi=(1/Q(lo)**2-P*P).sqrt()
    x=d['ax']+W*d['co'];z=Q(1.015)+lam*d['CA']+W*d['si'];out=[]
    theta=band.box((Q(lo)*P).asin(),(Q(hi)*P).asin())
    ymax=Q(.999);f=band.box(Q(0),ymax*QM)
    for i in range(steps):
        ph=band.box(phi_int(F(i,steps))/mhi,phi_int(F(i+1,steps))/mlo)
        a=theta+ph;cs=a.cos();sn=a.sin()
        X=x+band.box(min(Q(0),cs.lower()),max(Q(0),cs.upper()))/steps
        Z=z+band.box(min(Q(0),sn.lower()),max(Q(0),sn.upper()))/steps
        mm=band.box(mlo,mhi);out.append((X-mm*f*sn,Z+mm*f*cs))
        x+=cs/steps;z+=sn/steps
    return d,out


def absmax(z):return abs(z).upper()
def dist(x0,x1,y0,y1,z0,z1):return sum(absmax(v-w)**2 for v,w in zip((x0,y0,z0),(x1,y1,z1))).sqrt()
def interval(a,b):return band.box(Q(a),Q(b))
def union(rows,i):return band.box(min(q[i].lower() for q in rows),max(q[i].upper() for q in rows))


def initial():
    d,chart=ranges(F(1),F(1),256)
    X=union(chart,0);Z=union(chart,1);Y=interval(-.999,.999)
    X0=d['ax']+Q(.03)*d['co'];Z0=Q(1.015)+d['CA']+Q(.03)*P+Q(.004)
    ref=lambda a:band.box(-a,a)
    far={'new_to_own_reflection':dist(X,X,Y,Y,Z,-Z),
         'new_to_native_and_old_sleeves':dist(X,ref(X0+W),Y,ref(Q(1)),Z,ref(Z0+W))}
    # All side rails have x strictly increasing. Total length bounds the maximum radial ordinate.
    ix,_,_=band.state(d,2,Q(1),W,1);end=Q(5.079073454886494)+2*Q(.26).cos()
    side_max=(Q(6.44)+ix[1]+2*Q(.26).sin())/2
    far['new_to_products']=dist(X,band.box(ix[0],end),Y,ref(side_max),Z,ref(Q(.075)))
    c=Q(5.079073454886494)
    far['new_to_terminal_and_sphere']=dist(X,band.box(c+Q(1.998)*Q(.26).cos(),c+2),Y,ref(Q(.52)),Z,ref(Q(.52)))
    hel=Q(0)
    for kind in (0,1,2):
        for j in range(64):
            for i in range(4):
                x,_,_=band.state(d,kind,band.interval(F(j,64),F(j+1,64)),band.interval(F(3*i,80),F(3*(i+1),80)),12)
                h=dist(X,x[0],Y,ref(absmax(x[1])),Z,ref(absmax(x[2]+Q(1.015))))
                hel=max(hel,h.upper())
    far['new_to_entire_helix']=hel
    return {k:str(z) for k,z in far.items()},{k:bool(z<Q(9.9047031)) for k,z in far.items()},[str(X),str(Z)]


def geometry():
    # For the auxiliary complete graph keep q constant up to |y|=8, then smoothly taper over length one.
    # This preserves the full straight incoming return and bounds its entire primitive.
    wmin=(1-(P*QM)**2).sqrt()
    bmin=(1-(QM/LAMBDA_MIN)**2).sqrt()
    fmax=9*QM
    hmin=1-Q(.06)*fmax
    qder=max(Q(.004),(Q(F(15,8))*QM).upper())
    kn1=Q(.06)/(M_MIN*hmin)
    kn2=qder/(LAMBDA_MIN*wmin**4*bmin)
    nmin=(1-(PM*QM)**2).sqrt()
    native=max(Q(.99).upper(),(qder/(LAMBDA_MIN*bmin)).upper())/(nmin*(1-PM*QM))
    upper=(P.asin()+Q(.06)*Q(1.1)/M_MIN)
    assert kn1*r<1 and kn2*r<1 and native*r<1 and upper<Q(2.4)
    # The actual unswitched central source retains a quantitative positive curvature rectangle.
    hard_qp=Q(.004)/(Q(.3)*Q(.8)).cosh()**2
    mink=Q(.06)*hard_qp
    assert mink>Q(.00022)
    return dict(meridional_curvature_upper=str(kn1),transverse_curvature_upper=str(kn2),
                extended_native_curvature_upper=str(native),new_tangent_angle_upper=str(upper),
                common_gauss_lower_on_central_rectangle=str(mink),
                flat_source_margin=str(Q(3.27)-P*fmax-Q(3.22)))


def other_half():
    stack=[(F(1,50),F(1),0)];passed=[];left=[]
    while stack:
        lo,hi,k=stack.pop()
        try:
            d,chart=ranges(lo,hi,10)
            X=union(chart,0);Z=union(chart,1);minz=Z.lower()
            clearance=minz+Q(1.015)-2*r
            neg=Q(100)
            for j in range(50):
                u=band.interval(F(33*j,500),F(33*(j+1),500))
                dx=X.lower()+(Q(.99)*u).sinh().atan().lower()/Q(.99)
                top=Q(1.015)+Q(hi)*(Q(.99)*u).cosh().log().upper()/Q(.99)+QM/Q(lo)
                dz=Z.lower()-top
                distance=max(Q(0),dx.lower())**2+max(Q(0),dz.lower())**2
                neg=min(neg,distance.lower()-4*r*r)
            ok=neg>0 and clearance>0 and minz>r
        except (ValueError,ZeroDivisionError):ok=False
        if ok:passed.append([str(lo),str(hi),str(neg),str(clearance),str(minz)]);continue
        if k==15:left.append([str(lo),str(hi)]);continue
        mid=(lo+hi)/2;stack.extend(((lo,mid,k+1),(mid,hi,k+1)))
    return passed,left


def main(out):
    ctx.prec=144;out.mkdir(exist_ok=True)
    analytic=geometry();d,dgate,bounds=initial()
    passed,left=other_half()
    a,u=np.meshgrid(np.linspace(0,1,33),np.linspace(-.9974,.9974,57),indexing='ij')
    a=a.ravel();u=u.ravel();shared=None;err=0.;fd=0.;finite=0
    for lam in np.linspace(.02,1,13):
        V=ribbon(lam,a,u)
        G=np.einsum('ink,jnk->nij',V[1:3],V[1:3])
        if shared is None:shared=G
        err=max(err,float(abs(G-shared).max()))
        ss=np.array([.12,.23,.482,.83]);yy=np.array([.24,-.57,.88,-.935]);eps=1e-5
        base=ribbon(lam,ss,yy)
        for j,(ds,dy) in enumerate(((eps,0),(0,eps))):
            hi=ribbon(lam,ss+ds,yy+dy);lo=ribbon(lam,ss-ds,yy-dy)
            target=base[[1,3,4] if j==0 else [2,4,5]]
            fd=max(fd,float(abs((hi[:3]-lo[:3])/(2*eps)-target).max()))
        finite+=len(a)
    assert err<2e-13 and fd<2e-7
    row=dict(analytic=analytic,initial_upper=d,initial_gate=dgate,initial_XZ=bounds,
             all_phase_other_half_cells=len(passed),all_phase_other_half_unresolved=len(left),
             exact_other_phase=str(sum((F(b)-F(a) for a,b,*_ in passed),F(0))),
             six_jet_float_audit_points=finite,full_common_gram_audit=err,central_difference=fd)
    (out/'whole-curved-native-and-reflected-offset-gates.json').write_text(json.dumps(dict(passed=passed,left=left))+'\n')
    (out/'summary.json').write_text(json.dumps(row,indent=2)+'\n')
    print('ACTUAL_CURVED_RIMS_TO_COMMON_POSITIVE_GAUSS',json.dumps(row),flush=True)


if __name__=='__main__':main(Path(sys.argv[3]))
