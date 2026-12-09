"""Evaluate the complete two-equation reflection determinant without dividing by mode six."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk,transport,action
from r940_continue_the_complete_reflected_disk_through_its_fifth_order_load_with_free_turning_positions import geometry


def channels(cap,q,knots,sub,free6):
    cs=[np.zeros(len(cap.b.ids))]
    coef=[];hom=[];errors=[];controls=[]
    a=cap.a;R=2*a*(1-a*a)/cap.B
    h=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
    for j in range(1,6):
        c,edgek,edgem,error=cap.particular(j,cs)
        modes=np.arange(2*j,2,-4,dtype=np.int64)
        A=np.zeros((j+1,2*j+1));B=np.zeros_like(A)
        for degree in range(1,j+1):
            for l in range(-degree,degree+1,2):
                A[degree,j+l]=np.mean(edgek[degree]*np.cos(2*l*cap.theta))
                B[degree,j+l]=-np.mean(edgem[degree]*np.sin(2*l*cap.theta))
        linear=np.array([[cap.hom[n][1],cap.hom[n][2]] for n in modes]).ravel()
        y=transport(np.r_[R,h,A.ravel(),B.ravel(),linear],knots,q,sub,j,modes)
        offset=2+(j+1)*(2*j+1)
        b=y[offset:offset+B.size].reshape(B.shape)[j]
        loads={2*l:float(-2*b[j+l]) for l in range((j%2) or 2,j+1,2)}
        response={int(n):float(y[2+2*A.size+2*i+1]) for i,n in enumerate(modes)}
        cc={}
        if j<5:
            for n in modes:
                value=free6 if j==3 and n==6 else -loads[n]/response[n]
                cc[int(n)]=float(value)
                c+=value*cap.hom[n][0]
                loads[n]+=value*response[n]
        cs.append(c);coef.append(loads);hom.append(response);controls.append(cc);errors.append(float(error))
    return dict(terminal_slope=float(y[1]),modes=coef,responses=hom,controls=controls,polar_MA=errors)


def evaluate(cap,q,knots,sub,check=False):
    zero=channels(cap,q,knots,sub,0.)
    one=channels(cap,q,knots,sub,1.)
    A6=zero['modes'][2][6];B6=zero['responses'][2][6]
    A5=zero['modes'][4][2];B5=one['modes'][4][2]-A5
    det=A5*B6-A6*B5
    data=dict(A6=A6,B6=B6,A5=A5,B5=B5,determinant=det,
              regular_fifth=None if abs(B6)<1e-12 else det/B6,
              required_h6=None if abs(B5)<1e-12 else -A5/B5,
              first=zero['modes'][0][2],third=zero['modes'][2][2],slope=zero['terminal_slope'],
              action=action(knots,q),edge_responses=zero['responses'],polar_MA_at_zero=zero['polar_MA'])
    if check:
        half=channels(cap,q,knots,sub,-.5)
        data['independent_affine_check']=[half['modes'][2][6]-A6+.5*B6,half['modes'][4][2]-A5+.5*B5]
    return data


def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg');ap.add_argument('out',type=Path);args=ap.parse_args()
    cfg=json.loads(Path(args.cfg).read_text());args.out.mkdir(exist_ok=True,parents=True)
    result=[]
    def save(label,base,rec,radial,sub):
        q,k=np.array(base['q']),np.array(base['d'])
        D,C,S,minimum,parts=geometry(base['a'],cfg['R'],k,q,sub)
        row=dict(label=label,a=base['a'],q=q.tolist(),d=k.tolist(),radial_order=radial,substeps=sub,
                 D=D,max_curvature=C,focal=D*C/10,support=S,min_radius=minimum,**rec)
        result.append(row);print('ACTUAL_COUPLED_REFLECTION_CHANNELS',json.dumps(row),flush=True)
        (args.out/'summary.json').write_text(json.dumps(result,indent=2))
    for base in cfg['seeds']:
        q,k=np.array(base['q']),np.array(base['d']);a=base['a'];R=cfg['R']
        for radial,sub in cfg['grids']:
            c=PolarDisk(a,R,radial,5)
            z=evaluate(c,q,k,sub,True)
            save(base['name'],base,z,radial,sub)
    # The cubic compatibility depends on the complete order-two correction.
    # Use five physical q controls, allowing the near-null sixth displacement
    # to stay finite. Never divide by its homogeneous boundary response here.
    best=None
    for row in result:
        if row['radial_order']!=cfg['grids'][-1][0]:continue
        # A complete two-channel residual, along the better-conditioned sixth control.
        scale=max(abs(row['B5']),abs(row['B6']),1e-8)
        score=abs(row['determinant'])/scale
        if best is None or score<best[0]:best=(score,row)
    score,seed=best;q0=np.array(seed['q']);k=np.array(seed['d']);a=seed['a'];R=cfg['R']
    ids=np.array(cfg['adjust'],dtype=int);radial,sub=cfg['grids'][0]
    target=2*np.pi/13
    cap=PolarDisk(a,R,radial,5)
    for bound in cfg['bounds']:
        def residual(x):
            q=q0.copy();q[ids]=x
            z=evaluate(cap,q,k,sub)
            den=max(abs(z['B5']),abs(z['B6']),1.)
            D,K,S,minrho,parts=geometry(a,R,k,q,sub)
            return np.r_[z['slope']/.1,z['first']/.2,z['third'],(z['action']-target)/.1,
                         z['determinant']/den,4*np.maximum(0.,D*parts/10-.995)]
        x0=q0[ids]
        # Retain the one sign switch for large-frequency comparison.
        lo=np.maximum(x0-bound,np.where(ids<14,-2.,.0005))
        hi=np.minimum(x0+bound,np.where(ids<14,-.0005,2.))
        x0=np.clip(x0,lo+1e-12,hi-1e-12)
        opt=least_squares(residual,x0,bounds=(lo,hi),tr_solver='lsmr',x_scale='jac',
                          max_nfev=cfg['iterations'],ftol=1e-12,gtol=1e-10,xtol=1e-12)
        q=q0.copy();q[ids]=opt.x
        for rad,ms in cfg['grids']:
            c=PolarDisk(a,R,rad,5);z=evaluate(c,q,k,ms,True)
            save('five_equation_meridian',dict(q=q,d=k,a=a),z,rad,ms)
        if abs(z['determinant'])/max(abs(z['B5']),abs(z['B6']),1.)<1e-5 and abs(z['third'])<1e-5:break


if __name__=='__main__':main()
