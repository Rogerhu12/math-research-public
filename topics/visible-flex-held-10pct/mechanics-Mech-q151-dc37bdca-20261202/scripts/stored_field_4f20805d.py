"""Evaluate the six jets of fixed FreeShell coefficients without rebuilding every phase field."""
from copy import copy
from hashlib import sha256
import numpy as np
from q151_ritz import components,L,R


class StoredField:
    def __init__(self,shell,x):
        x=np.asarray(x,float)
        if x.shape!=(shell.size,) or not np.isfinite(x).all():
            raise ValueError('Expected one finite saved coefficient vector from this shell')
        self.shell=shell
        self.x=x.copy()
        self.base=self.x[:shell.basis.size]
        self.verified=False
        # Back-substitute the exact producer's sequential orthogonalization.
        remaining=x[shell.basis.size:].astype(np.longdouble)
        raw=np.zeros_like(remaining)
        for i in reversed(range(len(raw))):
            c=np.asarray(shell.enrichment_coeff[shell.enrichment[i]],np.longdouble)
            if c.shape!=(i+1,) or c[-1]<=0:
                raise ValueError('Invalid producer enrichment decomposition')
            raw[i]=remaining[i]/c[-1]
            remaining[:i]-=raw[i]*c[:-1]
        self.rotation=np.zeros(3)
        self.revolution=0.
        angles=[]
        weights=[]
        for label,weight in zip(shell.enrichment,raw,strict=True):
            if label.startswith('rigid_rotation_'):
                self.rotation[int(label.rsplit('_',1)[1])]=weight
            elif label=='revolution_minus_natural':
                self.revolution=float(weight)
            elif label.startswith('phase_'):
                angles.append(np.deg2rad(float(label.rsplit('_',1)[1])))
                weights.append(weight)
            else:
                raise ValueError('Unknown producer enrichment '+label)
        weights=np.asarray(weights,np.longdouble)
        n=shell.grid.nt*shell.grid.ss
        self.frequency=np.rint(np.fft.fftfreq(n,1/n)).astype(int)
        self.active=bool(np.any(weights))
        self.phase_sum=float(weights.sum())
        self.raw_weight_l1=float(abs(raw).sum())
        if self.active:
            phase=np.exp(-1j*np.outer(self.frequency.astype(np.longdouble),np.asarray(angles,np.longdouble)))
            self.filter=np.asarray(phase@weights,np.complex128)


class StoredChart:
    """Shared fixed-state evaluation data for one material chart and angular array."""
    def __init__(self,shell,chart,q,u,side):
        self.shell,self.chart,self.side=shell,chart,side
        self.q,self.u=np.asarray(q,float),np.asarray(u,float)
        base=copy(shell)
        base.enrichment=()
        sample=base.sample(chart,self.q,self.u,side)
        self.reference,self.basis=sample.grid.y0,sample.basis
        self.geom=base._geom
        if shell._geom is None:
            shell._geom=self.geom
        self.scale=shell.scale*150/self.geom.height
        self.revolution=None
        self.spectrum=None
        self.exponents=None
        self.direct=None
        self.native_count=shell.grid.nt*shell.grid.ss
        expected=self.u[0]+np.arange(len(self.u))*2*np.pi/len(self.u)
        self.uniform=len(self.u)>=4 and np.allclose(self.u,expected,rtol=0,atol=4e-15)

    def shifted(self,field):
        if self.spectrum is None:
            n=self.native_count
            u=np.arange(n)*2*np.pi/n
            natural=np.asarray(self.geom.jets(self.chart,self.q,u,side=self.side))*self.scale
            self.spectrum=np.fft.fft(components(natural,u),axis=2)/n
        k=field.frequency
        if self.uniform:
            n=len(self.u)
            shape=(*self.spectrum.shape[:2],n,3)
            coefficients=np.zeros(shape,dtype=np.complex128)
            filt=field.filter*np.exp(1j*k*self.u[0])
            weighted=self.spectrum*filt[None,None,:,None]
            if n>=len(k):
                coefficients[:,:,k%n,:]=weighted
            else:
                np.add.at(coefficients.transpose(2,0,1,3),k%n,weighted.transpose(2,0,1,3))
            shifted=np.fft.ifft(coefficients,axis=2).real*n
        else:
            if self.exponents is None:
                self.exponents=np.exp(1j*np.outer(k,self.u))
            weighted=field.filter[:,None]*self.exponents
            shifted=np.einsum('drkc,ku->druc',self.spectrum,weighted,optimize=True).real
        return components(shifted,self.u,True)

    def compressed_jets(self,field):
        if field.shell is not self.shell:
            raise ValueError('Stored field and chart use different coefficient spaces')
        natural=self.reference
        y=natural+self.basis.apply(field.base)
        if np.any(field.rotation):
            spin=np.cross(field.rotation,natural)
            spin[0]=np.cross(field.rotation,natural[0]-self.shell.centroid)
            y+=spin
        if field.revolution:
            if self.revolution is None:
                self.revolution=np.asarray(self.geom.jets(self.chart,self.q,self.u,side=self.side,
                                                       reference='revolution'))*self.scale-natural
            y+=field.revolution*self.revolution
        if field.active:
            y+=self.shifted(field)-field.phase_sum*natural
        return y


    def jets(self,field):
        if field.shell is not self.shell:
            raise ValueError('Stored field and chart use different coefficient spaces')
        if field.verified:
            return self.compressed_jets(field)
        if self.direct is None:
            self.direct=self.shell.sample(self.chart,self.q,self.u,self.side)
        return self.direct.jets(field.x)


def prepare_fields(shell,coefficients,tolerance=1.e-10):
    """Compare each saved field to the original sampler; retain direct evaluation on failure."""
    if not 0<tolerance<=1.e-10:
        raise ValueError('Absolute six-jet tolerance must be at most 1e-10')
    fields=[StoredField(shell,x) for x in coefficients]
    peaks=np.zeros((len(fields),6))
    for chart,extent in (('shoulder',L),('cap',R)):
        for side in (1,-1):
            native=np.flatnonzero((shell.grid.side==side)&((shell.grid.dq<0)==(chart=='shoulder')))
            q_native=shell.grid.q[native[[0,len(native)//2,-1]]]
            nu=shell.grid.nt
            patterns=[(q_native,shell.grid.u[np.unique(np.linspace(0,nu-1,min(7,nu),dtype=int))]),
                      (extent*np.array([.0037,.4871,.9941]),np.array([-.177,.321,2.148,4.552,6.391])),
                      ([.397*extent],.0127+np.arange(nu)*2*np.pi/nu),
                      ([.619*extent],.0131+np.arange(2*nu)*np.pi/nu)]
            for q,u in patterns:
                reference=shell.sample(chart,q,u,side)
                compressed=StoredChart(shell,chart,q,u,side)
                for j,field in enumerate(fields):
                    delta=compressed.compressed_jets(field)-reference.jets(field.x)
                    peaks[j]=np.maximum(peaks[j],np.max(np.abs(delta),axis=(1,2,3)))
    audits=[]
    for field,errors in zip(fields,peaks,strict=True):
        field.verified=bool(np.isfinite(errors).all() and errors.max()<=tolerance)
        audits.append(dict(coefficients_sha256=sha256(field.x.tobytes()).hexdigest(),
            absolute_tolerance=tolerance,raw_weight_l1=field.raw_weight_l1,
            worst_absolute_by_jet=dict(zip(('Y','Yq','Yu','Yqq','Yqu','Yuu'),errors.tolist())),
            evaluation='compressed' if field.verified else 'original',passed=field.verified))
    return fields,audits
