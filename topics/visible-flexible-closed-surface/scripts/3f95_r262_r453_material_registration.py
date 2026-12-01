"""Optimize periodic material coordinates on the actual R453 image family."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def emit(stage, **data):
    print(json.dumps(dict(stage=stage,**data),allow_nan=False),flush=True)


def digest(c):
    return sha256(np.ascontiguousarray(c,dtype='<f8').tobytes()).hexdigest()


def curve_bounds(chart):
    return (Q(0),Q(5,6)) if chart==1 else (Q(1,6),Q(1)) if chart==4 else (Q(0),Q(1))


class Coordinates:
    def __init__(self, spans,modes,degree):
        if spans<2 or modes<1 or degree<1:
            raise ValueError('expected nonconstant chart, angle and time spaces')
        self.spans,self.modes,self.degree=spans,modes,degree
        self.knots=[Q(0)]*5+[Q(i,spans) for i in range(spans+1)]+[Q(1)]*5
        n=len(self.knots)-6
        self.spline=BSpline(np.asarray(self.knots,float),np.eye(n)[:,3:-3],5,extrapolate=False)
        self.shape=(degree,n-6,2*modes+2)
        self.ks=np.arange(1,modes+1)
    def features(self,j,x,u,h,endpoint):
        # Slots encode a meridional shift a(x,h), followed by all angular
        # Fourier coordinates of a longitude shift b(x,u,h).
        lo,hi=map(float,curve_bounds(j))
        y=(x-lo)/(hi-lo)
        nr=self.shape[1]
        R,Rx=(self.spline(y),self.spline(y,1)/(hi-lo)) if 0<y<1 else (np.zeros(nr),np.zeros(nr))
        time=np.polynomial.legendre.legvander(2*h/endpoint-1,self.degree)[0,1:]-(-1.)**np.arange(1,self.degree+1)
        q=np.outer(time,R);qx=np.outer(time,Rx)
        angle=(u-h)[:,None]*self.ks
        F=np.column_stack([np.ones(len(u)),np.cos(angle),np.sin(angle)])
        Fu=np.column_stack([np.zeros(len(u)),-np.sin(angle)*self.ks,np.cos(angle)*self.ks])
        out=np.zeros((5,len(u),*self.shape))
        out[0,:,:,:,0]=q
        out[1,:,:,:,1:]=q[None,:,:,None]*F[:,None,None,:]
        out[2,:,:,:,0]=qx
        out[3,:,:,:,1:]=qx[None,:,:,None]*F[:,None,None,:]
        out[4,:,:,:,1:]=q[None,:,:,None]*Fu[:,None,None,:]
        return out.reshape(5,len(u),-1)
    def differential_bounds(self, controls):
        margins=[]
        for j,c in enumerate(controls):
            data=np.full((self.degree,self.spans+5,2*self.modes+2),Q(0),dtype=object)
            data[:,3:-3]=np.vectorize(Q.from_float,otypes=[object])(c)
            width=curve_bounds(j)[1]-curve_bounds(j)[0]
            radial=Q(0);angular=Q(0)
            for layer in data:
                radial+=2*max(abs(5*(layer[i+1,0]-layer[i,0])/(self.knots[i+6]-self.knots[i+1])/width)
                              for i in range(len(layer)-1))
                angular+=2*max(sum((k*(abs(row[1+k])+abs(row[1+self.modes+k]))
                                     for k in range(1,self.modes+1)),Q()) for row in layer)
            margins.append([radial,angular])
        return max(row[0] for row in margins),max(row[1] for row in margins)


def dot(a,b):
    return np.einsum('uv,uv->u',a,b)


def pullback(E,F,G,A,B,C):
    return np.stack((E*A*A+2*F*A*B+G*B*B,(F*A+G*B)*C,G*C*C),axis=1)


def pullback_data(y,A,B,C,derivatives):
    v,u,xx,xu,uu=y[1:,0]
    E,F,G=dot(v,v),dot(v,u),dot(u,u)
    ig=pullback(E,F,G,A,B,C)
    if not derivatives:
        return ig,None
    dX=pullback(2*dot(v,xx),dot(xx,u)+dot(v,xu),2*dot(u,xu),A,B,C)
    dU=pullback(2*dot(v,xu),dot(xu,u)+dot(v,uu),2*dot(u,uu),A,B,C)
    zero=np.zeros_like(E);mixed=F*A+G*B
    dAX=np.column_stack((2*(E*A+F*B),F*C,zero))
    dBX=np.column_stack((2*mixed,G*C,zero))
    dBU=np.column_stack((zero,mixed,2*G*C))
    return ig,(dX,dU,dAX,dBX,dBU)


def derivative_fixture(family,basis):
    n=int(np.prod(basis.shape))
    ix=np.arange(n)
    c=((ix*19+7)%67-33)*2.**-18
    d=((ix*7+17)%43-21)*2.**-8
    absolute=0.;relative=0.
    for j in range(6):
        u=np.linspace(.123,6.219,19);x=.413;h=family.space.time_endpoint*.37
        Z=basis.features(j,x,u,h,family.space.time_endpoint)
        def at(v,derivatives):
            a,b,ax,bx,bu=Z@v
            jets=family.six(j,[x+a[0]],u+b,h)
            return pullback_data(jets,1+ax,bx,1+bu,derivatives)
        val,partials=at(c,True)
        exact=np.einsum('tug,tu->ug',np.stack(partials),Z@d)
        delta=2.**-16
        fd=(at(c+delta*d,False)[0]-at(c-delta*d,False)[0])/(2*delta)
        err=float(np.max(abs(fd-exact))); absolute=max(absolute,err)
        relative=max(relative,err/max(1.,float(np.max(abs(exact)))))
    if relative>1e-6:
        raise ArithmeticError(('material pullback directional derivative',relative))
    return dict(components=6*19*3,absolute=absolute,scaled=relative)


class Observation:
    def __init__(self, family, basis, size, angles, phases, staggered):
        self.family,self.basis=family,basis
        self.times=np.linspace(0,family.space.time_endpoint,phases)
        regular=2*np.pi*(np.arange(angles)+(.31 if staggered else 0))/angles
        self.u=np.unique(np.mod(np.r_[regular,getattr(family,'material_angular_nodes',())],2*np.pi))
        marked_radii=getattr(family,'material_radial_nodes',{})
        self.x=[];self.reference=[]
        for j in range(6):
            x=np.r_[0.,(np.arange(size)+(.731 if staggered else .5))/size,1.,float(curve_bounds(j)[0]),float(curve_bounds(j)[1])]
            if j in (0,5):
                cluster=np.r_[.18,.195,.203125,.204,.21,.225,.25,.49,.515,.54]
                x=np.r_[x,cluster if j==5 else 1-cluster]
            if j in (1,4):
                x=np.r_[x,(1.12-1.01)/.12 if j==1 else .01/.12]
            x=np.unique(np.r_[x,marked_radii.get(j,())]);self.x.append(x)
            y=family.original.six(j,x,self.u)
            ref=np.swapaxes(y[1:3],0,2).transpose(1,0,2,3)
            self.reference.append(ref@np.swapaxes(ref,-1,-2))
    def evaluate(self,c,jac=False,peak_scale=1.0):
        high=0.;worst=None;immutable=0.;systems=[]
        for j in range(6):
            n=int(np.prod(self.basis.shape));normal=np.eye(n)*1e-12;right=np.zeros(n)
            for h in self.times:
                if h==0:continue
                for ri,x in enumerate(self.x[j]):
                    Z=self.basis.features(j,x,self.u,h,self.family.space.time_endpoint)
                    a,b,ax,bx,bu=Z@c[j].ravel()
                    A=1+ax;C=1+bu
                    if np.any(A<=0) or np.any(C<=0) or not 0<=x+a[0]<=1:
                        raise ValueError('invalid chart trial')
                    y=self.family.six(j,[x+a[0]],self.u+b,h)
                    ig,partials=pullback_data(y,A,bx,C,jac and np.any(Z))
                    ref=self.reference[j][ri]
                    e,f,g=ref[:,0,0],ref[:,0,1],ref[:,1,1]
                    slope=f/e;z=g-f*slope;middle=np.sqrt(e*z)
                    def whiten(mat):
                        a,b,c=mat.T
                        return np.column_stack((a/e,(b-slope*a)/middle,(c-2*slope*b+slope*slope*a)/z))
                    err=whiten(ig-np.column_stack((e,f,g)))
                    ee,ff,gg=err.T;spectral=(abs(ee+gg)+np.hypot(ee-gg,2*ff))*.5
                    index=int(np.argmax(spectral));value=float(spectral[index])
                    if value>high:high=value;worst=[j,float(x),float(self.u[index]),float(h)]
                    if not np.any(Z):immutable=max(immutable,value)
                    if not jac or not np.any(Z):continue
                    partial=np.array([whiten(v) for v in partials])
                    D=np.einsum('tuq,tuc->uqc',partial,Z,optimize=True)
                    D[:,1]*=np.sqrt(2.);err[:,1]*=np.sqrt(2.)
                    weight=.035+(spectral/peak_scale)**4
                    D=(D*weight[:,None,None]).reshape(-1,n)
                    evec=(err*weight[:,None]).ravel()
                    normal+=D.T@D;right-=D.T@evec
            systems.append((normal,right))
        return dict(peak=high,at=worst,clamped_peak=immutable),systems


def optimize(family,out,basis,grids,steps):
    out.mkdir(parents=True,exist_ok=True)
    c=np.zeros((6,*basis.shape))
    obs=[Observation(family,basis,*v) for v in grids]
    emit('material-chart-derivative-fixture',**derivative_fixture(family,basis))
    before=[o.evaluate(c)[0] for o in obs]
    emit('registration-baseline',field=family.physical,metric=family.original.metric_id,grids=before)
    for step in range(1,steps+1):
        peak=max(r['peak'] for r in before)
        _,systems=obs[0].evaluate(c,True,peak)
        directions=[]
        for damping in (.003,.03):
            d=[]
            for H,rhs in systems:
                diag=np.sqrt(np.maximum(np.diag(H),1e-12))
                Hn=H/diag[:,None]/diag[None,:]
                d.append((solve(Hn+damping*np.eye(len(H)),rhs/diag,assume_a='pos')/diag).reshape(basis.shape))
            directions.append(d)
        winner=None
        for i,d in enumerate(directions):
            d=np.asarray(d)
            for alpha in (1.,.5,.25,.125,.0625):
                trial=c+alpha*d
                ab=basis.differential_bounds(trial)
                if max(ab)>=1:continue
                row=obs[0].evaluate(trial)[0]
                if row['peak']>=peak-1e-11:continue
                rows=[row]+[o.evaluate(trial)[0] for o in obs[1:]]
                score=max(z['peak'] for z in rows)
                if score<peak-1e-11 and (winner is None or score<winner[0]):
                    winner=(score,rows,trial.copy(),ab,i,alpha)
        if winner is None:
            emit('registration-no-accepted-direction',step=step,grids=before);break
        _,before,c,ab,which,alpha=winner
        archive=out/f'step-{step}.npz'
        np.savez(archive,c=c,parent=family.physical,metric=family.original.metric_id,
                 spans=basis.spans,modes=basis.modes,degree=basis.degree)
        emit('registration-accepted',step=step,grids=before,coefficients=digest(c),
             archive=sha256(archive.read_bytes()).hexdigest(),route=which,alpha=alpha,
             absolute_chart_derivative_bounds=list(map(str,ab)))
    return c,before


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('factory','exterior','reference','discovery','out'):p.add_argument('--'+k,required=True,type=Path)
    for key,deflt in [('spans',6),('modes',4),('degree',2),('rad',11),('angles',35),('phases',5),('steps',3)]:
        p.add_argument('--'+key,type=int,default=deflt)
    o=p.parse_args()
    family=local('3f95_r262_r447_candidate_diameter').load_field(o.factory,o.exterior,o.reference,o.discovery)
    if family.physical!='56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e' or family.original.metric_id!='03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8':
        raise ValueError('expected actual R453 complete position and its own frozen metric')
    basis=Coordinates(o.spans,o.modes,o.degree)
    c,previous=optimize(family,o.out,basis,
        [(o.rad,o.angles,o.phases,False),(o.rad+4,o.angles+16,o.phases+2,True)],o.steps)
    independent=Observation(family,basis,o.rad+10,o.angles*2+3,o.phases+4,True)
    parent=independent.evaluate(np.zeros_like(c))[0]
    child=independent.evaluate(c)[0]
    ab=basis.differential_bounds(c)
    emit('material-registration-independent-grid',parent_physical=family.physical,
         fixed_metric=family.original.metric_id,controls=digest(c),parent=parent,child=child,
         source=sha256(Path(__file__).read_bytes()).hexdigest(),
         same_images_all_times=max(ab)<1,same_six_equatorial_material_labels=True,
         same_initial_metric=True,continuous_gram_proved=False)

