"""Check the old radial length with rational quadrature and restore several true cut rows."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import (
    Metric, Shoulder, TAU, archive, donor, original, sha,
)


def rational_length(frozen, panels):
    """Upper Riemann enclosure for the old density over every allowed true shoulder tip."""
    if not isinstance(panels,int) or panels<1:
        raise ValueError('A positive number of radial panels is needed')
    a,b,c=map(F.from_float,map(float,frozen['abc']))
    P0,v0,acc0=map(F.from_float,map(float,frozen['outer_p_v_acc']))
    cl=F(1)-c
    e0=1/P0-a-b;d0=(1+v0)/(2*P0)
    e1=(d0-b)*cl
    e2=((-acc0/(4*P0)+d0*d0)*P0-d0)*cl**2
    co=[21*e0-6*e1+e2/2,-35*e0+11*e1-e2,15*e0-5*e1+e2/2]
    loss=sum(abs(x-F.from_float(float(y))) for x,y in zip(co,frozen['q_raised_power_coefficients'],strict=True))
    # The true endpoint obeys R<=P<.823, 0<=v<.042, acc=.46² P.
    pl=F('2.56')*7/22;pu=F('.823');vu=F('.042')
    ke=-F('.46')**2
    if not pl<=P0<=pu or not 0<=v0<=vu:raise ValueError('Wrong old shoulder bounds')
    es=min(1/pu-a-b,e0)
    dm=(1+vu)/(2*pl)
    ds=max((dm-b)*cl,e1)
    # dd = (K/4+d²)P-d with K=ke and d in [1/(2pu),dm].
    dd=min((ke*pu/4+pl/(4*pu**2)-dm)*cl**2,e2)
    if es<=0 or not 0<c<1:raise ValueError('Query lies outside the length enclosure')
    total=0;minq=F(10);unit=2**64
    for j in range(panels):
        lo,hi=F(j,panels),F(j+1,panels)
        l=max(F(0),(lo**2-c)/cl);h=max(F(0),(hi**2-c)/cl)
        h0=l**5*(21-35*l+15*l*l)
        q=a+b*lo*lo+es*h0-max(ds,0)*h**5*(1-l)*(6-5*l)+min(dd,0)*h**5*(1-l)**2/2-loss
        if q<=0:raise ValueError('No directed positive inverse density')
        minq=min(minq,q)
        step=F(unit,panels)/q;total+=(step.numerator+step.denominator-1)//step.denominator
    # A>.36 R+.8192(1-.0024/mu0), mu0=.21/pi; pi<22/7 and pi>3.14.
    long_axis=F('.36')*pl+F('.8192')*(1-F('.0024')/(F('.21')*7/22))
    required=long_axis*(1+(F('3.14')/2-1)/5)
    length=F(total,unit)
    epsilon=max(F(0),(required/length)**2-1)
    return dict(old_length_upper=str(length),old_length_upper_decimal=float(length),
                reflected_relative_metric_error_lower=str(epsilon),reflected_relative_metric_error_lower_decimal=float(epsilon),
                necessary_length_lower=str(required),necessary_length_lower_decimal=float(required),
                true_long_support_lower=str(long_axis),q_lower=float(minq),
                finite_coefficient_discrepancy=str(loss),subdivisions=panels,
                excludes_this_true_profile_and_finite_clock_on_exact_shoulder=length<required)


class SourceBank:
    """Single restored rising shoulder. Its fixed turning-to-arclength chart is shared by all saved s."""
    def __init__(self,cfg,parent):
        old=cfg['shoulder']
        path=parent/old['field_name']
        if sha(path)!=old['field_sha256'] or path.stat().st_size!=old['field_bytes'] or sha(parent/'summary.json')!=old['parent_summary_sha256']:
            raise ValueError('Shoulder archive or receipt changed')
        with np.load(path,allow_pickle=False) as f:
            self.s=f['s'];self.clock=f['meridian'];self.cf=f['shoulder_primary_coefficients'];self.ry=f['residual_C_and_signed_Y']
            self.native_u=f['material_u'];self.rho=f['rho'];self.labels=f['material_labels'];self.six=f['six_at_labels']
        self.n=len(self.native_u);self.wa=donor.Waist(old['design'],160)
        if self.n!=32768 or len(self.cf)!=len(self.s):raise ValueError('Wrong saved meridian rows')


class CutShoulder(Shoulder):
    def __init__(self,bank,cut,source_modes):
        idx=int(np.argmin(abs(bank.s-cut)))
        self.i=idx;self.s=bank.s[:idx+1];self.cf=bank.cf[:idx+1];self.clock=bank.clock[:idx+1]
        self.six=bank.six[:idx+1];self.n=bank.n;self.wa=bank.wa;self.labels=bank.labels;self.angle_cache={}
        self.p,self.v,self.acc,self.qneg=self.clock[-1]
        if self.s[-1]<.005 or self.p<=0:raise ValueError('Cut must retain the complete genuine marking patch')
        v=self.v;rho=bank.rho;P=self.p;C=rho/np.sqrt(1-(rho*v)**2)+bank.ry[idx,0];Y=bank.ry[idx,1]
        l=1/(P*C);m=Y/(P**2*C);n=Y**2/(P**3*C)-self.acc*C
        self.full=CubicSpline(np.r_[bank.native_u,TAU],np.r_[np.array([l,m,n]).T,np.array([[l[0],m[0],n[0]]])],axis=0,bc_type='periodic')
        size=65536;u=TAU*np.arange(size)/size
        lt,mt,nt=self.full(u).T;ht=(nt+lt)/2;qt=P**2*((nt-lt)/2+1j*mt)
        h=np.fft.fft(ht)/size;q=np.fft.fft(qt)/size
        self.spect=np.array([[h[k].real,q[k].real,q[-k].real] for k in range(0,source_modes+1,2)])
        # A dense oversampled trigonometric grid, then cubic read at the true nonuniform original labels.
        # These native-label differences include this evaluation interpolation. They are sampled errors.
        def native_read(k):
            hcap=np.zeros(size,complex);qcap=np.zeros(size,complex)
            cols=np.arange(0,k+1,2);hcap[cols]=h[cols].real;qcap[cols]=q[cols].real
            hcap[-cols[1:]]=h[cols[1:]].real;qcap[-cols[1:]]=q[-cols[1:]].real
            H=np.fft.ifft(hcap)*size;Q=np.fft.ifft(qcap)*size
            Hh=CubicSpline(np.r_[u,TAU],np.r_[H.real,H[0].real],bc_type='periodic')(bank.native_u)
            Qq=CubicSpline(np.r_[u,TAU],np.r_[Q,Q[0]],bc_type='periodic')(bank.native_u)
            return [np.max(abs(Hh-(n+l)/2)),np.max(abs(Qq/P**2-((n-l)/2+1j*m)))]
        self.input=dict(requested_cut=cut,actual_cut=self.s[-1],actual_index=idx,
            original_waist_displacement=self.wa.R*(self.wa.A-self.wa.B),p_v_acc=[P,v,self.acc],k=source_modes,
            original_shape_range=[[x.min(),x.max()] for x in [l,m,n]],native_trace_discrepancy={str(k):native_read(k) for k in [512,2048,source_modes]})
        class Quartic:
            def data(_,s):
                R=self.wa.R
                return R*(1+(s/R)**4/64),(s/R)**3/16,3*s*s/(16*R**3),0.
        self.germ=Quartic()
