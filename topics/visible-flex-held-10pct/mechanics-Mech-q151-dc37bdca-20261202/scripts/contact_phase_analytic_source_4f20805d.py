"""Exact mode amplitudes for the frozen polar patches of the candidate source space."""
import numpy as np

from contact_phase_cap_spectrum_4f20805d import analytic_cap_spectrum,full_phase_displacement
from contact_phase_source_subspace_stream_4f20805d import Spectrum


class AnalyticCapSpectrum(Spectrum):
    def spectra(self,chart,q,side):
        if chart!='cap':
            return super().spectra(chart,q,side)
        full=analytic_cap_spectrum(self.geometry,q,side,512)
        table=np.zeros(full.shape[:2]+(self.count,3),dtype=complex)
        # The parent real-DFT columns pair ordinary frequencies with weight
        # two and store only the negative Nyquist column with weight one.
        # Preserve BOTH signs and the imaginary coefficient at this frequency.
        for k in self.k:
            table[:,:,k%self.count]=full[:,:,k%full.shape[2]]*(2. if k<0 else 1.)
        return table


def audit_source(sp,plan,R):
    from q151_geometry import INNER
    probes=((R*np.asarray(plan['probe_q_fractions']),np.array(plan['probe_u_rad'])),
        (R*np.array([.029,.177,.411,.731,.972]),np.array([.191,.741,1.437,2.399,3.913,4.821,5.701])),
        (INNER*np.array([0.,.27,1/3,.37,.5,.99]),np.array([0.,.08,.2,1.57,3.14])))
    result=[]
    phases=[0.]+list(np.arange(2.5,180.,2.5))+plan['heldout_angles_deg']
    for j,(q,u) in enumerate(probes):
        for side in (-1,1):
            full=analytic_cap_spectrum(sp.geometry,q,side,512)
            field=sp.columns(sp.spectra('cap',q,side),u)
            natural=np.asarray(sp.geometry.jets('cap',q,u,side=side))*150/sp.geometry.height
            hi=absdirect=absmodal=rel=0.
            for angle in phases:
                analytic=full_phase_displacement(full,u,angle,sp.components)
                direct=(np.asarray(sp.geometry.jets('cap',q,u,alpha=np.deg2rad(angle),side=side))*150/sp.geometry.height-natural).ravel()
                packed=field@sp.weights(angle)
                error=float(np.linalg.norm(packed-direct))
                norm=float(np.linalg.norm(direct))
                hi=max(hi,norm)
                absdirect=max(absdirect,error)
                absmodal=max(absmodal,float(np.linalg.norm(packed-analytic)))
                if norm:
                    rel=max(rel,error/norm)
            inside_norm=float(np.linalg.norm(field,ord=2)) if j==2 else None
            if j==2:
                valid=hi==0 and absdirect==0 and absmodal==0 and inside_norm==0
            else:
                valid=rel<plan['relative_tolerance'] and absmodal<1.e-12
            result.append(dict(probe=j,side=side,angles_tested=len(phases),q_model=q.tolist(),u_rad=u.tolist(),
                native_axis_maxima=[int(max(c[0])) for c in sp.geometry.cap_series],
                direct_max_norm=hi,candidate_minus_direct_max_absolute=absdirect,
                candidate_minus_direct_max_relative=rel if hi else None,
                candidate_minus_full512_absolute=absmodal,
                inner_flat_patch_full_source_operator_norm=inside_norm,passed=bool(valid)))
    return result

