"""Floating all-angle diagnostic for R388; not a certificate or closed surface.

Example:
 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python triangle_root_diagnostic.py \
   --nodes 1024 --cuts .79 .80 .81 .82 .83 --width .001 --output /tmp/r388.json \
   --state-prefix /tmp/r388
Only the exact certificate of R388 is a proof. In particular continuation beyond
x=.79, sampled windings, and this fixed-width shoulder are diagnostic here.
"""
import argparse
import json
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import beta

H = .3
LAMBDA = .15
SMOOTH = .022


def state_from_normal_radius(rho, nodes):
    """rho on an even uniform normal-angle grid, mean 1, first mode zero."""
    ng = len(rho)
    base = np.fft.fft(rho)
    if abs(base[0]/ng-1) > 1e-8 or max(abs(base[1]),abs(base[-1]))/ng > 1e-8:
        raise ValueError('radius does not have the required mean/first modes')
    k = np.fft.fftfreq(ng,1/ng)
    primitive = np.zeros(ng,dtype=complex)
    primitive[k != 0] = base[k != 0]/(1j*k[k != 0])
    supp = base/(1-k*k+(np.abs(k)==1))
    supp[np.abs(k)==1] = 0
    zeta = np.arange(ng)*(2*np.pi/ng)
    theta = zeta+np.fft.ifft(primitive).real
    height = np.fft.ifft(supp).real
    height_d = np.fft.ifft(1j*k*supp).real
    target = np.arange(nodes)*(2*np.pi/nodes)
    def transfer(values):
        return CubicSpline(np.r_[theta,theta[0]+2*np.pi],
                           np.r_[values,values[0]],bc_type='periodic')(target)
    zz = target+transfer(zeta-theta)
    rr,hh,hd = transfer(rho),transfer(height),transfer(height_d)
    normal = np.array([np.cos(zz),np.sin(zz),np.zeros(nodes)])
    tangent = np.array([-np.sin(zz),np.cos(zz),np.zeros(nodes)])
    y = np.zeros((14,nodes))
    y[1] = -rr
    y[2:5] = hh*normal+hd*tangent
    y[7] = 1
    y[8:11] = tangent
    y[11:14] = normal
    return y


