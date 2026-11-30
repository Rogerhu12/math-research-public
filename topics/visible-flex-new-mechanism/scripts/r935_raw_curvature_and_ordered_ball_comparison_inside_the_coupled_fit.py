"""Evaluate the finite raw physical shell during the nonlinear two-coordinate solve."""
import numpy as np
from scipy import sparse as sp
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_closed_r937_core_and_two_true_wings import MIRROR
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair,closest_signed
from r935_full_log_metric_and_ordered_contact_spline_derivatives import sample_row
from r935_bounded_signed_contact_rows_and_close_material_pairs import C,label


class PhysicalPhases:
    def __init__(self,S,grid):
        self.grid=grid;self.basis=grid.basis
        d=grid.d
        self.phases=[];self.fields=[]
        measured=list(d.grid.phases)
        selected=sorted(set((0.,measured[len(measured)//2],measured[-1])))
        for beta in selected:
            p=grid.zero if beta==0 else Phase(S,d.grid,beta)
            self.phases.append(p)
            y,a=np.meshgrid(p.y,p.p+beta,indexing='ij')
            self.fields.append(self.basis.matrices(y.ravel(),a.ravel()))

    def read(self,shape,near,limit,need_jac):
        basis=self.basis;zero=self.phases[0]
        rows=[];values=[];details=[];near_pairs=[];worst=-np.inf
        for phase,h in zip(self.phases,self.fields,strict=True):
            change=rotate(np.stack([a@shape for a in h],axis=1),phase.beta)[:,:3]
            Y=phase.base.copy();Y[phase.upper]+=change;Y[phase.lower]+=change*MIRROR
            if phase is zero:
                D,di=diameter_pair(Y[:,0]);tau=.03*D
                edge=(Y[di[0],0]-Y[di[1],0])/D
                dD=sample_row(zero,basis,[di[0]],0,edge[None])-sample_row(zero,basis,[di[1]],0,edge[None])
            p=Y[:,0];T=Y[:,1:3]
            n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
            for sign,j,gap in closest_signed(Y,D):
                ids=np.arange(len(Y));sep=p[j]-p;dd=np.sum(sep*sep,axis=1)
                for k in np.flatnonzero(dd<=1e-26):
                    near_pairs.append(dict(beta=phase.beta,source=label(phase,int(k)),target=label(phase,int(j[k])),
                                           squared_distance=float(dd[k]),coordinates=[p[k].tolist(),p[j[k]].tolist()]))
                den=dd+C*tau*tau;nd=np.sum(n*sep,axis=1)
                ratio=(2*sign*tau*nd-dd)/den
                worst=max(worst,float(np.max(gap)))
                # A positive target clearance proportional to distance squared remains compatible
                # with distinct arbitrarily close material vertices.
                r=ratio+(1-near)*dd/den
                ix=np.flatnonzero(r>0.)
                if len(ix)>limit:ix=ix[np.argsort(r[ix])[-limit:]]
                imax=int(np.argmax(gap))
                details.append(dict(beta=phase.beta,sign=sign,worst_squared_ball=float(gap[imax]),
                         source=imax,target=int(j[imax]),current_source=p[imax].tolist(),current_target=p[int(j[imax])].tolist(),source_label=label(phase,imax),target_label=label(phase,int(j[imax]))))
                if not need_jac or not len(ix):continue
                t=T[ix];z=sep[ix];N=n[ix];Q=den[ix];rr=r[ix]
                c=np.linalg.solve(t@t.swapaxes(1,2),t@z[:,:,None])[:,:,0]
                v=(2*sign*tau*N-2*(near+rr)[:,None]*z)/Q[:,None]
                J=sample_row(phase,basis,j[ix],0,v)-sample_row(phase,basis,ix,0,v)
                for k in range(2):
                    J+=sample_row(phase,basis,ix,k+1,-(2*sign*tau*c[:,k]/Q)[:,None]*N)
                J+=sp.csr_matrix((.03*(2*sign*nd[ix]-2*C*tau*rr)/Q)[:,None])@dD
                rows.append(J);values.append(rr)
        return dict(diameter=float(D),squared_ball_violation=worst,contact_pairs=details,suspect_close_pairs=near_pairs),dD,rows,values
