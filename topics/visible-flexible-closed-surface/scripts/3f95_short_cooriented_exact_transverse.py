"""Reconstruct the true cooriented polynomial with the original R407 transverse metric."""
import argparse
from types import SimpleNamespace
import functools
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import subprocess
import tempfile
import textwrap

import numpy as np

HERE = Path(__file__).resolve().parent
def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name+'.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

W = load('3f95_short_unequal_whole_taper_turning')
M, J, X = W.M, W.J, W.M.X
ACCESS = HERE / '3f95_short_cooriented_amplitude_rows.cjs'
TMP = tempfile.TemporaryDirectory(prefix='cooriented-amplitudes-')
WORK = Path(TMP.name)


@functools.lru_cache(maxsize=1)
def joins():
    return np.array(json.loads(subprocess.check_output(['node', ACCESS, '--cuts'])))


def coefficients(y, t, test=None):
    key = hashlib.sha256(y.tobytes()+np.float64(t).tobytes()).hexdigest()
    recipe, output = WORK/(key+'.json'), WORK/(key+'.bin')
    ref = None
    if test is not None or not output.exists():
        cfg = dict(y=y.tolist(), t=float(t))
        if test is not None:
            cfg['test'] = list(test)
        recipe.write_text(json.dumps(cfg))
        raw = subprocess.check_output(['node', ACCESS, recipe, output])
        if test is not None:
            ref = np.array(json.loads(raw))
    return np.memmap(output, dtype='<f8', mode='r', shape=(len(y),63)), ref


def polynomial(c, a, power):
    """Real polynomial with powers power+2i and its two amplitude derivatives."""
    v = np.zeros((len(a), len(c))); d = v.copy(); dd = v.copy()
    for j in reversed(range(c.shape[1])):
        k = power+2*j
        h = c[:, j][None,:]
        v += a**k*h
        if k:
            d += k*a**(k-1)*h
        if k >= 2:
            dd += k*(k-1)*a**(k-2)*h
    return v,d,dd


def native_arrays(rule, t):
    c,_ = coefficients(rule.all_y,t)
    a,p,d,j = (z[:,None] for z in (rule.a,rule.ap,rule.app,rule.appp))
    k=rule.ordered
    u,ua,uaa=polynomial(c[k:,30:41],a,1)
    X0=(rule.x[:,None]-p*u,1-d*u-p*p*ua,-j*u-3*p*d*ua-p**3*uaa)
    v,va,vaa=polynomial(c[:,41:52],a,1)
    vv=polynomial(c[:,52:63],a,1)[0]
    w=(-p*v,-d*v-p*p*va,-j*v-3*p*d*va-p**3*vaa,-p*vv)
    # The unscaled angle is atan(a*Q). Evaluating the removable quotient
    # atan(a*Q)/a on the flat seam avoids the subtraction of two O(1/a) terms.
    C,Ca,Caa=polynomial(c[:,10:15],a,2)
    B,Ba,Baa=polynomial(c[:,15:20],a,0)
    den=1+C
    Q=B/den;Qa=(Ba-Q*Ca)/den;Qaa=(Baa-2*Qa*Ca-Q*Caa)/den
    z=a*a*Q*Q
    if z.max()>.025:
        raise ArithmeticError(('atan series range',float(z.max())))
    za=2*a*Q**2+2*a*a*Q*Qa
    zaa=2*Q**2+8*a*Q*Qa+2*a*a*(Qa*Qa+Q*Qaa)
    h=0.;dh=0.;ddh=0.
    # The tail has magnitude < .025^18/37. The first two derivatives
    # are also computed by Horner iteration on the same polynomial.
    for i in reversed(range(18)):
        ddh=ddh*z+2*dh;dh=dh*z+h;h=h*z+(-1)**i/(2*i+1)
    T=rule.seed.THETA
    turn=Q*h/T
    ta=(Qa*h+Q*dh*za)/T
    taa=(Qaa*h+2*Qa*dh*za+Q*(ddh*za*za+dh*zaa))/T
    Cy=polynomial(c[:,20:25],a,2)[0]
    By=polynomial(c[:,25:30],a,0)[0]
    Qy=(By-Q*Cy)/den
    ty=Qy*(h+2*z*dh)/T
    return w,X0,(turn,p*ta,d*ta+p*p*taa,ty)


