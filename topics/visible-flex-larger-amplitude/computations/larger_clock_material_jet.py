"""Complete finite-clock design with a fixed material fourth tensor jet.

All resonant metric coefficients are free except the three component jets
of total order <= 4 at the fixed material point (pi/6, pi/8).  The orthogonal
Riesz projection keeps the complete physical Gram equation and its adjoint.
This is a new metric design class, not a fixed-g refinement.
"""
from __future__ import annotations
import argparse, json, sys
import numpy as np
import larger_torus_finite_clock as clock
from larger_torus_clock_fast import FastClock
from larger_clock_normal_input import normal_seed


class JetClock(FastClock):
    jet_s, jet_q = np.pi/6, np.pi/8

    def __init__(self, ns, nq, nt, over=2, mark_s=.5):
        super().__init__(ns,nq,nt,over=over,mark_s=mark_s)
        if ns < 2 or nq < 4:
            raise ValueError('The full cubic seed and fourth jet require ns>=2,nq>=4')
        self.orders = [(a,b) for a in range(5) for b in range(5-a)]
        # The true quadratic Gram has these exact bandwidths. In particular,
        # exclude the unpaired time Nyquist bin on an even oversampling grid;
        # keeping only half of a conjugate Nyquist pair is not a projection.
        fq = np.rint(np.fft.fftfreq(len(self.q))*len(self.q)).astype(int)
        fu = np.rint(np.fft.fftfreq(len(self.u))*len(self.u)).astype(int)
        fs = np.rint(np.fft.fftfreq(len(self.s))*len(self.s)).astype(int)
        self.resonant &= (abs(fq[:,None]) <= 4*(nq-1)) & (abs(fu[None,:]) <= 2*nt)
        self.full_mask = (abs(fs[:,None,None]) <= 2*ns) & self.resonant[None,:,:]
        p = np.arange(-2*ns,2*ns+1)
        ell = np.arange(-min(nq-1,2*nt),min(nq-1,2*nt)+1)
        es = np.exp(1j*p[:,None]*(self.s[None,:]-self.jet_s))
        et = np.exp(1j*ell[:,None,None]*(4*(self.q[None,:,None]-self.jet_q)
                                         -self.u[None,None,:]))
        rs = np.array([np.real(np.sum((-1j*p[:,None])**a*es,axis=0))
                       for a in range(5)])
        rt = np.array([np.real(np.sum((-4j*ell[:,None,None])**b*et,axis=0))
                       for b in range(5)]).reshape(5,-1)
        self.nscl = np.linalg.norm(rs,axis=1)
        self.ntcl = np.linalg.norm(rt,axis=1)
        qs,cs = np.linalg.qr((rs/self.nscl[:,None]).T,mode='reduced')
        qt,ct = np.linalg.qr((rt/self.ntcl[:,None]).T,mode='reduced')
        self.us,self.ut = qs.T,qt.T
        rows = np.array([np.outer(cs[:,a],ct[:,b]).ravel() for a,b in self.orders])
        _,singular,vh = np.linalg.svd(rows,full_matrices=False)
        rank = int(np.sum(singular > singular[0]*1e-12))
        if rank != len(self.orders):
            raise ArithmeticError('Requested material jet is not resolved at this bandwidth')
        self.jet_basis = vh[:rank].T
        self.jet_rows = rows
        self.jet_map = rows@self.jet_basis
        self.jet_scale = np.array([self.nscl[a]*self.ntcl[b]/self.size
                                   for a,b in self.orders])
        self.jet_singular = singular
        self.pin_frequency = np.arange(len(self.orders),dtype=int)
        self.pin_coefficient = np.zeros((3,len(self.orders)))

    def full_resonant(self, a):
        return np.fft.ifftn(np.fft.fftn(a)*self.full_mask).real

    def small_coordinates(self, a):
        return (self.us@a.reshape(len(self.s),-1)@self.ut.T).ravel()

    def expand_coordinates(self, a):
        return (self.us.T@a.reshape(5,5)@self.ut).reshape(self.shape)

    def project_jet(self, a):
        small = self.small_coordinates(a)
        return self.expand_coordinates(self.jet_basis@(self.jet_basis.T@small))

    def project_free(self, a):
        result = self.full_resonant(a)
        return result-self.project_jet(result)

    def jet(self, a):
        return self.jet_scale*(self.jet_rows@self.small_coordinates(a))

    def install_pin(self, frequency, coefficient):
        frequency,coefficient = np.asarray(frequency),np.asarray(coefficient)
        if not np.array_equal(frequency,np.arange(len(self.orders))) or coefficient.shape != (3,len(self.orders)):
            raise ValueError('This is not a fourth-jet clock checkpoint')
        if np.iscomplexobj(coefficient) and np.max(abs(coefficient.imag)) != 0:
            raise ValueError('Physical component derivatives must be real')
        self.pin_frequency = frequency.copy()
        self.pin_coefficient = coefficient.real.copy()
        vectors = [self.jet_basis@np.linalg.solve(self.jet_map,v/self.jet_scale)
                   for v in self.pin_coefficient]
        self.pinned = np.array([self.expand_coordinates(v) for v in vectors])
        self.last = None

    def pin_initial_metric(self, x):
        gram = self.build(x)['gram']
        values = np.array([self.jet(self.full_resonant(g)) for g in gram])
        self.install_pin(np.arange(len(self.orders)),values)

    def assess(self, x):
        result = super().assess(x)
        world = self.build(x)['gram']
        target = self.metric(world)
        actual = np.array([self.jet(g) for g in target])
        result['fixedMaterialJetRelativeError'] = float(np.max(
            abs(actual-self.pin_coefficient)/np.maximum(1,abs(self.pin_coefficient))))
        # The preceding check concerns the target's construction. Report the
        # actual world derivatives independently: small Gram L2 error alone
        # need not control a fourth derivative at one material point.
        fp = np.rint(np.fft.fftfreq(len(self.s))*len(self.s)).astype(int)
        fq = np.rint(np.fft.fftfreq(len(self.q))*len(self.q)).astype(int)
        mask = (abs(fp[:,None]) <= 2*self.ns) & (abs(fq[None,:]) <= 4*(self.nq-1))
        transforms = [np.fft.fftn(g,axes=(0,1))*mask[:,:,None]
                      /(len(self.s)*len(self.q)) for g in world]
        values=[]
        for a,b in self.orders:
            left=(1j*fp)**a*np.exp(1j*fp*self.jet_s)
            right=(1j*fq[:,None])**b*np.exp(1j*fq[:,None]*(self.jet_q+self.u[None,:]/4))
            values.append([np.einsum('s,sqt,qt->t',left,g,right).real for g in transforms])
        errors=abs(np.transpose(values,(1,0,2))-self.pin_coefficient[:,:,None])
        result['worldMaterialJetMaxAbsByOrder'] = {
            str(d):float(errors[:,[a+b==d for a,b in self.orders],:].max())
            for d in range(5)}
        result['worldMaterialJetMaxAbs'] = float(errors.max())
        result['targetMaterialJetMaxAbs'] = float(abs(actual-self.pin_coefficient).max())
        result['fixedMaterialJetPoint'] = [float(self.jet_s),float(self.jet_q)]
        result['fixedMaterialJetOrders'] = self.orders
        return result


