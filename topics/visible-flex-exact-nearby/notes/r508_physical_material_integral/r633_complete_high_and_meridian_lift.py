"""Full physical H1 and original parameter lift of the two-wave R607 response."""
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import sys

import numpy as np

from r623_complete_high_material_pair import HIGH, LAM
from r623_joint_material_reaction import (RAYS, OBSERVERS, SCALAR, exact_matrix,
                                           get_json, physical_ellipsoid)
from r623_native_reference_material_defects import only
from r623_original_source_high_fields import BUDGET
from r623_original_source_sector_comparison import HIGH as WEAK

UP=1.000006
TOP=2**31
L=.005999


def physical_tail(base):
    with np.load(only(base,'north-two-complete-high-trials.npz',HIGH)) as f:
        rr=f['root']
        if rr.ndim!=2 or rr.shape[1]!=2:raise ValueError('wrong two northern heads')
        north=[rr[:,0],rr[:,1]/LAM]
    with np.load(only(base,'remote-positive-trial.npz',
                      'bea8929cc8cc16ca13d7a6ae8a02ba4004d66d30006d831cbc3a263c42eb8764')) as f:
        if str(f['side'])!='south':raise ValueError('wrong southern head')
        south=f['rootHeight']
    radii=[1/LAM,np.linalg.norm(south),*(np.linalg.norm(v) for v in north)]
    if max(len(v) for v in (south,*north))>4097 or max(radii)*UP>=2:
        raise ValueError('actual incoming analytic datum outside the stated bound')
    # From the complete R607 complex drift energy at ordinate <=0.000161
    # on its own positive wing. Bounds apply at both signs and all heights.
    H=(.391*8.218+1.61*1.531*.14/.612)/.242
    qlo=.995*.4723/math.sqrt(4.427);qhi=1.61*12.252/math.sqrt(.6443)
    arg=.054788/.662+L*H+3*.001565/.005
    jlo=qlo*.662*math.exp(-L*H)*math.sqrt(.612)/(1.61*12.252)*math.cos(arg)
    jhi=qhi*2*math.exp(L*H)*math.sqrt(7.278)/(.995*.242)
    if arg>1.14 or jlo<=.001 or jhi>=1200:raise ValueError(('complex Jacobian',arg,jlo,jhi))
    # For the finite boundary data: true physical strip displacement at
    # the root <=.000957, original Fourier coefficients in the mass basis.
    h=2*math.sqrt(8193)*math.exp(12288*.000957)
    hx=h*12288*1200
    tent=math.sqrt((1/L+L/3)*h*h+60*L**2*hx**2/12)
    deformed=(1+10.230*30.639/.22269)*tent*UP
    t=.00000020001
    edge=.00004*(1-(t/L)**1.5)
    width=edge*.001
    if width<=3.8e-8 or deformed>=1.e19:raise ValueError('insufficient physical contour')
    # Small-contour d_x Y comes from plus/minus twice this ordinate.
    # The material Fourier coefficient satisfies the uniform Lt2 estimate
    # by shifting physical theta=Theta(t,x) and keeping its full Jacobian.
    lim=1e19*(1200+(6.11+1200*.011)*2/edge)*UP
    if lim>=1e26:raise ValueError('physical radial contour norm')
    # Sum both signs and all three physical derivatives using
    # sum_(j>J)(1+9j^2)exp(-6wj) and its geometric ratio upper estimate.
    width=3.8e-8
    ratio=math.exp(-6*width)*((TOP+2)/(TOP+1))**2
    log_tail=(math.log(6e52)+math.log(1.+9.*(TOP+1)**2)
              -6*width*(TOP+1)-math.log1p(-ratio))/2
    if log_tail>=math.log(1e-40):raise ValueError('unresolved whole angular tail')
    return dict(inputNorm=radii,angle=arg,jacobian=[jlo,jhi],deformedSobolev=deformed,
                physicalWidth=width,radialPrefix=lim,logTail=log_tail)