def replace_data():
    old=inspect.getsource(M.Rule.data)
    replacements=[
        ('wd,xd=self.native(t)[1:]','wd,xd,native_turn=native_arrays(self,t)'),
        ('vb,vyb=N.turning(self,t)','vb,vxb,vxxb,vyb=native_turn'),
        ('vx=a(1,1,self.turn);vxx=a(1,2,self.turn)', 'vx=vxb+a(1,1,self.turn);vxx=vxxb+a(1,2,self.turn)')]
    for previous,new in replacements:
        if old.count(previous)!=1:
            raise ValueError(previous)
        old=old.replace(previous,new)
    env=dict(vars(M),native_arrays=native_arrays)
    exec(compile(textwrap.dedent(old),str(__file__),'exec'),env)
    return env['data']


class Rule(W.Rule):
    data=replace_data()

    def __init__(self, seed, x,y,order):
        cfg=SimpleNamespace(**vars(seed))
        cfg.Y_KNOTS=np.unique(np.r_[seed.Y_KNOTS,joins()])
        super().__init__(cfg,x,y,order)

    def target(self):
        # This always uses type R407's original transverse position,
        # including all 48 frozen phases, prior to the new shape read.
        return X.B.Rule.target(self)


class Grid(X.Grid):
    physical=X.Grid.sample

    def __init__(self,seed,x,y,t,order):
        self.x,self.y,self.t=map(np.array,(x,y,t))
        self.rule=Rule(seed,self.x,self.y,order)
        self.gg=self.rule.target()
        self.target=seed.frozen_metric(self.x,self.y,12)
        self.name=(len(x),len(y),len(t))


def points(nx,ny,nt,offset):
    x=np.unique(np.r_[.111,.252,.42,.111+.309*np.arange(9)/8,
                      .111+.309*(np.arange(nx)+offset)/nx])
    landmarks=[.009594,.0096,.00465,.00485,.00505]
    y=np.unique(np.r_[-.0388,.0388,0.,landmarks,
                      .0097*(np.arange(ny)+offset)/ny*8-.0388,
                      (.0097*np.arange(-4,5))[1:-1]])
    t=np.unique(np.r_[0.,np.pi,(np.arange(nt)+offset)*np.pi/nt])
    return x,y,t


