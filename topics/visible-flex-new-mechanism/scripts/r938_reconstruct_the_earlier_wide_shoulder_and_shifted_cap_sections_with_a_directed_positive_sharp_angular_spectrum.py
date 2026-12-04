"""Reconstruct true constant-height supports with a sharp angular passband and a directed positive-radius fallback."""
import numpy as np
from fractions import Fraction as Q
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green
import r938_enclose_every_horizontal_curvature_of_the_two_stored_wide_support_control_nets as box

class Edge:
    def __init__(self,section,N,M,audit,shift):
        self.z=section.z;self.M=M
        u=2*np.pi*np.arange(N)/N;fields=[];errs=[]
        for v in np.array_split(u,(N+179)//180):
            h,info=section.read(v);fields.append(h);errs.append(info['inverse_residual'])
        H=np.hstack(fields);m=np.arange(M+1);c=green.coeff(H,M);c[:,1::2]=0.
        t=np.clip((m/M-.72)/.28,0,1);filter0=1-t**3*(10-15*t+6*t*t)
        center=(c[:3]*filter0).copy();high=m>=18
        center[0,high]=filter0[high]*c[5,high]/(1-m[high]**2);center[1,high]=filter0[high]*c[4,high]/(1j*m[high])
        cert=box.verify(center[:1],4096);floor=Q(cert['minimum_lower']);frac=1.
        if floor<=Q(1,6):
            # A positive squared Fejer fallback for this same new donor. Its normalization sums to one on the source grid.
            degree=M//4;k=np.arange(-degree,degree+1);w=1-abs(k)/(degree+1);ww=np.convolve(w,w)
            strength=np.zeros(M+1);strength[:4*degree+1:2]=ww[2*degree:]/ww[2*degree]
            positive=center.copy();positive[:]=c[:3]*strength
            positive[0,high]=strength[high]*c[5,high]/(1-m[high]**2)
            positive[1,high]=strength[high]*c[4,high]/(1j*m[high])
            lower=Q(box.verify(positive[:1],4096)['minimum_lower'])
            if lower<=Q(1,6):raise ValueError('The true new section has no useful verified positive radius')
            frac=float(min(Q(1),max(Q(0),(lower-Q(1,6))/(lower-floor))))*.985
            center=frac*center+(1-frac)*positive;cert=box.verify(center[:1],4096);floor=Q(cert['minimum_lower'])
        self.C=center;self.floor=float(floor)
        t=2*np.pi*(np.arange(audit)+shift)/audit;h,info=section.read(t);g=(center@green.waves(m,t)).real
        dg=(center@green.waves(m,t,1)).real;rho=(center[0]*(1-m*m)@green.waves(m,t)).real
        obs=np.stack((*g,dg[0],dg[1],rho))
        self.info=dict(original_sites=N,degree=M,sharp_fraction=frac,lower=str(floor),root_error=max(errs),
            independent_absolute_errors=abs(obs-h).max(axis=1).tolist(),original_rho_min=float(H[5].min()),original_rho_max=float(H[5].max()))
