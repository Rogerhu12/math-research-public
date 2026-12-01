"""Complete a pair of fitted twofold shoulders with their own stationary marked developable collar."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


N=load('3f95_strong_waist_native_fitted_rolled_family')
D=load('3f95_r262_waist_twofold_shoulder')
L=N.L
S=N.S
times=S.M.times
sincos=S.M.sincos
TAU=2*np.pi


class Collar(S.M.MarkedCollar):
    def __init__(self):
        super().__init__(D.Rolled())

    def coords(self,rr,angle):
        roll=self.roll;r0=D.R0
        x=angle.copy()
        for j in range(10):
            xm=x%TAU;data=roll.ode.sol(xm.ravel()).reshape((4,)+x.shape)
            a=data[0]+TAU*np.floor(x/TAU)
            th=D.AMPLITUDE*np.sin(D.FREQUENCY*x);th1=D.FREQUENCY*D.AMPLITUDE*np.cos(D.FREQUENCY*x)
            st,ct=sincos(th)
            w=np.hypot(ct,th1)
            tensor=(ct*ct+2*th1*th1)*st-D.FREQUENCY**2*ct*th
            beta=-roll.k*tensor/(roll.lam*w**3)
            weight_der=(-ct*st*th1-D.FREQUENCY**2*th*th1)/(w*w)
            tensor_der=ct*th1*(ct*ct-2*st*st+2*th1**2-D.FREQUENCY**2)-3*D.FREQUENCY**2*st*th1*th
            bp=-(roll.k/w)**2*(tensor_der-3*tensor*weight_der)/(w*w*roll.lam)
            v=(rr-r0)*(rr+r0)/(r0+np.sqrt(r0*r0+(1+beta**2)*(rr-r0)*(rr+r0)))
            jac=r0+v*(1-bp+beta**2)
            residual=a+np.arctan2(-beta*v,r0+v)-angle
            if np.max(abs(residual))<3e-15:break
            x-=residual*((r0+v*(1+beta**2))*roll.k)/(w*jac)
        if np.max(abs(residual))>5e-13 or np.min(jac)<.22:raise ArithmeticError('rolled material inverse')
        return x,a,v,jac,data

    def bare(self,r,u):
        rr,angle=np.meshgrid(r,u,indexing='ij')
        if np.min(rr)<1-2e-14 or np.max(rr)>D.R0+2e-14:raise ValueError('true material annulus 1..1.02 required')
        x,a,v,den,data=self.coords(rr,angle)
        gamma=data[1:].transpose(1,2,0)-self.roll.center
        roll=self.roll
        T,N,*_=D.spherical(x)
        T,N=np.moveaxis(T,0,-1),np.moveaxis(N,0,-1)
        B=np.cross(T,N)
        e=(-N+roll.lam*B)/roll.k;n=np.cross(e,T)
        xi=D.field.Jet(x,1.,0.);ell=(D.FREQUENCY*xi).sin()*D.AMPLITUDE;d=(D.FREQUENCY*xi).cos()*(D.FREQUENCY*D.AMPLITUDE)
        c,s=ell.cos(),ell.sin();wj=(c*c+d*d).sqrt()
        bj=-roll.k*((c*c+2*d*d)*s-D.FREQUENCY**2*c*ell)/(roll.lam*wj*wj*wj)
        k,w=roll.k,wj.x;rate=k/w
        beta=bj.x;bp=rate*bj.d;bpp=rate**2*(bj.dd-bj.d*wj.d/w)
        eu=T+times(roll.lam*beta,n)
        na=-roll.lam*(times(beta,e)+T)
        naa=-roll.lam*(times(bp,e)+times(beta,eu)+k*N)
        st,ct=sincos(angle-a);er=times(ct,e)+times(st,T);et=-times(st,e)+times(ct,T)
        gr=beta*ct+st;gu=rr*(ct-beta*st);cur=roll.lam/den
        base=[gamma+times(v,e-times(beta,T)),er,times(rr,et),times(cur*gr**2,n),
              et+times(cur*gr*gu,n),-times(rr,er)+times(cur*gu**2,n)]
        # Invert the material differential in the frame at the original seam label.
        def inv(dx,dy):
            da=(beta*dx+dy)/den
            return da,dx-v*beta*da
        ar,vr=inv(ct,st);au,vu=inv(-rr*st,rr*ct)
        qxx=-D.R0+v*(2*bp-1);qxy=v*(beta-bpp)
        def second(dx,dy,ai,vi,aj,vj):
            ai2=ai*aj;cross=ai*vj+vi*aj
            return inv(dx-qxx*ai2-beta*cross,dy-qxy*ai2-(1-bp)*cross)[0]
        arr=second(0.,0.,ar,vr,ar,vr)
        aru=second(-st,ct,ar,vr,au,vu)
        auu=second(-rr*ct,-rr*st,au,vu,au,vu)
        nod=[n,times(ar,na),times(au,na),times(ar**2,naa)+times(arr,na),
             times(ar*au,naa)+times(aru,na),times(au**2,naa)+times(auu,na)]
        return base,nod



class Whole(L.Whole):
    def __init__(self,base,upper,lower,report,inside,outside):
        # Take the original native complete metric, including its marked disks.
        super().__init__(base,'original',(),inside,outside)
        self.collar=Collar()
        self.original=S.Reference(base.original,self.collar,'original')
        self.native=self.original
        rows=json.loads(Path(report).read_text())
        self.sleeves=[]
        for path,top in ((upper,True),(lower,False)):
            digest=S.sha(path)
            row=next((q for q in rows if q['entry']=='twofold' and q['upper']==top and q['target']==self.original.metric_id and q['archive']==digest and q['reference']==S.sha(base.reference_path)),None)
            if row is None:raise ValueError('Mismatched twofold side, reference, or physical field')
            self.sleeves.append(D.Shoulder(path))
        if not np.array_equal(self.sleeves[0].radii,self.sleeves[1].radii):raise ValueError('Incompatible physical radial knots')
        self.rb=float(self.sleeves[0].radii[-1])
        if self.rb!=D.END:raise ValueError('The whole fitted flat arc is required')
        self.identity.update(assembler=S.sha(__file__),twofold_cuff=S.sha(D.__file__),
            band_positions=[S.sha(upper),S.sha(lower)],spherical_frequency=D.FREQUENCY,
            spherical_amplitude=D.AMPLITUDE.hex(),complete_metric=self.original.metric_id)
        self.physical=S.identity(self.identity)


def family(position,reference,upper,lower,proof,inside,outside):
    base=N.Native(position,reference)
    base.reference_path=reference
    return Whole(base,upper,lower,proof,inside,outside)


def load_family(position,reference,upper,lower,proof,configuration):
    with np.load(configuration,allow_pickle=False) as z:
        f=family(position,reference,upper,lower,proof,float(z['inside']),float(z['outside']))
        if str(z['physical'])!=f.physical or str(z['target'])!=f.original.metric_id:
            raise ValueError('Different complete physical surface or target')
        return f


def validate_collar(f):
    rr=np.array([1.0001,1.009,1.0108,1.0132,1.0186,1.01999])
    u=np.array([.0003,.0011,np.pi/3,2*np.pi/3+.0009,np.pi,5.63])
    eps=5e-7
    worst=seam=0.
    for top,sleeve in zip((True,False),f.sleeves):
        p=f.collar.six(rr,u,0.,top,True)
        xp=f.collar.six(rr+eps,u,0.,top,True);xm=f.collar.six(rr-eps,u,0.,top,True)
        yp=f.collar.six(rr,u+eps,0.,top,True);ym=f.collar.six(rr,u-eps,0.,top,True)
        for deriv,i,pp,mm in ((1,0,xp,xm),(2,0,yp,ym),(3,1,xp,xm),(4,1,yp,ym),(5,2,yp,ym)):
            worst=max(worst,float(np.max(abs((pp[i]-mm[i])/(2*eps)-p[deriv]))))
        left=np.stack(f.collar.bare(np.array([D.R0]),u)[0])[:,0]
        right=sleeve.jets(D.R0,sleeve.angles(u))
        seam=max(seam,float(np.max(abs(left-right))))
    if worst>3e-5 or seam>3e-12:raise ValueError(('twofold analytic cuff check',worst,seam))
    return dict(marked_six_fd=worst,actual_twofold_seam=seam)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('position','reference','upper','lower','receipt','out'):p.add_argument(k,type=Path)
    p.add_argument('--inside',type=float,default=.48);p.add_argument('--outside',type=float,default=1.44)
    p.add_argument('--observe',type=int,nargs=3,default=[37,79,11])
    o=p.parse_args()
    f=family(o.position,o.reference,o.upper,o.lower,o.receipt,o.inside,o.outside)
    np.savez(o.out,physical=f.physical,target=f.original.metric_id,inside=o.inside,outside=o.outside)
    f=load_family(o.position,o.reference,o.upper,o.lower,o.receipt,o.out)
    print(json.dumps(dict(physical=f.physical,identity=f.identity,configuration=S.sha(o.out),
        actual_collar=validate_collar(f),complete_seams=L.H.checks(f),
        independent=L.phase_score(f,*o.observe))),flush=True)