def initial_data(nodes, e=0.):
    ng = max(16384,8*nodes)
    freq = np.arange(2,ng//2,6)
    j = np.arange(len(freq))
    coeff = np.ones(len(freq))
    for k in range(1,len(freq)):
        coeff[k] = coeff[k-1]*(k-1+2/3)/k
    coeff *= (2/(beta(1/3,1/3)/3))*(-1.)**j/(3*j+1)
    gx,gw = np.polynomial.legendre.leggauss(512)
    weights = gw*np.exp(-1/(1-gx*gx))
    weights /= weights.sum()
    coeff *= np.cos(np.outer(freq*SMOOTH,gx)) @ weights
    base = np.zeros(ng,dtype=complex)
    base[freq] = coeff*ng/2
    base[-freq] = coeff*ng/2
    wave = np.fft.ifft(base).real
    r = np.arange(ng)*(2*np.pi/ng)
    psi = r+e*np.sin(2*r)
    rho_r = 1+LAMBDA*(wave-e*coeff[0])/(1-e*coeff[0])
    # Exact R385 input: rho(psi(r))=rho_r.  Its normal-angle mean is 1.
    # The interpolation below is floating only; no second normalization.
    rho = CubicSpline(np.r_[psi,2*np.pi],np.r_[rho_r,rho_r[0]],
                      bc_type='periodic')(r)
    return state_from_normal_radius(rho,nodes)


COEF = [1.]
for j in range(24):
    COEF.append((-1.5*COEF[j]+2.25*(COEF[j-1] if j else 0)) /
                ((3*j+3)*(3*j+2)))
COEF = np.array(COEF)


def radial(x):
    z = np.polynomial.polynomial.polyval(x**3, COEF)
    v = -2*x*x*np.polynomial.polynomial.polyval(x**3, np.arange(1,25)*COEF[1:])
    d = H*H+v*v
    a, slope = 1/z, v/np.sqrt(d)
    curvature = -H*H*x*(2/3-x**3)*z**4/d**2
    clock = 1.5*np.sqrt(d)/z**2
    return a, slope, curvature, clock


def evolve(state, a, slope, curvature, clock, nodes):
    y = state.reshape(14, nodes)
    u, v = y[:2]
    nfreq = np.fft.fftfreq(nodes, 1/nodes)
    nfreq[nodes//2] = 0
    angular = np.fft.ifft(1j*nfreq*np.fft.fft(y[:2], axis=1), axis=1).real
    du, dv = angular
    shape_sum = u*u+curvature*v*v
    b = slope/a
    out = np.empty_like(y)
    out[0] = (u*du+curvature*v*dv)/a-b*u*(1+shape_sum)
    out[1] = (u*dv-v*du)/a+b*v*(1-shape_sum)
    aa, mm = shape_sum/v, u/v
    es, tangent, normal = y[5:8], y[8:11], y[11:14]
    out[2:5] = es
    out[5:8] = aa*normal
    out[8:11] = mm*normal
    out[11:14] = -aa*es-mm*tangent
    return (clock*out).ravel()


def diagnostics(y, a, slope, curvature):
    nodes = y.shape[1]
    u, v = y[:2]
    cc, mm, aa = 1/v, u/v, (u*u+curvature*v*v)/v
    cref = -math.sqrt(1-slope*slope)/a
    aref = curvature/cref
    hopf = (aa-cc-aref+cref)/2-1j*mm
    winding = np.angle(np.roll(hopf, -1)/hopf).sum()/(2*np.pi)
    nfreq = np.fft.fftfreq(nodes, 1/nodes)
    nfreq[nodes//2] = 0
    dx = np.fft.ifft(1j*nfreq*np.fft.fft(y[2:5], axis=1), axis=1).real
    frame = y[5:14].reshape(3,3,nodes)
    gram = np.einsum('ain,bin->abn', frame, frame)
    low = {}
    for name, values in [('C',cc),('M',mm),('A',aa)]:
        cf = np.fft.rfft(values)/nodes
        low[name] = [[j,float(cf[j].real),float(cf[j].imag)]
                     for j in range(0,min(25,len(cf)),2)]
    return {
      'a':float(a), 'slope':float(slope), 'K':float(curvature),
      'C_range':[float(cc.min()),float(cc.max())],
      'M_abs_max':float(np.abs(mm).max()),
      'A_range':[float(aa.min()),float(aa.max())],
      'relative_hopf_min_abs':float(np.abs(hopf).min()),
      'relative_hopf_winding':float(winding),
      'angular_position_equation_error':float(np.max(np.abs(dx-a*y[8:11]))),
      'frame_gram_error':float(np.max(np.abs(gram-np.eye(3)[:,:,None]))),
      'low_complex_fourier':low,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--nodes',type=int,default=256)
    ap.add_argument('--cuts',type=float,nargs='+',default=[.79])
    ap.add_argument('--width',type=float,default=.01)
    ap.add_argument('--e',type=float,default=0.)
    ap.add_argument('--output')
    ap.add_argument('--state-prefix')
    args = ap.parse_args()
    n = args.nodes
    if n < 32 or n % 2 or min(args.cuts) <= 0:
        raise ValueError('positive cuts and even nodes >=32 required')
    if max(args.cuts) >= (2/3)**(1/3) or args.width <= 0:
        raise ValueError('this diagnostic stops on the negative side')
    if not 0 <= args.e <= .05:
        raise ValueError('this diagnostic implements R385 e in [0,.05]')
    y0 = initial_data(n,args.e)
    sol = solve_ivp(lambda x,y:evolve(y,*radial(x),n),
                    (0,max(args.cuts)),y0.ravel(),t_eval=sorted(set(args.cuts)),
                    method='DOP853',rtol=2e-10,atol=2e-12,max_step=.001)
    if not sol.success:
        raise RuntimeError(sol.message)
    report = {'classification':'floating diagnostic; not a certificate or a closed surface',
              'nodes':n,'e':args.e,'width':args.width,'body_nfev':sol.nfev,
              'initial':diagnostics(y0,1.,0.,0.),'cuts':[]}
    for xend in args.cuts:
        body = sol.y[:,np.searchsorted(sol.t,xend)].reshape(14,n)
        a0,l0,k0,_ = radial(xend)
        def shoulder(s,y):
            a,l = y[:2]
            k = k0*(1-(s/args.width)**2)
            return np.r_[l,-k*a,evolve(y[2:],a,l,k,1.,n)]
        end = solve_ivp(shoulder,(0,args.width),np.r_[a0,l0,body.ravel()],
                        method='DOP853',rtol=2e-10,atol=2e-12,
                        max_step=args.width/100)
        if not end.success:
            raise RuntimeError(end.message)
        a1,l1 = end.y[:2,-1]
        rim = end.y[2:,-1].reshape(14,n)
        report['cuts'].append({'x':xend,'rim_nfev':end.nfev,
                               'cut':diagnostics(body,a0,l0,k0),
                               'root':diagnostics(rim,a1,l1,0.)})
        if args.state_prefix:
            path = args.state_prefix+'_'+format(xend,'.6f')+'.npz'
            np.savez(path,theta=np.arange(n)*2*np.pi/n,initial=y0,cut=body,
                     root=rim,cut_metric=np.array([a0,l0,k0]),
                     root_metric=np.array([a1,l1,0.]),width=args.width,
                     C=1/rim[1],M=rim[0]/rim[1])
    if args.output:
        with open(args.output,'w') as f:
            json.dump(report,f,indent=2)
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
