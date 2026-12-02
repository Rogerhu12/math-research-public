"""Evaluate the arclength-corrected analytic rim and its metric-compatible radial two-jet."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def dot(x, y):
    return np.einsum('ij,ij->i', x, y)


def multiply(a, x):
    return a[:, None] * x


def norm(x):
    return np.sqrt(dot(x, x))


def evaluate(coeff, odd, even, angle, derivative):
    no = len(odd)
    o = np.outer(angle, odd)
    e = np.outer(angle, even)
    phase = derivative * (np.pi / 2)
    powo = odd.astype(float)**derivative
    powe = even.astype(float)**derivative
    x = np.cos(o + phase) @ (coeff[:no] * powo)
    y = np.sin(o + phase) @ (coeff[no:2*no] * powo)
    z = np.cos(e + phase) @ (coeff[2*no+1:] * powe)
    if derivative == 0:
        z += coeff[2*no]
    return np.column_stack((x, y, z))


def project(x, odd, even):
    xy = np.fft.rfft(x, axis=0) / len(x)
    return np.r_[2*xy[odd,0].real, -2*xy[odd,1].imag, xy[0,2].real, 2*xy[even,2].real]


def arclength_inverse(coeff, odd, even, theta):
    uniform = np.arange(len(theta))*2*np.pi/len(theta)
    speed = norm(evaluate(coeff, odd, even, uniform, 1))
    fs = np.fft.rfft(speed)/len(uniform)
    mu = fs[0].real
    cutoff = np.flatnonzero(abs(fs[1:]) > 0.25*np.finfo(float).eps*mu) + 1
    def arclength(x):
        v = np.outer(x, cutoff)
        return x + (np.sin(v) @ (2*fs[cutoff].real/cutoff)
                    + (np.cos(v)-1) @ (2*fs[cutoff].imag/cutoff))/mu
    psi = theta.copy()
    for _ in range(4):
        psi -= (arclength(psi)-theta) * mu / norm(evaluate(coeff, odd, even, psi, 1))
    return psi, mu, float(np.max(abs(arclength(psi)-theta)))


def port_from_curve(jets, odd, even, rs, R, W, theta):
    c = jets[0]
    psi,mu,inv_error = arclength_inverse(c,odd,even,theta)
    g,p,q,j = [evaluate(c,odd,even,psi,k) for k in range(4)]
    h = norm(p)
    v = np.cross(p,q)
    hv = norm(v)
    T = multiply(1/h,p)
    B = multiply(1/hv,v)
    N = np.cross(B,T)
    k = hv/h**3
    torsion = dot(v,j)/hv**2
    kpsi = k*(dot(v,np.cross(p,j))/hv**2-3*dot(p,q)/h**2)
    aa = -1/(mu*k)
    E = 1 + W**2
    bb = -np.sqrt(E-aa**2)
    ap = kpsi*mu/h/(mu*k**2)
    bp = -aa*ap/bb
    scale = R/mu
    center = np.array((0.,0.,c[2*len(odd)]))
    X = center + scale*(g-center)
    V = multiply(aa,N) + multiply(bb,B)
    Vt = T + multiply(ap-bb*mu*torsion,N) + multiply(bp+aa*mu*torsion,B)
    normal = (multiply(bb,N)-multiply(aa,B))/np.sqrt(E)
    M = dot(normal,Vt)
    C = R*mu*k*bb/np.sqrt(E)
    L = M**2/C
    U = multiply(L,normal)
    old = np.array([evaluate(jets[i],odd,even,theta,0)/rs**i for i in range(3)])
    results = np.array((X,V,U))
    new_co = np.array([project(a,odd,even) for a in results])
    nerr = [float(np.max(norm(evaluate(z,odd,even,theta,0)-a))) for z,a in zip(new_co,results)]
    digest = dict(samples=len(theta),mu=float(mu),length_difference=float(2*np.pi*(mu-R)),scale=float(scale),
                  inverse_residual=inv_error,old_mean_center=center.tolist(),
                  min_signed_frenet_margin=float(np.min(mu**2*k**2*E-1)),
                  max_signed_frenet_margin=float(np.max(mu**2*k**2*E-1)),
                  range_second_theta=[float(C.min()),float(C.max())],range_second_cross=[float(M.min()),float(M.max())],
                  range_second_radial=[float(L.min()),float(L.max())],
                  range_vertical_unit_normal=[float(normal[:,2].min()),float(normal[:,2].max())],
                  max_displacement_rim_radial_jets=[float(np.max(norm(a-b))) for a,b in zip(results,old)],
                  max_angular_normalization_errors=nerr,
                  metric_identity_floating_checks=[float(np.max(abs(dot(V,V)-E))), float(np.max(abs(dot(T,V)))),
                          float(np.max(abs(dot(Vt,T)-1))),float(np.max(abs(dot(V,Vt)))),
                          float(np.max(abs(dot(U,T)))),float(np.max(abs(dot(U,V)))),
                          float(np.max(abs(L*C-M**2)))])
    return new_co,digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('shoulder','field','out'):
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--samples', type=int, default=4096)
    args = parser.parse_args()
    with np.load(args.shoulder) as data:
        jets = data['jets'][:,:,-1]
        odd,even = data['odd'],data['even']
        rs = float(data['radius_jets'][1,0,-1])
    with np.load(args.field) as data:
        R,W = float(data['R']),float(data['W'])
    assert args.samples%4==0 and args.samples>4*max(odd[-1],even[-1]) and rs<0 and 0<R<1
    theta = np.arange(args.samples)*2*np.pi/args.samples
    co,report = port_from_curve(jets,odd,even,rs,R,W,theta)
    out=args.out.with_suffix('.npz')
    np.savez_compressed(out,odd=odd,even=even,jets=co,radius=R,radius_s=rs,slope=W)
    report.update(shoulder=sha(args.shoulder),field=sha(args.field),array=sha(out),source=sha(Path(__file__)),
                  status='sampled Fourier projection of a new exact arclength-compatible Cauchy rim')
    args.out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,sort_keys=True))


if __name__ == '__main__':
    main()

