"""Propagate terminal directions through genuine initial labelled point chains using two finite reach radii."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
import r939_refit_the_eleven_actual_screw_cap_parameters_against_every_saved_tapered_shoulder_front_and_both_normal_ball_orders_at_four_times as pose

spec=pose.geom;g=spec.gc;TAU=2*np.pi
metric_ratio=(1.000001/.999999)**.5
r=.29627;R0=.29788


def min_angle(u,v):return np.arccos(np.clip(np.sum(u*v,axis=-1),-1.,1.))


def intervals(P,pad=2.e-7):
    D=P[:,1:]-P[:,:-1];d=np.linalg.norm(D,axis=-1)
    skip=np.linalg.norm(P[:,2:]-P[:,:-2],axis=-1)
    if np.any(d+pad>=2*R0):raise ArithmeticError('An initial edge exceeds the reach comparison range')
    lower=lambda a:2*r*np.sin(np.minimum(np.pi/2,np.maximum(0.,a-pad)/(2*r*metric_ratio)))
    lo=lower(d);hi=2*R0*metric_ratio*np.arcsin((d+pad)/(2*R0));span=lower(skip)
    if lo.min()<=0:raise ArithmeticError('Zero chord in the selected chain')
    cs=np.minimum.reduce([(span*span-a*a-b*b)/(2*a*b) for a in (lo[:,:-1],hi[:,:-1]) for b in (lo[:,1:],hi[:,1:])])
    if cs.max()>1.+1.e-8:raise ArithmeticError(('Inconsistent proposed chord bounds',float(cs.max())))
    th=np.arccos(np.maximum(-1.,np.minimum(1.,cs)))
    return lo,hi,th


def support(w,x,tm,tp,lo,hi,th):
    left=min_angle(w,tm);right=min_angle(w,tp)
    ml=left[:,None]-np.cumsum(th,axis=1)[:,:-1]
    mr=right[:,None]-np.cumsum(th[:,::-1],axis=1)[:,::-1][:,1:]
    a=np.maximum(0.,np.maximum(ml,mr));cut=np.cos(a)
    d=np.where(cut>=0.,hi[:,1:-1],lo[:,1:-1])
    angle_cost=np.sum(cut*d,axis=1)
    gap=np.sum(w*x,axis=1)-angle_cost
    # Directional derivative on the unit sphere for the selected active angular cap.
    gl=np.sum(np.where((ml>=mr)&(ml>0),np.sin(a)*d,0.),axis=1)
    gr=np.sum(np.where((mr>ml)&(mr>0),np.sin(a)*d,0.),axis=1)
    def tang(v,angle):
        return -(v-np.cos(angle)[:,None]*w)/np.maximum(1.e-8,np.sin(angle))[:,None]
    grad=x+gl[:,None]*tang(tm,left)+gr[:,None]*tang(tp,right)
    grad-=np.sum(grad*w,axis=1)[:,None]*w
    return gap,angle_cost,grad


def propose(P,hw):
    lo,hi,th=intervals(P);xm,x0,x1,xp=hw
    tm=pose.fit.unit(x0-xm);tp=pose.fit.unit(xp-x1)
    d=x1-x0;dl=np.linalg.norm(d,axis=1);e=pose.fit.unit(d)
    best=np.full(len(d),-100.);best_w=e.copy();cos=np.zeros(len(d))
    starts=(e,tm,-tm,tp,-tp,pose.fit.unit(e-.45*tm),pose.fit.unit(e-.45*tp),pose.fit.unit(e-.36*(tm+tp)))
    for w in starts:
        for _ in range(7):
            val,co,j=support(w,d,tm,tp,lo,hi,th)
            ok=val>best;best=np.where(ok,val,best);cos=np.where(ok,co,cos);best_w=np.where(ok[:,None],w,best_w)
            wn=pose.fit.unit(w+.29*j/np.maximum(.2,dl)[:,None])
            nv=support(wn,d,tm,tp,lo,hi,th)[0]
            w=np.where((nv>val)[:,None],wn,w)
    return best,best_w,cos,th,lo,hi


def frame(c,q,t,x,u):
    rad=.83+(1-x)*1.24/pose.S;unit=pose.prior.cap.sphere(rad,u)
    nodes,weights=np.polynomial.legendre.leggauss(32)
    return pose.cap_points(unit,q,t,((nodes+1)/2,weights/2))[0]


def read(a,c,layout,v,coef):
    with np.load(a.input/'saved_reference'/('clean-reference-'+str(0 if layout=='work' else 1)+'.npz')) as ar:
        x,u,W=ar['x'],ar['u'],spec.warp(ar['W'])
    src=spec.cv.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=spec.cv.v.yaw.receiver.old.ports.world.Wide(src,2);ref=spec.Reference(wide)
    cv,_,_=spec.fit_factor(wide,[1,2,3,4,3,2,1]);records=[];n=len(u)
    for i,ff in enumerate(c['shoulder_refinement']['controls']):
        with np.load(a.input/'spectral_parent'/ff['name']) as z:ss,grid,C,t=z['s'],z['u'],z['controls'],float(z['t'])
        F=spec.integ.Harmonic(grid)
        # Both left and right actual directed edges lie strictly inside their corresponding hard material region.
        start=int(np.where(x<=0.+1.e-13)[0][-1]);end=int(np.where(x>=1.-1.e-13)[0][0])
        for m in (12,18,24):
            nodes=np.unique([int(np.argmin(abs(x-z))) for z in np.linspace(x[start],x[end],m+1)])
            last=float(x[nodes[-1]]);assert nodes[0]==start and nodes[-1]==end
            il=int(np.argmin(abs(x-(x[start]-.034))));ir=int(np.argmin(abs(x-(x[end]+.040))))
            if not(il<start<end<ir):raise ArithmeticError('The extra true hard edges are missing')
            js=np.r_[il,nodes,ir];s=np.maximum(0.,np.minimum(ss[-1],wide.grid[23]+1.24*x[[il,start]]))
            left=g.evaluate(ref,cv,t,F,ss,C,s,u)[1,0]
            for slope in (-2,-1,0,1,2):
                # One angular grid step is a material choice. These are actual stored nodes.
                ja=(np.arange(n)[:,None]+slope*(np.arange(len(js))-1)[None,:])%n
                P=W[0,js[None,:],ja];xm=left[0,ja[:,0]];x0=left[1,ja[:,1]]
                def cap(k):
                    return frame(c,v,t,np.full(n,x[js[k]]),u[ja[:,k]])
                x1=cap(-2);xp=cap(-1)
                admissible=np.all(np.linalg.norm(np.diff(P,axis=1),axis=-1)+2.e-7<2*R0,axis=1)
                keep=np.flatnonzero(admissible)
                if not len(keep):continue
                gap,w,cost,th,lo,hi=propose(P[keep],tuple(z[keep] for z in (xm,x0,x1,xp)))
                idx=int(gap.argmax());origin=int(keep[idx]);jrow=ja[origin]
                records.append(dict(layout=layout,t=t,nominal_edges=m,angular_increment=slope,
                    i=int(jrow[1]),j=int(jrow[-2]),gap=float(gap[idx]),upper=float(cost[idx]),w=w[idx].tolist(),
                    admissible=int(len(keep)),endpoint_dot=float(w[idx]@(x1[origin]-x0[origin])),radial=js.tolist(),angular=jrow.tolist(),
                    maximum_local_turn=float(th[idx].max()),minimum_edge_lower=float(lo[idx].min()),
                    original_shapes=[list(W.shape),list(C.shape)]))
    return records


def main(a,c):
    start=time.perf_counter();qs=c['shoulder_refinement']['compare_poses'];out=dict(status='computing',rows=[])
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for name,q in qs.items():
        for layout in ('work','held'):
            rows=read(a,c,layout,np.array(q),None)
            records=a.out/f'all-directional-chains-{name}-{layout}.json'
            records.write_text(json.dumps(rows,separators=(',',':')))
            out['rows'].append(dict(pose=name,layout=layout,top=[max([r for r in rows if r['t']==t],key=lambda k:k['gap'])
                for t in sorted(set(r['t'] for r in rows))],evaluations=sum(r['admissible'] for r in rows)));save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
