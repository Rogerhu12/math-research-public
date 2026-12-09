"""Enclose the complete meridian, its angular action and the two actual endpoint jets."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_enclose_the_four_pole_mark_motion_and_diameter_of_the_actual_reflected_77th_world import ExactHeight,fact

def main():
    cfgp,wp,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('wrong actual rigid ports')
    ctx.prec=128
    N=65536;body=ExactHeight(N);rad=fact('5/256');L=arb(0);action=arb(0)
    for i in range(N):
        left=arb(i)/N;right=arb(i+1)/N;w=body.wrange(left,right);speed=(1+w*w).sqrt()
        L+=speed/N
        if i>=5*N//256:action+=speed*(1/left-1/right)
    p=[fact(float(v)) for v in np.load(wp)['pose']]
    a,d,tx,ty=p;h=body.h(arb(0));phi=a*d*h
    B=(1-phi.cos())/a+tx;Y=phi.sin()/a+ty;dist=((1+B)**2+Y**2).sqrt()
    R=(2*Y+fact('.81'))/10
    c0=((1+B)*phi.cos()-Y*phi.sin())/dist
    beta=(Y/(1+B)).atan()
    if not(c0<0 and R*2*arb.pi()<dist):raise ArithmeticError('port orientation or disjoint terminal turns')
    print('COMPLETE_CAP_INPUT',L,action,phi,B,Y,dist,R,c0,beta,flush=True)
    answers=[]
    for eps_s in cfg['epsilon']:
        eps=fact(eps_s);plus=(1+eps).sqrt();minus=(1-eps).sqrt();delta=L*(plus/minus-1)
        Rmin=rad-delta/2
        if Rmin<=0:continue
        theta=(2*delta*(action+delta/Rmin**2)).sqrt()+2*(plus*delta/2).asin()
        if not theta<arb.pi()/2:continue
        alpha=(c0*theta.cos()).acos()
        need=dist+R*(alpha-alpha.sin()+beta-beta.sin());can=plus*L
        print('TRUE_POLE_RIM_NECESSITY',eps_s,'delta',delta.upper(),'angle',theta.upper(),
              'required',need.lower(),'available',can.upper(),'gap',(need-can).lower(),flush=True)
        if need>can:answers.append(eps_s)
    (out/'proved-near-radial-port-exclusions.json').write_text(json.dumps({'world':cfg['world_sha'],'excluded':answers}))
if __name__=='__main__':
    main()
