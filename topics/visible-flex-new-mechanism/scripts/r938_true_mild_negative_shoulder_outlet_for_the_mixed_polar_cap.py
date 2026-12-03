"""Develop the proved mild two-arc waist through its full nonlinear negative shoulder.

The material equation and initial curvature are evaluated at their actual parameters.
Every retained outlet includes its complete circle of position, frame and shape data.
The numerical histories are intended as the lower end of the subsequent mixed cap.
"""
import hashlib
from collections import deque
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.signal import resample


PI = np.pi
C = .07
K_HIGH = 25 / 8
K_LOW = 3 / 10
EPS = 1 / 25
SWITCH = (8 / 25) * (PI / 2 - 51 * PI / 452)
WAIST_HALF = .01


def initial_waist(u, order):
    """Quadrature of the exact compact convolution and its unwrapped turning angle."""
    pts, weights = leggauss(order)
    mass = weights @ np.exp(-1 / (1 - pts**2))
    kap = np.empty(len(u))
    turn = np.empty(len(u))
    for index, angle in enumerate(u):
        period = np.floor(angle / PI + .5)
        delta = angle - period * PI
        cuts = [-1., 1.]
        for cut in (-SWITCH, SWITCH):
            where = (delta - cut) / EPS
            if -1 < where < 1:
                cuts.append(where)
        cuts.sort()
        total = np.zeros(2)
        for lo, hi in zip(cuts[:-1], cuts[1:]):
            mid = (lo + hi) / 2
            v = mid + (hi - lo) * pts / 2
            x = delta - EPS * v
            # The arclength unit makes one complete half turn on each period.
            # Outside this single local half-period near ±π/2 the neighboring
            # low-arc affine expressions agree, including their intercept.
            raw = np.where(abs(x) < SWITCH, K_HIGH, K_LOW)
            angle0 = K_LOW * x + (K_HIGH - K_LOW) * np.clip(x, -SWITCH, SWITCH) + period * PI
            kernel = (hi - lo) * weights * np.exp(-1 / (1 - v*v)) / 2
            total += kernel @ np.column_stack((raw, angle0))
        kap[index], turn[index] = total / mass
        if abs(abs(delta) - SWITCH) >= EPS:
            kap[index] = K_HIGH if abs(delta) < SWITCH else K_LOW
            turn[index] = K_LOW * delta + (K_HIGH - K_LOW) * np.clip(delta, -SWITCH, SWITCH) + period * PI
    return kap, turn


