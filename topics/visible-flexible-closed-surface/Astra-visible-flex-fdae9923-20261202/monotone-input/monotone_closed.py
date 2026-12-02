"""Two-order C2 closed shell with a monotone negatively curved inner meridian."""
import argparse
import hashlib
import numpy as np
from scipy.integrate import quad, solve_ivp, cumulative_trapezoid
from scipy.interpolate import make_interp_spline
from scipy.optimize import root

P = .17
PARS = np.array([-.5382156195861016, .8651614896554944, .34620350793403093])


def profile(y, par):
    B, d, k = par
    y = np.asarray(y)
    left = y <= .5
    v = np.where(left, 2*np.pi*y, 2*np.pi*(y-.5))
    sn, cs = np.sin(v), np.cos(v)
    h, j = np.where(left, 0., d), np.where(left, 0., k)
    ph = np.pi*y*y*(3-2*y) + (h+j*cs)*sn**3
    hp = 6*np.pi*y*(1-y) + 2*np.pi*sn**2*(3*cs*(h+j*cs)-sn**2*j)
    ell = (.6+.1*np.hypot(hp, .5))*np.where(left, np.exp(sn**2*(B+cs**2)), 1.)
    return ph, ell, hp


def physical_spline(par, spans=256, output=False):
    m, n = 3, 6

    def dr(y):
        a, ell, _ = profile(y, par)
        return ell*np.sin(a)

    r = P + quad(dr, 0, .5, epsabs=2e-13)[0]
    _, ell, b = profile(.5, par)
    A2, H1 = ell*m*m*b/r, ell*m*m/r
    H2 = ell**2*m*m*(m*m-1)/(2*r*r)
    C0 = -m*m/(4*r)
    C1 = -m*m*H1/(2*r)-C0*ell/r
    C2 = -m*m*(H1*H1+H2)/(2*r)+m*m*H1*ell/r**2+2*C0*ell**2/r**2
    M0, M1 = -m*H1/2, -m*(H2+H1**2)/2
    N0, N1 = H1**2/4, H1*H2/2
    S0 = (ell*C0+n*M0)/r-C1
    S1 = (ell*C1+n*M1)/r-(ell*C0+n*M0)*ell/r**2-C2
    Q = ell*(n*n-1)/r
    a0, a1 = (S0+N0/ell)/Q, -N0/ell
    a2 = -Q*a1+Q*ell/r*a0+S1
    h1 = (a2+N1/ell)/b

    def rhs(y, state):
        A, H, rr, a, h, D, Z = state
        ph, speed, _ = profile(y, par)
        s, c = np.sin(ph), np.cos(ph)
        ap = -speed*((m*m-1)*s*A+m*m*c*H)/rr
        hp = -s/c*ap
        U, W = -(m-1/m)*A, -m*H
        C = -(U*U+W*W)/(4*rr)
        Cp = -((m-1/m)**2*A*ap+m*m*H*hp)/(2*rr)-C*speed*s/rr
        M, N = (ap*U+hp*W)/2, ((1-1/m**2)*ap**2+hp**2)/4
        bp = -speed*((n*n-1)*s*a+n*n*c*h)/rr+(speed*s*C+n*M)/rr-Cp
        kp = -(s*bp+N/speed)/c
        dp = -speed*((n*n-1)*s*D+n*n*c*Z)/rr
        return [ap, hp, speed*s, bp, kp, dp, -s/c*dp]

    y = np.linspace(0, 1, spans+1)
    vals = np.zeros((len(y), 7))
    vals[spans//2] = [0, 1, r, a0, 0, 0, 1]
    for sg in (-1, 1):
        e = sg*2e-7
        take = sg*(y-.5) > 0
        ini = [A2*e**2/2, 1+H1*e+H2*e**2/2, r+ell*e,
               a0+a1*e+a2*e**2/2, h1*e, ell*n*n*b*e**2/(2*r), 1+ell*n*n/r*e]
        sol = solve_ivp(rhs, (.5+e, .5+.5*sg), ini, method='DOP853', rtol=2e-11,
                        atol=2e-14, dense_output=True, max_step=1/256)
        if not sol.success:
            raise RuntimeError(sol.message)
        vals[take] = sol.sol(y[take]).T
    t = -vals[-1, 4]/vals[-1, 6]
    ends = np.array([vals[0, 1], vals[-1, 1], vals[0, 4]+t*vals[0, 6]])
    if not output:
        return ends
    A, H, rr, a, h, D, Z = vals.T
    a, h = a+t*D, h+t*Z
    C = -((m-1/m)**2*A*A+m*m*H*H)/(4*rr)
    H = H.copy()
    H[[0,-1]] = 0
    h[[0,-1]] = 0
    values = np.c_[A, -A/m, H, a, (-a-C)/n, h]
    zero = np.zeros(6)
    bc = ([(1, zero), (2, zero)], [(1, zero), (2, zero)])
    sp = make_interp_spline(y, values, k=5, bc_type=bc)
    sp.c[:3] = values[0]
    sp.c[-3:] = values[-1]
    return sp, ends


def waves(cf, u, order):
    ans = np.zeros((len(u), 3))
    for i, m in enumerate((3, 6)):
        ang = m*u+order*np.pi/2
        ans += np.column_stack((np.cos(ang), np.sin(ang), np.cos(ang)))*m**order*cf[3*i:3*i+3]
    return ans


def J(x):
    return np.stack((-x[:, 1], x[:, 0], np.zeros(len(x))), axis=1)


def native(x, u):
    return np.column_stack((x[:, 0]*np.cos(u)+x[:, 1]*np.sin(u),
                            -x[:, 0]*np.sin(u)+x[:, 1]*np.cos(u), np.zeros(len(x))))


def win(u):
    sector, w = 2*np.pi/3, np.pi/9
    x = ((np.asarray(u)%sector)-sector/2)/w
    v = np.clip(x, -.999999999999, .999999999999)
    z = 1/(1-v*v)
    e = np.where(abs(x)<1, np.exp(1-z), 0)
    return x*e, e*(1-2*v*v*z*z)/w


def true_waist(u, b):
    sector = 2*np.pi/3

    def dc(v):
        f, _ = win(v)
        al = v+b*f
        return P*np.array([-np.sin(al)+np.sin(v), np.cos(al)-np.cos(v)])

    def integ(v):
        return np.cos(v-sector/2+b*win(v)[0])-np.cos(v-sector/2)

    c = P*quad(integ, 0, sector, points=[2*np.pi/9, 4*np.pi/9], epsabs=1e-16)[0]/(2*np.sin(sector/2))
    sol = solve_ivp(lambda v, z: dc(v), (0., 2*np.pi), [c, 0.], dense_output=True,
                    rtol=2e-11, atol=1e-16, max_step=np.pi/192)
    if not sol.success:
        raise RuntimeError(sol.message)
    xy = sol.sol(u).T+P*np.column_stack((np.cos(u), np.sin(u)))
    f, df = win(u)
    al = u+b*f
    xu = P*np.column_stack((-np.sin(al), np.cos(al)))
    xuu = -P*(1+b*df[:, None])*np.column_stack((np.cos(al), np.sin(al)))
    return [native(v, u) for v in (xy, xu, xuu)]


def shell_row(sp, par, q, y, u, r, z, window):
    ph, ell, pp = profile(y, par)
    eps = 1e-7
    lp = (profile(y+eps, par)[1]-profile(y-eps, par)[1])/(2*eps)
    s, c = np.sin(ph), np.cos(ph)
    scale = np.array([q]*3+[q*q]*3)
    cf = [sp(y, nu=i)*scale for i in range(3)]
    x, xy, xyy = [waves(a, u, 0) for a in cf]
    v, vv, w = waves(cf[0], u, 1), waves(cf[0], u, 2), waves(cf[1], u, 1)
    x += np.array([r, 0, z])
    xy += np.array([ell*s, 0, ell*c])
    xyy += np.array([lp*s+ell*c*pp, 0, lp*c-ell*s*pp])
    xu, xyu = v+J(x), w+J(xy)
    xuu = vv+2*J(v)+J(J(x))
    t = np.clip(y/.4, 0, 1)
    cut = (1-t)**3*(1+3*t+6*t*t)
    cut1 = -30*t*t*(1-t)**2/.4
    cut2 = -60*t*(1-t)*(1-2*t)/.16
    d, e, f = window
    return [x+cut*d, xy+cut1*d, xu+cut*e, xyy+cut2*d, xyu+cut1*e, xuu+cut*f]


def canonical_rows(par, sp, ny, nu, q, height, b):
    y, u = np.linspace(0, 1, ny+1), np.linspace(0, 2*np.pi, nu+1)
    du = 2*np.pi/nu
    physical = sp(0)*np.array([q]*3+[q*q]*3)
    x, v = waves(physical, u, 0), waves(physical, u, 1)
    x[:, 0] += P
    old = [x, v+J(x), waves(physical, u, 2)+2*J(v)+J(J(x))]
    window = [a-bb for a, bb in zip(true_waist(u, b), old)]

    def tan(t):
        ph, ell, _ = profile(t, par)
        return np.stack((ell*np.sin(ph), ell*np.cos(ph)), axis=-1)

    inc = (tan(y[:-1])+4*tan((y[1:]+y[:-1])/2)+tan(y[1:]))/(6*ny)
    origin = np.array([P, height])
    rz = np.vstack((origin, origin+np.cumsum(inc, axis=0)))
    dot = lambda a, b: np.sum(a*b, axis=1)
    out = []
    diag = np.array([0., np.inf, 0., 0., 0.])
    for yy, (r, z) in zip(y, rz):
        x, xy, xu, xyy, xyu, xuu = shell_row(sp, par, q, yy, u, r, z, window)
        E, F, G = dot(xy, xy), dot(xy, xu), dot(xu, xu)
        det = E*G-F*F
        normal = np.cross(xy, xu)/np.sqrt(det)[:, None]
        l, m, n = [dot(normal, jj) for jj in (xyy, xyu, xuu)]
        tr = (G*l+E*n-2*F*m)/det
        cur = (np.abs(tr)+np.sqrt(np.maximum(0, tr*tr-4*(l*n-m*m)/det)))/2
        diag[0] = max(diag[0], 2*np.sqrt(dot(x, x)).max())
        diag[1] = min(diag[1], x[:, 2].min())
        jj = np.argmax(cur)
        if cur[jj] > diag[2]:
            diag[2:5] = [cur[jj], yy, u[jj]]
        speed = np.sqrt(G)
        vy = dot(xyu, xu)/speed
        a, ap = speed[:-1].mean(), vy[:-1].mean()
        U = cumulative_trapezoid(speed, dx=du, initial=0)/a
        Uy = (cumulative_trapezoid(vy, dx=du, initial=0)-ap*U)/a
        uy, uv = -Uy*a/speed, a/speed
        Em, Fm = E+2*F*uy+G*uy**2, uv*(F+G*uy)
        Ebar = np.mean((Em*speed/a)[:-1])
        out.append((a, Ebar, Em, Fm, U))
    return y, out, diag


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--ny', type=int, default=384)
    parser.add_argument('--nu', type=int, default=72)
    parser.add_argument('--refnu', type=int, default=768)
    parser.add_argument('--q', type=float, default=.0006)
    parser.add_argument('--height', type=float, default=.18)
    parser.add_argument('--b', type=float, default=1e-5)
    parser.add_argument('--retune', action='store_true')
    opt = parser.parse_args()
    par = PARS
    if opt.retune:
        par = root(physical_spline, par, tol=1e-10).x
    sp, ends = physical_spline(par, output=True)
    y, obs, diag = canonical_rows(par, sp, opt.ny, opt.nu, opt.q, opt.height, opt.b)
    refs = obs if opt.refnu == opt.nu else canonical_rows(par, sp, opt.ny, opt.refnu, opt.q, opt.height, opt.b)[1]
    scores = []
    for ref, row in zip(refs, obs):
        a, E = ref[:2]
        r, _, er, fr, u = row
        e, g, f = er/E-1, r*r/(a*a)-1, fr/(np.sqrt(E)*a)
        v = (np.abs(e+g)+np.hypot(e-g, 2*f))/2
        j = v.argmax()
        scores.append((v[j], u[j]))
    jj = np.argmax(np.array(scores)[:, 0])
    inside = np.max(np.array(scores)[y<.4, 0])
    mat = 2*opt.q*abs(sp(1.)[0])
    print('parameters', par, 'closure', ends, 'controls', hashlib.sha256(sp.c.astype('<f8').tobytes()).hexdigest())
    print('Dcent minz Kmax K-y K-u', diag, 'outer material', mat, 'ratios', mat/diag[0], 1/(diag[0]*diag[2]))
    print('Gram y v', scores[jj][0], y[jj], scores[jj][1], 'inner', inside)


if __name__ == '__main__':
    main()
