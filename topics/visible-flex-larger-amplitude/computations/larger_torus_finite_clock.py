"""Complete three-variable finite-clock torus design.

The physical movie is Y_u(s,q)=Z(s,q+u/4,u).  Both arguments of Z are periodic.
All three actual spatial Gram entries are projected on m+4k=0.  The conjugate
pair (m,k)=(4,-1),(-4,1) is fixed to the true initial linear-endpoint metric;
the other resonant entries are free design variables.  A design must later
freeze this entire metric for refinement.  No sampled result is a reach,
image-change, or exact-flex certificate.
"""
from __future__ import annotations
import argparse, gc, importlib.util, json, os, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import least_squares
from larger_torus_smooth_step import SmoothChord
from larger_torus_spectral_chord import dot


class ClockChord(SmoothChord):
    clock = 4

    def __init__(self, ns, nq, nt, over=2, mark_s=.5):
        if nq < 3 or nt < 1:
            raise ValueError("The actual (4,-1) metric harmonic must be resolved")
        self.ns, self.nq, self.nt, self.over = ns, nq, nt, over
        self.s = 2*np.pi*np.arange(over*(2*ns+1))/(over*(2*ns+1))
        self.q = 2*np.pi*np.arange(over*4*nq)/(over*4*nq)
        self.u = 2*np.pi*np.arange(over*(2*nt+1))/(over*(2*nt+1))
        self.shape = (len(self.s), len(self.q), len(self.u))
        self.size = int(np.prod(self.shape))
        self.mark_s = mark_s
        self.modes = []
        self.groups = []
        number = np.arange(ns+1)
        self.S = {}
        for order in range(3):
            angle = self.s[:,None]*number+order*np.pi/2
            self.S[order,False] = np.cos(angle)*number**order
            self.S[order,True] = np.sin(angle)*number**order
        for c in range(3):
            for odd in (False, True):
                atoms = []
                for j in range(nq):
                    if ((j % 2 == 1) if c < 2 else (j % 2 == 0)) != odd:
                        continue
                    ks = range(1 if c == 1 else 0, nt+1) if j == 0 else range(-nt, nt+1)
                    for k in ks:
                        atoms.append((j,k))
                        for n in range(int(odd), ns+1):
                            self.modes.append((c,n,j,k))
                if not atoms:
                    continue
                atoms = np.asarray(atoms, dtype=int)
                phase = (2*self.q[:,None,None]*atoms[None,None,:,0]
                         +self.u[None,:,None]*atoms[None,None,:,1])
                basis = {}
                for order in range(3):
                    fun = np.sin if c == 1 else np.cos
                    basis[order] = (fun(phase+order*np.pi/2)
                                    *(2*atoms[:,0])**order).reshape(-1,len(atoms))
                self.groups.append((c,odd,atoms[:,0],atoms[:,1]+nt,basis))
        self.modes = np.asarray(self.modes,dtype=int)
        self.index = {tuple(row):i for i,row in enumerate(self.modes)}
        self.index[(0,0,0)] = self.index[(0,0,0,0)]
        self.ix = (self.modes[:,0],self.modes[:,1],self.modes[:,2],
                   self.modes[:,3]+nt)
        self.count = len(self.modes)
        self.reg = (1+self.modes[:,1]**2+4*self.modes[:,2]**2
                    +self.modes[:,3]**2)**.75
        fq = np.rint(np.fft.fftfreq(len(self.q))*len(self.q)).astype(int)
        fu = np.rint(np.fft.fftfreq(len(self.u))*len(self.u)).astype(int)
        self.resonant = fq[:,None]+self.clock*fu[None,:] == 0
        self.pin_mask = self.resonant & (abs(fq[:,None]) == self.clock)
        self.free_mask = self.resonant & ~self.pin_mask
        self.pinned = np.zeros((3,*self.shape))
        self.pin_frequency = np.zeros(1,dtype=int)
        self.pin_coefficient = np.zeros((3,1),dtype=complex)
        self.pairs = np.empty((0,2),dtype=int)
        self.mark_floor = .01
        self.gauge_target = 1.
        self.minimum_area = .05
        self.weights = [np.ones(self.shape) for _ in range(3)]
        self.last = None

    def unpack(self, x):
        a = np.zeros((3,self.ns+1,self.nq,2*self.nt+1))
        a[self.ix] = x
        return a

    def raw(self, x):
        a = self.unpack(x)
        result = {}
        for ds,dq in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            z = np.zeros((3,*self.shape))
            for c,odd,js,ks,basis in self.groups:
                t = self.S[ds,odd]@a[c][:,js,ks]
                z[c] += (t@basis[dq].T).reshape(self.shape)
            result[ds,dq] = z
        return result

    def raw_adjoint(self, rows):
        a = np.zeros((3,self.ns+1,self.nq,2*self.nt+1))
        for (ds,dq),z in rows.items():
            for c,odd,js,ks,basis in self.groups:
                a[c][:,js,ks] += self.S[ds,odd].T@z[c].reshape(len(self.s),-1)@basis[dq]
        return a[self.ix]

    def cartesian(self, a):
        co = np.cos(self.q)[None,:,None]
        si = np.sin(self.q)[None,:,None]
        return np.stack([co*a[0]-si*a[1],si*a[0]+co*a[1],a[2]])

    def cylindrical(self, a):
        co = np.cos(self.q)[None,:,None]
        si = np.sin(self.q)[None,:,None]
        return np.stack([co*a[0]+si*a[1],-si*a[0]+co*a[1],a[2]])

    def project_free(self, a):
        f = np.fft.fftn(a, axes=(1,2))
        return np.fft.ifftn(f*self.free_mask[None,:,:], axes=(1,2)).real

    def minus_mean(self, a):
        # This name is inherited by both exact forward and adjoint chains.
        # It is now I-P_free on the full two-torus, not an angular mean.
        return a-self.project_free(a)

    def install_pin(self, frequency, coefficient):
        self.pin_frequency = np.asarray(frequency,dtype=int).copy()
        self.pin_coefficient = np.asarray(coefficient,dtype=complex).copy()
        values = self.pin_coefficient@np.exp(
            1j*self.pin_frequency[:,None]*self.s[None,:])
        phase = np.exp(1j*(self.clock*self.q[:,None]-self.u[None,:]))
        self.pinned = 2*np.real(values[:,:,None,None]*phase[None,None,:,:])
        self.last = None

    def pin_initial_metric(self, x):
        gram = self.build(x)["gram"]
        # Retain the full complex coefficient, in particular the imaginary
        # cross-metric coefficient. Its sine sector is indispensable.
        coefficient = np.array([
            np.mean(g[:,:,0]*np.exp(-1j*self.clock*self.q)[None,:],axis=1)
            for g in gram])
        frequency = np.rint(np.fft.fftfreq(len(self.s))*len(self.s)).astype(int)
        self.install_pin(frequency,np.fft.fft(coefficient,axis=1)/len(self.s))

    def markrows(self, at=None):
        at = self.mark_s if at is None else at
        rows = np.zeros((4,self.count))
        for i,(c,n,j,k) in enumerate(self.modes):
            odd = (j%2 == 1) if c < 2 else (j%2 == 0)
            value = np.sin(n*at) if odd else np.cos(n*at)
            if c == 0:
                rows[0,i] = value
                rows[1,i] = value*(-1)**int(j)
            if c == 2:
                rows[2,i] = value
                rows[3,i] = value*(-1)**int(j)
        return rows

    def choose_mark(self, x):
        ss = np.linspace(0,np.pi,4097)
        values = np.zeros((4,len(ss)))
        for value,(c,n,j,k) in zip(x,self.modes):
            odd = (j%2 == 1) if c < 2 else (j%2 == 0)
            sf = np.sin(n*ss) if odd else np.cos(n*ss)
            if c == 0:
                values[0] += value*sf
                values[1] += value*sf*(-1)**int(j)
            if c == 2:
                values[2] += value*sf
                values[3] += value*sf*(-1)**int(j)
        a,b,c,d = values
        self.mark_s = float(ss[np.argmax((abs(a)-abs(b))**2+(abs(c)-abs(d))**2)])

    def targets(self, x):
        self.last = None
        z = self.build(x)
        E,F,G = z["gram"]
        em = E.mean(axis=(1,2),keepdims=True)
        gm = G.mean(axis=(1,2),keepdims=True)
        self.weights = [np.broadcast_to(em,self.shape),
                        np.broadcast_to(np.sqrt(em*gm),self.shape),
                        np.broadcast_to(gm,self.shape)]
        self.minimum_area = .35*float(z["area"].min())
        self.gauge_target = float(x[self.index[(0,0,0)]])
        self.last = None

    def residual(self, x, anchor, lam):
        result = super().residual(x,anchor,lam)
        for i,w in enumerate(self.weights):
            result[i*self.size:(i+1)*self.size] -= (self.pinned[i]/w).ravel()
        return result

    def metric(self, gram):
        return [self.project_free(g)+p for g,p in zip(gram,self.pinned)]

    def material_differential_spectrum(self, x):
        # In the full repeated clock tau=u/4, remove only the common ambient
        # rotation R_z(tau). A scalar atom then has true time index 2*j+4*k.
        # This basis has no common translation modes. Sum the full complex
        # spatial derivative fields before taking their Parseval energies.
        fields = {}
        for value,(c,n,j,k) in zip(x,self.modes):
            if value == 0:
                continue
            ell = int(2*j+4*k)
            frequency = abs(ell)
            if frequency not in fields:
                fields[frequency] = np.zeros((2,3,len(self.s),len(self.q)),complex)
            row = fields[frequency]
            odd = (j%2 == 1) if c < 2 else (j%2 == 0)
            sf = self.S[0,odd][:,n,None]
            ds = self.S[1,odd][:,n,None]
            if ell == 0:
                phase = 2*j*self.q
                angular = np.sin(phase) if c == 1 else np.cos(phase)
                angular_q = 2*j*(np.cos(phase) if c == 1 else -np.sin(phase))
            else:
                sign = 1 if ell > 0 else -1
                angular = (.5 if c != 1 else -.5j*sign)*np.exp(2j*sign*j*self.q)
                angular_q = 2j*sign*j*angular
            position = value*sf*angular[None,:]
            row[0,c] += value*ds*angular[None,:]
            row[1,c] += value*sf*angular_q[None,:]
            if c == 0:
                row[1,1] += position
            elif c == 1:
                row[1,0] -= position
        energy = {ell:float(np.sum(abs(row)**2)/(len(self.s)*len(self.q))
                            *(1 if ell == 0 else 2)) for ell,row in fields.items()}
        total = sum(energy.values())
        return {str(ell):dict(differentialL2=float(np.sqrt(value)),
                              relativeToTotal=float(np.sqrt(value/max(total,1e-30))))
                for ell,value in sorted(energy.items())}

    def assess(self, x):
        z = self.build(x)
        E,F,G = z["gram"]
        em,fm,gm = self.metric(z["gram"])
        metric_det = em*gm-fm*fm
        if em.min() <= 0 or metric_det.min() <= 0:
            error = np.full(self.shape,np.inf)
        else:
            de,df,dg = E-em,F-fm,G-gm
            A = de/em
            B = (df-fm/em*de)/np.sqrt(metric_det)
            C = (dg-2*fm/em*df+(fm/em)**2*de)/(gm-fm*fm/em)
            error = abs((A+C)/2)+np.hypot((A-C)/2,B)
        L,M,N = z["ii"]
        determinant = E*G-F*F
        trace = (L*G-2*M*F+N*E)/determinant
        gauss = (L*N-M*M)/determinant
        curvature = (abs(trace)+np.sqrt(np.maximum(trace*trace-4*gauss,0)))/2
        norm2 = dot(z["parts"][0],z["parts"][0])
        D = 2*np.sqrt(norm2.max())
        D0 = 2*np.sqrt(norm2[:,:,0].max())
        a,b,c,d = self.markrows()@x
        mark = np.hypot(abs(a)-abs(b),abs(c)-abs(d))
        movement = np.max(np.sqrt(np.sum(
            (z["parts"][0]-z["parts"][0][:,:,:,0,None])**2,axis=0)))
        return dict(relativeGram=float(error.max()),sampleC=float(curvature.max()),
                    allTimeCenteredD=float(D),initialCenteredD=float(D0),
                    CD=float(curvature.max()*D0),
                    minArea=float(z["area"].min()),
                    minimumTargetDeterminant=float(metric_det.min()),
                    fourOrbitLower=float(mark),fourOrbitRatio=float(mark/D0),
                    fixedResonantMetricMagnitude=float(abs(self.pinned).max()),
                    comovingPositionVariation=float(movement),
                    materialDifferentialSpectrum=self.material_differential_spectrum(x))

    def exchange(self, x, limit=240):
        z = self.build(x)
        PC,NC = z["PC"],z["NC"]
        ns,nq,nu = self.shape
        # Spatial S4 is available at each time. Separate angular reflection
        # is not, so the full quarter sector replaces the old eighth sector.
        source_space = (np.arange(ns)[:,None]*nq+np.arange(nq//4+1)).ravel()
        all_pairs = []
        maximum = -np.inf
        max_d2 = 0.
        per_time = []
        diameter_by_time = []
        for t in range(nu):
            target_ids = np.arange(ns*nq)*nu+t
            P,N = PC[target_ids],NC[target_ids]
            norms = np.sum(P*P,axis=1)
            candidates,scores,rowbest = [],[],[]
            phase_max = -np.inf
            phase_d2 = 0.
            for start in range(0,len(source_space),96):
                ii = source_space[start:start+96]
                p,n = P[ii],N[ii]
                d2 = norms[ii,None]+norms[None,:]-2*p@P.T
                nd = n@P.T-np.sum(n*p,axis=1)[:,None]
                score = 2*self.offset*abs(nd)/np.maximum(d2,1e-20)-1
                score[d2 < 1e-14] = 1e20
                score[np.arange(len(ii)),ii] = -1e20
                phase_max = max(phase_max,float(score.max()))
                phase_d2 = max(phase_d2,float(d2.max()))
                take = min(limit,score.size)
                pos = np.argpartition(score.ravel(),-take)[-take:]
                row,col = np.unravel_index(pos,score.shape)
                candidates.append(np.c_[target_ids[ii[row]],target_ids[col]])
                scores.append(score.ravel()[pos])
                rowbest.append(np.c_[target_ids[ii],target_ids[np.argmax(score,axis=1)]])
            candidate = np.concatenate(candidates)
            value = np.concatenate(scores)
            keep = np.argpartition(value,-min(limit,len(value)))[-min(limit,len(value)):]
            all_pairs.append(np.r_[candidate[keep],np.concatenate(rowbest)])
            maximum = max(maximum,phase_max)
            max_d2 = max(max_d2,phase_d2)
            per_time.append(self.offset/(1+phase_max))
            diameter_by_time.append(float(np.sqrt(phase_d2)))
        self.pairs = np.unique(np.concatenate(all_pairs),axis=0)
        self.last = None
        return dict(maxSampleChordViolation=maximum,pairCount=len(self.pairs),
                    sampledNormalChordRadius=float(self.offset/(1+maximum)),
                    allTimeSampledDiameter=float(np.sqrt(max_d2)),
                    initialSampledDiameter=diameter_by_time[0],
                    sampleDiameterByTime=diameter_by_time,
                    sampleRadiusByTime=[float(v) for v in per_time])


def seed(model, grid, amplitude, samples=4096):
    s = 2*np.pi*np.arange(samples)/samples
    r,b,U,V,W,u,v,h,u2,v2,z2,u6,v6,z6 = model.complete(s)
    fields = {}
    fields[0,0,0],fields[2,0,0] = r,model.Z*np.sin(s)
    for c,f in enumerate((U,V,W)):
        fields[c,1,0] = amplitude*f
    # The old real second-order mode cancels the m=4 quadratic Gram forcing.
    # Its difference with the transported mode pays the new moving m=4
    # target to second order, while vanishing exactly at u=0 and 2*pi.
    for c,f in enumerate((u,v,h)):
        fields[c,2,0] = amplitude**2*f
        fields[c,2,-1] = -amplitude**2*f
    transforms = {key:np.fft.rfft(value)/samples for key,value in fields.items()}
    x = np.zeros(grid.count)
    for i,(c,n,j,k) in enumerate(grid.modes):
        f = transforms.get((int(c),int(j),int(k)))
        if f is None:
            continue
        odd = (j%2 == 1) if c < 2 else (j%2 == 0)
        x[i] = -2*f[n].imag if odd else (1 if n == 0 else 2)*f[n].real
    P = grid.forward(x)[0]
    scale = .99999*grid.ball/np.sqrt(dot(P,P).max())
    x *= scale
    return x,dict(amplitude=amplitude,worldScale=float(scale),
                  initialOrder="linear endpoint plus transported second order")


def check(model, x, anchor, lam):
    rng = np.random.default_rng(137001)
    point = x+rng.normal(size=model.count)*1e-8
    op = model.operator(point,anchor,lam)
    v = rng.normal(size=model.count)
    v /= np.linalg.norm(v)
    exact = op.matvec(v)
    w = rng.normal(size=len(exact))
    left,right = float(w@exact),float(v@op.rmatvec(w))
    duality = abs(left-right)/max(abs(left),abs(right),1.)
    consecutive = 0
    records = []
    for h in (1e-7,1e-8,1e-9,1e-10):
        numerical = (model.residual(point+h*v,anchor,lam)
                     -model.residual(point-h*v,anchor,lam))/(2*h)
        error = np.linalg.norm(exact-numerical)/max(np.linalg.norm(numerical),1e-30)
        records.append(dict(step=h,relativeError=float(error)))
        consecutive = consecutive+1 if error < 1e-5 else 0
        if consecutive == 2:
            break
    z = model.build(point)
    target = model.metric(z["gram"])
    transport = max(float(np.max(abs(
        np.fft.fftn(g,axes=(1,2))*(~model.resonant)[None,:,:])))/(len(model.q)*len(model.u))
        for g in target)
    print(json.dumps(dict(fullAdjointRelativeError=duality,directionalSteps=records,
                          twoConsecutiveStepsPassed=consecutive == 2,
                          targetNonresonantCoefficient=transport,
                          coefficients=model.count,physicalGrid=model.shape)),flush=True)
    if duality > 1e-10 or consecutive != 2 or transport > 1e-10:
        raise ArithmeticError("Complete finite-clock operator check failed")


def save(path, model, x, amplitude):
    np.savez_compressed(path,x=x,modes=model.modes,mark_s=model.mark_s,
                        pin_frequency=model.pin_frequency,
                        pin_coefficient=model.pin_coefficient,
                        amplitude=amplitude,mark_floor=model.mark_floor,
                        minimum_area=model.minimum_area,
                        gauge_target=model.gauge_target)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("--ns",type=int,default=96)
    parser.add_argument("--nq",type=int,default=4)
    parser.add_argument("--nt",type=int,default=1)
    parser.add_argument("--amplitude",type=float,default=.01)
    parser.add_argument("--max",type=int,default=80)
    parser.add_argument("--passes",type=int,default=2)
    parser.add_argument("--lsmr-max",type=int,default=350)
    parser.add_argument("--regularization",type=float,default=0.)
    parser.add_argument("--load")
    parser.add_argument("--out",required=True)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    model = ClockChord(args.ns,args.nq,args.nt)
    if args.load:
        prior = np.load(args.load)
        x = np.zeros(model.count)
        for mode,value in zip(prior["modes"],prior["x"]):
            if tuple(mode) in model.index:
                x[model.index[tuple(mode)]] = value
        model.mark_s = float(prior["mark_s"])
        model.install_pin(prior["pin_frequency"],prior["pin_coefficient"])
        identity = dict(amplitude=args.amplitude,load=args.load,newModes="zero")
    else:
        spec = importlib.util.spec_from_file_location("clock_input",args.input)
        inp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(inp)
        x,identity = seed(inp.model(),model,args.amplitude)
        model.pin_initial_metric(x)
        model.choose_mark(x)
    model.targets(x)
    a,b,c,d = model.markrows()@x
    model.mark_floor = .98*np.hypot(abs(a)-abs(b),abs(c)-abs(d))
    if args.load:
        for name in ("mark_floor","minimum_area","gauge_target"):
            if name in prior:
                setattr(model,name,float(prior[name]))
    model.last = None
    anchor = x.copy()
    pairs = model.exchange(x)
    print(json.dumps(dict(input=identity,mark_s=model.mark_s,
                          mark_floor=model.mark_floor,initial=model.assess(x),
                          pairScreen=pairs)),flush=True)
    check(model,x,anchor,args.regularization)
    if args.check:
        return
    save(args.out,model,x,args.amplitude)
    for outer in range(args.passes):
        begin = time.monotonic()
        scaling = model.scales(model.operator(x,anchor,args.regularization))
        count = [0]
        def callback(intermediate_result):
            count[0] += 1
            if count[0]%5 == 0:
                save(args.out,model,intermediate_result.x,args.amplitude)
                print(json.dumps(dict(passIndex=outer,iteration=count[0],
                                      cost=float(intermediate_result.cost),
                                      elapsed=time.monotonic()-begin)),flush=True)
        sol = least_squares(model.residual,x,jac=model.operator,
                            args=(anchor,args.regularization),tr_solver="lsmr",
                            tr_options=dict(atol=1e-11,btol=1e-11,
                                            maxiter=args.lsmr_max,regularize=True),
                            x_scale=scaling,max_nfev=args.max,
                            ftol=2e-12,xtol=2e-12,gtol=1e-11,callback=callback)
        x = sol.x.copy()
        pairs = model.exchange(x)
        save(args.out,model,x,args.amplitude)
        print(json.dumps(dict(passIndex=outer,cost=float(sol.cost),
                              optimality=float(sol.optimality),
                              status=int(sol.status),evaluations=sol.nfev,
                              grid=model.assess(x),pairScreen=pairs)),flush=True)
        del sol
    pin_frequency,pin_coefficient = model.pin_frequency,model.pin_coefficient
    mark_s = model.mark_s
    del model
    gc.collect()
    fine = ClockChord(args.ns,args.nq,args.nt,over=3,mark_s=mark_s)
    fine.install_pin(pin_frequency,pin_coefficient)
    fine.targets(x)
    print(json.dumps(dict(fine=fine.assess(x),
                          finePairScreen=fine.exchange(x,120))),flush=True)


if __name__ == "__main__":
    main()

