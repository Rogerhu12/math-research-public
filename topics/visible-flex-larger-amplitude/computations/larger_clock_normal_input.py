"""Cold normal-profile input for the complete physical finite-clock solver.

An independently specified smooth normal mode is selected in the nullspace
of all four actual cubic radial returns. This changes the metric design
input. It is not a frozen-metric refinement or an exact-flex certificate.
All coefficients below are generated, not supplied as fitted data.
"""
from __future__ import annotations
import argparse, json, sys
import numpy as np
from scipy.integrate import solve_ivp
from torus_second_order import SecondOrder
from larger_torus_clock_fast import FastClock
import larger_torus_finite_clock as clock


def profiles(s, count):
    s = np.asarray(s)
    j = np.arange(count)
    c, h = np.cos(s)[..., None], np.sin(s)[..., None]
    co, si = np.cos(s[..., None]*j), np.sin(s[..., None]*j)
    return c**4*co, -4*c**3*h*co-c**4*j*si


def profile_jet(s, count, order):
    # Product-to-sum is safe here: this function is only used at a regular
    # interior jet point, never to evaluate the high-order turn zero.
    j = np.arange(count)
    out = np.zeros(count)
    for a, weight in ((0, 3/8), (2, 1/2), (4, 1/8)):
        for k in (j+a, j-a):
            out += weight/2*k**order*np.cos(k*s+order*np.pi/2)
    return out


