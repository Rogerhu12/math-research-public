"""A nonparallel ruling field on the two material coordinates of the attained fifth cap."""
import numpy as np
from scipy.spatial.transform import Rotation,Slerp

from r940_bend_two_complete_material_coordinates_of_the_actual_cap_in_a_protected_cylindrical_strip import coordinates
from r940_move_the_entire_fifth_cap_along_shared_material_height_bands_using_its_actual_initial_mirror_chords import compose,multiply


def polar_coordinates(z,az,rho,hh):
    s,h,e,ep=coordinates(z,az,rho,hh)
    diameter=2.065;apex=.31*diameter
    p=s.copy();p[:,0]+=apex
    if np.any(p[:,0]<.99*apex):raise ArithmeticError('cone apex entered the actual material domain')
    w=p+1j*h
    arg=compose(w,np.log(w[:,0]),1/w[:,0],-1/w[:,0]**2).imag
    sq=multiply(p,p)+multiply(h,h);val=np.sqrt(sq[:,0])
    rad=compose(sq,val,1/(2*val),-1/(4*val**3))
    return arg,rad,apex,e,ep


def cone_jets(co,rho,hh,lam,rot):
    angle,rad,L,e,ep=co
    if abs(lam)>.951:raise ValueError('sphere latitude radius must stay positive')
    k=np.sqrt(1.-lam*lam);u=np.exp(1j*angle[:,0]/k)
    phase=compose(angle,u,1j*u/k,-u/k**2)
    D=2.065;mu=min(hh,rho)/(14*(L+D))
    out=np.empty((len(rad),6,3,3))
    for j,sign in enumerate((-1.,0.,1.)):
        t=(rad[:,0]-L)/(2*D)
        factor=1.+sign*mu*t**(j+1)
        df=sign*mu*(j+1)*t**j/(2*D)
        ddf=0*t if j==0 else sign*mu*(j+1)*j*t**(j-1)/(2*D)**2
        A=compose(rad,rad[:,0]*factor,factor+rad[:,0]*df,2*df+rad[:,0]*ddf)
        xy=k*multiply(A,phase);xy[:,0]-=k*L
        v=lam*A.copy();v[:,0]-=lam*L
        # The material frame is E1=-ez, E2=e, E3=E1 x E2=-ep.
        Q=-xy.real[:,:,None]*np.array([0.,0.,1.])+xy.imag[:,:,None]*e-v[:,:,None]*ep
        out[:,:,:,j]=Q@rot.T
    return out


