"""Choose a periodic angular coordinate by two exact second-order cone constraints per station."""
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.fft import dct
from scipy.optimize import linprog
from c9e73f4a_constructive_rayfit import dot,integrate


def fields(chart,z,lamb=None):
    # Work in the genuine common arclength chart, with the small fixed end correction on held-out worlds.
    x,xt,xq,xtt,xtq,xqq=chart.X
    f,ft,fq,ftt,ftq,fqq=[v[...,None] for v in chart.amplitudes(z,lamb)]
    m=1+f;S=m*xt+ft*x;U=m*xq+fq*x
    SS=m*xtt+2*ft*xt+ftt*x;SU=m*xtq+ft*xq+fq*xt+ftq*x;UU=m*xqq+2*fq*xq+fqq*x
    v=np.linalg.norm(S,axis=-1);T=S/v[...,None];L=integrate(v,chart.t);A=L[-1:]-L
    L=A[0];length=L.mean();dL=L-length;t=chart.t[:,None]
    cut=1-10*t**3+15*t**4-6*t**5;dc=-30*t*t*(1-t)**2;dd=-60*t*(1-t)*(1-2*t)
    s=A-cut*dL;st=-v-dc*dL;sq=s@chart.even
    stq=-dot(T,SU)-dc*(dL@chart.even);stt=-dot(T,SS)-dd*dL
    tq=-sq/st;tqq=-(sq@chart.odd+2*stq*tq+stt*tq*tq)/st
    V=U+S*tq[...,None];absV=np.linalg.norm(V,axis=-1);unit=V/absV[...,None]
    VV=UU+2*SU*tq[...,None]+SS*(tq*tq)[...,None]+S*tqq[...,None]
    wa=dot(S/st[...,None],VV-unit*dot(VV,unit)[...,None])/absV
    q=chart.q;levels=chart.radial_fraction
    def pull(h):return np.stack([np.interp(levels*length,s[::-1,j],h[::-1,j]) for j in range(len(q))],axis=1)
    w,curv,f,e=map(pull,(absV,wa,dot(S,unit)/st,(v/st)**2))
    k=2*np.arange(1,len(q))
    def antiderivative(v):
        h=dct(v,type=1,axis=1)/(len(q)-1);h[:,[0,-1]]*=.5
        return h[:,0,None]*q+(h[:,1:]/k)@np.sin(k[:,None]*q),h[:,0,None]
    arc,r=antiderivative(w);flux,avg=antiderivative(curv);y=flux-arc*avg/r
    return w,f,e,y,r,length


def basis(x,q,nr,nm):
    edge=np.r_[np.zeros(4),np.linspace(0,1,nr+1)[1:-1],np.ones(4)]
    B=BSpline(edge,np.eye(len(edge)-4),3);k=2*np.arange(1,nm+1)
    def radial(j):
        a=B(x,j);return np.c_[a[:,3:-2],a[:,-2]+a[:,-1]]
    def product(a,b):return (a[:,None,:,None]*b[None,:,None,:]).reshape(len(x)*len(q),-1)
    return product(radial(1),np.sin(q[:,None]*k)),product(radial(0),k*np.cos(q[:,None]*k))


from c9e73f4a_theta_cone import AngularCone


