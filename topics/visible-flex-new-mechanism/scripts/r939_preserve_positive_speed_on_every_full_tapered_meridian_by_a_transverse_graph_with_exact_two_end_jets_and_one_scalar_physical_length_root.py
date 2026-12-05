"""Use a strictly positive longitudinal projection for each material meridian between the real hard rims."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly

import r939_close_the_full_cartesian_meridians_at_both_real_tapered_rims_by_one_convex_tangent_translation_and_recover_all_six_material_derivatives as arc
import r939_recover_the_exactly_shared_initial_spindle_with_both_open_material_donors_and_its_full_free_orbit_two_jet as source

spec=arc.spec
dot=lambda x,y:np.sum(x*y,axis=-1)
unit=lambda x:x/np.maximum(np.linalg.norm(x,axis=-1),1.e-14)[...,None]


def choose_axis(d,T0,T1):
    v=np.stack((d,T0,T1));directions=[]
    for i in range(7):
        for j in range(7-i):
            k=6-i-j;directions.append(unit(i*d+j*T0+k*T1))
    A=np.stack(directions);a=np.einsum('quj,kuj->quk',A,v)
    soft=-.023*np.log(np.exp(-a/.023).sum(axis=2))
    weights=np.exp((soft-soft.max(axis=0))/.018)
    return unit(np.einsum('qu,quj->uj',weights,A))


def ramp(x,w):
    t=np.clip(x/w,0.,1.);k=(1-t)**3*(1+3*t);kd=-12*t*(1-t)**2/w
    q=w*t*(1-t)**3;qd=(1-t)**2*(1-4*t)
    I=w*(t-2*t**3+2*t**4-.6*t**5);J=w*w*(t*t/2-t**3+.75*t**4-.2*t**5)
    return k,kd,q,qd,I,J


class Sweep:
    def __init__(self,A,Z,mid,width,phi):
        D=Z[0]-A[0];d=unit(D);a,b=unit(A[1]),unit(Z[1]);e=choose_axis(d,a,b)
        self.D=D;self.A=A[0];self.e=e;self.advance=dot(D,e)
        self.observed=dict(chord_tangents=[float(dot(d,a).min()),float(dot(d,b).min())],
            axial_cos=[float(dot(e,d).min()),float(dot(e,a).min()),float(dot(e,b).min())])
        if min(self.observed['axial_cos'])<.012:raise ValueError('No uniformly positive ordinate for these actual meridians')
        def jet(P):
            rate=dot(P[1],e)/self.advance;acc=dot(P[3],e)/self.advance
            slope=P[1]/rate[:,None]-D
            bend=(P[3]-(D+slope)*acc[:,None])/(rate*rate)[:,None]
            return slope,bend
        self.p,self.k=jet(A);self.q,self.m=jet(Z);self.w=width
        self.mean=-(.4*width*(self.p+self.q)+.05*width**2*(self.k-self.m))/(1-.8*width)
        N=unit(np.cross(A[2],A[1]));rad=unit(mid-(A[0]+Z[0])/2)
        h=N-.35*rad;h-=dot(e,h)[:,None]*e
        self.observed['transverse_normal']=float(np.linalg.norm(h,axis=1).min())
        h=unit(h);self.axis=np.cos(phi)*h+np.sin(phi)*np.cross(e,h)

    def at(self,t):
        # t may be an x by u array or a subquadrature by x by u array.
        w=self.w;L=ramp(t,w);R=ramp(1-t,w)
        p=self.p-self.mean;q=self.q-self.mean
        co=lambda x:x[...,None]
        V=self.D+self.mean+co(L[0])*p+co(R[0])*q+co(L[2])*self.k-co(R[2])*self.m
        F=co(t)*(self.D+self.mean)+co(L[4])*p+co(.4*w-R[4])*q+co(L[5])*self.k-co(.05*w*w-R[5])*self.m
        A=co(L[1])*p-co(R[1])*q+co(L[3])*self.k+co(R[3])*self.m
        f=.5*np.sin(2*np.pi*t)-.25*np.sin(4*np.pi*t)
        fd=np.pi*(np.cos(2*np.pi*t)-np.cos(4*np.pi*t))
        integ=(1-np.cos(2*np.pi*t))/(4*np.pi)-(1-np.cos(4*np.pi*t))/(16*np.pi)
        return self.A+F,V,A,co(integ)*self.axis,co(f)*self.axis,co(fd)*self.axis


class Graph(arc.Actual):
    def __init__(self,hard,t,grid,u,R,side,phi,order):
        self.hard=hard;self.t=t;self.u=u
        A=hard.get(False,t,np.array([0.]),u)[:,0];Z=hard.get(True,t,np.array([1.]),u)[:,0]
        original=arc.Directions(R,A,Z,0.)
        nodes,weights=np.polynomial.legendre.leggauss(order);n=(nodes+1)/2;w=weights/2
        ds=np.diff(grid)
        xx=(grid[:-1,None]+ds[:,None]*n).ravel()
        v=original.at(xx)[0].reshape(len(ds),order,len(u))
        length=np.r_[np.zeros((1,len(u))),np.cumsum(np.einsum('x,xu->xu',ds,np.einsum('k,xku->xu',w,v)),axis=0)]
        target=length[-1];flat=grid[:,None]
        # Select one width for the full physical circle. This selection
        # leaves a single smooth angle-dependent field within the chosen case.
        for width in side:
            curve=Sweep(A,Z,R(.5),width,phi)
            h=np.unique(np.r_[np.linspace(0,1,161),width,1.-width])
            rr=np.diff(h);gx=h[:-1,None]+rr[:,None]*n;wt=(rr[:,None]*w).ravel()
            V=curve.at(gx.ravel()[:,None]);v0,dv=V[1],V[4]
            def L(a):return wt@np.linalg.norm(v0+dv*a[...,None],axis=-1)
            baseline=L(np.zeros(len(u)))
            if np.min(target-baseline)>2.e-5:break
        self.stats=dict(width=float(width),minimum_baseline_margin=float(np.min(target-baseline)),**curve.observed)
        self.valid=self.stats['minimum_baseline_margin']>2.e-5
        if not self.valid:return
        lo=np.zeros(len(u));hi=np.ones(len(u))
        for _ in range(14):
            bad=L(hi)<target
            if not np.any(bad):break
            hi[bad]*=2
        if np.any(L(hi)<target):raise ValueError('Unbracketed longitudinal length')
        for _ in range(46):
            c=(lo+hi)/2;test=L(c)<target;lo=np.where(test,c,lo);hi=np.where(test,hi,c)
        a=(lo+hi)/2
        V=v0+dv*a[...,None]
        speed=np.linalg.norm(V,axis=-1);der=wt@(dot(V,dv)/speed)
        line=rr[:,None]*np.einsum('k,xku->xu',w,speed.reshape(len(rr),order,len(u)))
        cum=np.r_[np.zeros((1,len(u))),np.cumsum(line,axis=0)]
        place=np.stack([np.searchsorted(cum[:,j],length[:,j],side='right')-1 for j in range(len(u))],axis=1)
        place=np.clip(place,0,len(rr)-1);j=np.arange(len(u))[None,:]
        low=h[place];high=h[place+1];defect=length-cum[place,j]
        z=low+rr[place]*np.clip(defect/line[place,j],0.,1.)
        def distance(z):
            sample=low[None]+(z-low)[None]*n[:,None,None]
            Q=curve.at(sample)
            return (z-low)*np.einsum('k,kxu->xu',w,np.linalg.norm(Q[1]+Q[4]*a[:,None],axis=-1))
        for _ in range(6):
            D=curve.at(z);s=np.linalg.norm(D[1]+D[4]*a[:,None],axis=-1)
            z=np.clip(z-(distance(z)-defect)/s,low,high)
        X,Q,K,P,F,Fd=curve.at(z);X+=P*a[:,None];Q+=F*a[:,None];K+=Fd*a[:,None]
        sd=np.linalg.norm(Q,axis=-1);st=dot(Q,K)/sd
        v,vx=original.at(grid)[:2];zx=v/sd;zxx=(vx-st*zx*zx)/sd
        T=Q*zx[...,None];TT=K*(zx*zx)[...,None]+Q*zxx[...,None]
        X[0]=A[0];X[-1]=Z[0];T[0]=A[1];T[-1]=Z[1];TT[0]=A[3];TT[-1]=Z[3]
        self.P=arc.poly(grid,np.stack((X,T,TT)))
        self.stats.update(length_residual=float(abs(L(a)-target).max()),inverse_residual=float(abs(distance(z)-defect).max()),
            min_speed=float(sd.min()),min_length_derivative=float(der.min()),amplitude=[float(a.min()),float(a.max())],
            min_axial_advance=float(curve.advance.min()))


def mixed_reference(hard,worlds,u):
    sources={}
    worst=0.
    for x,us,W in worlds:
        pick=(x>1.e-12)&(x<1.-1.e-12)
        v=arc.project(W[[0,1,3]][:,pick],us,u)[[0,1,3]]
        for j,t in enumerate(x[pick]):
            if float(t) in sources:worst=max(worst,float(np.max(abs(sources[float(t)]-v[:,j]))))
            sources[float(t)]=v[:,j]
    sources[0.]=hard.get(False,0.,np.array([0.]),u)[[0,1,3],0]
    sources[1.]=hard.get(True,0.,np.array([1.]),u)[[0,1,3],0]
    knots=np.array(sorted(sources));R=arc.poly(knots,np.stack([sources[t] for t in knots],axis=1))
    return knots,R,worst


def full(X,W,xx,us):
    q=arc.base.two_ball_measure(W,X,xx,us)
    T=X[1:3].transpose(1,2,0,3);n=unit(np.cross(X[2],X[1]))
    c=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    h=np.einsum('kxui,xui->xuk',X[3:],n)[:,:,[0,1,1,2]].reshape(len(xx),len(us),2,2)
    vals=np.linalg.eigvalsh(c@h@c.swapaxes(-1,-2))
    im=np.unravel_index(abs(vals).argmax(),vals.shape)
    err=np.sum(X[1]**2,axis=-1)/np.sum(W[1]**2,axis=-1)-1
    q.update(curvature_site=[xx[im[0]],us[im[1]],float(vals[im])],radial_error=float(abs(err).max()))
    return q


def main(a,c):
    start=time.perf_counter();cfg=c['sweep'];hard=arc.Hard(a,c);worlds=[]
    for k in (0,1):
        with np.load(a.input/'saved_reference'/f'clean-reference-{k}.npz') as z:worlds.append((z['x'],z['u'],spec.warp(z['W'])))
    native=source.Source(a,c);extra=native.grid(41,109,.36719)
    valid=(extra[0]>1.e-12)&(extra[0]<1-1.e-12)
    third=(extra[0],extra[1],spec.warp(extra[2]))
    ii,uu=np.meshgrid(extra[0][valid],extra[1],indexing='ij')
    u=arc.TAU*(np.arange(cfg['angles'])+.131)/cfg['angles']
    knots,R,worst=mixed_reference(hard,worlds,u)
    grid=np.unique(np.r_[knots,np.linspace(0.,1.,161)]);grid=grid[np.r_[True,np.diff(grid)>1.e-11]]
    def mark_reference():
        z=arc.project(np.stack([R(extra[0][valid],j) for j in range(3)]),u,extra[1])
        return np.max(abs(z-third[2][:,valid]),axis=(1,2,3)).tolist()
    out=dict(status='in progress',stages=[],source_replay=mark_reference(),source_overlap=worst,
             independent=spec.save_npz(a.out/'new-independent-initial-physical-field.npz',x=third[0],u=third[1],W=third[2]))
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    for t in cfg['times']:
        opts=[];best=None
        for phi in cfg['phases']:
            try:obj=Graph(hard,t,grid,u,R,cfg['widths'],phi,cfg['order'])
            except ValueError as failure:
                opts.append(dict(phi=phi,unavailable=str(failure)));continue
            o=dict(phi=phi,stats=obj.stats,fields=[]);opts.append(o)
            if not obj.valid:continue
            for k,(xx,us,W) in enumerate(worlds):
                Y=obj.eval(xx,us);d=full(Y,W,xx,us)
                d['file']=spec.save_npz(a.out/f'new-monotone-physical-{t}-{phi}-{k}.npz',x=xx,u=us,W=Y)
                o['fields'].append(d)
            metric=max(max(abs(np.log(z['mu']))) for z in o['fields'])
            bend=max(max(abs(np.asarray(z['principal']))) for z in o['fields'])
            score=metric+1.8*np.log1p(max(0.,bend*.29628-1))
            o['score']=float(score)
            if best is None or score<best[0]:best=(score,phi,obj)
        rec=dict(t=t,options=opts)
        if best is not None:
            _,phi,obj=best;Y=obj.eval(third[0],third[1]);q=full(Y,third[2],third[0],third[1])
            q['file']=spec.save_npz(a.out/f'wholly-independent-monotone-physical-{t}.npz',x=third[0],u=third[1],W=Y)
            rec.update(best_phase=phi,independent=q,polynomial=spec.save_npz(a.out/f'winning-monotone-meridians-{t}.npz',c=obj.P.c,x=grid,u=u))
        out['stages'].append(rec);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
