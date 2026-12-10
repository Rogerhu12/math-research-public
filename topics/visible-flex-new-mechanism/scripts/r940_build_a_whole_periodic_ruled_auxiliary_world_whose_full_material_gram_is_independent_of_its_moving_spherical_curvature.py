"""Ruled world increments whose material metric is independent of the spherical curvature."""
import numpy as np
from scipy.special import hyp1f1
from integrable_rotating_cylinder_world import IJ, RotationTable


def harmonic_scalar(q, wave, angle=0.0):
    v = 2*np.pi*np.asarray(wave)
    phase = q@v-angle
    cosine, sine = np.cos(phase), np.sin(phase)
    return np.stack((cosine, -v[0]*sine, -v[1]*sine,
                     -v[0]**2*cosine, -v[0]*v[1]*cosine, -v[1]**2*cosine), axis=1)


def spherical_coefficients(k):
    """Each row gives the constant, cosine and sine vector of a moving unit frame."""
    omega = np.hypot(1.0, k)
    constant = np.array([k*k, 0., k])/(omega*omega)
    cosine = np.array([1., 0., -k])/(omega*omega)
    sine = np.array([0., 1./omega, 0.])
    gamma = np.stack((constant, cosine, sine))
    tangent = np.stack((np.zeros(3), omega*sine, -omega*cosine))
    binormal = -k*gamma
    binormal[0] += [k, 0., 1.]
    return np.stack((gamma, tangent, binormal)), omega


class RuledWorld:
    """h and the three components of C'(s) are common physical control fields."""
    count_axial = 6

    def __init__(self, times, rotations, waves, shift, curvature):
        self.times = np.asarray(times)
        self.rotation = RotationTable(times, rotations)
        self.waves = np.asarray(waves, dtype=int)
        self.shift = np.asarray(shift)
        self.curvature = np.asarray(curvature)
        if len(curvature) != len(times):
            raise ValueError('one spherical curvature at each rotation knot')
        self.count = self.count_axial + 2*len(self.waves)
        self.s_bound = .61

    def material(self,q):
        s = .40*harmonic_scalar(q,(1,0),self.shift[0])
        s += .21*harmonic_scalar(q,(1,1),self.shift[1])
        h = []
        for k in self.waves:
            scale = 1/(2*np.pi*np.linalg.norm(k))
            for offset in (0., np.pi/2):
                h.append(scale*harmonic_scalar(q,k,offset))
        return s,np.stack(h,axis=-1)

    def design(self,t,material):
        s,h = material
        x = s[:,0]
        k = float(np.interp(t,self.times,self.curvature))
        frame,omega = spherical_coefficients(k)
        trig = np.stack((np.ones(len(x)),np.cos(omega*x),np.sin(omega*x)),axis=1)
        trig_prime = omega*np.stack((np.zeros(len(x)),-trig[:,2],trig[:,1]),axis=1)
        unit = np.einsum('pi,jia->pja',trig,frame)
        prime = np.einsum('pi,jia->pja',trig_prime,frame)
        jet = np.zeros((len(x),6,3,self.count))
        for m in (0,1):
            primitive = x**(m+1)*hyp1f1(m+1,m+2,1j*omega*x)/(m+1)
            integrals = np.stack((x**(m+1)/(m+1),primitive.real,primitive.imag),axis=1)
            for j in range(3):
                column = 3*m+j
                f = x[:,None]**m*unit[:,j]
                df = x[:,None]**m*prime[:,j]
                if m: df += unit[:,j]
                jet[:,0,:,column] = integrals@frame[j]
                jet[:,1:3,:,column] = s[:,1:3,None]*f[:,None]
                for a,(i,l) in enumerate(IJ,3):
                    jet[:,a,:,column] = s[:,a,None]*f + (s[:,1+i]*s[:,1+l])[:,None]*df
        gamma = unit[:,0,:,None]
        tangent = unit[:,1,:,None]
        acceleration = prime[:,1,:,None]
        indices = slice(self.count_axial,None)
        jet[:,0,:,indices] = gamma*h[:,0,None]
        for i in range(2):
            jet[:,1+i,:,indices] = gamma*h[:,1+i,None] + tangent*(s[:,1+i,None]*h[:,0])[:,None]
        for a,(i,l) in enumerate(IJ,3):
            linear = h[:,1+i]*s[:,1+l,None] + h[:,1+l]*s[:,1+i,None] + h[:,0]*s[:,a,None]
            square = h[:,0]*(s[:,1+i]*s[:,1+l])[:,None]
            jet[:,a,:,indices] = gamma*h[:,a,None]+tangent*linear[:,None]+acceleration*square[:,None]
        return np.einsum('ab,pjbc->pjac',self.rotation.at(t),jet,optimize=True)

    def sup_weights(self):
        h = np.repeat(1/(2*np.pi*np.linalg.norm(self.waves,axis=1)),2)
        return np.r_[np.full(3,self.s_bound),np.full(3,self.s_bound**2/2),h]

    def audit(self,q,t):
        rng = np.random.default_rng(408)
        c = rng.standard_normal(self.count);c /= np.linalg.norm(c)
        at = lambda place,time: self.design(time,self.material(place))@c
        z = at(q,t);z0 = at(q,0.)
        residual = np.max(abs(z[:,1:3]@z[:,1:3].swapaxes(-1,-2)-z0[:,1:3]@z0[:,1:3].swapaxes(-1,-2)))
        step=2e-6;deviation=0.
        for i in range(2):
            d=step*np.eye(2)[i]
            fd=(at(q+d,t)-at(q-d,t))/(2*step)
            deviation=max(deviation,np.max(abs(fd[:,0]-z[:,1+i])),np.max(abs(fd[:,1:3]-z[:,[3+i,4+i]])))
        if residual>2e-10 or deviation>2e-6:
            raise ArithmeticError(('ruled material frame',residual,deviation))
        return dict(common_increment_gram=float(residual),second_derivatives=float(deviation))