class NormalProfile:
    def __init__(self, values, count=16, jet_s=np.pi/6, magnitude=.2,
                 start=3e-6, tolerance=2e-11, coefficients=None):
        self.count, self.start = count, start
        self.low = SecondOrder(values, wstart=start, tolerance=tolerance)
        self.Z, self.c, self.k = self.low.Z, self.low.c, self.low.k
        self.solutions = {}
        end = []
        for m in (2, 6):
            for branch, side in enumerate((-1, 1)):
                def rhs(w, y, m=m, branch=branch, side=side):
                    data = self.forcing(w, branch, side)
                    r, d, dz, ec, green, gd, f2, f6 = data
                    sign = 1 if m == 2 else -1
                    J = -sign*green/(2*r)
                    Jd = -sign*gd/(2*r)-d*J/r
                    force = f2 if m == 2 else f6
                    a, z = y.reshape(2, count)
                    ad = (r*Jd-d*J+m*force-(m*m-1)*d*a-m*m*dz*z)/r
                    zd = (-ec/2-d*ad)/dz
                    return np.r_[ad, zd]
                sol = solve_ivp(rhs, (start, np.pi/2), np.zeros(2*count),
                                method='DOP853', rtol=tolerance,
                                atol=tolerance*.003, dense_output=True)
                if not sol.success:
                    raise ArithmeticError(sol.message)
                self.solutions[m, branch] = sol
                end.append(sol.y[:count, -1])
        self.returns = np.array(end)
        jets = np.array([profile_jet(jet_s, count, d) for d in range(4)])
        if coefficients is None:
            constraints = np.r_[self.returns, jets[:3]]
            weights = (1+np.arange(count)**2)**2
            scaled = constraints/weights
            norms = np.linalg.norm(scaled, axis=1)
            if np.any(norms == 0):
                raise ArithmeticError('An identically zero requested constraint needs review')
            scaled /= norms[:, None]
            _, singular, vh = np.linalg.svd(scaled, full_matrices=True)
            rank = int(np.sum(singular > singular[0]*1e-10))
            null = vh[rank:].T
            wanted = jets[3]/weights
            coeff = null@(null.T@wanted)/weights
            if np.linalg.norm(coeff) < 1e-15:
                raise ArithmeticError('This explicit basis has no surviving third jet')
            sample, _ = profiles(np.linspace(0, 2*np.pi, 16385), count)
            coeff *= magnitude/np.max(abs(sample@coeff))
            self.selection = dict(rank=rank, singularValues=singular.tolist(),
                                  scaledNullResidual=float(np.max(abs(scaled@(weights*coeff)))))
        else:
            coeff = np.asarray(coefficients).copy()
            self.selection = dict(independentReintegration=True)
        self.coefficients = coeff
        self.receipt = dict(**self.selection, start=start, tolerance=tolerance,
                            rawReturns=(self.returns@coeff).tolist(),
                            regularPoint=float(jet_s), regularJet=(jets@coeff).tolist(),
                            coefficients=coeff.tolist())

    def forcing(self, w, branch, side):
        s = np.pi/2+side*w
        phase = self.k*s
        r = 1+np.cos(phase)@self.c
        d = -side*np.sin(phase)@(self.k*self.c)
        dd = -np.cos(phase)@(self.k**2*self.c)
        dz, ddz = -self.Z*np.sin(w), -self.Z*np.cos(w)
        speed = np.hypot(d, dz)
        speed_d = (d*dd+dz*ddz)/speed
        nr, nz = side*dz/speed, -side*d/speed
        nrd = side*(ddz/speed-dz*speed_d/speed**2)
        nzd = -side*(dd/speed-d*speed_d/speed**2)
        f, fs = profiles(s, self.count)
        H, K = f*nr, f*nz
        Hd, Kd = side*fs*nr+f*nrd, side*fs*nz+f*nzd
        U, W = self.low.branches[branch][0].sol(w)[:2]
        Ud = (-3*d*U-4*dz*W)/r
        Wd = -d*Ud/dz
        ec = Ud*Hd+Wd*Kd
        green = 6*U*H+8*W*K
        gd = 6*(Ud*H+U*Hd)+8*(Wd*K+W*Kd)
        a1 = -4*(Ud*H+Wd*K)
        a2 = -.5*Ud*H-1.5*U*Hd-2*W*Kd
        return r, d, dz, ec, green, gd, (a1-a2)/2, (a1+a2)/2

    def normal_fields(self, s):
        s = np.asarray(s)
        r_s = -np.sin(s[..., None]*self.k)@(self.k*self.c)
        z_s = self.Z*np.cos(s)
        length = np.hypot(r_s, z_s)
        f = profiles(s, self.count)[0]@self.coefficients
        return f*z_s/length, -f*r_s/length

    def responses(self, s):
        s = np.asarray(s)%(2*np.pi)
        mirror = np.where(s > np.pi, -1., 1.)
        fold = np.where(s > np.pi, 2*np.pi-s, s)
        output = {}
        for m in (2, 6):
            ar, tr, zr = [np.zeros_like(s) for _ in range(3)]
            for branch, side in enumerate((-1, 1)):
                mask = fold <= np.pi/2 if branch == 0 else fold > np.pi/2
                w = abs(fold[mask]-np.pi/2)
                if not w.size:
                    continue
                val = self.solutions[m, branch].sol(np.maximum(w, self.start))
                a = self.coefficients@val[:self.count]
                z = self.coefficients@val[self.count:]
                # Zero particular germ has errors O(start^4), O(start^3).
                # The second independent integration explicitly checks them.
                a = np.where(w < self.start, a*(w/self.start)**4, a)
                z = np.where(w < self.start, z*(w/self.start)**3, z)
                r,U,V,W,_,_,_ = self.low.radial_fields(fold[mask])
                H,K = self.normal_fields(fold[mask])
                J = -(1 if m == 2 else -1)*(6*U*H+8*W*K)/(2*r)
                ar[mask] = mirror[mask]*a
                zr[mask] = z
                tr[mask] = mirror[mask]*(J-a)/m
            output[m] = ar, tr, zr
        return output

    def cross_check(self):
        # Independent direct cylindrical spatial derivatives, followed by
        # angular Fourier extraction. This checks the normal T4=0 forcing
        # without borrowing the old forced mode's tangential formula.
        q = 2*np.pi*np.arange(64)/64
        errors = []
        for branch, side in enumerate((-1, 1)):
            w = .371
            s = np.pi/2+side*w
            r,d,dz,ec,green,gd,f2,f6 = self.forcing(w,branch,side)
            f,fs = profiles(s,self.count)
            f,fs = f@self.coefficients,fs@self.coefficients
            k,c = self.k,self.c
            dd = -np.cos(k*s)@(k*k*c)
            ddz = -self.Z*np.cos(w)
            v = np.hypot(d,dz);vd = (d*dd+dz*ddz)/v
            nr,nz = side*dz/v,-side*d/v
            nrp,nzp = side*(ddz/v-dz*vd/v**2),-side*(dd/v-d*vd/v**2)
            H,K = f*nr,f*nz
            Hd,Kd = side*fs*nr+f*nrp,side*fs*nz+f*nzp
            U,W = self.low.branches[branch][0].sol(w)[:2]
            Ud = (-3*d*U-4*dz*W)/r;Wd = -d*Ud/dz
            Ys = np.array([Ud*np.cos(2*q),-.5*Ud*np.sin(2*q),Wd*np.cos(2*q)])
            Yq = np.array([-1.5*U*np.sin(2*q),0*q,-2*W*np.sin(2*q)])
            Hs = np.array([Hd*np.cos(4*q),0*q,Kd*np.cos(4*q)])
            Hq = np.array([-4*H*np.sin(4*q),H*np.cos(4*q),-4*K*np.sin(4*q)])
            actual = [2*np.sum(Ys*Hs,axis=0),np.sum(Ys*Hq+Yq*Hs,axis=0),2*np.sum(Yq*Hq,axis=0)]
            for m,sign,fm in ((2,1,f2),(6,-1,f6)):
                numeric = np.array([2*np.mean(actual[0]*np.cos(m*q)),2*np.mean(actual[1]*np.sin(m*q)),2*np.mean(actual[2]*np.cos(m*q))])
                analytic = np.array([ec@self.coefficients,fm@self.coefficients,sign*green@self.coefficients])
                errors.append(float(np.max(abs(numeric-analytic))))
        return max(errors)


