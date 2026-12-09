"""Rebuild the complete region from the outer cylinder to a common polar disk."""
import argparse
import json
import numpy as np
from scipy.integrate import cumulative_trapezoid, trapezoid
from scipy.interpolate import PchipInterpolator
from r940_price_the_complete_nonhorizontal_material_shear_of_the_area_corrected_outer_caps import make_oval, TMAX

RR, HEIGHT, B, D = .88, .20, .125, .004
ANGLE = -.10
M = np.tan(ANGLE)
PI = np.pi
neg_l = np.linspace(0, .2, 10001)
neg_a = -.1 * np.sin(PI * neg_l / .4)**2
neg_u = cumulative_trapezoid(np.sin(neg_a), neg_l, initial=0)
neg_y = cumulative_trapezoid(np.cos(neg_a), neg_l, initial=0)


def nodes(t, n):
    s, k, tangent, support, theta, area, halfturn = make_oval(t, n, with_theta=True)
    keep = np.r_[np.diff(s) > 1e-13, True]
    return tuple(np.asarray(a)[keep] for a in (s, k, tangent, support, theta)), area, halfturn


def trim_support(s):
    # x^8+y^8=1 with a nonsingular parameter at both ends.
    a, b = s, 1-s
    w = a**8 + b**8
    g = w**(-1/8)
    l1 = -(a**7-b**7)/w
    l2 = -7*(a**6+b**6)/w + 8*(a**7-b**7)**2/w**2
    gp = l1*g
    gpp = (l2+l1*l1)*g
    return a*g, b*g, g+a*gp, -g+b*gp, 2*gp+a*gpp, -2*gp+b*gpp


def geometry(seg, v, curves, wave):
    s,k,p,h,ang = curves
    zero = np.zeros_like(k)
    if seg in ('cylinder','return'):
        if seg=='cylinder':
            u=0.; height=v; aa=0.
        else:
            angle=-.1*np.sin(PI*v/.4)**2
            u=np.interp(v,neg_l,neg_u); height=np.interp(v,neg_l,neg_y)
            aa=angle
        H=h-u; T=p; Y=zero+height
        sa=zero; sb=1-u*k; sc=zero
        va=zero-np.sin(aa); vb=zero; vc=zero+np.cos(aa)
    elif seg=='face':
        H=zero+B-v;T=zero;Y=zero+neg_y[-1]-RR*np.sin(ANGLE)+HEIGHT+RR
        sa=zero;sb=H*k;sc=zero;va=zero-1;vb=zero;vc=zero
    else:
        x,y,x1,y1,x2,y2=trim_support(v)
        k0=neg_u[-1]+RR*np.cos(ANGLE)
        aa=h-k0-B-D-M*HEIGHT
        a=HEIGHT*x1
        ap=HEIGHT*x2
        h0=B+D*y+aa*y**3-M*HEIGHT*(x-1)
        hs=D*y1+3*aa*y*y*y1-M*HEIGHT*x1
        hss=D*y2+aa*(6*y*y1*y1+3*y*y*y2)-M*HEIGHT*x2
        w=np.hypot(a,hs)
        nb=-hs/w;na=a/w
        betav=(-a*hss+hs*ap)/w**2
        betas=-a*3*y*y*y1*p*k/w**2
        H=h0+RR*na;T=y**3*p
        Y=neg_y[-1]-RR*np.sin(ANGLE)+HEIGHT*x+RR*nb
        sa=-RR*nb*betas
        sb=k*(B+D*y+(-k0-B-D-M*HEIGHT)*y**3-M*HEIGHT*(x-1)+RR*na)+y**3
        sc=RR*na*betas
        va=hs-RR*nb*betav; vb=3*y*y*y1*p; vc=a+RR*na*betav
    # n=(sin theta,-cos theta), T=(cos theta,sin theta) in the horizontal plane.
    co=np.cos(ang);si=np.sin(ang)
    X=H*si+T*co; Z=-H*co+T*si
    sx=sa*si+sb*co;sz=-sa*co+sb*si
    vx=va*si+vb*co;vz=-va*co+vb*si
    if wave is not None:
        eps,phi=wave
        u=(Y-.36)/.36; q=np.maximum(0,1-u*u)
        bp=-8*u*q**3/.36; bi=q**4
        aphi=np.cos(phi);bphi=np.sin(phi)
        S=((X*X-Z*Z)*aphi+2*X*Z*bphi)/16
        dsx=(2*X*aphi+2*Z*bphi)/16
        dsz=(-2*Z*aphi+2*X*bphi)/16
        sc=sc+eps*(bp*sc*S+bi*(dsx*sx+dsz*sz))
        vc=vc+eps*(bp*vc*S+bi*(dsx*vx+dsz*vz))
        Y=Y+eps*bi*S
    speed=np.sqrt(sa*sa+sb*sb+sc*sc)
    tang=(sa*va+sb*vb+sc*vc)/speed
    rho=np.sqrt((sb*vc-sc*vb)**2+(sc*va-sa*vc)**2+(sa*vb-sb*va)**2)
    return speed,tang,rho/speed,rho,np.hypot(np.hypot(X,Z),Y+.18)


def prefix_curve(seg,v,curve,wave):
    g=geometry(seg,v,curve,wave)
    pref=cumulative_trapezoid(g[3],curve[0],initial=0.)
    return pref[-1],pref/pref[-1],g