def fields(whole):
    squares=np.asarray(whole['negativeJets'])**2
    estimates={}
    for side in ('south','north'):
        tab=whole['positive'][side]
        south=side=='south';zeta=1.276 if south else 3.043;mass=.00275 if south else .00277
        t=.00000020001*.999999999  # actual pad is below 4e-12
        if t<=2.e-7+4.1e-12:raise ValueError('short strip truncated')
        split=2.e-7-1.e-11
        bet=1.2*t/math.sqrt(.10)*UP
        low=(1/math.sqrt(.05)+(zeta+2e4+3*TOP*.451/.05)*bet,3*TOP*bet,bet)
        ell=(6.4 if south else .63)*split/36.101
        mid=(math.sqrt(1/.05+(.451/.05)**2/ell+zeta*zeta/(mass*.05)),
             1/math.sqrt(ell),1/math.sqrt(mass*.05))
        far=np.maximum(mid,tab['geometry']['far'])
        gain=np.hypot(far,low)*UP
        h=np.asarray(tab['h1Jets'])+np.asarray(tab['error'])[:,None]*gain+2e-40
        squares+=h**2
        estimates[side]=dict(gain=gain.tolist(),h1=np.linalg.norm(h,axis=1).tolist())
    return np.sqrt(np.sum(squares,axis=1))*UP,estimates


def main(base,out):
    tail=physical_tail(base)
    whole=get_json(base,'original-source-two-high-weak-actions.json',WEAK)
    low=get_json(base,'original-source-low-pairings.json',BUDGET)
    stage=get_json(base,'actual-parameter-and-field-skew-readers.json',OBSERVERS)
    scalar=get_json(base,'both-retained-and-zero-source-radii.json',SCALAR)
    six=get_json(base,'six-original-observations-on-the-shared-rays.json',
                 'ebe886c1cedb3d9cd82df94d036d184b3adc38a153de47bca87f19c0c356475e')
    receipt=get_json(base,'native-reference-and-pressure-defects.json',
                     'c9ccb179ce57cba118b7f2d6366263566b3d8eeb2db3abb4979daab6f42978bb')
    with np.load(only(base,'native-reference-defect-squares.npz',receipt['memberSHA'])) as z:
        xf=np.sqrt(np.sum(z['fieldComponentSquared'][:,:,:2],axis=(0,1)))*UP
        widths=np.diff(z['nodes'])[[1216,3159]]
    correction=xf+np.array([r['Zderivative'] for r in low['rows']])*math.sqrt(
        1+(1+1062**2)*(max(widths)*UP/3.14159265358979)**2)
    H,parts=fields(whole)
    forms=list(map(exact_matrix,stage['exactRationalUpperForms']))
    rays=[];mu=Q('4.79154174e-10')
    for i,(a,b) in enumerate(RAYS):
        matches=[v for v in scalar['rows'] if v['ray']==i and abs(Q(v['rho'])-mu)<Q('1e-19')]
        if len(matches)!=1:raise ValueError('wrong meridian weight')
        v=[tuple(map(Q,k)) for k in six['highMinusU'][i]]
        shape=physical_ellipsoid(forms,i,v,Q(matches[0]['scalarComparisonCharge'])*(a*a+b*b)/2)
        sigma=math.sqrt(1/float(mu)+306*1.533**2/.0998) if i==0 else 41973.42
        norm=math.sqrt(2*float(shape[2]))*sigma*UP
        pars=np.array([max(map(lambda q:abs(float(q)),row)) for row in shape[3][:2]])*UP
        rays.append([H[i+2]+correction[i]+norm,*pars])
    V=np.array(RAYS,dtype=float).T
    vec=np.linalg.norm(np.array(rays).T@abs(np.linalg.inv(V)),axis=1)*UP
    # Coefficient rows were bounded separately on the two raw rays.
    dx=4.322623e-8+1.503783e-9
    gamma=2.983159e-6
    gauge=3.075e-18
    pulse_field=1.236115e-5+31.433103*3.358096e-11+95.329815*1.002192e-11
    pulse=[pulse_field+41973.42*(gamma+.068610431*gauge)+.0036,
           8.860493e-6+11.367164*3.358096e-11+64.282028*1.002192e-11
           +2.002378/math.sqrt(2)*gamma+.538602*gauge,
           5.634054e-11+1.577547*3.358096e-11+1.578631*1.002192e-11
           +.02596661/math.sqrt(2)*gamma+.001303690*gauge]
    bound=(np.array([2.538909e-9,1.0410e-13,1.9761e-14])
           +6.48860e-11*vec+dx*np.array(pulse))*UP
    result=dict(completeH1=H.tolist(),positive=parts,complex=tail,rawRayLowTrial=correction.tolist(),
                lifts=rays,coefficientGains=vec.tolist(),pulseGains=pulse,
                wholeHeldFieldAndParameters=bound.tolist(),physicalEta=bound[1]/16)
    out.mkdir(parents=True,exist_ok=True);f=out/'two-high-complete-physical-lift.json'
    f.write_text(json.dumps(result,sort_keys=True,allow_nan=False))
    print('COMPLETE_PHYSICAL_TWO_HIGH_LIFT',f.read_text(),hashlib.sha256(f.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