class Cone(AngularCone):
    def __init__(self,chart,z,nr,nm,lamb=None,reference=None):
        w,f,e,y,r,length=fields(chart,z,lamb);q=chart.q;x=chart.radial_fraction;nx=len(x);nq=len(q)
        self.shape=w.shape;a=np.sqrt(e-f*f);weights=np.r_[.5,np.ones(nq-2),.5]/(nq-1)
        A=(a*a)@weights;ell=r[:,0]
        self.ref=dict(x=x,E=length**2*A,G=ell*ell,L=length)
        if reference is not None:
            E0=CubicSpline(reference['x'],np.log(reference['E']),bc_type=((1,0.),(1,0.)))
            G0=CubicSpline(reference['x'],np.log(reference['G']),bc_type=((1,2*reference['L']/chart.g.rho),(1,0.)))
            A=np.exp(E0(x))/length**2;ell=np.exp(G0(x)/2)
        rel=ell[:,None]/r
        self.r=(np.sqrt(A)[:,None]/a).ravel();self.b0=(-rel*y/a).ravel()
        self.c0=np.broadcast_to(rel,w.shape).ravel()
        ds,dq=basis(x,q,nr,nm)
        self.B=(ell[:,None]/a).ravel()[:,None]*(ds/length-(f/w).ravel()[:,None]*dq)
        self.C=(ell[:,None]/w).ravel()[:,None]*dq
        self.scalar_floor=float(np.max(np.ptp(a*a,axis=1)/(np.min(a*a,axis=1)+np.max(a*a,axis=1))))
        self.fixed_floor=float(np.max(abs(1/self.r**2-1)))
        phase_weight=np.tile((1+np.arange(1,nm+1))**1.5,ds.shape[1]//nm)
        edge=np.r_[np.zeros(4),np.linspace(0,1,nr+1)[1:-1],np.ones(4)]
        B0=BSpline(edge,np.eye(len(edge)-4),3)(x);rad=np.c_[B0[:,3:-2],B0[:,-2]+B0[:,-1]]
        radial=np.broadcast_to(rad[:,None,:],(nx,nq,rad.shape[1])).reshape(nx*nq,-1)
        H=np.c_[np.zeros_like(self.B),radial];B=np.c_[self.B,np.zeros_like(radial)];C=np.c_[self.C,np.zeros_like(radial)]
        super().__init__(self.r,self.b0,self.c0,B,C,self.shape,np.r_[phase_weight,np.ones(rad.shape[1])],H=H)
        self.nphase=len(phase_weight)

def angular_solve(cone,warm,n):
    x=warm.copy();initial=cone.maximum(x)
    if not np.isfinite(initial):
        x=np.zeros_like(x);initial=cone.maximum(x)
    hi=initial;left=cone.fixed_floor;steps=[]
    for _ in range(n):
        eps=.5*(left+hi);trial,status=cone.feasible(eps,x,waves=24)
        if trial is not None and cone.maximum(trial)<=eps+2.e-8:
            x=trial;hi=cone.maximum(x)
        else:left=eps
        steps.append([eps,status,hi])
    return x,steps


def errors(cone,theta):
    b,c,op=cone.matrices(theta);r=cone.r
    e=(1+(b/c)**2)/r**2-1;f=-b/(r*c*c);g=1/c**2-1
    if min(c)<=0 or np.min(cone.unscaled(theta)[2])<cone.min_h:op=np.full_like(op,np.inf)
    return np.array([e,f,g]),op


def active_projectors(tensor,peak):
    e,f,g=tensor;gap=np.hypot(e-g,2*f)
    cos=np.divide(e-g,gap,out=np.ones_like(e),where=gap>1.e-14)
    sin=np.divide(2*f,gap,out=np.zeros_like(f),where=gap>1.e-14)
    indices=[];weights=[]
    for sign in (1.,-1.):
        eig=.5*(e+g+sign*gap);ix=np.flatnonzero(abs(eig)>.30*peak)
        indices.append(ix);weights.append(np.column_stack(((1+sign*cos[ix])/2,sign*sin[ix],(1-sign*cos[ix])/2)))
    # At a repeated eigenvalue every unit vector is active. These four extra fixed
    # directions stabilize almost multiple eigenvalues while keeping the true projectors.
    ix=np.flatnonzero((gap<.03*peak+2.e-12)&(abs(e+g)>.60*peak))
    for direction in ((1.,0.,0.),(0.,0.,1.),(.5,1.,.5),(.5,-1.,.5)):
        indices.append(ix);weights.append(np.broadcast_to(direction,(len(ix),3)))
    return np.concatenate(indices),np.vstack(weights)


def rayleigh(tensor,ids,weights):
    return np.einsum('ij,ji->i',weights,tensor[:,ids])


def world_step(chart,guard,z,phase,nr,nm,trust):
    from c9e73f4a_constructive_rayfit import cosine_transfer
    lift=cosine_transfer(chart.q,guard.q)
    def score(z):
        c=Cone(chart,z,nr,nm)
        metric,op=errors(c,phase)
        D,k,delta=guard.values(z,lift@chart.last_lamb)
        return metric,op.max(),k,delta
    tensor,old,k,delta=score(z);ids,weights=active_projectors(tensor,old);m=rayleigh(tensor,ids,weights)
    ik=np.flatnonzero(abs(k)>9.65)
    if abs(np.max(abs(m))-old)>1.e-10:raise ArithmeticError('frozen eigenprojectors lost the true spectral maximum')
    J=[];K=[];dd=[];ep=6.e-7
    for i in range(len(z)):
        zz=z.copy();zz[i]+=ep;v,_,c,d=score(zz)
        J.append((rayleigh(v,ids,weights)-m)/ep);K.append((c[ik]-k[ik])/ep);dd.append((d-delta)/ep)
    M=np.array(J).T;B=np.array(K).T;dd=np.asarray(dd)
    n=len(z);pad=lambda a,k:np.c_[a,np.full(len(a),k)]
    A=np.vstack([pad(M,-1.),pad(-M,-1.),pad(B,0.),pad(-B,0.),np.r_[-dd,0.]])
    top=np.max(abs(k));bound=trust/(1+(.15*np.tile(2*np.arange(chart.nm+1),chart.nd))**2)
    for cap in [max(9.9915,top-.004),max(9.994,top-.001),max(9.997,top)]:
        rhs=np.r_[-m,m,cap-k[ik],cap+k[ik],delta-.20002]
        ans=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=rhs,bounds=list(zip(-bound,bound))+[(0,None)],method='highs')
        if not ans.success:continue
        for alpha in [1.,.5,.25,.1,.04]:
            nxt=z+alpha*ans.x[:-1];v,op,ck,de=score(nxt)
            restores=top>9.999 and np.max(abs(ck))<top-.00009 and op<old+2.e-5
            if (restores or (op<old*(1-1.e-5) and np.max(abs(ck))<=max(9.998,top-1.e-5))) and de>.2:
                return nxt,dict(alpha=alpha,before=float(old),after=float(op),frozen_projector_rows=len(ids),kD=float(np.max(abs(ck))),material=float(de))
    return z,dict(no_accepted_world_step=True,old=float(old),frozen_projector_rows=len(ids),kD=float(top))


