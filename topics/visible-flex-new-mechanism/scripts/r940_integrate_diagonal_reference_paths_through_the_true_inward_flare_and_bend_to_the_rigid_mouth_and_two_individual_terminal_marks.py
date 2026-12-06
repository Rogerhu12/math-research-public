"""Find and then outwardly bound diagonal MATERIAL paths. Their lengths give true upper distances."""
import importlib
import json
import math
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
import closed
import inclined

old=importlib.import_module('r940_enclose_the_entire_initial_diameter_and_the_true_marked_and_unmarked_motion_of_a_long_handle_with_a_fixed_eccentric_base_plate')
turn=old.base.turn
rat=old.base.binary
pi=arb.pi()
eps=arb(1)/1000000


def make(body,L,Lh,t,nose,shape):
    # One common angular chart through the consecutive true meridians.
    # The oscillatory entrance retains a constant angle for this upper bound.
    q=body.nose
    sections=[('flare',3,body.cfg['flare']*body.flare.length),('vertical',2,L),
              ('bend',8,body.cfg['bend']*q.length)]
    if nose:sections+= [('horizontal',2,Lh),('nose',4,body.nscale*q.length*t)]
    sections=[z for z in sections if z[2]>0]
    gx,gw=np.polynomial.legendre.leggauss(12);u=(gx+1)/2;w=gw/2
    N=sum(z[1] for z in sections);P=[];J=[];H=[]
    for key,n,length in sections:
        x=(np.arange(n)[:,None]+u)/n;flat=x.ravel()
        if key=='flare':p=(body.r1-shape['flare']*body.flare.curve(flat)[0]).reshape(x.shape)
        elif key=='nose':p=(body.rad-body.nscale*q.curve(t*flat)[1]).reshape(x.shape)
        else:p=np.full_like(x,body.rad)
        if key=='bend':
            j=np.array([body.rad*q.at(v)[2]/(shape['bend']*q.length) for v in flat]).reshape(x.shape)
        else:j=np.zeros_like(x)
        P.extend(p);J.extend(j);H.extend([length/n]*n)
    return np.array(P),np.array(J),np.array(H),u,w,sections


def fit(body,L,Lh,t,nose,phase,yaw,shift,locked,cfg):
    P,J,H,u,w,sections=make(body,L,Lh,t,nose,cfg['shape']);hh=H[:,None]
    n=len(H);a=body.rad;q=body.nose;Rc=body.cfg['bend'];xe=Rc*q.curve(1.)[1]
    ax=xe+(Lh+body.nscale*q.curve(t)[0] if nose else 0.)
    rr=a-(body.nscale*q.curve(t)[1] if nose else 0.);Z=body.zv+L+xe+shift
    tail=(body.r0-body.r1)*math.hypot(1.,body.collar['q'])
    def calc(x):
        az=x if locked is None else np.r_[x,locked]
        v=az[:-1,None]*(1-u)+az[1:,None]*u
        du=np.diff(az)[:,None]/hh;h=1-J*np.cos(v)
        f=np.hypot(h,P*du);length=tail+np.sum(hh*w*f)
        co=np.cos(az[0]);sn=np.sin(az[0]);g=az[-1]+phase
        E=np.array([body.r0*co,body.r0*sn,0.]);dE=np.array([-body.r0*sn,body.r0*co,0.])
        T=inclined.spin(np.array([ax,rr*np.sin(g),Z-rr*np.cos(g)]),yaw)
        dT=inclined.spin(np.array([0.,rr*np.cos(g),rr*np.sin(g)]),yaw)
        vec=T-E;d=np.linalg.norm(vec);unit=vec/d
        dz=hh*w*h*J*np.sin(v)/f;dw=w*P**2*du/f
        gg=np.zeros(len(az));gg[:-1]+=np.sum(dz*(1-u)-dw,axis=1);gg[1:]+=np.sum(dz*u+dw,axis=1)
        K=math.sqrt((1+1.e-6)/(1-1.e-6))
        gg*=K;gg[0]+=unit@dE;gg[-1]-=unit@dT
        return K*length-d,gg if locked is None else gg[:-1]
    best=None
    for angle in np.arange(cfg['starts'])*2*np.pi/cfg['starts']:
        init=np.linspace(angle,angle if locked is None else locked+2*np.pi*round((angle-locked)/(2*np.pi)),n+1)
        if locked is not None:
            # The end is a specified lift. Translate all representatives
            # by the same winding so the trial starts nearest that lift.
            init+=locked-init[-1];init=init[:-1]
        sol=minimize(calc,init,method='L-BFGS-B',jac=True,options=dict(maxiter=410,ftol=5e-15,gtol=8e-9,maxcor=25))
        if best is None or sol.fun<best.fun:best=sol
    az=best.x if locked is None else np.r_[best.x,locked]
    return az,float(-best.fun),sections


def arbrate(t):
    e=rat(.024)
    if t<e:x=t/e
    elif t>1-e:x=(1-t)/e
    else:return arb(1)
    return x*x*(3-2*x)


