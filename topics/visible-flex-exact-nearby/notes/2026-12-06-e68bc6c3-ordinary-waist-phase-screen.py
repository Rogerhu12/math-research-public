"""Replay the four-segment ordinary-waist comparison against a complete sampled port."""
import json
import sys
import numpy as np
from scipy.integrate import solve_ivp, quad

with open(sys.argv[1], encoding="utf8") as handle:
    port = json.load(handle)
terminal = port["u"]
if abs(port["w"] - 1.76491) > 1.e-6:
    raise ValueError("this turning profile was selected for the 1.76491 port")
u = np.array([0., .7876286238798057, .6176830792672219, .6185779093605045, terminal])
times = np.array([.11251807117236087, .0347467069000143, .37278904534878177, .0120000000000024])
k = np.diff(u) / times
q = 2*np.fft.rfft(port["q"]).real[1:9]/len(port["q"])
p = -2*np.fft.rfft(port["p"]).imag[1:9]/len(port["p"])
waist_radius = port["w"]*np.exp(np.sum(times*(u[:-1]+u[1:])/2))
axial = 0.
radius = waist_radius
for a, b, h, kk in zip(u[:-1], u[1:], times, k):
    axial += quad(lambda t: radius*np.exp(-a*t-kk*t*t/2)*np.sqrt(1-(a+kk*t)**2),
                  0, h, epsabs=1.e-12)[0]
    radius *= np.exp(-(a+b)*h/2)
amp, defect = [], []
for ix in range(8):
    m = 4*(ix+1)
    state = [1., 0.]
    for a, h, kk in zip(u[:-1], times, k):
        def jacobi(t, y):
            uu = a + kk*t
            c = kk/(1-uu*uu)
            return [-m*y[1]+uu*c*y[0], uu*y[1]-m*c*y[0]]
        sol = solve_ivp(jacobi, [0, h], state, method="DOP853", rtol=2e-11, atol=2e-13)
        if not sol.success:
            raise RuntimeError(sol.message)
        state = sol.y[:, -1]
    nq, np_ = state
    length = np.hypot(nq, np_)
    amp.append((q[ix]*nq+p[ix]*np_)/length**2)
    defect.append((q[ix]*np_-p[ix]*nq)/length)
print(json.dumps(dict(u=u.tolist(), times=times.tolist(), k=k.tolist(), waistRadius=waist_radius,
                      axialHeightOfComparison=axial, q=q.tolist(), p=p.tolist(),
                      waistCosine=amp, signedOrthogonalDefect=defect), indent=2))
