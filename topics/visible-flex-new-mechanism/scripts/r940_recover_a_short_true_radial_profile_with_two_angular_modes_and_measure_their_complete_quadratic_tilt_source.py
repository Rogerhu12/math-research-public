"""One narrow radial metric with two specified angular modes on its finite central part."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, simpson, solve_ivp

T = np.pi / np.sqrt(23.0)
V0 = 0.25
E = np.array([4.0, 9.0, 23.25, 92.25])
K = np.sqrt(E - V0)
AMP = np.sqrt(2 / T)
J = np.diag([1.0, 1.0, -1.0, -1.0])


def sin_integral(y, freq):
    return y * np.sinc(y * freq / np.pi)


def prepared(y):
    f = AMP * np.sin(K*y)
    fp = AMP * K * np.cos(K*y)
    gram = (sin_integral(y, K[:, None]-K[None, :])
            - sin_integral(y, K[:, None]+K[None, :])) / T
    d = J + gram
    coeff = np.linalg.solve(d, f)
    diag = f @ coeff
    potential = V0 - 4 * (fp @ coeff) + 2 * diag**2
    return f, fp, d, coeff, diag, potential


def solution(y, energy, data):
    f, fp, d, c, diag, _ = data
    k = np.sqrt(energy - V0)
    raw = np.sin(k*y)/k
    cross = AMP/(2*k) * (sin_integral(y, K-k) - sin_integral(y, K+k))
    co = np.linalg.solve(d, cross)
    value = raw - c @ cross
    deriv = np.cos(k*y) - fp @ co - diag*value
    return value, deriv


def make_fundamental():
    # y increases from the future outer edge towards the inner edge.
    def rhs(y, states):
        z = states.reshape(2, 2, 2)
        vv = prepared(y)[-1]
        dz = np.empty_like(z)
        dz[:, 0] = z[:, 1]
        dz[:, 1] = (vv-np.arange(2))[:, None]*z[:, 0]
        return dz.ravel()
    ans = solve_ivp(rhs, (0,T), np.tile(np.eye(2), (2,1,1)).ravel(),
                    method="DOP853", rtol=8e-13, atol=1e-14,
                    max_step=T/250, dense_output=True)
    if not ans.success:
        raise ValueError(ans.message)
    return ans


def jet_moments(jet):
    (u2, p2, h2, t2, z2), (u3, p3, h3, t3, z3) = jet
    A = -0.5 * (u2*u3*(1+1/6) + p2*p3)
    B = -0.5 * (t2*t3 + z2*z3)
    C = 0.5 * (u2*t3+p2*z3-u3*t2-p3*z2)
    Bp = -0.5 * (1.5*u2*t3 + t2*(3-1/3)*u3 + 2*p2*z3 + z2*3*p3)
    return A,B,C,Bp


def direct_angular(jet):
    u = 2*np.pi*np.arange(32)/32
    out = []
    for mode, (up,p,_,tu,zu) in zip((2,3),jet):
        cn = np.cos(mode*u); sn = np.sin(mode*u)
        radial = np.stack([up[:,None]*cn, -up[:,None]*sn/mode, p[:,None]*cn],axis=-1)
        angular = np.stack([-tu[:,None]*sn, np.zeros_like(up[:,None]*sn), -zu[:,None]*sn],axis=-1)
        out.append((radial, angular))
    a,b = out[0]; c,d = out[1]
    A = -2*np.mean(np.sum(a*c,axis=-1)*np.cos(u),axis=1)
    B = -2*np.mean(np.sum(b*d,axis=-1)*np.cos(u),axis=1)
    C = -2*np.mean(np.sum(a*d+c*b,axis=-1)*np.sin(u),axis=1)
    return A,B,C


def actual(o, eta, fundamental, out):
    N = o["radial_intervals"]
    s = np.linspace(0,T,N+1)
    y = (T-s).clip(0,T)
    g = fundamental.sol(y).reshape(2,2,2,-1)
    # For eta=0 both right solutions would vanish. Positive W(0)=c*eta^2.
    initial = np.array([[eta,1.0],[eta,1.0-o["right_slope_gap"]*eta]])
    uv = np.einsum('eijm,ej->eim',g,initial)
    u0, du0 = uv[0]; u1, du1 = uv[1]
    W = du0*u1-u0*du1
    if min(u0.min(),u1.min(),W.min()) <= 0:
        return {"eta":eta,"minima":[float(u0.min()),float(u1.min()),float(W.min())]}
    scale = o["inner_radius"]/(u1[0]/u0[0])
    r = scale*u1/u0
    rs = scale*W/u0**2
    # w0=M u0^2 dr/ds; choose the common amplitude once on this new profile.
    wb = scale*W
    wrb = -r*u0**2/rs
    M = min(o["max_slope"]/wb.max(),o["meridian_derivative_budget"]/max(abs(wrb)))
    w = M*wb; wr = M*wrb
    k1 = wr/(1+w*w)**1.5
    k2 = w/(r*np.sqrt(1+w*w))
    hh = cumulative_simpson(w*rs,x=s,initial=0)
    data = [prepared(z) for z in y]
    vectors = []
    jets = []
    for n in (2,3):
        vv = np.array([solution(z,n*n,d) for z,d in zip(y,data)])
        v,v_y = vv.T
        H = v/u0
        P = (-v_y*u0+v*du0)/(u0*u0*rs)
        Up = -w*P
        tang = w*(r*P/n-n*H)
        U = tang/(n-1/n)
        normal = max(np.hypot(U,H).max(), np.abs(U/n).max())
        H,P,Up,tang,U = [z/normal for z in (H,P,Up,tang,U)]
        jets.append((Up,P,H,tang,n*H))
        vectors.append(np.array([U,H,Up,P]))
    A,B,C,Bp = jet_moments(jets)
    angular_check = direct_angular(jets)
    diff = [float(np.max(abs(z-a))/(1+np.max(abs(z)))) for z,a in zip((A,B,C),angular_check)]
    js = (C-Bp+2*B/r+r*A)*rs/(r*r*w)
    center_source = -A*rs + (r*w-hh)*js
    ints = [[float(-simpson(js[::j],x=s[::j])),
             float(simpson(center_source[::j],x=s[::j]))] for j in (1,2,4,8)]
    # Endpoint derivatives are retained. A central Dirichlet value is not a collar Cauchy line.
    table = np.array([solution(T,e,prepared(T)) for e in [4,9,23*9+.25,23*16+.25]])
    record = {"eta":eta,"radii":[r[0],r[-1]],"radius_ratio":r[-1]/r[0],
              "margins_to_rim_bounds":[r[0]-o["guaranteed_inner_rim_upper"],3.4-r[-1]],
              "curvatures_max":[float(max(abs(k1))),float(max(abs(k2)))],"slope_amplitude":M,
              "slope_range":[float(w.min()),float(w.max())],
              "central_mixed_tilt_and_translation_fine_to_coarse":ints,"angular_crosscheck":diff,
              "eigen_endpoint_value_and_derivative":table.tolist(),
              "mode_2_3_edge_height_and_radial_derivative":[z[[1,3]][:,[0,-1]].tolist() for z in vectors],
              "maximum_slope_incline":float(np.max(abs(w))),
              "minimum_u0_u1_W":list(map(float,(u0.min(),u1.min(),W.min()))),
              "max_abs_central_tilt_density":float(max(abs(js)))}
    np.savez_compressed(out/f'finite-central-profile-{str(eta).replace(".","p")}.npz',
                        s=s,y=y,r=r,w=w,wr=wr,rs=rs,height=hh,u0=u0,u1=u1,W=W,
                        curvature_meridian=k1,curvature_parallel=k2,
                        V=[d[-1] for d in data],mode_fields=vectors,
                        tilt_density=js,center_density=center_source,
                        source=np.array([A,B,C,Bp]),fundamental=g)
    return record


if __name__ == "__main__":
    opts=json.loads(Path(sys.argv[1]).read_text())
    output=Path(sys.argv[2]); output.mkdir(exist_ok=True)
    f=make_fundamental()
    result=[]
    for eta in opts["right_regularizations"]:
        row=actual(opts,eta,f,output)
        result.append(row)
        print("ACTUAL_FINITE_CENTER",json.dumps(row),flush=True)
        (output/"continuation.json").write_text(json.dumps(result,indent=2))
