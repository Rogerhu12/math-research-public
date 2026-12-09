"""Restore the true 131-step surface, express its complete jets in the fixed intrinsic disk,
and move that surface and a separately stored material chart."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.special import fresnel
from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import J,jvars,step
from r940_fit_one_curvature_compatible_rotational_metric_and_two_certifiably_invertible_shears_on_the_real_elliptic_sphere import open_knots,bfun
from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import (
    Bank,Ellipse,Developed,ShoulderEnd,fixed_target,measurements,metrics,monotone
)
from r940_release_the_actual_elliptic_polar_height_and_jointly_correct_both_grids_of_the_frozen_complete_metric import Collection,samples

def spline_of(q,sp):
    return q.lift(sp(q.v),sp(q.v,nu=1),sp(q.v,nu=2))

def frozen_chart_jets(ss,uu,wd,t):
    S,U=jvars(ss,uu);knots=wd['material_knots'];p=wd['shear_controls'];nc=len(knots)-4
    R,T=[np.pad(c.reshape(nc-6,-1),((3,3),(0,0))) for c in np.split(p,2)]
    th=U
    for j in range(T.shape[1]):
        th=th+spline_of(S,BSpline(knots,T[:,j],3))*((2*j+2)*U).sin()
    ell=spline_of(S,t.ell)-t.ell(0.)
    for j in range(R.shape[1]):
        ell=ell+spline_of(S,BSpline(knots,R[:,j],3))*(2*j*th).cos()
    return ell/t.L,th

def canonical_world(w,xi,th):
    n=len(w);s0,s1=xi.q[1:3];t0,t1=th.q[1:3]
    det=s0*t1-s1*t0
    if det.min()<=0:raise ArithmeticError('lost construction chart')
    inv=np.stack([t1,-s1,-t0,s0],axis=1).reshape(n,2,2)/det[:,None,None]
    first=np.einsum('nad,nai->nid',w[:,1:3],inv)
    second=w[:,3:6]-np.stack(xi.q[3:],1)[:,:,None]*first[:,0,None,:]-np.stack(th.q[3:],1)[:,:,None]*first[:,1,None,:]
    tensor=second[:,[0,1,1,2]].reshape(n,2,2,3)
    h=np.einsum('naid,nab->nbid',tensor,inv)
    h=np.einsum('nbid,nic->nbcd',h,inv)
    j=np.stack((np.stack(xi.q[1:3],1),np.stack(th.q[1:3],1)),axis=1)
    old_first=np.einsum('nbi,nbd->nid',j,first)
    old_second=np.einsum('nbcD,nbi,ncj->nijD',h,j,j).reshape(n,4,3)[:,[0,1,3]]
    old_second+=np.stack(xi.q[3:],1)[:,:,None]*first[:,0,None,:]+np.stack(th.q[3:],1)[:,:,None]*first[:,1,None,:]
    errors=[np.max(np.abs(old_first-w[:,1:3])),np.max(np.abs(old_second-w[:,3:6]))]
    if max(errors)>2e-8:raise ValueError('failed full world-jet round trip '+str(errors))
    print('TRUE_WORLD_CHART_ROUND_TRIP',*[float(x) for x in errors],flush=True)
    return np.concatenate([w[:,:1],first,h.reshape(n,4,3)[:,[0,1,3]]],axis=1)

def unpack(w):
    return [J.raw(np.moveaxis(w[:,:,j],0,1)) for j in range(3)]
def pack(values):
    return np.stack([np.stack(x.q,axis=-1) for x in values],axis=-1)

def cubic_modes(k,r,u):
    B=bfun(k,3);active=np.flatnonzero((np.arange(len(k)-4)>=3)&(np.arange(len(k)-4)<len(k)-7))
    values=[B(r.v,nu=j) for j in range(3)]
    for i in active:
        basis=min(1.,((k[i+4]-k[i])/.20)**2)*r.lift(*(v[:,i] for v in values))
        for axis in range(3):
            for m in range(6):
                n=2*m if axis==1 else 2*m+1
                trig=(n*u).sin() if axis==2 else (n*u).cos()
                yield axis,np.stack((basis*trig).q,axis=1)

def bent_flat_coordinates(q,k):
    u=np.maximum(np.abs(q.v)-.30,0.);sign=np.sign(q.v)
    scale=np.sqrt(2*abs(k)/np.pi)
    si,co=fresnel(scale*u);phase=k*u*u
    x=np.where(u>0,sign*(.30+co/scale),q.v)
    y=np.sign(k)*si/scale
    return (q.lift(x,np.cos(phase),-2*k*u*sign*np.sin(phase)),
            q.lift(y,sign*np.sin(phase),2*k*u*np.cos(phase)))

class CanonicalSet:
    def __init__(self,E,S,wd,t,ss,uu,k):
        P=wd['base_coefficients'];cc=int(wd['radial_count']);fc=int(wd['fine_radial_count']);mm=int(wd['modes'])
        coarse=Bank(E,S,P,ss,uu,cc,mm);raw=coarse.eval(wd['coarse_physical']);del coarse
        fine=Bank(E,S,P,ss,uu,fc,mm)
        for x,(axis,col) in zip(wd['fine_physical'],fine.cols):
            raw[:,:,:,axis]+=x*col
        del fine
        A,B=np.meshgrid(ss,uu,indexing='ij')
        xi,th=frozen_chart_jets(A.ravel(),B.ravel(),wd,t)
        self.s=np.clip(xi.v,0.,1.);self.u=th.v;self.base=canonical_world(raw.reshape(-1,6,3),xi,th)
        self.r,self.t=jvars(self.s,self.u)
        parent=unpack(self.base);radius=.30+t.L*(1-self.r)
        self.desired=[radius*self.t.cos(),J(np.full(len(self.s),P[20])),radius*self.t.sin()]
        self.diff=[a-b for a,b in zip(self.desired,parent)]
        self.bends=[]
        for axis in (0,2):
            for kappa in (-1.,1.):
                cx,cy=bent_flat_coordinates(self.desired[axis],kappa)
                delta=[J(np.zeros_like(self.s)) for _ in range(3)]
                delta[axis]=cx-self.desired[axis];delta[1]=cy
                self.bends.append(delta)
        self.cols=[]
        for axis,col in cubic_modes(k,self.r,self.t):self.cols.append((axis,col))
        self.height=np.stack(step(self.r,.12,.85).q,1)
    def set_blend(self,start):
        ch=step(self.r,start,.95)
        self.patch=pack([d*ch for d in self.diff])
        self.bendcols=[pack([d*ch for d in delta]) for delta in self.bends]
    def world(self,weights):
        W=self.base+weights[0]*self.patch
        W[:,:,1]+=weights[1]*self.height
        for v,col in zip(weights[2:6],self.bendcols):
            if v:W+=v*col
        for w,(axis,col) in zip(weights[6:],self.cols):
            if w:W[:,:,axis]+=w*col
        return W

class Coordinates(Collection):
    def directions(self,ids):
        groups=[ids[(ids>=a)&(ids<b)]-a for a,b in zip(self.cuts,self.cuts[1:])]
        yield None,np.concatenate([s.patch[g] for s,g in zip(self.sets,groups)])
        yield 1,np.concatenate([s.height[g] for s,g in zip(self.sets,groups)])
        for j in range(4):yield None,np.concatenate([s.bendcols[j][g] for s,g in zip(self.sets,groups)])
        yield from super().directions(ids)

class Comparison:
    def __init__(self,t):
        self.L=t.L;self.kt=t.kt;self.vs=np.array([self.L])
    def base(self,s):return self.L*s,np.full_like(s,self.L)

def fitted_step(G,W,V,keep,t,c,k,p,z,A,limits,trust,free,projected):
    indices=samples(V,G,keep);ix=np.unique(np.concatenate(indices))
    compressed=[np.searchsorted(ix,items) for items in indices]
    def select(y):return np.concatenate([y[key,j] for j,key in enumerate(compressed)])
    w=W[ix];s=G.s[ix];u=G.u[ix];base=select(V[ix]);h=1e-6
    cols=[]
    for axis,col in G.directions(ix):
        ww=w.copy()
        if axis is None:ww+=h*col
        else:ww[:,:,axis]+=h*col
        cols.append((select(measurements(ww,s,u,t,c,k,p,A))-base)/h)
    for j in free:
        pp=p.copy();pp[j]+=h
        trial=V[ix].copy();trial[:,:2]=metrics(w,s,u,t,c,k,pp)
        cols.append((select(trial)-base)/h)
    J0=np.stack(cols,axis=1);m=len(indices[0])+len(indices[1])
    rows=np.c_[J0,np.r_[-np.ones(m),np.zeros(len(base)-m)]]
    rhs=-base+np.concatenate([np.zeros(m)]+[np.full(len(indices[j+2]),v) for j,v in enumerate(limits)])
    weights=np.r_[.25,.095,np.full(4,.65),np.full(len(z)-6,.025),np.where(free<len(p)//2,.032,.008)]*trust
    bnd=[(-v,v) for v in weights]+[(0,None)]
    bnd[0]=(0.,0.) if projected else (max(-z[0],-weights[0]),min(1-z[0],weights[0]))
    solution=linprog(np.r_[np.zeros(J0.shape[1]),1.],A_ub=rows,b_ub=rhs,bounds=bnd,method='highs')
    if not solution.success:raise ValueError(solution.message)
    dq=np.zeros_like(p);dq[free]=solution.x[len(z):-1]
    return solution.x[:len(z)],dq,solution.fun

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    sd,wd,td=[np.load(f) for f in sys.argv[2:5]]
    out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    E=Ellipse(sd['shape']);S=ShoulderEnd(E,Developed(sd['meridian_arclength'],sd['angle'],sd['position_radial_jet']))
    t,c=fixed_target(td,E);A=wd['A'];cmp=Comparison(t);k=np.sort(np.r_[open_knots(3,20),.955,.965,.975,.985,.995])
    n=len(k)-10;nm=6;p=np.zeros(2*n*nm)
    internal=np.arange(len(k)-4)[3:-3]
    use=np.ones(len(internal),dtype=bool)
    free=np.nonzero(np.tile(np.repeat(use,nm),2))[0]
    fc=int(wd['fine_radial_count'])
    knots=np.arange(fc+5)/(fc+4)
    s0=np.unique(np.r_[knots,k,.04,.39,.63,.94,np.linspace(0,1,77)])
    s1=np.unique(np.r_[knots,k,.04,.39,.63,.94,(.617+np.arange(137))/137])
    sets=[CanonicalSet(E,S,wd,t,s0,np.arange(104)*2*np.pi/104,k),CanonicalSet(E,S,wd,t,s1,(.351+np.arange(144))*2*np.pi/144,k)]
    G=Coordinates(sets);z=np.zeros(6+len(sets[0].cols))
    def price(z,p):
        w=G.world(z);return w,measurements(w,G.s,G.u,cmp,c,k,p,A)
    tests=[];best=None
    for start in (.48,.60,.70,.79,.86):
        for g in sets:g.set_blend(start)
        z[0]=0.;w0,base=price(z,p);eps0=base[:,:2].max();z[0]=1.
        try:
            ww,val=price(z,p)
            high=val.max(axis=0)
        except (ValueError,FloatingPointError):
            high=np.full(6,1e6)
        e=high[:2].max()
        tests.append([start,*high.tolist()])
        if max(high[2:5])<.997 and high[5]<-.024 and e<=eps0+1e-6 and (best is None or e<best[0]):
            best=e,start
    if best is None:projected=False;start=min(tests,key=lambda a:max(a[1:3])+4*max(0,max(a[3:6])-1.,a[6]))[0];z[0]=0.
    else:projected=False;start=best[1];z[0]=1.
    for g in sets:g.set_blend(start)
    print('FULL_POLAR_EXTENSION_TESTS',json.dumps(tests),flush=True)
    w,val=price(z,p);v=val.max(axis=0);oldf=max(v[2:4])
    if max(v[2:5])>=1 or v[5]>=0:raise ValueError('actual geometry on restored canonical grids')
    limit=np.array([max(.991,oldf+.0004)]*2+[max(.99999,(1+v[4])*.5),max(-.024,.7*v[5])])
    done=0;records=[];keep=[set() for _ in range(6)];trust=1.
    def save(a):
        peaks=[val[i:j].max(axis=0).tolist() for i,j in zip(G.cuts,G.cuts[1:])]
        rep=dict(steps=done,accepted=a,polar_replacement=z[0],cutoff=start,polar_height=wd['base_coefficients'][20]+z[1],
                 signed_gram_focals_point_minus_support=peaks,additional_material_factors=monotone(k,p,cmp.vs))
        print('TRUE_FIXED_INTRINSIC_COORDINATES',json.dumps(rep),flush=True);records.append(rep)
        np.savez_compressed(out/'actual-canonical-world-perturbation-and-second-material-chart.npz',
                            polar_start=start,world_controls=z,second_chart=p,second_knots=k)
        (out/'summary.json').write_text(json.dumps(records,indent=2))
    save(0.)
    for it in range(cfg['iterations']):
        initial=val[:,:2].max()
        dz,dp,pred=fitted_step(G,w,val,keep,cmp,c,k,p,z,A,limit,trust,free,projected)
        accepted=False
        for a in (1.,.6,.35,.2,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625):
            zz=z+a*dz;pp=p+a*dp
            if min(monotone(k,pp,cmp.vs))<=.10:continue
            try:tw,tv=price(zz,pp)
            except (ValueError,FloatingPointError):continue
            high=tv.max(axis=0)
            if high[:2].max()<initial-2.e-7 and np.all(high[2:]<=limit+1e-11) and wd['base_coefficients'][20]+zz[1]<3.35:
                z=zz;p=pp;w=tw;val=tv;done+=1;accepted=True;save(a);trust=min(1.,trust*1.25);break
            for j in range(6):
                keep[j].update(map(int,np.argpartition(tv[:,j],-5)[-5:]))
        if not accepted:
            trust*=.5
            if trust<.006:break
    del G,sets,g,w,val,w0,base,tests
    import gc
    gc.collect()
    final=CanonicalSet(E,S,wd,t,np.unique(np.r_[knots,.04,.39,.63,.94,(.143+np.arange(199))/199]),
                       (.431+np.arange(200))*2*np.pi/200,k)
    final.set_blend(start)
    q=measurements(final.world(z),final.s,final.u,cmp,c,k,p,A)
    print('INDEPENDENT_FULL_CANONICAL',json.dumps(q.max(axis=0).tolist()),flush=True)
    (out/'independent.json').write_text(json.dumps(q.max(axis=0).tolist()))
if __name__=='__main__':main()