@lru_cache(maxsize=1)
def enclose_generators(ns,quad):
    return turn(pi/2,ns,quad),turn(pi/2-(arb(1)/128).atan(),ns,quad)


def directed(cfg,data,t,nose,phase,yaw,shift,az,sections,locked_ratio):
    ns=cfg['directed_steps'];quad=10
    (A,B,G,L),(X,Y,U,Lf)=enclose_generators(ns,quad)
    co=1/(1+(arb(1)/128)**2).sqrt();sn=co/128;FA=[co*x-sn*y for x,y in zip(X,Y)]
    FB=[sn*x+co*y for x,y in zip(X,Y)]
    R,Rf,rn=map(rat,[cfg['shape'][k] for k in ['bend','flare','nose']])
    a=rn*B[-1];xe=R*B[-1];r1=a+Rf*FA[-1];r0=r1*(arb(1)/4).exp()
    ht=rat(data['tail_height'][0]).union(rat(data['tail_height'][1]))
    lv=rat(cfg['L']);lh=rat(cfg['Lh']);Z=ht+Rf*FB[-1]+lv+xe+rat(shift)
    sl=(r0-r1)/co;az=[rat(v) for v in az]
    if locked_ratio is not None:az[-1]=2*pi*locked_ratio[0]/locked_ratio[1]
    off=0
    sign=arb(1);blocks=[]
    for name,n,_ in sections:
        if ns%n:raise ValueError('parameter divisor')
        lng={'flare':Rf*Lf,'vertical':lv,'bend':R*L,'horizontal':lh,'nose':rn*L*t}[name]
        ds=lng/ns;tot=arb(0)
        for i in range(ns):
            j=i*n//ns
            ua=az[off+j];da=az[off+j+1]-ua;x0=arb(i*n)/ns-j;x1=arb((i+1)*n)/ns-j
            v=(ua+x0*da).union(ua+x1*da);der=da*n/lng
            p=a;jr=arb(0)
            if name=='flare':p=r1-Rf*FA[i].union(FA[i+1])
            elif name=='bend':
                k=arbrate(arb(i)/ns).union(arbrate(arb(i+1)/ns))
                if 2*i<=ns<=2*(i+1):k=k.union(sign)
                jr=a*k/R
            elif name=='nose':
                # The two precomputed monotone turn primitives enclose
                # every fractional location inside this physical interval.
                gl=math.floor(float((t*i).lower()));gr=math.ceil(float((t*(i+1)).upper()))
                gl=max(0,gl-1);gr=min(ns,gr+1)
                p=a-rn*B[gl].union(B[gr])
            h=1-jr*v.cos()
            tot=(tot+ds*(h*h+p*p*der*der).sqrt()).upper()
        sl=(sl+tot).upper();blocks.append(old.high(tot));off+=n
    s0,c0=az[0].sin(),az[0].cos();g=az[-1]+rat(phase)
    if nose:
        # Reintegrate only these scalar end coordinates, on the original
        # complete turn evaluated at its selected fractional station.
        i=int(round(float(t.mid())*ns));ti=arb(i)/ns
        if not abs(t-ti).upper()<arb(1)/10**15:raise ValueError('nose station')
        ax=xe+lh+rn*A[i];rr=a-rn*B[i]
    else:ax=xe;rr=a
    xx=ax*rat(yaw).cos()+rr*g.sin()*rat(yaw).sin()-r0*c0
    yy=-ax*rat(yaw).sin()+rr*g.sin()*rat(yaw).cos()-r0*s0
    zz=Z-rr*g.cos();dd=(xx*xx+yy*yy+zz*zz).sqrt()
    rel=((dd*dd-sl*sl)/(dd*dd+sl*sl)).lower()
    return dict(path_upper=old.high(sl),hard_chord_lower=old.low(dd),
          tolerance_lower=old.low(rel),one_ppm_excess=old.low(dd-sl*((1+eps)/(1-eps)).sqrt()),
          directed_legs=blocks)


def run(cfg,prior,out):
    ctx.prec=110;out.mkdir(exist_ok=True,parents=True);data=json.loads(next(prior.rglob('directed.json')).read_text())[0]
    o=dict(cfg['shape'],initial_angles=[np.pi/2],terminal_angles=[np.pi/2]);body=inclined.Sphere(o,inclined.collar())
    rows=[]
    for name,tq,gq in cfg['stations']:
        t=tq[0]/tq[1];locked=(2*np.pi*gq[0]/gq[1] if gq else None);nose=(name!='mouth')
        yaw=cfg['yaw'];phase=cfg['phase'];shift=cfg['shift']
        az,gap,sections=fit(body,cfg['L'],cfg['Lh'],t,nose,phase,yaw,shift,locked,cfg)
        res=directed(cfg,data,arb(tq[0])/tq[1],nose,phase,yaw,shift,az,sections,gq)
        row=dict(name=name,working_gap=gap,angles=az.tolist(),**res);rows.append(row)
        print('TRUE_DIAGONAL_MATERIAL_ROUTE',json.dumps(row),flush=True)
        (out/'actual-labelled-diagonal-paths.json').write_text(json.dumps(rows,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
