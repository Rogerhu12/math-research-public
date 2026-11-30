"""Fit the unused spherical curvature sign and the physical frame to both complete hard openings."""
import numpy as np
from scipy.optimize import least_squares
from r938_full_closed_spherical_directrix_and_two_actual_wings import Directrix,RL,RR,hardends,TWOPI
from r938_differentiate_the_moving_spherical_curve_and_both_attached_ends import move,curve_frame,length

def pad(c,n):
    a,b=np.asarray(c['shape']).reshape(2,-1);extra=n-len(a)
    return {**c,'shape':np.r_[np.pad(a,(0,extra)),np.pad(b,(0,extra))].tolist()}

def parts(c,curve,p,A,B):
    T=np.array(c['T']);n=np.array(c['source_normal']);q=np.array(c['apex'])
    M=curve_frame(curve,curve.alpha,T,n,c.get('parity',1))
    y,dy,ddy=[v@M for v in curve.field(p-c['p0'])]
    L=q-RL*y;R=q-RR*y
    left=length(L-A);right=length(R-B)
    n0=-np.cross(y,dy);n0/=length(n0)[:,None]
    w=np.array(c['target']);D=c['diameter_hint']
    def witness(wanted,offset):
        v=q-w-offset*n0
        t=np.clip(np.sum(v*y,axis=1),RR,RL)
        return wanted-length(v-t[:,None]*y)
    k=abs(np.sum(n0*ddy,axis=1))/(RR*length(dy)**2)
    return np.stack((left/1.25-1.,right-1.,witness(.3*D,0.),witness(.4*D,.1*D),
                     .1*D*k-1.)),dict(max_left=float(max(left)),max_right=float(max(right)),
                                      max_abs_curvature=float(max(k)))

def models(old,cfg):
    p=np.arange(cfg['fit_angles'])*TWOPI/cfg['fit_angles'];A,B=hardends(p);curves={}
    pool=[];count=0
    for row in old['pose_screen']:
        if 'source_normal' not in row:continue
        c={**row,**cfg['transition'],'parity':-1};key=tuple(c['shape'])
        if key not in curves:curves[key]=Directrix(key,cfg['clock_panels'])
        v,obs=parts(c,curves[key],p,A,B);count+=1
        pool.append((float(np.max(v)),c,obs))
    best=[];seeds=[]
    for val,c,obs in sorted(pool,key=lambda k:k[0]):
        if any(c['s0']==b['s0'] and c['phase_radians']==b['phase_radians'] and c['slot']==b['slot']
               and c['p0']==b['p0'] and c['source']==b['source'] for b in seeds):continue
        seeds.append(c)
        if len(seeds)==cfg['cap_fit_seeds']:break
    # The earlier positive branch is retained as a starting state for a new central refit.
    seeds.insert(0,{**old['chosen'],'parity':1})
    fitted=[];calls=0
    for c0 in seeds:
        c=pad(c0,cfg['harmonics']);n=cfg['harmonics'];kk=np.arange(1,n+1);span=np.r_[.18/kk,.18/kk,[.8,.8,.8]]
        nr=5*len(p)+5+len(span)
        def residual(z):
            nonlocal calls
            calls+=1
            try:
                q=move(c,z);d,_=parts(q,Directrix(q['shape'],cfg['clock_panels']),p,A,B)
                pos=np.maximum(0,d)
                return np.r_[pos.ravel()/np.sqrt(len(p)),.72*pos.max(axis=1),.015*z/span]
            except (ArithmeticError,ValueError,FloatingPointError):
                return np.full(nr,100.+np.linalg.norm(z))
        result=least_squares(residual,np.zeros(len(span)),bounds=(-span,span),max_nfev=cfg['fit_evaluations'],
                       x_scale=span,ftol=4e-5,xtol=4e-5,gtol=4e-5)
        opt=move(c,result.x);v,obs=parts(opt,Directrix(opt['shape'],cfg['clock_panels']),p,A,B)
        fitted.append((float(v.max()),opt,dict(**obs,least_squares=float(result.cost),calls=int(result.nfev))))
    for _,c,_ in sorted(fitted,key=lambda z:z[0]):
        best.append(c)
        if len(best)==cfg['complete_reflected_options']:break
    return best,dict(new_reflected=len(pool),optimization_residual_calls=calls,
            wing_opening_measurements=[dict(maximum=v,chosen=c,measure=o) for v,c,o in fitted])
