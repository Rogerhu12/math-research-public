"""Price the four-step world's own registered marks, radius, and both ends using the literal returned coefficients."""
from pathlib import Path
from fractions import Fraction
import json,sys
import numpy as np
from flint import arb,ctx
import r940_certify_both_actual_diameters_and_marked_positions_of_the_sphere_after_releasing_its_initial_tenth_degree_profile as parent

dy=parent.dy
def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]

def rotate_latitude(p,world):
    axes=[(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,2,-1),(-1,1,2)]
    for i,(axis,degree) in enumerate(zip(axes,world['levels'])):
        n=[arb(k)/arb(sum(k*k for k in axis)).sqrt() for k in axis]
        assert all(abs(k-dy(float(l)))<arb('3e-16') for k,l in zip(n,world['axes'][i]))
        z=parent.dot(n,p)
        f,b=[dy(float(k))*parent.legendre(int(degree),z)[0] for k in world['latitude_and_twist'][i,0]]
        v=[k-z*l for k,l in zip(p,n)]
        r=(1-2*z*f-(1-z*z)*f*f).sqrt()
        j=z+(1-z*z)*f
        u=cross(n,v)
        p=[r*(b.cos()*k+b.sin()*l)+j*w for k,l,w in zip(v,u,n)]
    assert abs(parent.dot(p,p)-1)<arb('1e-30')
    return p

def interval(bounds):
    return dy(float(bounds[0])).union(dy(float(bounds[1])))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=Path(sys.argv[2]),Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda f:np.load(next(root.rglob(f)))
    state=get('actual-repaired-focal-and-material-spherical-contact-position.npz')
    release=get('actual-fold-sphere-with-both-endpoints-and-own-initial-diameter-released.npz')
    old=get('literal-physical-tenth-degree-mode-axes-and-support-basis.npz')
    base=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    orig=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    for k in release.files:
        assert np.array_equal(state[k],release[k])
    axes,ell,c,mode=parent.native_coefficients(release,base)
    assert np.array_equal(axes,old['axes']) and np.array_equal(ell,old['degrees']) and np.array_equal(mode,old['mode_matrix'])
    q=[dy(float(k)) for k in state['fold_time_coefficients'][0]]
    v=[sum(dy(float(t))*a for t,a in zip(row,q)) for row in state['fold_guide']]
    start=len(base['axes'])
    for j,row in enumerate(mode):
        c[1][start+j]+=sum(dy(float(t))*a for t,a in zip(row,v) if t)
    print('THE COMPLETE TWO NEW TIME CONTROLS VANISH INITIALLY; INCORPORATED ALL TERMINAL PROFILE COEFFICIENTS',len(v),flush=True)
    prev=json.loads(next(root.rglob('directed-higher-degree-physical-initial-and-terminal-diameter-and-macro.json')).read_text())
    assert all(prev['passes'])
    initial=json.loads(next(root.rglob('directed-moment-bounds-section-0.json')).read_text())
    s0=interval(initial['scale']);d0=interval(initial['offset']);diam0=interval(prev['sections'][0]['diameter_bounds'])
    assert diam0.upper()<arb('7.103375')
    F=parent.samples(axes,ell,[c[1]])[0];n=cfg['shape_grid'];grid,U,low,W,A=parent.geomlimits(F,n)
    (a,m),ng,error=parent.moments(F,low,W,A)
    raw=parent.mass.build_samples(base['axes'],orig['coeff'][[0]])[:,:,0]
    (a0,m0),_,_=parent.price.true_moments(raw)
    s=((m0*m0-4*arb.pi()*a0)/(m*m-4*arb.pi()*a)).sqrt()
    d=dy(float(bal['offset']))+dy(float(frozen['offset']))+(m0-s*m)/(4*arb.pi())
    asbox=lambda z:(float(z.lower())-2e-12,float(z.upper())+2e-12)
    jac,support,H=parent.cell_geometry(grid,U,n,asbox(s),asbox(d))
    assert jac>0 and support>0
    diam1=s*parent.diam(F,H,cfg['diameter_grid'])+2*d
    ax=[[dy(float(x)) for x in row] for row in axes]
    mats=[[[dy(float(y)) for y in v] for v in arr] for arr in frozen['field'][:2]]
    polys=parent.prior.angular.polynomials(int(np.sqrt(len(mats[0])))-1)
    pts=[[],[]]
    for vec in frozen['marked']:
        p=parent.prior.initial.e.unit([dy(float(k)) for k in vec])
        for j,vv in enumerate((p,rotate_latitude(p,state))):
            nm=parent.prior.angular.mapped(vv,mats[j],polys)
            pts[j].append(parent.point(nm,ax,ell,c[j],(s0,s)[j],(d0,d)[j]))
    signs=[parent.price.signed(*pts,w,h) for w,h in zip(frozen['weights'],(1,-1))]
    factors=[1-(2+Fraction(int(l)*(int(l)+1),2))*sum(abs(Fraction.from_float(float(v))) for v in row[:,0]) for l,row in zip(state['levels'],state['latitude_and_twist'])]
    assert all(f>0 for f in factors)
    product=np.prod(np.array(factors,dtype=object));target=3*diam0.upper()/10
    result=dict(initial=asbox(diam0),terminal=asbox(diam1),area=asbox(a),mean=asbox(m),scale=asbox(s),offset=asbox(d),
      all_time_new_area_factors=[str(x) for x in factors],area_product=str(product),area_product_decimal=float(product),
      terminal_geometry=[jac,support,H],diameter_gap_lower=str(((diam1.lower()-diam0.upper())/2).lower()),
      signs_lower=[str(x.lower()) for x in signs],required_upper=str(target.upper()),mark_passes=[bool(x>target) for x in signs],grid=ng)
    print('TRUE FINAL MARKS AND UNMARKED GAP AFTER THE FOUR FOCAL CONTACT REPAIRS',result,flush=True)
    (out/'actual-directed-final-sphere-and-material-labels-after-four-contact-repairs.json').write_text(json.dumps(result))
    assert all(result['mark_passes']) and diam1.lower()>diam0.upper()
if __name__=='__main__':main()
