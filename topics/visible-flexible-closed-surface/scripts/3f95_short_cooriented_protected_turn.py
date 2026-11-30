"""Cooriented inlay with material turns constant on the original positive-curvature probes."""
import argparse
import hashlib
import importlib.util
import json
import inspect
import textwrap
from pathlib import Path
import subprocess
from types import SimpleNamespace

import numpy as np

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('fixed_transverse',HERE/'3f95_short_cooriented_exact_transverse.py')
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
M,J,X=C.M,C.J,C.X
RAW_RULE=C.Rule
RAW_GRID=C.Grid
CENTERS=np.array([-3.75,-2.75,-1.5,-.5,1.5,2.75,3.75])
HALF_WIDTHS=np.array([.12,.12,.018,.018,.018,.12,.12])


def step(q):
    z=np.clip(q,0.,1.)
    return z**3*(10+z*(-15+6*z)),30*z*z*(1-z)**2


def grip_conditioned_data():
    code=inspect.getsource(M.Rule.data)
    edits=[
        ('wd,xd=self.native(t)[1:]','wd,xd,native_turn=native_arrays_fn(self,t)'),
        ('vb,vyb=N.turning(self,t)', '''vb,vxb,vxxb,vyb=native_turn
        ih=self.ordered+np.searchsorted(self.knots,self.seed.H_CENTER)
        vh,vhx,vhxx=vb[:,[ih]],vxb[:,[ih]],vxxb[:,[ih]]
        central=vb-vh+np.cos(t)
        bc=central*self.kh;bcx=(vxb-vhx)*self.kh;bcxx=(vxxb-vhxx)*self.kh
        theta=self.seed.THETA;a0=self.a[:,None];pa=self.ap[:,None];da=self.app[:,None]
        base=theta*a0*bc
        basex=theta*(pa*bc+a0*bcx)
        basexx=theta*(da*bc+2*pa*bcx+a0*bcxx)
        basey=theta*a0*(vyb*self.kh+central*self.khy)
        vyb=(1-self.kh)*vyb-vb*self.khy
        vb=(1-self.kh)*vb
        vxb=(1-self.kh)*vxb
        vxxb=(1-self.kh)*vxxb'''),
        ('vx=a(1,1,self.turn);vxx=a(1,2,self.turn)','vx=vxb+a(1,1,self.turn);vxx=vxxb+a(1,2,self.turn)'),
        ('for j in range(12):','for j in range(25):'),
        ('dz=np.linalg.solve(mat,rr);z0-=dz', '''dz=np.linalg.solve(mat,rr)
                step=1.
                while step>1/128 and np.linalg.norm(residual(z0-step*dz)[0])>=np.linalg.norm(rr):step/=2
                z0-=step*dz'''),
        ('p=ai*(z0[0]*vi+z0[1]*hi)','p=base[i,:k]+ai*(z0[0]*vi+z0[1]*hi)'),
        ('psi=lam*v+chi*h','psi=base+lam*v+chi*h'),
        ('part=lam*vx','part=basex+lam*vx'),
        ('part=2*lx*vx+lam*vxx','part=basexx+2*lx*vx+lam*vxx'),
        ('psiy=lam*vy+chi*self.hy','psiy=basey+lam*vy+chi*self.hy')]
    for old,new in edits:
        if code.count(old)!=1:raise ValueError(old)
        code=code.replace(old,new)
    env=dict(vars(M),native_arrays_fn=C.native_arrays)
    exec(compile(textwrap.dedent(code),str(__file__),'exec'),env)
    return env['data']


class Rule(RAW_RULE):
    data=grip_conditioned_data()
    def __init__(self,seed,x,y,order):
        s=SimpleNamespace(**vars(seed));w=s.WIDTH
        s.Y_KNOTS=np.unique(np.r_[s.Y_KNOTS,w*(CENTERS-HALF_WIDTHS),w*(CENTERS+HALF_WIDTHS),
                                  -3.55*w,3.55*w,s.H_CENTER])
        super().__init__(s,x,y,order)
        yy=self.all_y[:,None]
        h,dh=step((yy/w-CENTERS+HALF_WIDTHS)/(2*HALF_WIDTHS))
        self.turn=h[:,:-1]-h[:,1:]
        dd=dh/(w*2*HALF_WIDTHS)
        self.turn_y=dd[:,:-1]-dd[:,1:]
        a,ad=step((4-abs(self.all_y)/w)/.45)
        # The initial and final grip tangents are prescribed by an inhomogeneous term.
        # Both moment directions vanish on its complete open material rectangle.
        self.kh=self.turn[:,3][None,:].copy();self.khy=self.turn_y[:,3][None,:].copy()
        self.h=a[None,:]*(1-self.kh)
        self.hy=(-np.sign(self.all_y)*ad/(.45*w))[None,:]*(1-self.kh)-a[None,:]*self.khy
        zz=(self.all_y/w+3.75)/.12
        bump=np.maximum(0.,1-zz*zz)
        self.turn[:,3]=bump**3
        self.turn_y[:,3]=-6*zz*bump**2/(.12*w)
        # The first coordinate has both reflection colors on the whole true width.
        z=yy/(4*w);v=np.maximum(0.,1-z*z)
        cols=[]
        for k,odd in [(0,False),(1,False),(1,True),(2,False),(2,True),(3,False)]:
            f=np.pi*k
            tr=np.sin(f*z) if odd else np.cos(f*z)
            tr1=f*np.cos(f*z) if odd else -f*np.sin(f*z)
            tr2=-f*f*tr
            cols.append((v**3*tr,(-6*z*v*v*tr+v**3*tr1)/(4*w),
                         ((-6*v*v+24*z*z*v)*tr-12*z*v*v*tr1+v**3*tr2)/(4*w)**2))
        self.yder=[np.column_stack([k[d][:,0] for k in cols]) for d in range(3)]