def world(t,curve,area,n,nu,nv,wave):
    s=curve[0]; P=s[-1]
    # The exact common polar disk has radius B. Use a flat annulus down
    # to .10 for canonical-angle registration on an actual open plane collar.
    vectors={'return':np.linspace(0,.2,n+1),
             'bowl':np.unique(np.r_[50*np.arange(4*n+1),156*n+22*np.arange(2*n+1)])/(200*n),
             'face':np.linspace(0,B-.10,n//4+1)}
    pieces={}
    total_curved=0.
    for seg,V in vectors.items():
        rs=np.array([trapezoid(geometry(seg,v,curve,wave)[3],s) for v in V])
        leaves=cumulative_trapezoid(rs,V,initial=0.)
        pieces[seg]=(V,leaves)
        total_curved+=leaves[-1]
    # A common area above the inserted cylinder, less its protected flat
    # disk; this constant is independently checked for positivity and D0.
    k0=neg_u[-1]+RR*np.cos(ANGLE)
    pc=P-2*PI*k0
    fixed=-k0*P+PI*k0*k0+RR*(PI/2+.1)*pc+2*PI*RR**2*(1+np.sin(.1))
    return_area=trapezoid(P-2*PI*neg_u,neg_l)
    goal=21.27+4.1+fixed+return_area-PI*.10**2
    cyl=(goal-total_curved)/P
    if cyl<=0: raise ValueError("area-restoring cylinder has negative length")
    pieces={'cylinder':(np.array([-cyl,0.]),np.array([0.,P*cyl])),**pieces}
    U=(np.arange(nu)+.5)/nu
    depths=(np.arange(nv)+.5)/nv*goal
    out=np.empty((nv,nu,3))
    cur=0.; jac_error=0.; min_speed=1e20
    for seg,(V,acc) in pieces.items():
        pick=np.flatnonzero((depths>=cur)&(depths<cur+acc[-1]))
        if np.any(np.diff(V)<=0) or np.any(np.diff(acc)<=0):
            raise ArithmeticError((seg, np.min(np.diff(V)), np.min(np.diff(acc))))
        vals=PchipInterpolator(acc,V)(depths[pick]-cur)
        for idx,v in zip(pick,vals):
            mass,au,g=prefix_curve(seg,v,curve,wave)
            ds=np.minimum(4e-6,np.minimum((v-V[0])/3,(V[-1]-v)/3))
            m1,u1,_=prefix_curve(seg,v+ds,curve,wave)
            m2,u2,_=prefix_curve(seg,v-ds,curve,wave)
            Uv=(u1-u2)/(2*ds)
            if np.any(g[3] <= 0) or np.any(np.diff(au) < 0):
                raise ValueError("physical area-angle inverse lost orientation")
            keep=np.r_[np.diff(au)>0, True]
            pos=np.interp(U,au[keep],s[keep])
            at=tuple(np.interp(pos,s,val) for val in curve)
            sp,ta,tr,_,_=geometry(seg,v,at,wave)
            if tr.min()<=0:raise ArithmeticError("transverse derivative vanished")
            m=mass
            du=m/tr
            dv=(ta-m*np.interp(pos,s,Uv)/tr)*goal/m
            perp=tr*goal/m
            out[idx]=np.stack((du*du,du*dv,dv*dv+perp*perp),axis=-1)
            jac_error=max(jac_error,np.max(np.abs(du*perp/goal-1)))
            min_speed=min(min_speed,tr.min())
        cur+=acc[-1]
    if abs(cur/goal-1)>1e-10:raise ArithmeticError("whole cap missing stations")
    return out,dict(whole_area=goal,effective_area=total_curved-fixed-return_area+PI*.10**2,
                    waist_area=area,area_restoring_length=cyl,tree_free_area_identity=jac_error,
                    minimum_transverse_rate=min_speed,maximal_flat_disk_radius=B)


def compare(x, y):
    a,b,c=np.moveaxis(x,-1,0);d,e,f=np.moveaxis(y,-1,0)
    # Both oriented areas are the same constant. Gram determinants are
    # independently evaluated here to monitor cancellation on this chart.
    det=np.sqrt((a*c-b*b)*(d*f-e*e))
    z=np.maximum(1,(a*f+c*d-2*b*e)/(2*det))
    return dict(area_mean_trace_excess_over_two=float(np.mean(z-1)),
                max_absolute_log_eigenvalue=float(np.max(np.arccosh(z))))


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("cfg");cli.add_argument("--out",required=True);args=cli.parse_args()
    with open(args.cfg,encoding="utf8") as stream:cfg=json.load(stream)
    result=[]
    chosen={}
    for gi,(n,ns,nu,nv) in enumerate(cfg['grids']):
        reports=[]
        ref=None
        for t in cfg['phases']:
            cv,area,half=nodes(t,ns)
            M,diag=world(t,cv,area,n,nu,nv,None)
            if ref is None:ref=M
            base=compare(M,ref)
            best=base;pick=None;trialdata=[]
            if t!=cfg['phases'][0]:
                waves=([(.00022*np.cos(p),p) for p in np.linspace(0,2*PI,8,endpoint=False)]
                       +[(-.00022*np.cos(p),p) for p in np.linspace(0,2*PI,8,endpoint=False)]
                       if gi==0 else [chosen.get(t)])
                for w in waves:
                    if w is None or abs(w[0])<1e-12:continue
                    G,dg=world(t,cv,area,n,nu,nv,w)
                    rr=compare(G,ref)
                    trialdata.append([w,rr])
                    if rr['area_mean_trace_excess_over_two']<best['area_mean_trace_excess_over_two']:
                        best=rr;pick=w
            if gi==0:chosen[t]=pick
            reports.append(dict(t=t,base=base,accepted=best,wave=pick,diagnostics=diag,
                                half_turn_numerical_error=half,trial_prices=trialdata))
            print('R940_NEW_COMPLETE_POLAR_OUTLINE',gi,t,base,best,pick,diag,flush=True)
        result.append(reports)
        with open(args.out,'w',encoding='utf8') as dest:json.dump(result,dest,indent=2)


if __name__=='__main__':main()