def checking():
    s=M.N.Surface(8).s
    x=[-.252,0.,.111,.252,.4,.42]
    y=np.array([-.0388,-.01422,0,.00465,.00485,.00505,.009594,.0096,.0388])
    r=Rule(s,x,y,4);t=.67
    c,ref=coefficients(y,t,x)
    w,xx,v=native_arrays(r,t)
    ii=r.ordered+r.knot_id
    check=max(float(abs(actual-want).max()) for actual,want in [
        (xx[0][:,r.knot_id],ref[:,:,0,0]),(xx[1][:,r.knot_id],ref[:,:,1,0]),
        (xx[2][:,r.knot_id],ref[:,:,3,0]),(w[0][:,ii],ref[:,:,2,0]),
        (w[1][:,ii],ref[:,:,4,0]),(w[3][:,ii],ref[:,:,5,0]),
        (r.a[:,None]*s.THETA*v[0][:,ii],np.arctan2(ref[:,:,2,2],ref[:,:,2,1]))])
    # Roundoff in the two differently partitioned polynomial primitives is retained here.
    if check>2e-10:
        raise ArithmeticError(('actual first-moment coefficient comparison',check))
    gg=r.target();coef=np.zeros(M.SHAPE);coef[0,1,2,1]=.11;coef[1,2,1,3]=-.07
    r.coefficient=coef;field,beta=r.phase(t,gg)
    ii0,jj=np.indices((len(x),len(y)));idx=(ii0.ravel(),jj.ravel())
    Jc=M.jac_site(r,t,idx,field);err=[]
    for dim in [(0,1,2,1),(1,2,1,3)]:
        vec=np.zeros_like(coef);vec[dim]=.002
        r.coefficient=coef+vec;ja=r.phase(t,gg)[0]
        r.coefficient=coef-vec;jb=r.phase(t,gg)[0]
        derivative=(s.first_form(ja)-s.first_form(jb))/.004
        col=Jc[(slice(None),slice(None))+dim]
        err.append([float(abs(derivative[idx]-col).max()),float(abs(col).max())])
    sig=np.array([-1.,1.,1.])
    parity=max(float(abs(q[0]-q[3]*sig*(-1 if i in (1,4) else 1)).max()) for i,q in enumerate(field))
    # The target derivative g_yy is split as g_yy-1; compare on the actual requested y.
    gram=s.first_form(field)
    gerr=float(abs(gram[:,:,2]-1-gg[0][:,r.ordered+r.knot_id]).max())
    if parity>2e-10 or gerr>2e-14 or max(z[0] for z in err)>5e-11:
        raise ArithmeticError(('nonzero corrected position',parity,gerr,err))
    print(json.dumps(dict(zero_parent_six_components=check,nonzero_jac=err,reflection=parity,transverse=gerr,
                          angular_nodes=r.ordered,closure=r.last[2])),flush=True)


def run(steps):
    s=M.N.Surface(8).s
    grids=[Grid(s,*points(*p),4) for p in [(12,24,6,.19),(19,35,9,.61)]]
    hold=Grid(s,*points(29,53,12,.37),5)
    coef=np.zeros(M.SHAPE)
    J.jac_site=M.jac_site
    def obs(gs,c):return [g.physical(c) for g in gs]
    rows=obs(grids,coef);h0=hold.physical(coef)
    print(json.dumps(dict(stage='cooriented_exact_G_parent',training=rows,hold=h0)),flush=True)
    # The explicit end check uses the new cooriented rule at the held rectangle.
    M.Rule=Rule
    for i in range(steps):
        blocks=[J.price(g,coef) for g in grids]
        A=np.concatenate([b[0] for b in blocks]);B=np.concatenate([b[1] for b in blocks])
        del blocks
        step=W.P.exchange(A,B);del A,B
        candidates=[]
        for a in (1.,.5,.25,.125,.0625):
            c=coef+a*step;v=obs(grids,c);he=M.endcheck(s,c)
            print(json.dumps(dict(stage='cooriented_trial',iteration=i,scale=a,observations=v,held=he['held_support'])),flush=True)
            if all(e['peak']<p['peak']-1e-13 and e['K']<9.03 and e['G']<8e-15 for e,p in zip(v,rows)) and he['held_support']>.05536:
                candidates.append((max(e['peak'] for e in v),a,c,v))
        if not candidates:
            break
        _,a,coef,rows=min(candidates,key=lambda row:row[0])
        print(json.dumps(dict(stage='cooriented_accepted',iteration=i,scale=a,observations=rows,
                              controls_sha256=hashlib.sha256(coef.astype('<f8').tobytes()).hexdigest())),flush=True)
    print(json.dumps(dict(stage='cooriented_independent',parent=h0,child=hold.physical(coef),
                          controls_sha256=hashlib.sha256(coef.astype('<f8').tobytes()).hexdigest(),controls=coef.tolist())),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--fixture',action='store_true');parser.add_argument('--steps',type=int)
    args=parser.parse_args()
    if args.fixture:checking()
    if args.steps is not None:run(args.steps)
