"""Continue each of the four true tapered shoulder boundary forms into the actual free metric, on negative-curvature samples only."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
import r939_close_the_full_cartesian_meridians_at_both_real_tapered_rims_by_one_convex_tangent_translation_and_recover_all_six_material_derivatives as arc
import r939_recover_the_exactly_shared_initial_spindle_with_both_open_material_donors_and_its_full_free_orbit_two_jet as original

spec=arc.spec;g=spec.gc;TAU=2*np.pi


class Native:
    def __init__(self,s):self.source=s
    def read(self,x,u):
        a,b=np.meshgrid(np.atleast_1d(x),u,indexing='ij')
        return spec.warp(self.source.read(a,b).reshape(6,len(np.atleast_1d(x)),len(u),3))


def signrow(V):
    k=V['det']/np.linalg.det(V['G']);N=V['II'][2]
    return [float(k.min()),float(k.max()),float(N.min()),float(N.max())]


def valid(V):
    k=V['det']/np.linalg.det(V['G']);N=V['II'][2]
    return k.max()<-1.e-8 and min(abs(N))>3.e-5 and np.all(N*N[0]>0)


def begin(body,t,W,F):
    a=body.get(False,t,np.array([0.]),F.u)[:,0];d=g.geometric(a);init=a-W['W']
    q=np.stack((d['II'][2]-W['II'][2],d['II'][1]-W['II'][1]))
    R=g.frame(a)@g.frame(W['W']).transpose(0,2,1)
    return dict(t=t,q=q,R=R,Y=a[0],base=init,controls=[np.stack((np.zeros_like(a[0]),init[1],init[3]))],
                minimum_divisor=float(np.min(abs(d['II'][2]))),phase_error=0.,rows=[],ODE=[])


def extra(f,F,H,uh,body):
    # The previous fine source makes its first and second radial displacement
    # exact trigonometric polynomials on the last native ring.  Use the fine
    # coefficients of that difference to keep the actual native interface.
    full=body.get(False,f['t'],np.array([0.]),H.u)[:,0]-body.get(False,0.,np.array([0.]),H.u)[:,0]
    a=np.stack((full[1],full[3]));c=np.stack((f['base'][1],f['base'][3]))
    return [[H.periodic(i,uh,j)-F.periodic(k,uh,j) for j in range(3)] for i,k in zip(a,c)]


def reconstruct(raw,xx,uu,F,grid,f,hard):
    H=spec.integ.Harmonic(TAU*np.arange(2048)/2048)
    e=extra(f,F,H,uu,hard)
    original=hard.get(False,0.,np.array([0.]),uu)[:,0]
    now=hard.get(False,f['t'],np.array([0.]),uu)[:,0]-original
    P=arc.poly(grid,np.asarray(f['controls']).swapaxes(0,1))
    out=[]
    for x in xx:
        V=[P(x,j) for j in range(3)]
        B=[]
        for s,u in arc.base.DER:
            base=now[[0,2,5][u]] if s==0 else 0.
            value=base+F.periodic(V[s],uu,u)
            # The quadratic correction concerns only the missed boundary modes.
            if s==0:value+=x*e[0][u]+.5*x*x*e[1][u]
            elif s==1:value+=e[0][u]+x*e[1][u]
            else:value+=e[1][u]
            B.append(value)
        out.append(np.stack(B))
    return raw+np.stack(out,axis=1)


def stage(a,c,src,hard,n,stop,anchor):
    u=TAU*(np.arange(n)+.211)/n;F=spec.integ.Harmonic(u);native0=g.geometric(src.read([0.],u)[:,0])
    hard_zero=hard.get(False,0.,np.array([0.]),u)[:,0]
    stored_interface_error=np.max(abs(hard_zero-native0['W']),axis=(1,2)).tolist()
    states=[begin(hard,t,native0,F) for t in c['free_gc']['times']]
    grid=[0.];x=0.;left=native0;end_note='coarse negative interval reached';diag=[]
    knots=np.array(sorted(set([y for y in [0.,.0006,.001,.0017,.004,.012,.026,.053,*anchor,stop] if 0<=y<=stop])))
    steps=0;next_i=1
    while x<stop-1.e-14 and steps<c['free_gc']['max_steps']:
        speed=0.
        for s in states:
            M=left['II'][1]+s['q'][1];N=left['II'][2]+s['q'][0]
            speed=max(speed,float(np.max((abs(M)+np.sqrt(np.maximum(0.,-left['det'])))/np.maximum(1.e-10,abs(N)))))
        if not np.isfinite(speed) or speed>1.e4:
            end_note='large actual characteristic speed';break
        while next_i<len(knots)-1 and knots[next_i]<=x+1.e-14:next_i+=1
        dt=min(.0009*384/n,.36*TAU/(n*max(1.,speed)),float(knots[next_i]-x))
        if dt<1.e-10:
            end_note='small admissible step';break
        raw=src.read([x+.5*dt,x+dt],u);mid,right=[g.geometric(raw[:,j]) for j in (0,1)]
        if not(valid(mid) and valid(right)):
            end_note='a fresh midpoint or right station leaves the negative noncharacteristic sign test';diag.append([x+dt,signrow(right)]);break
        updated=[]
        try:
            for s in states:
                q,R,Y=g.one(left,mid,right,dt,F,s['q'],s['R'],s['Y'])
                div=q[0]+right['II'][2]
                if not np.all(np.isfinite(q)) or min(abs(div))<3.e-5 or np.any(div*div[0]<=0):raise ArithmeticError('small or sign-changing moved angular form')
                data=spec.integ.row(right,R,q,Y,s['base'],F)
                updated.append((q,R,Y,data))
        except (ValueError,ArithmeticError,FloatingPointError) as bad:
            end_note=str(bad);break
        steps+=1;x+=dt;left=right;grid.append(x)
        for s,(q,R,Y,(raw,integrated,info)) in zip(states,updated):
            s.update(q=q,R=R,Y=Y,minimum_divisor=min(s['minimum_divisor'],float(np.min(abs(right['II'][2]+q[0])))))
            s['controls'].append(integrated);s['phase_error']=max(s['phase_error'],float(info['flux']))
        if steps%10==0:diag.append([x,signrow(right)])
    if steps==c['free_gc']['max_steps']:end_note='work limit reached before selected endpoint'
    result=dict(n=n,end=float(x),steps=steps,note=end_note,interface_reference=stored_interface_error,interval_diagnostics=diag,stages=[])
    if len(grid)<2:return result
    # Distinct angular and radial nodes. Include the true material interface
    # and points on both sides of each prescribed thin registration window.
    grid=np.array(grid)
    z=np.unique(np.r_[0.,x,np.linspace(0.,x,31),grid[:-1]+.391*np.diff(grid)])
    uh=TAU*(np.arange(n+81)+.473)/(n+81);old=src.read(z,uh)
    for s in states:
        Y=reconstruct(old,z,uh,F,grid,s,hard);data=g.report(np.stack((old,Y)));err=[]
        for j,b in enumerate(z):
            if j in (0,len(z)-1) or any(abs(b-g)<1.e-12 for g in anchor):
                err.append([float(b),g.report(np.stack((old[:,j:j+1],Y[:,j:j+1])))])
        hard_actual=hard.get(False,s['t'],np.array([0.]),uh)[:,0]
        data.update(t=s['t'],interface_maximum_by_jet=np.max(abs(Y[:,0]-hard_actual),axis=(1,2)).tolist(),sections=err,minimum_moved_divisor=s['minimum_divisor'],angular_flux_defect=s['phase_error'])
        data['controls']=spec.save_npz(a.out/f'free-material-relative-controls-{n}-{s["t"]}.npz',x=grid,u=u,C=np.asarray(s['controls']))
        data['field']=spec.save_npz(a.out/f'free-material-actual-{n}-{s["t"]}.npz',x=z,u=uh,W=Y)
        result['stages'].append(data)
    return result



def hull_width(points):
    from scipy.spatial import ConvexHull
    # Width is even in the direction. For an angular rectangle, use the
    # pair active at its center to bound every direction in that rectangle.
    # This gives an inexpensive complete-direction enclosure for the
    # numerical point table; physical input enclosures are a separate step.
    P=points[ConvexHull(points).vertices]
    far=0.
    for block in np.array_split(P, max(1,int(np.ceil(len(P)/150)))):
        far=max(far,float(np.sqrt(np.max(np.sum((block[:,None]-P[None])**2,axis=2)))))
    T,U=np.meshgrid((np.arange(8)+.5)*np.pi/16,(np.arange(32)+.5)*TAU/32,indexing='ij')
    centers=np.stack((T.ravel(),U.ravel()),axis=1);ht=np.pi/32;hu=TAU/64
    history=[];discarded_floor=np.inf;best=(np.inf,None,None)
    for level in range(12):
        floors=[];near=[]
        for block in np.array_split(centers,max(1,int(np.ceil(len(centers)/80)))):
            t,u=block.T
            n=np.stack((np.sin(t)*np.cos(u),np.sin(t)*np.sin(u),np.cos(t)),axis=1)
            q=P@n.T;ii,jj=q.argmax(axis=0),q.argmin(axis=0);diff=P[ii]-P[jj]
            w=np.sum(diff*n,axis=1);j=int(w.argmin())
            if w[j]<best[0]:best=float(w[j]),n[j].tolist(),[P[ii[j]].tolist(),P[jj[j]].tolist()]
            rad=np.hypot(ht,hu*np.sin(np.minimum(np.pi/2,t+ht)))
            floors.append(w-2*np.sin(rad/2)*np.linalg.norm(diff,axis=1))
        low=np.concatenate(floors);lo=min(discarded_floor,float(low.min()))
        history.append([level,len(centers),float(lo),best[0]])
        if best[0]-lo<.00015 or level==11:break
        pending=low<best[0]-.00014
        if not np.all(pending):discarded_floor=min(discarded_floor,float(low[~pending].min()))
        if not np.any(pending):break
        ht*=.5;hu*=.5
        centers=(centers[pending,None]+np.array([[-ht,-hu],[-ht,hu],[ht,-hu],[ht,hu]])[None]).reshape(-1,2)
        if len(centers)>160000:break
    return dict(minimum_width=[history[-1][2],best[0]],direction=best[1],active_pair=best[2],
                sampled_hull_vertices=len(P),sampled_diameter=far,angular_boxes=history)


def waist_diameter(hard):
    from fractions import Fraction
    from flint import arb,ctx
    ctx.prec=160;v=spec.cv.v;wide=hard.ref.wide
    X=v.hard_native(wide,0,960,Fraction(0))[0]
    cum=spec.cv.curve_lengths(wide);P=arb(float(cum.l[-1])).union(arb(float(cum.h[-1])))/(2*arb.pi())
    r=arb(31)/100;R=P+(P-r)*arb(263801)/495495
    # A single old antipodal pair is sufficient for the lower bound.
    d=X[:480]-X[480:];idx=int(np.argmax(np.linalg.norm(d.mid(),axis=1)))
    pair=[arb(float(d.l[idx,j])).union(arb(float(d.h[idx,j]))) for j in range(3)]
    distance=sum(q*q for q in pair).sqrt();delta=(distance-2*R)/2
    return dict(initial_diameter_pair=[idx,idx+480],initial_pair=str(distance),new_diameter=str(2*R),curve_hausdorff_lower=str(delta),perimeter_radius=str(P))


def hard_widths(a,c,hard):
    out=[];u=TAU*np.arange(192)/192
    s=hard.ref.grid[:24];x=(s-hard.end)/1.24
    theta=np.unique(np.r_[.00001,np.linspace(.01,.83,25)])
    y=1.+(theta[::-1]*-1+.83)*1.10/1.24
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as z:
        initial=z['W'][0]
    slab=np.max(abs(initial[:,:,1]))
    sym=lambda p:np.concatenate((p,p*np.array([1.,1.,-1.])))
    for t in c['free_gc']['times']:
        shoulder=hard.get(False,t,x,u)[0];cap=hard.get(True,t,y,u)[0].reshape(-1,3)
        low=np.r_[shoulder[0],cap];allpts=np.r_[shoulder.reshape(-1,3),cap]
        o=dict(t=t,initial_sampled_weak_width=float(2*slab),cap_and_waist=hull_width(sym(low)),
               with_complete_sampled_shoulder=hull_width(sym(allpts)))
        o['file']=spec.save_npz(a.out/f'unmarked-hard-spatial-points-{t}.npz',u=u,x=x,shoulder=shoulder,cap_theta=theta[::-1],cap=cap.reshape(-1,len(u),3))
        out.append(o)
    return out


def main(a,c):
    start=time.perf_counter();src=Native(original.Source(a,c));hard=arc.Hard(a,c);cfg=c['free_gc']
    u=TAU*(np.arange(193)+.239)/193;xs=np.array(cfg['scan'])
    raw=src.read(xs,u);layers=[g.geometric(raw[:,j]) for j in range(len(xs))]
    scan=[signrow(layer) for layer in layers];flags=np.array([valid(layer) for layer in layers])
    signed_sites=[]
    for x,layer in zip(xs,layers):
        K=layer['det']/np.linalg.det(layer['G']);N=layer['II'][2]
        ids=[int(np.argmin(K)),int(np.argmax(K)),int(np.argmin(abs(N)))]
        signed_sites.append(dict(x=float(x),angle=u[ids].tolist(),K=K[ids].tolist(),angular_form=N[ids].tolist()))
    stop=xs[np.flatnonzero(~flags)[0]-1] if flags[0] and not flags.all() else (xs[-1] if flags.all() else 0.)
    stop=min(stop,cfg['maximum_free_width'])
    out=dict(status='in progress',signed_sites=signed_sites,scan=[(float(i),z) for i,z in zip(xs,scan)],negative_prefix=float(stop),levels=[])
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    out['waist_diameter']=waist_diameter(hard);save()
    out['hard_widths']=hard_widths(a,c,hard);save()
    if stop>0:
        for n in cfg['angular_orders']:
            try:rec=stage(a,c,src,hard,n,stop,sorted(set([v for v in xs if v<=stop])))
            except ArithmeticError as error:rec=dict(n=n,error=str(error))
            out['levels'].append(rec);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