def install():
    X.NY=6
    M.SHAPE=J.SHAPE=(2,X.NX,X.NY,5)
    C.Rule=M.Rule=Rule


def atlas():
    q=json.loads(subprocess.check_output(['node',HERE/'3f95_short_cooriented_material_atlas.cjs']))
    x,y=np.array(q['x']),np.array(q['y'])
    signs=np.array(q['signs'])
    mask=np.array(q['K']).reshape(len(x),len(y))>.001
    if np.any(mask[:,signs==0]):
        raise ValueError('the true metric has an unmapped positive-curvature probe')
    return x,y,signs,mask


def signed_observation(seed,c,nt):
    x,y,signs,mask=atlas()
    R=Rule(seed,x,y,5);R.coefficient=c;gg=R.target()
    slope=abs(R.turn_y[R.ordered+R.knot_id]).max(axis=-1)
    if np.max(slope[mask.any(axis=0)])>1e-10 or np.max(abs(R.hy[0,R.ordered+R.knot_id][mask.any(axis=0)]))>1e-10:
        raise AssertionError('the added turn is varying on a protected material coordinate')
    counts=[0,0];minimum=np.inf;worst=None
    for t in np.linspace(0,np.pi,nt):
        p,_=R.phase(t,gg);n=np.cross(p[1],p[2]);n/=np.linalg.norm(n,axis=2)[:,:,None]
        ky=np.einsum('xyi,xyi->xy',p[5],n)/np.einsum('xyi,xyi->xy',p[2],p[2])
        score=ky*signs[None,:]
        min_idx=np.unravel_index(np.where(mask,score,np.inf).argmin(),mask.shape)
        lo=score[min_idx]
        if lo<minimum:minimum=lo;worst=[x[min_idx[0]],y[min_idx[1]],t]
        counts[0]+=int(np.count_nonzero(mask&(score>0.)));counts[1]+=int(np.count_nonzero(mask&(score<=0.)))
    return dict(same=counts[0],opposite=counts[1],min_signed=float(minimum),site=worst,phases=nt)


def end_support(seed,c):
    result=M.endcheck(seed,c)
    a=result['first'];b=result['second'];delta=a['angle']-b['angle']
    # The original lower flat face contains this farther physical point (4d7727f2).
    result['held_support']=(.70960-a['center'][1])*np.sin(delta)-.228056473465*(1-np.cos(delta))+a['center'][2]*np.cos(delta)-b['center'][2]
    return result


def fit(n):
    install()
    seed=M.N.Surface(8).s
    grids=[C.Grid(seed,*C.points(*q),5) for q in [(12,24,6,.19),(19,35,9,.61)]]
    hold=C.Grid(seed,*C.points(29,53,12,.37),5)
    J.jac_site=M.jac_site
    co=np.zeros(M.SHAPE)
    def obs(c):return [v.physical(c) for v in grids]
    old=obs(co);h0=hold.physical(co)
    orient=signed_observation(seed,co,13)
    print(json.dumps(dict(stage='protected_parent',observations=old,independent=h0,held=end_support(seed,co),positive_metric=orient)),flush=True)
    for i in range(n):
        blocks=[J.price(g,co) for g in grids]
        a=np.concatenate([q[0] for q in blocks]);j=np.concatenate([q[1] for q in blocks]);del blocks
        d=C.W.P.exchange(a,j);del a,j
        qualified=[]
        for scale in (1.,.5,.25,.125,.0625):
            c=co+scale*d
            try:
                v=obs(c);supp=end_support(seed,c)
            except (ArithmeticError,np.linalg.LinAlgError) as exc:
                print(json.dumps(dict(stage='protected_trial_unclosed',step=i,scale=scale,reason=str(exc))),flush=True)
                continue
            print(json.dumps(dict(stage='protected_trial',step=i,scale=scale,obs=v,held=supp['held_support'])),flush=True)
            if all(z['peak']<p['peak']-1e-13 and z['K']<9.03 and z['G']<2e-12 for z,p in zip(v,old)) and supp['held_support']>.055288557:
                qualified.append((max(z['peak'] for z in v),scale,v,c))
        if not qualified:
            break
        for _,scale,v,c in sorted(qualified,key=lambda k:k[0]):
            trial=signed_observation(seed,c,13)
            if trial['opposite']<=orient['opposite']:
                co,old,orient=c,v,trial
                print(json.dumps(dict(stage='protected_accepted',step=i,scale=scale,observations=v,positive_metric=trial,
                                     sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest())),flush=True)
                break
        else:break
    print(json.dumps(dict(stage='protected_independent',original=h0,actual=hold.physical(co),positive_metric=orient,
                          sha=hashlib.sha256(co.astype('<f8').tobytes()).hexdigest(),controls=co.tolist())),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--steps',type=int)
    a=p.parse_args()
    if a.fixture:
        install();C.checking()
    if a.steps is not None:fit(a.steps)
