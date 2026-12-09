"""Raw minus type-fixed first variation for the actual R628 material direction."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from r628_two_complete_taylor_actions import ENERGY, MEREN, GEOM, JET
from r628_full_cauchy_response import load_input


UP = 1.0000001
EPS = 1.220e-15
DETA = 1.85154e-12
DXI = 1.349704e-8
ELL = 7 / 2048
RHO = .005


def local(t, h, x, y):
    g, b, force = t['G'], t['B'], t['F']
    cutoff = float(x < 7.11 and y > 4.29)
    ramp = 8.1 * float((x < 4.54 and y > 4.29) or (x < 7.11 and y > 6.86))
    if bool(cutoff) != g['chi']:
        raise ValueError('different physical cutoff')

    w, iw, u = g['w'], g['iw'], g['u']
    pc = min(1.54 * iw, 1.54 / .898) if cutoff else 0.
    ac = min(.72 * iw, .72 / .898) if cutoff else 0.
    # -C >= amin/J follows directly from A=-CJ. The independent support
    # bound -Re C > .242 holds throughout the complex angular contour.
    invc = min(1 / .242, g['J'] / g['amin']) * UP
    invc_a = 1 / (.242 * RHO) * UP
    xx = b['X'] + .010301
    cc = b['C'] + .00001001
    mm = b['M'] + .00001801
    # C_t = M_theta + u(X-C)-K p on the actual base.
    invc_t = invc**2 * (1.476/RHO + u*(xx+cc) + g['K']*1.54*w) * UP
    dr = DETA*g['g'] + DXI*ELL**2*g['shell']
    dt = 24.2*DETA*g['active'] + DXI*ELL*g['shell']
    dtt = 2502*DETA*w*w*g['active'] + DXI*g['shell']

    # For n=3j>=3 the scalar Neumann trace gives the additional 615*E.
    hz = min(w*h[2], w*w*h[7], 615*ENERGY) * UP
    z = min(h[7], iw*iw*hz) * UP
    zp = min(h[6], iw*h[1]) * UP
    alpha = cutoff*z*invc
    alpha_t = ramp*z*invc + cutoff*((h[4]+u*z)*invc+z*invc_t)
    alpha_a = cutoff*((h[5]+u*zp)*invc+z*invc_a)
    beta0 = 2*dr*(1+invc)+dt*pc*invc
    beta = cutoff*beta0
    beta_t = ramp*beta0 + cutoff*(2*dt*(1+invc)+2*dr*invc_t+
                  dtt*pc*invc+dt*((xx+1+u*pc)*invc+pc*invc_t))
    beta_a = cutoff*(2*dr*invc_a+dt*((mm+u*ac)*invc+pc*invc_a))
    mass = max(0., y-x+2e-13)*UP
    peak, integral = force[1], force[0]
    fl2 = np.sqrt(min(mass*peak*peak,peak*integral+2e-13*peak**2))*UP
    la = cutoff*g['J']*invc
    lv = cutoff*w*w*g['J']*beta0
    return np.array([alpha,alpha_t,alpha_a,beta,beta_t,beta_a,
                     la*peak,la*fl2*hz,lv*fl2,cutoff*dr,cutoff*dt,w,pc,fl2,mass])*UP


def pullback(forms, n):
    a, at, aa, b, bt, ba = forms[:,:6].T
    t = np.zeros((len(a),3,3))
    # Columns order (value, tau, theta); output same order.
    t[:,0,0], t[:,0,2] = b, a
    t[:,1,0], t[:,1,1], t[:,1,2] = bt, n*a+b, at
    t[:,2,0], t[:,2,2] = ba, n*a+aa+b
    return t*UP


def high(forms, j):
    # The two Fourier half axes are estimated on opposite contours.
    # Only the genuine 355-mode R628 field is shifted to its fixed degree.
    drift, slope, w, pc, fl, mass = forms[:,9:].T
    shell = np.exp(-3*(j+1-354)*RHO)*UP
    maxphi = .79/(.898**2*.242)
    angular = 1.415*shell*maxphi*ENERGY
    metric = .79*(2*drift*(1+1/.242)+slope*(1.54/.898)/.242)
    value = 1.415*np.exp(-3*(j+1)*RHO)*np.linalg.norm(np.sqrt(mass)*metric)
    return np.hypot(angular,value/(3*(j+1)))*UP


def main(jet, geometry, features, output):
    nodes, field, rows = load_input(jet,geometry)
    raw = features.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MEREN or raw[:8]!=b'MEREN001':
        raise ValueError('different original two physical tests')
    q = np.frombuffer(raw,dtype='<f8',offset=8).reshape(4119,12)
    if not np.array_equal(q[:,0],nodes[:-1]) or not np.array_equal(q[:,1],nodes[1:]):
        raise ValueError('different materials')
    if np.any(~np.isfinite(field)) or np.min(field)<0 or np.min(q[:,2:8])<0:
        raise ValueError('invalid physical input')
    forms = np.stack([local(t,h*UP,x,y) for t,h,x,y in zip(rows,field,nodes[:-1],nodes[1:])])
    if np.any(~np.isfinite(forms)) or np.min(forms)<0:
        raise ValueError('invalid transformed test')
    v0 = np.linalg.norm(forms[:,8])*UP
    a0 = min(np.linalg.norm(forms[:,7]),np.max(forms[:,6])*ENERGY)*UP
    ordinary = np.hypot(v0,a0)*UP

    waves = []
    p = pullback(forms,1062)
    for j in range(2):
        fv,ft,fa = (q[:,i+j]*UP for i in (6,2,4))
        direct = np.sum(forms[:,7]*fa+forms[:,8]*fv)*UP
        # The compactly supported transformed test sees exactly the
        # unaugmented R607 raw H1-dual residual, even above mode 354.
        y = np.einsum('ijk,ik->ij',p,np.stack((fv,ft,fa),axis=1))
        weak = EPS*np.linalg.norm(y)*UP
        best = min(direct,weak)*UP
        waves.append(dict(test=[1,3][j],direct=direct,weak=weak,complete=best,
                          normalized=best/[8.03818554,7.82275949][j]*UP))

    # One additional physical test on the actual original R607 metric.
    # W_theta=-2(pM+aC), W_tau=-2(pX+aM). Its derivative bounds on
    # the .005 physical angular contour price both second derivatives.
    area=np.full(len(forms),7.278**1.5*UP)
    w=forms[:,11]
    first=3*np.sqrt(7.278)*w*(1.54*1.476+.72*12.252)*UP
    time=3*np.sqrt(7.278)*w*(1.54*8.217+.72*1.476)*UP
    a,at,aa,b,bt,ba=forms[:,:6].T
    area_test=np.array([a*first+b*area,
        a*time/RHO+b*time+at*first+bt*area,
        a*first/RHO+(aa+b)*first+ba*area])
    area_weak=EPS*np.linalg.norm(area_test*np.sqrt(forms[:,14])[None,:])*UP
    area_direct=np.sqrt(forms[:,14])@(forms[:,7]*first+forms[:,8]*area)*UP

    scans=[]
    for j in list(range(354,3001,8))+[354,500,800,1000,1500,2000,2500,3000]:
        coeff=pullback(forms,3*j)
        # The Frobenius norm is an upper bound for the induced norm and
        # therefore also prices the full continuous radial test space.
        low=EPS*np.max(np.sqrt(np.sum(coeff*coeff,axis=(1,2))))*UP
        tail=high(forms,j)
        scans.append([j,low,tail,min(ordinary,np.hypot(low,tail)*UP)])
    best=min(scans,key=lambda a:a[-1])
    # Constant test on the full original cylinder, not unit H1-normalized.
    unit=np.linalg.norm(np.sqrt(forms[:,14,None])*forms[:,3:6])*EPS*UP
    unitdir=np.sqrt(forms[:,14])@forms[:,8]*UP
    # Original normalized scalar+metric at the two complete exterior ports.
    size=float(max(forms[:,9].max(),(forms[:,10]/.898).max()))
    exterior={str(j):[(p0*ENERGY+p1*size)*UP for p0,p1 in zip(a,b)] for j,a,b in
              [(98304,(7.009e-11,1.877e-10),(1.261e-13,6.600e-14)),
               (114688,(6.519e-17,2.033e-16),(1.173e-19,7.147e-20))]}
    ans=dict(inputs=dict(physical=JET,geometry=GEOM,energies=MEREN),ordinary=ordinary,
             ordinaryAngular=a0,ordinaryMetric=v0,finite355=EPS*np.max(np.linalg.norm(p,axis=(1,2)))*UP,
             fullRead=best,constant=min(unit,unitdir)*UP,constantTransformed=unit,
             constantDirect=unitdir,areaBaseTest=min(area_direct,area_weak)*UP,
             areaBaseDirect=area_direct,areaBaseWeak=area_weak,waves=waves,exterior=exterior)
    output.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(output/'raw-type-test-pullbacks.npz',nodes=nodes,forms=forms,
                        scan=np.array(scans))
    (output/'complete-raw-type-readings.json').write_text(json.dumps(ans,indent=2)+'\n')
    print('R628_COMPLETE_ACTUAL_RAW_TYPE_READINGS',json.dumps(ans),flush=True)


if __name__=='__main__':
    main(*(Path(s) for s in sys.argv[1:]))
