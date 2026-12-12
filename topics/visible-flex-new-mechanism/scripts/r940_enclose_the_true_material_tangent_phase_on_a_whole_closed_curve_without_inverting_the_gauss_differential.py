"""Exact finite Fourier enclosure of both material jets followed by a fold-regular physical position test."""
from pathlib import Path
import json,math,sys
import numpy as np
from flint import arb,ctx
import r940_enclose_the_target_metric_square_root_around_a_complete_material_loop_of_the_six_step_spherical_pair as old
A,dy,dot,cross=old.A,old.dy,old.dot,old.cross

def norm2(v):
    lo=sum((q.abs_lower()**2 for q in v),arb(0))
    hi=sum((q.abs_upper()**2 for q in v),arb(0))
    return lo.union(hi)
def norm(v):
    q=norm2(v);return max(arb(0),q.lower()).sqrt().union(q.upper().sqrt())
def unit(v):
    n=norm(v)
    if not n>0:raise ArithmeticError("unresolved frame length")
    return v/n

class Price:
    def __init__(self,seed,center,radius,axis,scale,offset):
        self.loop=old.Loop(seed,center,radius,axis,scale,offset)
        lo=self.loop;L=math.isqrt(len(lo.cc[0]))-1;order=2*L+3
        # Along the material circle each Cartesian polynomial and its two sphere
        # directional derivatives have degree at most L; both direction frames
        # are themselves trigonometric of degree at most one.
        ang=[2*arb.pi()*i/order for i in range(order)]
        samples=[]
        for phi in ang:
            si,cs=phi.sin(),phi.cos();P=lo.b*cs+lo.c*si;v=-lo.b*si+lo.c*cs
            p=lo.center*lo.cs+P*lo.si;dp=A([-lo.center*lo.si+P*lo.cs,v]).T
            row=[]
            for c in lo.cc:
                h,z=old.material_raw(p,dp,c,lo.bank);row.extend(h);row.extend(z.ravel())
            samples.append(row)
        samples=A(samples);self.a=[samples.sum(axis=0)/order];self.b=[0]
        for j in range(1,L+1):
            self.a.append((A([(j*x).cos() for x in ang])@samples)*(arb(2)/order))
            self.b.append((A([(j*x).sin() for x in ang])@samples)*(arb(2)/order))
    def value(self,phi):
        x=self.a[0].copy()
        for j in range(1,len(self.a)):x+=self.a[j]*(j*phi).cos()+self.b[j]*(j*phi).sin()
        jets=[]
        for s in (0,9):jets.append(old.jetunit(x[s:s+3],x[s+3:s+9].reshape(3,2)))
        o=self.loop;X,D=old.unit_normal_and_position(*jets[0],o.axes,o.co[0],o.scale,o.offset)
        N,J=old.unit_normal_and_position(*jets[1],o.axes,o.co[1])
        d1,d2=D[:,0],D[:,1];n1,n2=J[:,0],J[:,1]
        v=norm(d2);a=norm(cross(d1,d2));assert v.is_finite() and a.is_finite()
        if not (v>0 and a>0):raise ArithmeticError("unresolved material metric")
        # g0-unit source frame with second vector along the oriented loop.
        h=dot(d1,d2)/norm2(d2);L1=(n1-h*n2)*v/a;L2=n2/v
        J2=cross(N,L2);plus=L1-J2;minus=L1+J2;pl=norm(plus)
        if not pl>0:raise ArithmeticError("unresolved conformal part of the normal derivative")
        E=cross(N,plus)/pl
        num=dot(o.e,E)*o.si*v
        # The world projection has length |e x N|. One is also a rigorous upper bound.
        length=min(arb(1),norm(cross(o.e,N)).upper())*o.si*v
        rat=norm(minus).upper()/pl.lower()
        return num,length,rat.upper()

def price(p,n,depth):
    num=arb(0);length=arb(0);r=arb(0);visited=0;deep=0
    def one(lo,hi,d):
        nonlocal num,length,r,visited,deep
        w=hi-lo
        try:z,l,k=p.value(lo.union(hi))
        except ArithmeticError:
            if not d:raise
            m=(lo+hi)/2;one(lo,m,d-1);one(m,hi,d-1);return
        if not(z.is_finite() and l.is_finite() and k.is_finite()):raise ArithmeticError("nonfinite enclosure")
        if d and (z.rad()>arb('.11') or k>arb('2.5')):
            m=(lo+hi)/2;one(lo,m,d-1);one(m,hi,d-1);return
        num+=w*z;length+=w*l;r=max(r,k);visited+=1;deep=max(deep,depth-d)
    for i in range(n):one(2*arb.pi()*i/n,2*arb.pi()*(i+1)/n,depth)
    h=num.abs_lower()/length.upper()
    floor=min(h/(1+arb(2).sqrt()*r),1/(2*max(arb(1),r)))
    return dict(initial_panels=n,leaves=visited,depth=deep,circulation=str(num),weighted_length_upper=str(length.upper()),anti_ratio_upper=str(r),epsilon_lower=str(floor.lower()))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    def get(x):return np.load(next(root.rglob(x)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    oldfield=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    # Use the literal archived material polynomial, not the unrounded array sum.
    saved=dict(seed);saved['field']=frozen['field'];saved['material']=np.zeros_like(seed['material'])
    assert np.array_equal(frozen['physical'],seed['physical'])
    off=dy(float(get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')['offset']))+dy(float(frozen['offset']))
    X=old.exact.mass.build_samples(seed['axes'],np.vstack((seed['physical'][[0]],oldfield['coeff'][[0]])))
    (A0,M0),_,_=old.exact.initial.price.true_moments(X[:,:,1]);(Ai,Mi),_,_=old.exact.initial.price.true_moments(X[:,:,0])
    scale=((M0*M0-4*arb.pi()*A0)/(Mi*Mi-4*arb.pi()*Ai)).sqrt();off+=(M0-scale*Mi)/(4*arb.pi())
    report=json.loads(next(root.rglob('closed-normal-loop-prices-and-candidate-geometry.json')).read_text())['coarse']
    rows=report.get('1',report.get('1.0'));model=old.search.Sphere(root,96);results=[]
    for center,radius,_ in rows[:cfg['try_loops']]:
        cc=np.asarray(center);pk=old.search.make(model,1.,cc[None],np.array([radius]),cfg['choice_angles'])
        axis=old.search.loop_rows(model,pk,model.P[1])[1][0];axis=axis/np.linalg.norm(axis)
        lp=Price(saved,center,radius,axis,scale,off)
        for n in cfg['grids']:
            rec=price(lp,n,cfg['depth']);rec.update(center=center,radius=radius,world_axis=axis.tolist());results.append(rec)
            print('DIRECTED FOLD-REGULAR TANGENT POSITION CIRCULATION',rec,flush=True)
            (out/'directed-fold-regular-tangent-circulation-on-the-literal-material-normal-field.json').write_text(json.dumps(results))
            if arb(rec['epsilon_lower'])>dy(cfg['stop_floor']):return
if __name__=='__main__':main()