class ConicalStrip:
    def __init__(self,world,grid,times,hot,az,rho,hh):
        self.az=az;self.rho=rho;self.hh=hh;self.times=np.asarray(times)
        q=grid(15,33,.429,hot);z=world(0.,q);co=polar_coordinates(z,az,rho,hh)
        T=z[:,1:3];W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));T0=W@T
        old=W@cone_jets(co,rho,hh,0.,np.eye(3))[:,1:3].mean(axis=-1)
        # One independent true-material check for both first-form identities and spatial second jets.
        candidate=cone_jets(co,rho,hh,.71,Rotation.from_rotvec([.26,-.51,.19]).as_matrix())
        flat=cone_jets(co,rho,hh,0.,np.eye(3))
        for w in np.array([[1.,0.,0.],[0.,1.,0.],[0.,0.,1.],[.18,.31,.47]]):
            a=flat[:,1:3]@w;b=candidate[:,1:3]@w
            if np.max(abs(a@a.swapaxes(1,2)-b@b.swapaxes(1,2))/(1+abs(a@a.swapaxes(1,2))))>2e-12:
                raise ArithmeticError('the conical common quadratic form changed')
        ix=int(np.argmax(np.sum(candidate[:,1:3]**2,axis=(1,2,3))))
        v=np.array([.68,-.54]);v2=np.r_[v[0]**2,2*v.prod(),v[1]**2]
        zero=z[ix:ix+1].copy();d=v@zero[0,1:3];dd=v2@zero[0,3:]
        eps=1.2e-4/(1+np.linalg.norm(d))
        def pos(sign):
            step=sign*eps;m=zero.copy();m[0,0]+=step*d+.5*step**2*dd
            return cone_jets(polar_coordinates(m,az,rho,hh),rho,hh,.71,Rotation.from_rotvec([.26,-.51,.19]).as_matrix())[0,0]
        p,m=pos(1),pos(-1);exact1=np.einsum('a,aij->ij',v,candidate[ix,1:3]);exact2=np.einsum('a,aij->ij',v2,candidate[ix,3:])
        err1=np.linalg.norm((p-m)/(2*eps)-exact1)/(1+np.linalg.norm(exact1))
        err2=np.linalg.norm((p+m-2*candidate[ix,0])/eps**2-exact2)/(1+np.linalg.norm(exact2))
        if err1>6e-5 or err2>3e-4:raise ArithmeticError(('true conical two-jet check',err1,err2))
        print('SPATIAL TWO JETS OF THE FULL CAP CONICAL FIELD',err1,err2,flush=True)
        rotations=[np.zeros(3)]
        for ax in (co[3],co[4],np.array([0.,0.,1.])):
            rotations.extend(v*ax for v in (-1.4,-.55,.55,1.4))
        table=np.array([np.r_[v,a] for v in rotations for a in (0.,-.90,-.60,.60,.90)])
        loads=[W@cone_jets(co,rho,hh,f[3],Rotation.from_rotvec(f[:3]).as_matrix())[:,1:3].mean(axis=-1) for f in table]
        cost=np.zeros((len(times),len(table)))
        for ti,t in enumerate(times):
            T=W@world(t,q)[:,1:3];err=T@T.swapaxes(1,2)-np.eye(2)
            for j,U in enumerate(loads):
                d=T@U.swapaxes(1,2)-T0@old.swapaxes(1,2)
                ev=np.max(abs(np.linalg.eigvalsh(err+.055*(d+d.swapaxes(1,2)))),axis=1)
                k=min(20,len(ev));cost[ti,j]=ev.max()+.18*np.partition(ev,-k)[-k:].mean()
        distances=np.linalg.norm(table[:,None,:]-table[None,:,:],axis=2)**2
        smooth=.017*max(1e-8,np.max(np.ptp(cost,axis=1)))
        before=np.full(len(table),np.inf);before[0]=0.;prev=[]
        for j in range(1,len(times)):
            v=before[:,None]+smooth*distances;i=np.argmin(v,axis=0)
            before=cost[j]+v[i,np.arange(len(table))];prev.append(i)
        ids=np.zeros(len(times),int);ids[-1]=np.argmin(before)
        for j in range(len(times)-1,0,-1):ids[j-1]=prev[j-1][ids[j]]
        self.knots=table[ids];self.rotation=Slerp(times,Rotation.from_rotvec(self.knots[:,:3]))

    def reference(self,z):return self.field(z,0.)

    def field(self,z,t):
        ck=polar_coordinates(z,self.az,self.rho,self.hh)
        lam=np.interp(t,self.times,self.knots[:,3])
        return cone_jets(ck,self.rho,self.hh,lam,self.rotation(float(t)).as_matrix())


def restore_cylindrical_field(world,folder,score):
    import json
    from pathlib import Path
    import r940_bend_two_complete_material_coordinates_of_the_actual_cap_in_a_protected_cylindrical_strip as old
    path=Path(folder)
    report=json.loads((path/'the-common-quadratic-fields-and-their-actual-three-Grams-on-the-fifth-sphere.json').read_text())
    with np.load(path/'actual-associated-minimal-disks-in-the-fifth-sphere-initial-hull.npz') as data:
        az=float(data['ruled_azimuth'][0]);r=float(data['waist_inradius']);h=float(data['waist_top'])
        knots=data['knots'].copy();phases=data['phases'].copy()
        if phases.shape!=(len(knots),5):raise ValueError('missing actual two-frequency cylindrical rulings')
        row=min(report['independent'],key=lambda v:(score(np.asarray(v['peak'])),v['norm']))
        label=row['model']
        if label=='parent':coeff=np.zeros_like(data['controls'])
        elif label=='accepted':coeff=data['controls'].copy()
        elif label.startswith('tested-'):coeff=data['tests'][int(label.split('-')[1])].copy()
        elif label.startswith('probe-'):coeff=data['probes'][int(label.split('-')[1])].copy()
        else:raise ValueError(label)
        if abs(np.linalg.norm(coeff)-row['norm'])>2e-14:raise ArithmeticError('cylindrical coefficients disagree')
    print('SAVED CYLINDRICAL PHYSICAL PARENT',label,row['norm'],row['peak'],flush=True)
    if not np.any(coeff):return world
    interp=Slerp(knots,Rotation.from_rotvec(phases[:,:3]))
    def field(t,q):
        base=world(0.,q)
        co=old.coordinates(base,az,r,h)
        freq=np.array([np.interp(t,knots,v) for v in phases[:,3:].T])
        A=old.raw_fields(co,r,h,interp(float(t)).as_matrix(),freq)
        return (base if t==0. else world(t,q))+A@coeff
    return field
