"""Continue the true marked screw-cap velocity over physical space using a stopped inverse into the northern sphere."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
import r939_extend_the_equal_perimeter_waist_to_the_two_moving_screw_disks_by_an_ambient_flow_in_their_actual_material_tubes as source
import r939_measure_the_closed_sphere_after_transporting_both_true_pitched_caps_and_their_full_collars_over_the_changed_waist as reading


Jet=source.Jet
S=1.10


def down_step(t):
    return 1.-source.step(t)


def rounded_max(x,level,width):
    # Average the positive part against a symmetric C1 nonnegative density on [-width,width].
    d=x.x[0]-level;v=np.clip(d/width,-1.,1.)
    pos=np.where(d>=width,d,np.where(d<=-width,0.,width*(3/16+v/2+3*v*v/8-v**4/16)))
    first=np.where(d>=width,1.,np.where(d<=-width,0.,.5+.75*v-.25*v**3))
    second=np.where(abs(d)<width,.75*(1-v*v)/width,0.)
    return x.compose(level+pos,first,second)


def symmetric_stop(v,start,end):
    # Integral of a smooth cutoff agreeing exactly with the identity in the central interval.
    x=v.x[0];absolute=np.abs(x);d=end-start
    u=np.clip((absolute-start)/d,0.,1.)
    value=np.where(absolute<start,absolute,start+d*(u-u**4*(2.5+u*(-3.+u))))
    velocity=1.-u**3*(10.+u*(-15.+6*u))
    accel=-np.sign(x)*30*u*u*(1-u)**2/d
    return v.compose(np.sign(x)*value,velocity,accel)


class PhysicalFrame(source.ScrewFrame):
    def __init__(self,t,fit,order):
        super().__init__(t,fit,order)
        O,dO=source.rotation(2,t*fit['q'][10]);q=self.Q.copy()
        self.dQ=self.dQ@O+q@dO*fit['q'][10];self.Q=q@O
        h=self.h;dh=self.dh;l=self.p/S;dl=self.dp/S
        def integrands(eta):
            d=np.cos(eta)**2
            g=np.sqrt(1-l*l/d-h*h*(1-d));dg=(-l*dl/d-h*dh*(1-d))/g
            b=-l*g/(h*(d-l*l))
            db=-(dl*g+l*dg)/(h*(d-l*l))-b*(dh/h-2*l*dl/(d-l*l))
            return np.stack((S*g,b,S*dg,db),axis=-1)
        self.grid=np.linspace(-1.395,1.395,2*order+1)
        self.z,self.b,self.zt,self.bt=source.primitive(self.grid,integrands)
        self.K=self.z(self.grid)-self.p*self.h*self.b(self.grid)
        self.start=float(self.z(1.013)-self.p*self.h*self.b(1.013))
        self.end=float(self.z(1.18)-self.p*self.h*self.b(1.18))
        if not(self.end>self.start>0) or np.min(np.diff(self.K))<=0:raise ArithmeticError('Invalid stopped inverse')
        unit=[Jet.constant(np.array([x])) for x in (0.,0.,1.)]
        e,v=self.angles(source.rotate(self.Q,unit));z,d=self.local(unit,e,v,Jet.constant(np.array([0.])))
        self.pole=np.array([x.x[0,0] for x in z]);self.dpole=np.array([x.x[0,0] for x in d])

    def material_foot(self,W):
        f=[x+y for x,y in zip(source.rotate(self.O.T,[Jet(W[:,:,i])-self.P[i] for i in range(3)]),self.pole)]
        f[2]=f[2]+self.r0
        # At true retained points, the denominator is modified only when |f_y|<.25.
        # The hard set then lies on the upper branch of the same circular cylinder.
        small=down_step((f[1]*f[1]-.10**2)/(.25**2-.10**2))
        z=f[2]+small*(rounded_max(f[2],.14,.020)-f[2])
        az=source.argument(f[1],z)
        k=symmetric_stop(f[0]-self.p*self.h*az,self.start,self.end)
        g=k.x[0];eta=np.interp(g,self.K,self.grid);p=self.p*self.h
        for _ in range(3):
            eta-=(self.z(eta)-p*self.b(eta)-g)/(self.z(eta,1)-p*self.b(eta,1))
        d=self.z(eta,1)-p*self.b(eta,1);dd=self.z(eta,2)-p*self.b(eta,2)
        e=k.compose(eta,1/d,-dd/d**3);v=self.h*(az-source.compose_fun(self.b,e))
        se,ce=e.sincos();sv,cv=v.sincos()
        U=source.rotate(self.Q.T,[ce*sv,-se,ce*cv])
        # This last stop contains the entire retained material cap in its identity region.
        U[2]=rounded_max(U[2],.48,.05)
        length=sum(y*y for y in U).sqrt()
        return [y/length for y in U]

    def rate(self,W):
        Y=[Jet(W[:,:,j]) for j in range(3)];u=self.material_foot(W)
        e,v=self.angles(source.rotate(self.Q,u))
        p,dp=self.local(u,e,v,Jet.constant(np.zeros(W.shape[1])))
        world=[a+b for a,b in zip(source.rotate(self.O,[s-c for s,c in zip(p,self.pole)]),self.P)]
        dt=source.rotate(self.dO,[s-c for s,c in zip(p,self.pole)])
        dw=source.rotate(self.O,[s-c for s,c in zip(dp,self.dpole)])
        omega=source.rotate(self.dO@self.O.T,[y-x for y,x in zip(Y,world)])
        weight=source.step((Y[2]-.020)/(.595-.020))*source.step((16.-sum(y*y for y in Y))/7.)
        return np.stack([(weight*(a+b+c+d)).x for a,b,c,d in zip(dt,dw,omega,self.dP)],axis=2)


class Motion:
    def __init__(self,fit,order):
        self.fit=fit;self.order=order;self.cache={}

    def frame(self,t):
        t=float(t)
        if t not in self.cache:
            self.cache[t]=PhysicalFrame(t,self.fit,self.order)
            if len(self.cache)>350:self.cache.pop(next(iter(self.cache)))
        return self.cache[t]

    def apply(self,W,t,tol):
        W=W.copy();idx=np.flatnonzero(W[0,:,2]>.020)
        p=W[:,idx].copy()
        if len(idx)==0:return W,0
        def rhs(s,v):return self.frame(s).rate(v.reshape(p.shape)).ravel()
        sol=solve_ivp(rhs,(0.,t),p.ravel(),method='DOP853',max_step=.125,rtol=tol,atol=.025*tol)
        if not sol.success:raise ArithmeticError(sol.message)
        W[:,idx]=sol.y[:,-1].reshape(p.shape)
        return W,sol.nfev


def checks(m):
    # Test the full spinning cap at three times, including the original genuine chart.
    u=np.arange(1,84)*.89;ang=np.linspace(.002,.832,len(u))
    a=[Jet.constant(z) for z in (np.sin(ang)*np.sin(u),-np.sin(ang)*np.cos(u),np.cos(ang))]
    d=Jet.constant(np.zeros(len(u)));errs=[];fd=[]
    for t in (0.,.437,1.):
        frame=m.frame(t);W=frame.push(a,d);U=frame.material_foot(W)
        errs.append(max(np.max(abs(x.x[0]-y.x[0])) for x,y in zip(U,a)))
        if t==.437:
            h=3.e-5
            v=(m.frame(t+h).push(a,d)[0]-m.frame(t-h).push(a,d)[0])/(2*h)
            fd.append(float(np.max(abs(v-frame.rate(W)[0]))))
            W[1]=[.11,-.17,.08];W[2]=[-.08,.09,.14]
            W[0,:,2]-=.30
            F=frame.rate(W)
            def value(i,j):
                g=W.copy();g[0]=W[0]+i*W[1]+j*W[2];return frame.rate(g)[0]
            fd.append(float(np.max(abs((value(h,0)-value(-h,0))/(2*h)-F[1]))))
            h=.00018
            fd.append(float(np.max(abs((value(h,h)-value(-h,h)-value(h,-h)+value(-h,-h))/(4*h*h)-F[4]))))
    if max(errs)>1.e-8 or max(fd[:2])>1.e-5 or fd[2]>.015:raise ArithmeticError(('Real stopped-foot velocity mismatch',errs,fd))
    return dict(complete_cap_inverse=errs,velocity_and_spatial_jet_fd=fd)


def main(a,c):
    tic=time.perf_counter();out=a.out;result=dict(fields=[],status='true ambient velocity')
    def save():
        result['seconds']=time.perf_counter()-tic;(out/'summary.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    check=Motion(c['fit'],92);result['checks']=checks(check);save()
    for item in c['layouts']:
        name=item['name'];motion=Motion(c['fit'],item['order'])
        with np.load(a.input/name/'reference.npz') as ar:
            W,x,u=ar['W'],ar['x'],ar['u']
        keep=np.arange(W.shape[2])[::item['angular_stride']];W=W[:,:,keep]
        p=W.reshape(6,-1,3);D=p[1:3].transpose(1,0,2);ref=D@D.transpose(0,2,1)
        waist=np.repeat(x<=x[1]+1.e-9,len(keep));cap=np.repeat(x>=1.,len(keep))
        for t in (.5,1.):
            with np.load(a.input/name/('waist-'+str(t)+'.npz')) as f:
                P=f['W'][:,:,keep].reshape(6,-1,3)
            Y,calls=motion.apply(P,t,item['tol']);raw=reading.measure(Y,ref,waist,cap)
            if t==1.:Y=reading.compression(Y,1.36,1.42)
            actual=reading.measure(Y,ref,waist,cap);fp=out/f'{name}-world-foot-spin-{t}.npz'
            np.savez_compressed(fp,W=Y.reshape(W.shape),u=u[keep],x=x)
            rec=dict(layout=name,t=t,rhs=calls,actual=actual,raw=raw,saved=[fp.name,fp.stat().st_size,hashlib.sha256(fp.read_bytes()).hexdigest()])
            for k in ('worst_bend_point','worst_stretch_point'):
                i,j=np.unravel_index(actual[k],(len(x),len(keep)));rec[k]=[float(x[i]),float(u[keep[j]]),float(Y[0,actual[k],2])]
            result['fields'].append(rec);save()
    result['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
