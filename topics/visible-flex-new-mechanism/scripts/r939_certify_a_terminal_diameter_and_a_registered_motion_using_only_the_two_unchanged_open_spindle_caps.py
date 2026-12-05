"""Directed endpoints of material pairs lying strictly inside the two retained physical spindle caps."""
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial.distance import cdist
import r939_evaluate_all_six_material_jets_of_the_portable_five_layout_spindle_from_polar_and_cartesian_control_arrays as portable


def ar(x):
    q=Fraction.from_float(float(x))
    return arb(q.numerator)/q.denominator


def dot(v,w):return sum(a*b for a,b in zip(v,w))


def cross(v,w):
    return [v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]]


def moved(z,coeff,it,side,theta,u,quadrature):
    S=ar(z['S']);i=1 if side>0 else 0;k=0 if it==0 else -1
    h,phase,yaw=map(ar,z[f'h_phase_yaw_{i}'][k])
    x,y,v,w=map(ar,z[f'quat_{i}'][k]);d=x*x+y*y+v*v+w*w
    R=[[1-2*(y*y+v*v)/d,2*(x*y-v*w)/d,2*(x*v+y*w)/d],
       [2*(x*y+v*w)/d,1-2*(x*x+v*v)/d,2*(y*v-x*w)/d],
       [2*(x*v-y*w)/d,2*(y*v+x*w)/d,1-2*(x*x+y*y)/d]]
    omega=list(map(ar,coeff[i,k,:3]));h+=ar(coeff[i,k,3])
    st,ct=theta.sin(),theta.cos();beta=side*u-phase
    eta=(st*beta.cos()).asin();phi=(st*beta.sin()/ct).atan()/h
    dmin=(1-(h*theta.sin())**2).sqrt()
    if not (h>0 and dmin>0 and theta<ar(z['inner'])):raise ValueError('hard cap domain')
    width=eta/quadrature
    E=width*sum((1-(h*(width*(2*j+1)/2).sin())**2).sqrt() for j in range(quadrature))
    M=h*h/dmin+h**4/(4*dmin**3)
    err=(abs(eta)**3*M/(24*quadrature**2)).upper()
    E+=arb(0,err)
    X=S*E;Y=S*h*eta.cos()*phi.sin();Z=S*h*(eta.cos()*phi.cos()-1)
    co=(phase+yaw).cos();si=(phase+yaw).sin()
    v=[dot(row,[co*X-si*Y,si*X+co*Y,Z]) for row in R]
    if np.any(coeff[i,k,:3]):
        ang=dot(omega,omega).sqrt();cos=ang.cos();sin=ang.sin()
        cr=cross(omega,v);a=dot(omega,v)/ang**2
        v=[cos*y+sin/ang*b+(1-cos)*a*o for y,b,o in zip(v,cr,omega)]
    return [ar(k)+v_i for k,v_i in zip(z[f'C_{i}'][k],v)]


def run(cfg,out):
    ctx.prec=180;root=Path('spindle');model=portable.Spindle(root)
    with np.load(root/'input/movie-0.npz') as f:z={k:f[k] for k in f}
    with np.load(root/'new/family-0-controls.npz') as f:
        coeff=f['coefficients'][:24].reshape(2,3,4)
        if len(f['cut']):raise ValueError('unexpected replacement collar')
    n=cfg['angles'];alpha=[Fraction(s) for s in cfg['theta']]
    labels=[(a,j) for a in alpha for j in range(n) if a!=0 or j==0]
    theta=np.array([float(a) for a,j in labels]);u=np.array([2*np.pi*j/n for a,j in labels])
    clouds=[]
    for t in (0.,1.):
        clouds.append([model.read(t,d*(model.pole-model.S*theta),u)[0] for d in (-1,1)])
    # The scan only proposes labels. The final two inequalities below use fresh directed enclosures.
    ds=[cdist(*p) for p in clouds]
    candidates={'diameter':np.unravel_index(ds[1].argmax(),ds[1].shape),
                'registered':np.unravel_index(np.argmax(abs(ds[1]-ds[0])),ds[1].shape)}
    rows={}
    for name,ids in candidates.items():
        points=[];chords=[];error=0.
        for t in (0,1):
            pair=[]
            for side,idx in zip((-1,1),ids):
                a,j=labels[int(idx)]
                point=moved(z,coeff,t,side,arb(a.numerator)/a.denominator,2*arb.pi()*j/n,cfg['quadrature'])
                for d,v in zip(point,clouds[t][(side+1)//2][idx]):
                    error=max(error,float(abs(d-ar(v)).upper()))
                    if not abs(d-ar(v))<arb('0.000001'):raise ArithmeticError('hard cap reconstruction or integral error')
                pair.append(point)
            points.append([[str(k) for k in v] for v in pair])
            chords.append(sum((a-b)**2 for a,b in zip(*pair)).sqrt())
        displacement=abs(chords[1]-chords[0])/2
        rows[name]=dict(labels=[[str(labels[int(i)][0]),int(labels[int(i)][1]),n] for i in ids],
                        directed_X=points,D0_chord=str(chords[0]),D1_chord=str(chords[1]),
                        registered_bound=str(displacement.lower()),unmarked_bound_against_current_D0=str(((chords[1]-arb(cfg['D0']))/2).lower()),
                        raw_reconstruction_window=error)
    np.savez_compressed(out/'exact-cap-label-search.npz',theta=theta,u=u,coordinates=np.asarray(clouds),
                        diameter=np.array(candidates['diameter']),registered=np.array(candidates['registered']))
    rep=dict(source=47509175263,geometry='complete retained terminal and initial caps at original material angles',
             pairs=len(labels)**2,initial_diameter_upper=cfg['D0'],selected=rows)
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    print('TWO_CERTIFIED_HARD_CAP_PAIRS',json.dumps(rep),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