def projection_check():
    g = JetClock(8,4,1)
    s,q,u = g.s[:,None,None],g.q[None,:,None],g.u[None,None,:]
    field = np.cos(3*s)*np.cos(4*q-u)+.2*np.sin(5*s)*np.sin(8*q-2*u)+.1*np.cos(2*s)+0*q+0*u
    expected=[]
    for a,b in g.orders:
        v=3**a*np.cos(3*g.jet_s+a*np.pi/2)*4**b*np.cos(4*g.jet_q+b*np.pi/2)
        v+=.2*5**a*np.sin(5*g.jet_s+a*np.pi/2)*8**b*np.sin(8*g.jet_q+b*np.pi/2)
        if b==0:v+=.1*2**a*np.cos(2*g.jet_s+a*np.pi/2)
        expected.append(v)
    expected=np.array(expected)
    analytic=float(np.max(abs(g.jet(field)-expected)/np.maximum(1,abs(expected))))
    rng=np.random.default_rng(1371)
    a,b=rng.normal(size=(2,*g.shape))
    pa,pb=g.project_free(a),g.project_free(b)
    idempotent=float(np.max(abs(g.project_free(pa)-pa)))
    adjoint=float(abs(np.sum(a*pb)-np.sum(pa*b))/max(1,abs(np.sum(a*pb))))
    jet_null=float(np.max(abs(g.jet(pa))/g.jet_scale))
    g.install_pin(np.arange(15),np.stack([expected,2*expected,3*expected]))
    saved=g.pin_coefficient.copy()
    warm=JetClock(12,5,2)
    warm.install_pin(g.pin_frequency,saved)
    transported=np.array([warm.jet(v) for v in warm.pinned])
    warm_error=float(np.max(abs(transported-saved)/np.maximum(1,abs(saved))))
    print(json.dumps(dict(materialJetProjectionCheck=dict(
        analyticRelativeError=analytic,idempotence=idempotent,adjoint=adjoint,
        nullJetNormalized=jet_null,changedBandwidthSameJet=warm_error,
        singularValues=g.jet_singular.tolist()))),flush=True)
    if max(analytic,idempotent,adjoint,jet_null,warm_error)>1e-8:
        raise ArithmeticError('The full material-jet projector check failed')


def main():
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--projection-check-only',action='store_true')
    parser.add_argument('--profiles',type=int,default=16)
    parser.add_argument('--jet-normal-size',type=float,default=.2)
    args,remaining=parser.parse_known_args()
    projection_check()
    if args.projection_check_only:return
    clock.ClockChord=JetClock
    clock.seed=lambda m,g,a:normal_seed(m,g,a,args.profiles,np.pi/6,args.jet_normal_size)
    sys.argv=[sys.argv[0],*remaining]
    clock.main()


if __name__=='__main__':
    main()
