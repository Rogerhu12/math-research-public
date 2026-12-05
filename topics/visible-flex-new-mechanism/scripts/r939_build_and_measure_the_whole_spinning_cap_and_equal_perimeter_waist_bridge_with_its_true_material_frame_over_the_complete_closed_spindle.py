"""Transport one complete clean sphere between its genuinely different waist and its spinning pitched caps."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import ctx
import r939_extend_the_equal_perimeter_waist_to_the_two_moving_screw_disks_by_an_ambient_flow_in_their_actual_material_tubes as flow
import r939_measure_the_closed_sphere_after_transporting_both_true_pitched_caps_and_their_full_collars_over_the_changed_waist as reading
import r939_enclose_the_two_moving_screw_caps_and_their_rolling_centers_at_every_time_of_the_new_equal_perimeter_waist_motion as hard

Jet=flow.Jet
S=1.10
TAU=2*np.pi


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def variables(values,which):
    a=Jet.constant(values);a.x[which]=1.;return a


def vectors(W):
    return [Jet(W[:,:,j]) for j in range(3)]


def pack(a):
    return np.stack([v.x for v in a],axis=-1)


def rotate(M,X):
    return flow.rotate(M,X)


def mean_speed_ramp(t,eps):
    # Integrate a nonnegative quintic speed ramp at both ends. The interior is linear.
    v=t.x[0];s=np.clip(v/eps,0.,1.);q=np.clip((1-v)/eps,0.,1.)
    def integral(w):return w**4*(2.5+w*(-3+w))
    def step(w):return w**3*(10+w*(-15+6*w))
    z=np.where(v<eps,eps*integral(s),
               np.where(v>1-eps,1-eps-eps*integral(q),v-.5*eps))/(1-eps)
    d=step(s)*step(q)/(1-eps)
    dd=30*(s*s*(1-s)**2-q*q*(1-q)**2)/(eps*(1-eps))
    return t.compose(z,d,dd)


def stopped_alpha(x):
    # True cap chart on the entire marked cap and on an adjacent open strip.
    # Traversing the free annulus only increases the donor angle by at most .035.
    v=(1-x)*(1.24/S);lo=.003;hi=.067
    q=np.clip((v.x[0]-lo)/(hi-lo),0.,1.)
    y=np.where(v.x[0]<lo,v.x[0],lo+(hi-lo)*(q-q**4*(2.5+q*(-3+q))))
    f=1-q**3*(10+q*(-15+6*q))
    ff=-30*q*q*(1-q)**2/(hi-lo)
    return .83+v.compose(y,f,ff)


class MovingDisk:
    def __init__(self,t,fit,order):
        q=fit['q'];self.h=.69+t*(fit['h']-.69);self.ell=t*fit['pitch']/S
        self.spin=t*q[10];self.P=(1-t)*np.array([0.,0.,1.44])+t*np.array(q[:3])
        u,v=t*np.array(q[8:10]);M=np.array([[0.,-u,0.],[u,0.,v],[0.,-v,0.]])
        Q=np.eye(3)+M+M@M/(1+np.sqrt(1-u*u-v*v))
        self.Q=Q@flow.rotation(2,self.spin)[0]
        self.O=flow.rotation(0,t*q[4])[0]@flow.rotation(1,t*q[3])[0]@flow.rotation(2,t*q[5])[0]
        n,w=np.polynomial.legendre.leggauss(order);self.nodes=(n+1)/2;self.weights=w/2
        vals=[Jet.constant(np.array([p])) for p in (0.,0.,1.)]
        self.origin=np.array([p.x[0,0] for p in self.chart(vals,[])[0]])

    def coefficients(self,eta):
        sin,cos=eta.sincos();d=cos*cos;root=(d-self.ell**2).sqrt()
        r=S*self.h*root
        dr=-S*self.h*sin*cos/root
        g=(1-self.ell**2*Jet.constant(np.ones_like(d.x[0]))/d-self.h**2*sin*sin).sqrt()
        return r,dr,S*g,(-self.ell/self.h)*g/(d-self.ell**2)

    def chart(self,unit,bases):
        n=rotate(self.Q,unit);e,v=flow.ScrewFrame.angles(n)
        se,ce=e.sincos();sv,cv=v.sincos()
        r,dr,zp,bp=self.coefficients(e);az=v/self.h;z=S*self.ell*v
        for x,w in zip(self.nodes,self.weights):
            _,_,zz,bb=self.coefficients(e*x);z=z+w*e*zz;az=az+w*e*bb
        sa,ca=az.sincos()
        Y=[z,r*sa,r*ca];basis=[]
        for b in bases:
            b=rotate(self.Q,b)
            de=-b[1]/ce;dv=(cv*b[0]-sv*b[2])/ce
            da=dv/self.h+bp*de
            V=[zp*de+S*self.ell*dv,dr*de*sa+r*ca*da,dr*de*ca-r*sa*da]
            basis.append(rotate(self.O,[x/S for x in V]))
        return Y,basis

    def material(self,alpha,u):
        sa,ca=alpha.sincos();su,cu=u.sincos();zero=0.*u
        unit=[sa*su,-sa*cu,ca]
        Y,E=self.chart(unit,[[ca*su,-ca*cu,-sa],[cu,su,zero]])
        X=rotate(self.O,[v-p for v,p in zip(Y,self.origin)])
        return [v+p for v,p in zip(X,self.P)],E+[cross(*E)]


def relative_frame(old,new,G):
    components=[dot(e,G) for e in old]
    return [sum(v*frame[j] for v,frame in zip(components,new)) for j in range(3)]


def stage(W,other,x,u,base,moving):
    nr,n=W.shape[1:3];xmesh,umesh=np.meshgrid(x,u,indexing='ij')
    xs=variables(xmesh.ravel(),1);us=variables(umesh.ravel(),2)
    pos=vectors(W.reshape(6,-1,3));alpha=stopped_alpha(xs)
    old,e0=base.material(alpha,us);new,e1=moving.material(alpha,us)
    residual=relative_frame(e0,e1,[v-p for v,p in zip(pos,old)])
    top=[v+p for v,p in zip(new,residual)]
    # The two true equal-perimeter waist curves are in constant-height planes.
    # Translating each old material meridian by its own genuine waist change fixes
    # the Euclidean two-jet on the whole straight central strip.
    displacement=other[:,0]-W[:,0]
    ds=np.zeros((6,nr,n,3))
    for k in (0,2,5):ds[k]=displacement[k][None]
    lower=[a+b for a,b in zip(pos,vectors(ds.reshape(6,-1,3)))]
    return pos,lower,top,xs


def main(a,c):
    tic=time.perf_counter();ctx.prec=144;fit=c['fit'];out=a.out
    result=dict(status='all-time hardware',fields=[],fit=fit)
    def save():
        result['seconds']=time.perf_counter()-tic
        (out/'summary.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    save()
    hd=out/'full-time-hard';hd.mkdir(exist_ok=True)
    hard.main(SimpleNamespace(out=hd),dict(whole_pitched_motion={**c['full_hard'],'fit':fit}))
    result['all_time_hard']=json.loads((hd/'summary.json').read_text());save()
    for layout in c['layouts']:
        name=layout['name']
        with np.load(a.input/name/'reference.npz') as ar:
            W,x,u=ar['W'],ar['x'],ar['u']
        base=MovingDisk(0.,fit,layout['quad']);p=W.reshape(6,-1,3);tangent=p[1:3].transpose(1,0,2)
        ref=tangent@tangent.transpose(0,2,1)
        waist=np.broadcast_to((x<=x[1]+1.e-8)[:,None],W.shape[1:3]).ravel()
        cap=np.broadcast_to((x>=1.)[:,None],W.shape[1:3]).ravel()
        for t in (.5,1.):
            with np.load(a.input/name/('waist-'+str(t)+'.npz')) as ar:wa=ar['W']
            moving=MovingDisk(t,fit,layout['quad'])
            pos,left,right,X=stage(W,wa,x,u,base,moving)
            for mode,v in enumerate(c['blends']):
                coordinate=(1-v[0])*(pos[2]-.022)/(.945-.022)+v[0]*(X-x[1]-.004)/(.985-x[1]-.004)
                weight=mean_speed_ramp(coordinate,v[1]);Y=pack([l+weight*(r-l) for r,l in zip(right,left)])
                # Restrict to the genuine cap, where both the height and material
                # blend already reach one. The endpoint norm cap is a separate map.
                raw=reading.measure(Y,ref,waist,cap)
                if t==1.:Y=reading.compression(Y,1.36,1.42)
                row=reading.measure(Y,ref,waist,cap)
                record=dict(layout=name,t=t,mode=mode,raw=raw,actual=row,cap_whole_weight_min=float(np.min(weight.x[0][cap])),
                            equator_whole_weight_max=float(np.max(weight.x[0][waist])))
                for k in ('worst_bend_point','worst_stretch_point'):
                    i,j=np.unravel_index(row[k],(len(x),len(u)))
                    record[k]=[float(x[i]),float(u[j]),float(Y[0,row[k],2])]
                if mode in c['save_modes']:
                    fp=out/f'{name}-global-frame-bridge-{t}-{mode}.npz'
                    np.savez_compressed(fp,W=Y.reshape(W.shape),x=x,u=u)
                    record['saved']=[fp.name,fp.stat().st_size,hashlib.sha256(fp.read_bytes()).hexdigest()]
                result['fields'].append(record);save()
    result['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
