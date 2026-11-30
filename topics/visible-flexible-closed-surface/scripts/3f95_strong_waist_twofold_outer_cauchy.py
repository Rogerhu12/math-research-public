"""Continue an actual D2 R395 shoulder into both outer torus charts.

Use meridional arclength s and periodic fronts s=tau+w(tau)cos(2u-phase).
Each completed or partial trial stores a clamped spatial position field.
Search quantities, including material registration and endpoint fitting,
are independently sampled. The closed family requires separate seam and
whole-surface proofs.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import importlib.util

import numpy as np
from scipy.integrate import solve_ivp


spec = importlib.util.spec_from_file_location('d2arc',Path(__file__).with_name('3f95_strong_waist_twofold_outer_arclength.py'))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


def emit(label, **values):
    print(json.dumps(dict(stage=label, **values)), flush=True)


def dot(a, b):
    return np.einsum('ij,ij->i',a,b)


class Evolution:
    def __init__(self, arc, inlet, front, modes, angles):
        if angles < 4*modes+1:
            raise ValueError('increase the angular grid to de-alias projected products')
        self.arc,self.inlet,self.front = arc,inlet,front
        self.n,self.mode = angles,modes
        self.u = 2*np.pi*np.arange(angles)/angles
        self.k = np.fft.fftfreq(angles)*angles
        self.mask = abs(self.k) <= modes+.25
        self.table = inlet.table(self.u)
        P,V,U = self.table[0,0],self.table[1,0],self.table[0,1]
        A,B,C = self.table[2,0],self.table[1,1],self.table[0,2]
        N = np.cross(V,U)
        N /= np.linalg.norm(N,axis=1)[:,None]
        self.Y0 = np.column_stack([dot(N,B),dot(N,C),P,V,U])
        f,fs,kg = arc.parts(np.array([0.]))
        self.inlet_checks = dict(gram=float(max(max(abs(dot(V,V)-1)),max(abs(dot(V,U)/f)),
                                           max(abs(dot(U,U)/f**2-1)))),
                                 gauss=float(max(abs((dot(N,A)*dot(N,C)-dot(N,B)**2)/f**2-kg))))
        if np.min(self.Y0[:,1]) <= 0:
            raise ValueError('the complete actual initial ring is not positively noncharacteristic')

    def project(self,z,derivative=False):
        a = np.fft.fft(z,axis=0)
        k = self.mask*(1j*self.k if derivative else 1.)
        return np.fft.ifft(k[:,None]*a,axis=0).real

    def coefficients(self,tau,Y):
        s,p,q,pp,pq,qq = self.front.jets(tau,self.u)
        f,fs,K = self.arc.parts(s)
        m,n = Y[:,0],Y[:,1]
        l = (K*(p*f)**2 + m*m)/n
        zu = 2*fs*q/f
        tu = fs*p/f
        # Exact Christoffel symbols in the oblique (tau,u) coordinate chart.
        gtt = pp/p
        gtu = (pq-q*tu)/p
        guu = (qq-f*fs-q*zu)/p
        return (s,p,q,pp,pq,qq), (f,fs,K), (l,m,n), (gtt,gtu,tu,guu,zu)

    def derivatives(self,tau,Y):
        coord,metric,(l,m,n),(gtt,gtu,tu,guu,zu) = self.coefficients(tau,Y)
        V,U = Y[:,5:8],Y[:,8:11]
        N = np.cross(V,U)
        N /= np.linalg.norm(N,axis=1)[:,None]
        dl,dm = self.project(np.column_stack([l,m]),True).T
        mt = dl + (gtt-tu)*m - gtu*l
        nt = dm + (gtu-zu)*m + tu*n - guu*l
        A = gtt[:,None]*V + l[:,None]*N
        B = gtu[:,None]*V + tu[:,None]*U + m[:,None]*N
        return np.column_stack([mt,nt,V,A,B])

    def ode(self,tau,flat):
        Y = flat.reshape(self.n,11)
        return self.project(self.derivatives(tau,Y)).ravel()

    def min_curvature(self,tau,flat):
        s,p,q,*_ = self.front.jets(tau,self.u)
        f,_,_ = self.arc.parts(s)
        return float(np.min(flat.reshape(self.n,11)[:,1]/(q*q+f*f)))

    def section(self,tau,Y):
        coord,(f,fs,K),(l,m,n),_ = self.coefficients(tau,Y)
        s,p,q,*_ = coord
        a = l/(p*p)
        b = (m/p-q*a)/f
        c = (n-2*p*q*m/(p*p)+q*q*a)/(f*f)
        i = int(np.argmin(n/(q*q+f*f)))
        dirs = {}
        for delta in (-1.,-.5,0.,.5,1.):
            # Curvature along the direction partial_u + delta*f*partial_s.
            dirs[str(delta)] = float((a[i]*delta*delta+2*b[i]*delta+c[i])/(1+delta*delta))
        return dict(tau=float(tau),s_min=float(min(s)),s_max=float(max(s)),angle=float(self.u[i]),
                    normal_curvature_min=float(min(n/(q*q+f*f))),K_at_min=float(K[i]),
                    principal_abs_max=float(max((abs(a+c)+np.hypot(a-c,2*b))/2)),
                    alternate_direction_curvatures_at_min=dirs)

    def archive(self,times,states,path):
        rows = []
        for tau,Y in zip(times,states,strict=True):
            P,V = Y[:,2:5],Y[:,5:8]
            A = self.derivatives(tau,Y)[:,5:8]
            base = M.reference(self.table,*self.front.jets(tau,self.u))
            raw = np.array([P-base[0],V-base[1],A-base[3]])
            co = np.fft.rfft(raw,axis=1)[:,:self.mode+1]/self.n
            if tau == 0.:
                seam_gap = float(np.max(abs(raw)))
                co[:] = 0.  # physical field has exactly the input two-jet by construction
            rows.append(co)
        np.savez_compressed(path,tau=np.array(times),coeff=np.array(rows),length=self.front.length,
                            tilt=self.front.tilt,phase=self.front.phase,metric='R395-original-angular-mean',
                            shoulder=self.inlet.archive,amplitude=self.inlet.amplitude)
        return seam_gap


def principal(PVA):
    _,V,U,A,B,C = PVA
    N = np.cross(V,U)
    N /= np.linalg.norm(N,axis=1)[:,None]
    E,F,G = dot(V,V),dot(V,U),dot(U,U)
    l,m,n = dot(N,A),dot(N,B),dot(N,C)
    det = E*G-F*F
    H = .5*(G*l-2*F*m+E*n)/det
    return abs(H)+np.sqrt(np.maximum(0,H*H-(l*n-m*m)/det))


def material_and_closure(field,arc,inlet):
    u = np.arange(64)*2*np.pi/64
    p0 = inlet.table(u)
    end = field.nodes[-1]
    stencil = field.stencil(u)
    # The first ring alone is present in every complete continuation with
    # these data. A full angle-shift registration includes all orthogonal maps.
    angle = np.pi/3
    rotation = np.array([[np.cos(angle),np.sin(angle),0],[-np.sin(angle),np.cos(angle),0],[0,0,1.]])
    x = p0[0,0]
    y = inlet.table(u-angle)[0,0] @ rotation
    xc,yc = x-x.mean(0),y-y.mean(0)
    L,_,R = np.linalg.svd(xc.T@yc)
    rms = float(np.sqrt(np.mean(np.sum((xc@(L@R)-yc)**2,axis=1))))
    out = dict(material_rms_64_labels_on_inlet=rms)
    if abs(end-2*arc.half) > 1e-10:
        return out
    x = field.jets(end,u,stencil)
    c = field.front.jets(end,u)
    x[3] -= c[3][:,None]*x[1]  # straighten the end front for the actual X_ss
    best = None
    for k in range(len(u)):
        for sign in (-1,1):
            idx = (k+sign*np.arange(len(u)))%len(u)
            source = [p0[i,j,idx]*(-1)**i*sign**j for i,j in M.ORDERS]
            a,b = source[0].mean(0), x[0].mean(0)
            L,_,R = np.linalg.svd((source[0]-a).T@(x[0]-b))
            rot = L@R
            err = [float(max(np.linalg.norm((z-a)@rot+b-x[0],axis=1))) if j==0
                   else float(max(np.linalg.norm(z@rot-x[j],axis=1))) for j,z in enumerate(source)]
            if best is None or err[0]<best['end_jet_max'][0]:
                best = dict(angular_shift=2*np.pi*k/len(u),angular_sign=sign,
                            placement_determinant=float(np.linalg.det(rot)),end_jet_max=err)
    out['opposite_shoulder_fit'] = best
    return out


def observe(path,inlet,arc,nr,nu):
    field = M.OuterField(path,inlet)
    u = 2*np.pi*(np.arange(nu)+.283)/nu
    stencil = field.stencil(u)
    end = field.nodes[-1]
    ring_grid = np.linspace(0,end,nr)
    # At least one independent point in every archived Hermite span.
    stations = np.unique(np.r_[ring_grid,field.nodes[:-1]+.419*np.diff(field.nodes)])
    error,curvature = 0.,0.
    worst = None
    for t in stations:
        jets = field.jets(t,u,stencil)
        s,p,q,*_ = field.front.jets(t,u)
        f,_,_ = arc.original(s)
        V = jets[1]/p[:,None]
        U = (jets[2]-q[:,None]*V)/f[:,None]
        x,y,z = dot(V,V)-1,dot(V,U),dot(U,U)-1
        spec = .5*(abs(x+z)+np.hypot(x-z,2*y))
        k = int(np.argmax(spec))
        if spec[k]>error:
            error = float(spec[k])
            worst = [float(t),float(s[k]),float(u[k])]
        curvature = max(curvature,float(max(principal(jets))))
    return dict(archive=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                actual_angular_radial_grid=[nu,len(stations)],span_interior=True,
                spectral_peak=error,principal_peak=curvature,site=worst,
                **material_and_closure(field,arc,inlet))


def run(o):
    arc = M.Arc(o.metric_panels)
    inlet = M.Inlet(o.amplitude,o.shoulder)
    front = M.Front(2*arc.half,o.tilt,o.phase)
    model = Evolution(arc,inlet,front,o.mode,o.angles)
    end = o.fraction*2*arc.half
    times = np.unique(np.r_[np.linspace(0,end,o.cells+1),
                             np.linspace(0,min(.08,end),max(9,o.cells//2)+1)])
    def stop(t,y):
        return model.min_curvature(t,y)-o.curvature_floor
    stop.terminal=True
    stop.direction=-1
    emit('physical-inlet',amplitude=str(o.amplitude),archive=inlet.archive,outer_half_length=arc.half,
         origin_radius_turns=arc.first_radius_turn,metric_table_error=arc.table_error,
         computed_equator_slope=arc.turn_slope,mode=o.mode,tilt=o.tilt,phase=o.phase,
         **model.inlet_checks)
    sol = solve_ivp(model.ode,(0,end),model.Y0.ravel(),method='DOP853',t_eval=times,
                    max_step=o.max_step,rtol=2e-9,atol=2e-11,events=stop)
    st = list(sol.t)
    ys = [a.reshape(model.n,11) for a in sol.y.T]
    event = bool(len(sol.t_events[0]))
    if event and (not st or sol.t_events[0][0]>st[-1]+1e-14):
        st.append(float(sol.t_events[0][0]))
        ys.append(sol.y_events[0][0].reshape(model.n,11))
    if len(st)<2:
        raise RuntimeError('no physical outward interval computed: '+sol.message)
    o.out.parent.mkdir(parents=True,exist_ok=True)
    gap = model.archive(st,ys,o.out)
    emit('actual-covered-front',**model.section(st[-1],ys[-1]),requested_end=end,solver=sol.message,
         event_floor=o.curvature_floor,event_reached=event,nfev=sol.nfev,
         closure_available=abs(st[-1]-2*arc.half)<1e-10,raw_seam_jet_defect=gap)
    emit('independent-physical-position',**observe(o.out,inlet,arc,o.observe[0],o.observe[1]))


def fixture():
    # This torus has an exact nonconstant angular radius and an analytic
    # immersion on either side of its greatest-radius latitude.
    from types import SimpleNamespace
    evo=Evolution.__new__(Evolution)
    b=.7
    def metric(s):
        rad=2+b*np.cos(s/b)
        return rad,-np.sin(s/b),np.cos(s/b)/(b*rad)
    evo.arc=SimpleNamespace(parts=metric)
    evo.front=M.Front(1.3,.15,.37)
    evo.n,evo.mode=96,30
    evo.u=2*np.pi*np.arange(evo.n)/evo.n
    evo.k=np.fft.fftfreq(evo.n)*evo.n
    evo.mask=abs(evo.k)<=evo.mode+.25
    er=np.column_stack([np.cos(evo.u),np.sin(evo.u),np.zeros(evo.n)])
    et=np.column_stack([-np.sin(evo.u),np.cos(evo.u),np.zeros(evo.n)])
    ez=np.array([0.,0.,1.])
    def state(t):
        s,p,q,pp,pq,qq=evo.front.jets(t,evo.u)
        rad,fs,kg=metric(s)
        co,si=np.cos(s/b)[:,None],np.sin(s/b)[:,None]
        X=rad[:,None]*er+b*si*ez
        E=-si*er+co*ez
        V=p[:,None]*E
        U=q[:,None]*E+rad[:,None]*et
        return np.column_stack([p*q/b,q*q/b+rad*co[:,0],X,V,U])
    t=.21
    h=2e-6
    fd=(state(t+h)-state(t-h))/(2*h)
    rhs=evo.ode(t,state(t).ravel()).reshape(evo.n,11)
    err=np.max(abs(fd-rhs),axis=0)
    if np.max(err)>3e-8:
        raise ArithmeticError(('analytic oblique torus evolution',err))
    emit('analytic-oblique-torus',codazzi_error=err[:2].tolist(),position_frame_error=float(max(err[2:])),
         normal_curvature_min=evo.min_curvature(t,state(t)))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('shoulder',type=Path,nargs='?')
    p.add_argument('out',type=Path,nargs='?')
    p.add_argument('--amplitude',type=Fraction)
    p.add_argument('--fixture',action='store_true')
    p.add_argument('--mode',type=int,default=28)
    p.add_argument('--angles',type=int,default=128)
    p.add_argument('--cells',type=int,default=240)
    p.add_argument('--fraction',type=float,default=1.)
    p.add_argument('--tilt',type=float,default=0.)
    p.add_argument('--phase',type=float,default=0.)
    p.add_argument('--metric-panels',type=int,default=768)
    p.add_argument('--max-step',type=float,default=.004)
    p.add_argument('--curvature-floor',type=float,default=.008)
    p.add_argument('--observe',type=int,nargs=2,default=(73,119))
    o=p.parse_args()
    if o.fixture:
        fixture()
        raise SystemExit(0)
    if o.amplitude is None or o.shoulder is None or o.out is None:
        p.error('provide amplitude and actual input/output paths')
    if not 0<o.fraction<=1 or not 0<o.curvature_floor<1:
        p.error('invalid material interval or Cauchy curvature floor')
    run(o)
