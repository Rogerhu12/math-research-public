"""Evaluate complete cap contraction and a physical parabolic-circle shear."""
import argparse
import json
import numpy as np
from scipy.integrate import cumulative_trapezoid, trapezoid
from scipy.interpolate import PchipInterpolator
from r940_change_the_entire_polar_outline_and_the_physical_parabolic_latitude_in_the_equal_area_sphere_family import (
    B, D, HEIGHT, M, RR, PI, ANGLE, neg_l, neg_u, neg_y, nodes, trim_support, compare
)


def shift(z,L):
    if z>=0:
        return z+L/2,1.,0.
    if z<=-L:
        return 0.,0.,0.
    x=(z+L)/L
    return (L*x**4*(2.5-3*x+x*x),x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2/L)


def geometry(seg,v,curve,parameters):
    j,L,velocity=parameters
    s,k,p,h,ang=curve
    si=np.sin(ang); co=np.cos(ang)
    V=velocity[0]*si-velocity[1]*co
    Vphi=velocity[0]*co+velocity[1]*si
    zero=np.zeros_like(s)
    if seg=='face':
        speed=(B-v)*k
        return speed,zero,zero+1.,speed,zero
    if seg=='bowl':
        x,y,x1,y1,x2,y2=trim_support(v)
        k0=neg_u[-1]+RR*np.cos(ANGLE)
        weight=y**j
        first=j*y**(j-1)*y1
        second=j*(j-1)*y**(j-2)*y1*y1+j*y**(j-1)*y2
        a=h-k0-B-D-M*HEIGHT
        z=neg_y[-1]-RR*np.sin(ANGLE)+HEIGHT*x
        zv,zvv=HEIGHT*x1,HEIGHT*x2
        hv=D*y1+a*first-M*HEIGHT*x1
        hvv=D*y2+a*second-M*HEIGHT*x2
        hphiv=p*first
        krho=weight+k*(B+D*y+(-k0-B-D-M*HEIGHT)*weight-M*HEIGHT*(x-1))
    else:
        if seg=='return':
            aa=-.1*np.sin(PI*v/.4)**2
            av=-.1*PI/.4*np.sin(2*PI*v/.4)
            avv=-.2*(PI/.4)**2*np.cos(2*PI*v/.4)
            sn,cs=np.sin(aa),np.cos(aa)
            z=np.interp(v,neg_l,neg_y)-RR*sn
            zv=cs*(1-RR*av)
            zvv=-sn*av*(1-RR*av)-RR*cs*avv
            hv=-sn*(1-RR*av)
            hvv=-cs*av*(1-RR*av)+RR*sn*avv
            krho=1-k*(np.interp(v,neg_l,neg_u)+RR*cs)
        else:
            z=v
            zv,zvv,hv,hvv=1.,0.,0.,0.
            krho=1-k*RR
        hphiv=zero
    _,slope,accel=shift(z,L)
    hv=hv+slope*zv*V
    hvv=hvv+(slope*zvv+accel*zv*zv)*V
    hphiv=hphiv+slope*zv*Vphi
    norm=np.hypot(zv,hv)
    na,nb=zv/norm,-hv/norm
    bv=(-zv*hvv+hv*zvv)/norm**2
    bs=-zv*k*hphiv/norm**2
    sx,st,sy=-RR*nb*bs,krho+RR*k*na,RR*na*bs
    vx,vt,vy=hv-RR*nb*bv,hphiv,zv+RR*na*bv
    speed=np.sqrt(sx*sx+st*st+sy*sy)
    tang=(sx*vx+st*vt+sy*vy)/speed
    rho=np.sqrt((st*vy-sy*vt)**2+(sy*vx-sx*vy)**2+(sx*vt-st*vx)**2)
    return speed,tang,rho/speed,rho,zero


def prefix_curve(seg,v,curve,wave):
    g=geometry(seg,v,curve,wave)
    pref=cumulative_trapezoid(g[3],curve[0],initial=0.)
    return pref[-1],pref/pref[-1],g


def world(t,curve,area,n,nu,nv,parameters,H0=None):
    j,scale,az=parameters
    L=1. if H0 is None else .60*H0
    wave=(j,L,scale*min(.045,.23*L)*np.array([np.cos(az),np.sin(az)]))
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
    if H0 is None:
        return cyl
    V=np.linspace(-L,0.,max(15,n//2)+1)
    rm=[trapezoid(geometry('ramp',v,curve,wave)[3],s) for v in V]
    acc=cumulative_trapezoid(rm,V,initial=0.)
    straight=cyl-acc[-1]/P
    if straight<=0:
        raise ValueError("physical area restoration consumed the ramp")
    pieces={'cylinder':(np.array([-L-straight,-L]),np.array([0.,P*straight])),
            'ramp':(V,acc),**pieces}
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
                    waist_area=area,area_restoring_length=L+straight,j=j,ramp=L,velocity=wave[2].tolist(),tree_free_area_identity=jac_error,
                    minimum_transverse_rate=min_speed,maximal_flat_disk_radius=B)



def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("cfg")
    cli.add_argument("--out",required=True)
    args=cli.parse_args()
    with open(args.cfg,encoding="utf8") as f:
        cfg=json.load(f)
    rows=[]
    chosen={}
    for gi,(n,ns,nu,nv) in enumerate(cfg['grids']):
        current=[]
        for ti,t in enumerate(cfg['phases']):
            curve,area,_=nodes(t,ns)
            def evaluate(parameters,H0):
                return world(t,curve,area,n,nu,nv,parameters,H0)
            if ti==0:
                pars=(3.,0.,0.)
                H0=evaluate(pars,None)
                ref,diag=evaluate(pars,H0)
                current.append(dict(t=t,reference=diag))
                continue
            cases=([(j,amp,az) for j in cfg['contractions'] for amp,az in cfg['shears']]
                   if gi==0 else [chosen[t]])
            trials=[]
            H={}
            for pars in cases:
                j=pars[0]
                if j not in H:
                    H[j]=evaluate((j,0.,0.),None)
                metric,diag=evaluate(pars,H[j])
                cost=compare(metric,ref)
                trials.append(dict(parameters=pars,geometry=diag,price=cost))
            opt=min(trials,key=lambda d:d['price']['area_mean_trace_excess_over_two'])
            if gi==0:
                chosen[t]=opt['parameters']
            print('WHOLE_SHEARED_CONVEX_CORE',gi,t,opt,flush=True)
            current.append(dict(t=t,best=opt,trials=trials))
        rows.append(current)
        with open(args.out,'w',encoding='utf8') as f:
            json.dump(rows,f,indent=2)


if __name__=='__main__':
    main()
