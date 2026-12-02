import argparse
import hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from accurate_shell import AccurateShell
from phase_kinematics import spin
from moving_g0_probe import PhaseGrid
from initial_velocity import VelocityGrid

def sha(c):return hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()
def run(a):
    f=AccurateShell(a.source,a.parent,a.order)
    u=np.array([.119,.733,1.426,2.271,3.0]);h=np.pi/5;d=2e-5
    for y in (.237,.573,.821):
        def jets(s,v):return [spin(z,v-h) for z in f.material_jets(s,v,h,f.ring(s))[0]]
        v=jets(y,u);up=jets(y,u+d);um=jets(y,u-d);yp=jets(y+d,u);ym=jets(y-d,u)
        est=[(yp[0]-ym[0])/(2*d),(up[0]-um[0])/(2*d),(yp[1]-ym[1])/(2*d),(up[1]-um[1])/(2*d),(up[2]-um[2])/(2*d)]
        print('twojet',y,[float(np.max(abs(vv-dd))) for vv,dd in zip(v[1:],est)],flush=True)
    if a.limit=='jets':return
    for path in a.velocities:
        raw=np.load(path);v=raw['coeff'];spans=len(np.unique(raw['knots']))-1;modes=int(raw['desc'][:,0].max()//3)
        obs=[]
        for ny,nu,sy,su in ((53,57,.37,.19),(71,66,.61,.29),(93,81,.43,.71)):
            yy=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.]);uu=(np.arange(nu)+su)*2*np.pi/nu
            g=VelocityGrid(f,yy,uu,spans,modes);obs.append((g.observe(np.zeros_like(v)),g.observe(v)))
        print('velocity',sha(v),obs,flush=True)
    if a.limit=='velocity':return
    v=np.load(a.position)['coeff'];rss=[]
    for ny,nu,sy,su,ph in ((21,39,.37,.19,[0,.25,.5,.75,1.]),(35,54,.53,.37,[.125,.375,.625,.875,1.])):
        yy=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.]);uu=(np.arange(nu)+su)*2*np.pi/nu
        for s in ph:
            g=PhaseGrid(f,yy,uu,s);o0=g.state(np.zeros_like(v),True)[-1];o=g.state(v,True)[-1]
            rss.append((o0['peak'],o['peak'],o0['gauss'],o['gauss'],o['focal'],o['pos_wrong'],o['positive_points']))
    print('position',sha(v),'corrected stages',rss,'maxima',np.max(rss,axis=0).tolist(),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);p.add_argument('--order',type=int,default=768)
    p.add_argument('--velocities',nargs='*',type=Path,default=[]);p.add_argument('--position',type=Path,default='moving01.npz');p.add_argument('--limit',choices=['all','jets','velocity'],default='all')
    run(p.parse_args())