def main():
    import argparse,hashlib
    from pathlib import Path
    from c9e73f4a_conformal_exchange import transfer,emit
    from c9e73f4a_constructive_rayfit import RayChart,cosine_transfer
    from bbc97128_polar_conformal import Polar
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('source','warm','parent','output'):p.add_argument(n,type=Path)
    for n,v in [('nt',109),('nq',65),('phase-radial',16),('phase-modes',14),('rounds',5),('bisections',8)]:
        p.add_argument('--'+n,type=int,default=v)
    args=p.parse_args();o=args.output;o.mkdir(parents=True,exist_ok=True)
    expected={'field.npy':'1c35704d2b1716241e0046c5b410c4f52c3b5e91420737151e6c02bdacad755c',
              'physical.npy':'bf5bfc1298b94b16d261e958c725c2cff2f9e45fde02e6e92df5599838577369',
              'metric.npz':'404d4bb88cf5f399db20e1a6255546063abc26236ecf73da73e800940ea3a21b'}
    for name,sha in expected.items():
        if hashlib.sha256((args.parent/name).read_bytes()).hexdigest()!=sha:raise ValueError('wrong parent '+name)
    _,g=transfer(args.source,args.warm);p=Polar(g,32,4);p.coeff=np.load(args.parent/'field.npy')
    chart=RayChart(g,p,args.nt,args.nq,3,11);chart.equal=True;chart.target=1.82693
    guard=RayChart(g,p,int(1.55*args.nt),int(1.6*args.nq)+1,3,11)
    z=np.load(args.parent/'physical.npy');arc=np.load(args.parent/'metric.npz')
    fixed=arc['lambda_cosine'];native=np.cos(chart.q[:,None]*2*np.arange(len(fixed)))@fixed
    nr,nm=args.phase_radial,args.phase_modes
    initial=Cone(chart,z,nr,nm,native);phase=np.zeros(initial.B.shape[1])
    emit('actual_parent',Gram=initial.maximum(phase),physical=chart.report(z,native),
         any_fixed_leaf_gauge_floor=initial.scalar_floor,chosen_reference_floor=initial.fixed_floor)
    cone=initial;log=[]
    for i in range(args.rounds):
        if i:cone=Cone(chart,z,nr,nm)
        phase,hist=angular_solve(cone,phase,args.bisections)
        emit('convex_angular_exchange',turn=i+1,Gram=cone.maximum(phase),history=hist,physical=chart.report(z))
        if i+1<args.rounds:
            nz,change=world_step(chart,guard,z,phase,nr,nm,.00035*(.8**i));emit('full_physical_exchange',turn=i+1,**change)
            z=nz
    # From here onward the physical graph, angular coefficients and both radial reference rows are fixed.
    c=Cone(chart,z,nr,nm);phase,hh=angular_solve(c,phase,args.bisections)
    fine=RayChart(g,p,2*args.nt+1,2*args.nq+1,3,11);fine.radial_fraction=np.linspace(0,1,401)
    cf=dct(chart.last_lamb,type=1)/(len(chart.q)-1);cf[[0,-1]]*=.5;lf=np.cos(fine.q[:,None]*2*np.arange(len(cf)))@cf
    finec=Cone(fine,z,nr,nm,lf,c.ref);b,cc,op=finec.matrices(phase)
    geo=fine.report(z,lf)
    emit('frozen_actual_angle_shape',train=c.maximum(phase),held_out=float(op.max()),min_angle_orientation=float(cc.min()),
         pure_leaf_floor=finec.scalar_floor,reference_floor=finec.fixed_floor,peak=np.unravel_index(op.argmax(),finec.shape),physical=geo)
    h=c.unscaled(phase)[2].reshape(c.shape)[:,0]
    np.savez(o/'design.npz',z=z,phase_and_inverse_radius=phase,nphase=c.nphase,G_final=c.ref['G']/h**2,
             lambda_cosine=cf,nr=nr,nm=nm,**c.ref)
    emit('full_true_normal_pairs',**fine.normal_screen(z,lf,geo['D_sample']))
if __name__=='__main__':main()