def derivative(values):
    n = len(values)
    modes = 1j * np.arange(n // 2 + 1, dtype=float)
    if n % 2 == 0:
        modes[-1] = 0.
    shape = (-1,) + (1,) * (values.ndim - 1)
    return np.fft.irfft(np.fft.rfft(values, axis=0) * modes.reshape(shape), n=n, axis=0)


def periodic_primitive(values):
    n = len(values)
    modes = np.zeros(n // 2 + 1, dtype=complex)
    modes[1:] = 1 / (1j * np.arange(1, len(modes)))
    if n % 2 == 0:
        modes[-1] = 0.
    shape = (-1,) + (1,) * (values.ndim - 1)
    return np.fft.irfft(np.fft.rfft(values, axis=0) * modes.reshape(shape), n=n, axis=0)


def profile(t):
    return 1 + C * t**4, 4 * C * t**3, 12 * C * t*t


def state_to_fields(t, state):
    p, dp, ddp = profile(t)
    L, M = state[:, 0], state[:, 1]
    if not (np.isfinite(state).all() and np.min(L) > .05):
        raise ArithmeticError("The actual circumferential branch lost its positive chart")
    m = M / p**2
    n = p * (m*m - ddp / p) / L
    return L / p, m, n


def rhs(t, y):
    # L=p*l, M=p²*m obey two linear Codazzi conservation identities after
    # n=p*(m²+K)/L exactly eliminates Gauss. This system has no 1/t at the waist.
    p, dp, ddp = profile(t)
    dense = resample(y[:, :2], 3 * len(y) // 2, axis=0)
    _, _, n_dense = state_to_fields(t, dense)
    nf = resample(n_dense, len(y))
    out = np.empty_like(y)
    m = y[:, 1] / p**2
    out[:, 0] = derivative(m) + dp * nf
    out[:, 1] = p * derivative(nf)
    out[:, 2] = p * nf  # W_t; W_u=M independently at every time.
    e, T, N = [y[:, a:a+3] for a in (3, 6, 9)]
    out[:, 3:6] = m[:, None] * N
    out[:, 6:9] = nf[:, None] * N
    out[:, 9:12] = -m[:, None] * e - nf[:, None] * T
    out[:, 12:15] = T
    return out


def rim_read(t, y, u, kappa):
    p, dp, ddp = profile(t)
    l, m, n = state_to_fields(t, y)
    L, M, W = y[:, 0], y[:, 1], y[:, 2]
    e, T, N, X = [y[:, j:j+3] for j in (3, 6, 9, 12)]
    er = np.column_stack((np.cos(u), np.sin(u)))
    et = np.column_stack((-np.sin(u), np.cos(u)))
    Su = L[:, None]*et + (p*dp*m)[:, None]*er
    S = periodic_primitive(Su)
    A = PI*np.mean(S[:, 0]*Su[:, 1] - S[:, 1]*Su[:, 0])
    E = 1 + p*ddp - dp*dp
    work = -2*PI*E*np.mean(np.einsum("ij,ij->i", S, et) * m)
    normal = np.cross(T, derivative(X))
    norm = np.linalg.norm(normal, axis=1)
    if np.min(norm) < .05:
        raise ArithmeticError("The independent cylindrical position normal lost rank")
    normal /= norm[:, None]
    Xtheta = derivative(X) / p
    true_gram = [np.max(abs(np.sum(T*T, axis=1)-1)),
                 np.max(abs(np.sum(T*Xtheta, axis=1))),
                 np.max(abs(np.sum(Xtheta*Xtheta, axis=1)-1))]
    physical_error = [np.max(np.linalg.norm(derivative(X)-p*e, axis=1)),
                      np.max(np.linalg.norm(derivative(e)+dp*T-p*l[:, None]*N, axis=1)),
                      np.max(np.linalg.norm(derivative(T)-dp*e-p*m[:, None]*N, axis=1)),
                      np.max(np.linalg.norm(derivative(N)+p*(l[:, None]*e+m[:, None]*T), axis=1))]
    rr = np.abs((u+PI/2) % PI-PI/2)
    theta_max = np.sqrt(3) * np.arcsinh(np.sqrt(C)*t*t)
    high = rr <= SWITCH-EPS-theta_max/np.sqrt(K_HIGH**2-dp**2)
    low = rr >= SWITCH+EPS+theta_max/np.sqrt(K_LOW**2-dp**2)
    plateaus = {}
    for name, mask, k in (("high",high,K_HIGH),("low",low,K_LOW)):
        if not np.any(mask):
            raise ArithmeticError("An exact constant sector has no resolved sampling node")
        stable = np.sqrt(k*k-dp*dp)
        plateaus[name] = dict(count=int(np.sum(mask)), max_shape_error=float(np.max(np.abs(
            np.column_stack((l[mask]-stable/p, m[mask], n[mask]+ddp/stable))))))
    # A whole-angle comparison on this grid, separate from the continuum theorem.
    spectrum = abs(np.fft.rfft(np.column_stack((L,M)),axis=0))/len(u)
    return dict(t=float(t),p=float(p),dp=float(dp),K=float(-ddp/p),
                B=float(A+PI*dp*dp),work_rate=float(work),
                waist_mean_curvature=float(np.mean(kappa)),area_primitive_closure=float(np.linalg.norm(np.mean(Su,axis=0))),
                W_u_minus_M=float(np.max(abs(derivative(W)-M))),
                max_high_fourier_coefficients=np.max(spectrum[3*len(u)//8:],axis=0).tolist(),
                independent_angular_GW=physical_error,relative_position_Gram=true_gram,
                minimum_oriented_normal_agreement=float(np.min(np.sum(normal*N,axis=1))),
                min_L=float(np.min(L)),min_l=float(np.min(l)),max_abs_m=float(np.max(abs(m))),
                min_n=float(np.min(n)),max_n=float(np.max(n)),constant_sectors=plateaus)


def physical_position_read(stack, dt):
    """Independently differentiate the last nine actual RK positions at a one-sided outlet."""
    X = stack[-1]
    Xu = derivative(X)
    Xuu = derivative(Xu)
    reads = []
    for stride in (1, 2):
        Y = [stack[-1-i*stride] - X for i in range(5)]
        h = stride*dt
        Xt = (-48*Y[1]+36*Y[2]-16*Y[3]+3*Y[4])/(12*h)
        Xtt = (-104*Y[1]+114*Y[2]-56*Y[3]+11*Y[4])/(12*h*h)
        Xtu = derivative(Xt)
        normal = np.cross(Xt, Xu)
        J = np.linalg.norm(normal,axis=1)
        if np.min(J) < .05:
            raise ArithmeticError("The independently differentiated outlet position lost rank")
        normal /= J[:,None]
        def dot(a,b):
            return np.einsum("ij,ij->i",a,b)
        E,F,G = dot(Xt,Xt),dot(Xt,Xu),dot(Xu,Xu)
        a,b,c = dot(normal,Xtt),dot(normal,Xtu),dot(normal,Xuu)
        mean = (G*a-2*F*b+E*c)/(2*J*J)
        kg = (a*c-b*b)/(J*J)
        curv=abs(mean)+np.sqrt(np.maximum(0.,mean*mean-kg))
        reads.append((E,F,G,normal,float(np.max(curv)),float(np.min(kg)),float(np.max(kg))))
    return reads


def develop(nangle, nominal_steps, order, keep_t, checkpoint):
    """One fixed initial geometry. Save the physical lower-end data before any upper fit."""
    if nangle % 8 or nangle < 128 or nominal_steps < 16 or not 0 < min(keep_t) <= max(keep_t) <= .5:
        raise ValueError("Unsupported true shoulder mesh or outlet")
    u = 2*PI*np.arange(nangle)/nangle
    kappa, turn = initial_waist(u, order)
    e = np.column_stack((-np.sin(turn), np.cos(turn), np.zeros_like(u)))
    T = np.zeros_like(e)
    T[:, 2] = 1.
    N = np.cross(T, e)
    X = periodic_primitive(e)
    X[:, 2] = WAIST_HALF
    state = np.column_stack((kappa, np.zeros((nangle, 2)), e, T, N, X))
    times = np.unique(np.r_[0., keep_t])
    rows = [rim_read(0., state, u, kappa)]
    arrays = {"t000000_state":state.copy(),"t000000_shape":np.column_stack(state_to_fields(0.,state))}
    total = 0
    for lo, hi in zip(times[:-1],times[1:]):
        count = max(8, int(np.ceil(nominal_steps*(hi-lo)/.5)))
        h = (hi-lo)/count
        # Intermediate paid work uses full actual area snapshots at the RK time mesh.
        # Its independent quadrature below is on smoothed negative shoulder data.
        rates=[]
        positions=deque([state[:,12:15].copy()],maxlen=9)
        for j in range(count):
            t=lo+j*h
            if j == 0 or j % max(1,count//24)==0:
                rates.append((t,rim_read(t,state,u,kappa)["work_rate"]))
            k1=rhs(t,state)
            k2=rhs(t+h/2,state+h*k1/2)
            k3=rhs(t+h/2,state+h*k2/2)
            k4=rhs(t+h,state+h*k3)
            state += h*(k1+2*k2+2*k3+k4)/6
            positions.append(state[:,12:15].copy())
        total+=count
        row=rim_read(hi,state,u,kappa)
        row["fully_independent_position_jets"]=[]
        p=profile(hi)[0]
        for stride,(E,F,G,nn,curv,kglo,kghi) in zip((1,2),physical_position_read(list(positions),h)):
            row["fully_independent_position_jets"].append(dict(radial_stride=stride,relative_Gram=[float(np.max(abs(E-1))),float(np.max(abs(F/p))),float(np.max(abs(G/p**2-1)))],principal_peak=curv,Gauss_interval=[kglo,kghi],normal_agreement=float(np.min(np.sum(nn*state[:,9:12],axis=1)))))
        rates.append((hi,row["work_rate"]))
        row["work_since_waist"] = row["B"]-rows[0]["B"]
        row["segment_work_minus_trapezoid"] = row["B"]-rows[-1]["B"]-float(np.trapezoid(
            [r[1] for r in rates],[r[0] for r in rates]))
        if abs(hi-.43)<1e-12 or abs(hi-.5)<1e-12:
            row["proved_paid_lower"]=.0119 if abs(hi-.43)<1e-12 else .0195
            row["paid_exceeds_proved_lower_at_nodes"]=row["work_since_waist"]>row["proved_paid_lower"]
        key=("t%06d"%round(hi*1.e6))
        l,m,n=state_to_fields(hi,state)
        arrays[key+"_state"]=state.copy()
        arrays[key+"_shape"]=np.column_stack((l,m,n))
        rows.append(row)
    np.savez_compressed(checkpoint,u=u,kappa=kappa,unwrapped_angle=turn,t=times,
                        species=np.array(["L","M","W","eXYZ","TXYZ","NXYZ","XXYZ"]),
                        parameters=np.array([C,K_LOW,K_HIGH,EPS,SWITCH,WAIST_HALF]),**arrays)
    return u,arrays,dict(rows=rows,RK4_steps=total,checkpoint=dict(name=checkpoint.name,
        bytes=checkpoint.stat().st_size,sha256=hashlib.sha256(checkpoint.read_bytes()).hexdigest()))