class NormalClock(FastClock):
    def pin_initial_metric(self, x):
        gram = self.build(x)['gram']
        phase = np.exp(-1j*(4*self.q[:,None]-self.u[None,:]))
        coefficient = np.array([np.mean(g*phase[None,:,:],axis=(1,2)) for g in gram])
        frequency = np.rint(np.fft.fftfreq(len(self.s))*len(self.s)).astype(int)
        self.install_pin(frequency,np.fft.fft(coefficient,axis=1)/len(self.s))


def normal_seed(model, grid, amplitude, count=16, jet_s=np.pi/6, magnitude=.2):
    if grid.nq < 4:
        raise ValueError('The actual cubic mode6 response requires nq >= 4')
    p = NormalProfile(model.v, count, jet_s, magnitude)
    independent = NormalProfile(model.v,count,jet_s,magnitude,start=1e-6,
                                tolerance=2e-12,coefficients=p.coefficients)
    cross_error = p.cross_check()
    print(json.dumps(dict(normalSelection=p.receipt,independentReturns=independent.receipt,
                          directCrossGramCheck=cross_error)),flush=True)
    if cross_error > 1e-10 or max(abs(independent.returns@p.coefficients)) > 1e-8:
        raise ArithmeticError('Normal cubic input did not pass its independent check')
    s = 2*np.pi*np.arange(4096)/4096
    r,b,U,V,W,u,v,h,u2,v2,z2,u6,v6,z6 = model.complete(s)
    H,K = p.normal_fields(s)
    resp = p.responses(s)
    fields = {(0,0,0):r+amplitude**2*b,(2,0,0):model.Z*np.sin(s)}
    for c,(a,y) in enumerate(zip((U,V,W),(u2,v2,z2))):
        fields[c,1,0] = amplitude*a+amplitude**3*y
    for c,y in enumerate((u,v,h)):
        fields[c,2,0] = amplitude**2*y
    for c,y in enumerate((H,np.zeros_like(H),K)):
        fields[c,2,-1] = amplitude**2*y
    for c,y in enumerate((u6,v6,z6)):
        fields[c,3,0] = amplitude**3*y
    for m in (2,6):
        for c,y in enumerate(resp[m]):
            fields[c,m//2,-1] = amplitude**3*y
    transforms = {key:np.fft.rfft(value)/len(s) for key,value in fields.items()}
    x = np.zeros(grid.count)
    for i,(c,n,j,k) in enumerate(grid.modes):
        f = transforms.get((int(c),int(j),int(k)))
        if f is not None:
            odd = (j%2 == 1) if c < 2 else (j%2 == 0)
            x[i] = -2*f[n].imag if odd else (1 if n == 0 else 2)*f[n].real
    P = grid.forward(x)[0]
    scale = .99999*grid.ball/np.sqrt(np.sum(P*P,axis=0).max())
    x *= scale
    return x,dict(amplitude=amplitude,worldScale=float(scale),profiles=count,
                  regularPoint=float(jet_s),normalMagnitude=magnitude,
                  initialOrder='static cubic plus transported normal mode and actual cubic response')


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--profiles',type=int,default=16)
    parser.add_argument('--jet-s',type=float,default=np.pi/6)
    parser.add_argument('--normal-size',type=float,default=.2)
    args, remaining = parser.parse_known_args()
    clock.ClockChord = NormalClock
    clock.seed = lambda model,grid,amplitude:normal_seed(model,grid,amplitude,args.profiles,args.jet_s,args.normal_size)
    sys.argv = [sys.argv[0],*remaining]
    clock.main()


if __name__ == '__main__':
    main()
