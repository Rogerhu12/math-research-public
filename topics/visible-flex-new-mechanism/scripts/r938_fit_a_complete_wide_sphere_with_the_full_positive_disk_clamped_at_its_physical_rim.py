"""Join one returned wide-waist sphere to an entire nonrotational polar disk.

The disk and receiving sphere are restored once. The intervening Cartesian
position is fitted with both end two-jets clamped and a continuous origin bound.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.sparse import csr_matrix, eye, vstack

import r938_join_a_circle_orbit_tail_to_the_actual_wide_sphere_and_solve_its_physical_acceleration as previous
from r938_restore_the_positive_nonrotational_polar_disk_as_one_bounded_Cartesian_donor import ShallowDisk

END=previous.END
R=previous.R
AXIS=previous.AXIS
FIELDS=previous.FIELDS
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def multiply(a,b,inner=False):
    def f(i,j):
        v=a[i]*b[j]
        return v.sum(-1,keepdims=True) if inner else v
    return [f(0,0),f(0,1)+f(1,0),f(0,2)+f(2,0),
            f(0,3)+2*f(1,1)+f(3,0),f(0,4)+f(1,2)+f(2,1)+f(4,0),
            f(0,5)+2*f(2,2)+f(5,0)]


def plus(a,b):
    return [i+j for i,j in zip(a,b,strict=True)]


def constant(a,k,v=1.):
    y=[v*i for i in a]
    y[0]=y[0]+k
    return y


def reciprocal(d):
    k=1/d[0]
    return [k,-d[1]*k*k,-d[2]*k*k,
            (2*d[1]**2*k-d[3])*k*k,(2*d[1]*d[2]*k-d[4])*k*k,
            (2*d[2]**2*k-d[5])*k*k]


def transition(t,left,right):
    if not left<right:raise ValueError('Invalid radial interval')
    x=np.clip((t-left)/(right-left),0.,1.)
    y=x**3*(10+x*(-15+6*x))
    dy=30*x*x*(1-x)**2/(right-left)
    ddy=60*x*(1-x)*(1-2*x)/(right-left)**2
    return [v[:,None,None] for v in (y,dy,0*y,ddy,0*y,0*y)]


def azimuth(u,centers):
    """All vectors are equivariant under both vertical mirrors and half-turn."""
    a=np.cos(u);b=np.sin(u);z=0*u
    radial=np.array([[a,b,z],[-b,a,z],[-a,-b,z]]).transpose(0,2,1)
    tan=np.array([[-b,a,z],[-a,-b,z],[b,-a,z]]).transpose(0,2,1)
    vert=np.zeros_like(radial);vert[0,:,2]=1.
    even=[];odd=[]
    for k in (0,2,4,6):
        even.append((np.cos(k*u),-k*np.sin(k*u),-k*k*np.cos(k*u)))
        if k:odd.append((np.sin(k*u),k*np.cos(k*u),-k*k*np.sin(k*u)))
    q=np.cos(2*u);q1=-2*np.sin(2*u);q2=-4*q
    for center,width in centers:
        d=(q-center)/width
        a0=np.exp(-.5*d*d);a1=-d*a0/width;a2=(d*d-1)*a0/width**2
        g=(a0,a1*q1,a2*q1*q1+a1*q2)
        even.append(g)
        si,co=np.sin(2*u),np.cos(2*u)
        odd.append((g[0]*si,g[1]*si+2*g[0]*co,
                    g[2]*si+4*g[1]*co-4*g[0]*si))
    modes=[]
    for vectors,scalars in ((radial,even),(tan,odd),(vert,even)):
        for scalar in scalars:
            x,y,z=(a[:,None] for a in scalar)
            modes.append([vectors[0]*x,vectors[0]*y+vectors[1]*x,
                          vectors[0]*z+2*vectors[1]*y+vectors[2]*x])
    return np.asarray(modes).transpose(1,0,2,3),[len(even),len(odd),len(even)]


class Bridge:
    def __init__(self,cfg,disk):
        self.disk=disk;self.pace=cfg['pace'];self.rim=END-disk.rim/self.pace
        self.cut=cfg['cut'];self.left=cfg['blend_starts'];self.centers=cfg['angular_lobes']
        self.L=float(Fraction(cfg['D_upper_exact'])/2)
        if Fraction.from_float(self.L)!=Fraction(cfg['D_upper_exact'])/2:
            raise ValueError('The physical ball of this parent must be represented exactly')
        self.knots=np.r_[[self.cut]*4,cfg['radial_breaks'],[self.rim]*4]
        if np.any(np.diff(self.knots)<0):raise ValueError('Knots exceed the physical rim')
        n=len(self.knots)-4
        self.B=BSpline(self.knots,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.nr=n-6
        _,sizes=azimuth(np.asarray([0.]),self.centers)
        self.nm=sum(sizes);self.n=self.nr*self.nm
        self.bound=cfg['component_bound']
        self.eta=float(np.linalg.norm(np.array(sizes)*self.bound))
        if self.eta>=.82:raise ValueError('No uniform ball-automorphism margin')

    def radial(self,t):
        t=np.asarray(t);ok=(t>self.cut)&(t<self.rim)
        out=np.zeros((3,len(t),self.nr))
        for j in range(3):out[j,ok]=self.B(t[ok],nu=j)
        return out


class Position:
    def __init__(self,b,raw,ids,angles,rotation,start):
        self.b=b;self.t=raw['t'][ids];self.u=raw['source_u'][angles];self.p=raw['p'][ids].ravel()
        if np.max(abs(raw['material_theta'][ids][:,angles]-self.u))>2e-13:
            raise ValueError('Parent material label is no longer identity')
        if min(self.p)<=0 or max(self.t)>=END:raise ValueError('Unexpected old labels')
        self.radial=b.radial(self.t);self.mode,_=azimuth(self.u,b.centers)
        pos=[raw[f][ids][:,angles] for f in FIELDS]
        self.donor=b.disk.eval(self.t,self.u,END,b.pace,rotation)
        self.gate=transition(self.t,start,b.rim)
        # Direct assignment on hard pieces removes numerical cancellation at
        # exactly-zero endpoint weights. The underlying definition is C2 there.
        Y=plus(pos,multiply(self.gate,[a-z for a,z in zip(self.donor,pos,strict=True)]))
        tail=self.t>=b.rim
        for j in range(6):Y[j][tail]=self.donor[j][tail]
        self.x=[i/b.L for i in Y]
        self.sxx=multiply(self.x,self.x,True)
        self.rotation=rotation

    def jets(self,c):
        z=np.asarray(c).reshape(self.b.nr,self.b.nm)
        if np.max(abs(z))>self.b.bound+5e-10:raise ValueError('Displacement coefficient outside the uniform box')
        # The common scalar normalization in the ball formula cancels. Q at
        # the boundary remains anisotropic; there is no division by 1-|x|².
        coef=self.radial@z
        a=[np.einsum('tm,muc->tuc',coef[i],self.mode[j],optimize=True) for i,j in ORDERS]
        sa=multiply(a,a,True);xa=multiply(a,self.x,True)
        n1=constant(plus(self.sxx,[2*v for v in xa]),1.)
        n2=constant(sa,1.,-1.)
        d=constant(plus([2*v for v in xa],multiply(sa,self.sxx)),1.)
        if d[0].min()<.01:raise ValueError('Insufficient ball denominator')
        return [self.b.L*v for v in multiply(plus(multiply(n1,a),multiply(n2,self.x)),reciprocal(d))]

    def read(self,c,keep=False):
        return tensors(self.jets(c),self.p,keep)


def tensors(jets,p,keep):
    X,T,U,TT,TU,UU=jets
    N=np.cross(U,T);area=np.linalg.norm(N,axis=-1)
    if not np.all(np.isfinite(area)) or area.min()<1.e-13:raise ValueError('Degenerate sampling chart')
    N/=area[...,None]
    dot=previous.dot
    e,f,g=dot(T,T),dot(T,U),dot(U,U)
    l,m,n=dot(N,TT),dot(N,TU),dot(N,UU)
    h=(e*n+g*l-2*f*m)/(2*area**2);K=(l*n-m*m)/area**2
    out=dict(e=e,f=f/p[:,None],g=g/p[:,None]**2,
             k=abs(h)+np.sqrt(np.maximum(0.,h*h-K)),signed_angular=-n/g,
             flow=dot((X-R*N)*AXIS,N),Dminus=2*np.linalg.norm(X,axis=-1),area=area)
    if keep:out['jets']=jets
    return out


class PolarObservations:
    """One fixed new 512-angle observation at every native knot and midpoint."""
    def __init__(self,b,rotation):
        self.b=b;self.rotation=rotation
        disk=b.disk
        s=np.unique(np.r_[disk.arc,(disk.arc[:-1]+disk.arc[1:])/2])[1:]
        self.t=END-s/b.pace;self.u=np.arange(512)*2*np.pi/512
        self.p=s
        jets=disk.eval(self.t,self.u,END,b.pace,rotation)
        self.fixed=tensors(jets,self.p,True)

    def read(self,c,keep=False):
        return self.fixed


def whole(models,c,cfg,out=None):
    rows={};loc={};parts=[];b=models[0].b;pole_k=b.disk.polar_curvatures
    k=(max(float(np.max(abs(pole_k))),cfg['protected']['protected_sample_k']),['pole/prefix'])
    flow=(.23*(b.disk.height-R),['pole'])
    D=(max(2*b.disk.height,cfg['prefix_D_sample_lower']),['pole/prefix'])
    CM=(cfg['protected']['protected_common'],['prefix']);PH=(cfg['protected']['protected_phase'],['prefix'])
    minarea=np.inf
    for i,model in enumerate(models):
        y=model.read(c,keep=out is not None)
        item=dict(layout=[len(model.t),len(model.u)])
        for name,fn in [('k',np.argmax),('flow',np.argmin),('Dminus',np.argmax)]:
            a,j=np.unravel_index(fn(y[name]),y[name].shape)
            v=float(y[name][a,j]);w=[i,float(model.t[a]),float(model.u[j])]
            item[name]=[v,w]
            if name=='k' and v>k[0]:k=(v,w)
            if name=='flow' and v<flow[0]:flow=(v,w)
            if name=='Dminus' and v>D[0]:D=(v,w)
        minarea=min(minarea,float(y['area'].min()))
        for r,t in enumerate(model.t):
            rows.setdefault(float(t),[]).append((y['e'][r],y['f'][r]*model.p[r],
                                                 y['g'][r]*model.p[r]**2,model.u))
        if out is not None:
            item['file']=previous.record(out/('hard-position-'+str(i)+'.npz'),t=model.t,u=model.u,p=model.p,
               **dict(zip(FIELDS,y['jets'],strict=True)),pole=[0.,0.,b.disk.height],
               pole_shape=pole_k[::-1] if model.rotation else pole_k,
               pole_cartesian_stretches=[b.pace,b.pace],signed_angular=y['signed_angular'])
        parts.append(item)
    clocks=[]
    for t,group in sorted(rows.items()):
        e,f,g,u=[np.concatenate(a) for a in zip(*group,strict=True)]
        # Normalize jointly after assembling every layout at the very same t.
        # Restore the raw-angular metric in the exported common clock.
        scale=float(np.sqrt(g.mean()))
        f=f/scale;g=g/scale**2
        err,h1,h2=previous.common_ring(e,f,g);phase,i,j=previous.ordered(e,f,g)
        if err>CM[0]:CM=(err,[t])
        if phase>PH[0]:PH=(phase,[t,float(u[i]),float(u[j])])
        clocks.append([t,h1,h2*scale**2])
    if out is not None:loc['clock']=previous.record(out/'hard-shared-clock.npz',rows=clocks)
    return dict(common=CM[0],common_at=CM[1],phase=PH[0],phase_at=PH[1],
                k=k[0],k_at=k[1],focal=R*k[0]-1,free_flow=flow[0],flow_at=flow[1],
                D_sample_lower=D[0],D_at=D[1],min_area=minarea,layouts=parts,**loc)


def residual(model,c):
    v=model.read(c);e=v['e'];f=v['f'];g=v['g']
    a=e.mean(1)[:,None];b=g.mean(1)[:,None]
    x=e/a-1;y=f/np.sqrt(a*b);z=g/b-1
    defect=(abs(x+z)+np.hypot(x-z,2*y))/2
    directions=[]
    for w in np.arange(6)*np.pi/6:
        co,si=np.cos(w),np.sin(w)
        ri=(x+1)*co**2+2*y*co*si+(z+1)*si**2
        directions.append(ri.max(1)/ri.min(1)-1.)
    focus=np.maximum(0.,R*v['k']-1.)
    badflow=np.maximum(0.,(.025-v['flow'])/.1)
    # Include signed angular tensor residuals at every observed label, along
    # with ring maxima of physical curvature, common error and positive stretch.
    return np.column_stack([x,y,z,focus,badflow,2*defect.max(1),np.max(directions,axis=0),
                            focus.max(1),badflow.max(1)])


def rank(m):
    return max(2*m['common'],m['phase'],max(0.,m['focal']),max(0.,(.025-m['free_flow'])/.1))


def run(args,cfg,doc,save):
    def chk(ref):return previous.checked(args.input,ref)
    pin=cfg['orbit_parent'];pr=json.loads(chk(pin['summary']).read_bytes())
    with np.load(chk(pin['state']),allow_pickle=False) as state:
        if np.any(state['controls']!=0) or pr['winner']!='baseline':raise ValueError('Unexpected parent winner')
    raw=[]
    for ref in pin['maps']:
        with np.load(chk(ref),allow_pickle=False) as z:raw.append({k:z[k] for k in z.files})
    disk=ShallowDisk(chk(cfg['disk']),cfg['disk']['sha256'],cfg['P'],cfg['height'])
    proof=disk.origin_bound();doc['disk_bound']=proof;save()
    if Fraction(proof['extended_donor_bound'])>Fraction(cfg['D_upper_exact'])/2:
        raise ValueError('Independent Bernstein disk bound exceeds the inherited global ball')
    b=Bridge(cfg,disk);n=b.n
    doc.update(physical_rim=b.rim,D_upper_exact=cfg['D_upper_exact'],pole=disk.polar_curvatures.tolist(),
               uniform_ball_parameter_bound=b.eta,parameters=n,protected_until=b.cut,
               source_disk_symmetry_adjustment=disk.symmetry_projection_frobenius);save()
    def make(rotation,start,full):
        ans=[]
        for i,r in enumerate(raw):
            if full:ids=angles=slice(None)
            elif i==0:
                ids=np.unique(np.r_[np.arange(0,len(r['t']),cfg['train_stride']),
                                    np.argsort(abs(r['t']-b.rim))[:4]])
                angles=slice(None,None,2)
            elif i==2:
                ids=np.arange(cfg['train_offset'],len(r['t']),cfg['train_fine_stride'])
                angles=slice(None,None,6)
            elif i==3:
                ids=slice(None);angles=slice(None,None,8)
            else:continue
            ans.append(Position(b,r,ids,angles,rotation,start))
        return ans
    zero=np.zeros(n);best=None;coef=zero.copy();passno=0
    polar=[PolarObservations(b,rot) for rot in (0,1)]
    doc['polar_reads']=[]
    for po in polar:
        yy=po.fixed
        doc['polar_reads'].append(dict(rotation=po.rotation,layout=[len(po.t),len(po.u)],
            max_k=float(yy['k'].max()),flow_min=float(yy['flow'].min()),
            common=max(previous.common_ring(a,f,g)[0] for a,f,g in zip(yy['e'],yy['f'],yy['g'],strict=True)),
            phase=max(previous.ordered(a,f,g)[0] for a,f,g in zip(yy['e'],yy['f'],yy['g'],strict=True))))
    save()
    for rotation in (0,1):
        for start in cfg['blend_starts']:
            models=make(rotation,start,True)
            row=dict(rotation=rotation,start=start);doc['hard_seeds'].append(row)
            try:
                value=whole([*models,polar[rotation]],zero,cfg);row['metrics']=value
                if best is None or rank(value)<rank(best):best=value;choice=(rotation,start)
            except (ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:
                row['error']=repr(exc)
            save()
        del models
    if best is None:raise ValueError('All distinct hard-disk initial positions were singular')
    rot,start=choice;doc.update(selected_pose=rot,selected_blend_start=start)
    work=make(rot,start,False);held=[*make(rot,start,True),polar[rot]]
    for stage,budget in enumerate(cfg['stage_evaluations']):
        base=coef.copy();f0=[residual(m,base) for m in work]
        weights=[];mat=[]
        for m,r0 in zip(work,f0,strict=True):
            nu=len(m.u);weight=np.ones(r0.shape)
            weight[:,:-4]/=np.sqrt(nu)
            weight*=(1+np.minimum(abs(r0),8.))**cfg['peak_exponents'][stage]/np.sqrt(len(m.t))
            weights.append(weight)
            active=np.any(abs(m.radial)>0,axis=0)
            mat.append(csr_matrix(np.repeat(np.repeat(active,r0.shape[1],axis=0),b.nm,axis=1)))
        mat=vstack(mat+[eye(n,format='csr')],format='csr')
        def fun(z):
            return np.r_[np.concatenate([(residual(m,z)*w).ravel() for m,w in zip(work,weights,strict=True)]),
                         cfg['regularization']*(z-base)]
        sol=least_squares(fun,base,bounds=(-b.bound,b.bound),jac_sparsity=mat,tr_solver='lsmr',
                         max_nfev=budget,xtol=1e-7,ftol=1e-7,gtol=1e-7,x_scale=.01)
        stageinfo=dict(stage=stage,nfev=sol.nfev,njev=sol.njev,cost=sol.cost,
                       optimality=sol.optimality,status=sol.status,message=sol.message)
        stageinfo['plan']=previous.record(args.out/f'plan-{stage}.npz',parent=base,proposal=sol.x,
                                          radial_knots=b.knots,rotation=rot,blend_start=start)
        doc['stages'].append(stageinfo);save()
        for alpha in (1.,.5,.25):
            c=base+alpha*(sol.x-base)
            ident=previous.record(args.out/f'trial-{stage}-{alpha}.npz',controls=c)
            row=dict(stage=stage,fraction=alpha,controls=ident);doc['trials'].append(row);save()
            try:
                m=whole(held,c,cfg)
                row.update(metrics=m,score=rank(m))
                if rank(m)<rank(best)-1e-8:
                    best=m;coef=c.copy();passno+=1
                    doc['last_selected']=ident
                save()
            except (ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:
                row['error']=repr(exc);save()
    doc['winner']=previous.record(args.out/'frozen-positive-disk-bridge.npz',controls=coef,
                  rotation=rot,blend_start=start,radial_knots=b.knots,angular_lobes=b.centers,
                  disk_SHA=cfg['disk']['sha256'],parent_SHA=pin['state']['sha256'])
    doc['accepted_improvements']=passno
    doc['final']=whole(held,coef,cfg,out=args.out);save()
    doc['status']='complete';save()


def main():
    p=argparse.ArgumentParser()
    for a in ('config','input','out'):p.add_argument('--'+a,required=True,type=Path)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(args.config.read_bytes());tic=time.perf_counter_ns()
    doc=dict(status='entered',hard_seeds=[],stages=[],trials=[],old_disk_solves=0,old_orbit_fits=0,
        scope='One finite two-jet matched positive disk on the complete reflected wide-sphere candidate. '
              'The hard polar cap is a fixed registered finite interpolation of the unique returned disk. '
              'The inherited origin bound is continuous. Common metric, curvature, support and immersion are sampled. '
              'The exact Smyth disk and the original exact Cauchy shoulder are separate mathematical comparison fields.')
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic
        tmp=args.out/'summary.tmp';tmp.write_text(json.dumps(doc,default=previous.serial,allow_nan=False)+'\n')
        tmp.replace(args.out/'summary.json')
    try:run(args,cfg,doc,save)
    except Exception as exc:doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
