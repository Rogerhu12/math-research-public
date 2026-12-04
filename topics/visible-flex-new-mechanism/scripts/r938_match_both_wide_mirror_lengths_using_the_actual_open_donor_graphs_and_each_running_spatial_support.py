"""Integrate the two actual spatial mirrors on both hard charts and on their intervening rolling support."""
import numpy as np
from scipy.optimize import brentq,least_squares
import r938_lengthen_each_registered_wide_mirror_by_support_centers_in_its_own_spatial_plane as bank
import r938_recover_both_true_transverse_wide_collars_on_the_uncut_new_rolling_support_without_a_material_interpolation as paid
def quadrature(edges,n):
    k,w=np.polynomial.legendre.leggauss(n);edges=np.unique(edges);delta=np.diff(edges)
    return (edges[:-1,None]+delta[:,None]*(1+k)/2).ravel(),(delta[:,None]*w/2).ravel()

class Integrals:
    def __init__(self,raw,hard,L,morph,o,order):
        self.data=[];self.weights=None;self.morph=morph
        self.base=raw;self.hard=hard;self.L=L;self.opt=o
        self.raw=raw
        extent=o['arc_physical_extent'];core=o['arc_physical_core'];cut=extent*1.014
        y,wy=quadrature(np.r_[0.,core*np.array([.025,.15,.25,.5,.75,1.,1.5,3.,10.,50.]),extent*np.array([.12,.21,.38,.5,.65,.81,.92,1.,1.014])],order)
        for ph in (0.,np.pi/2):
            caps=[];bounds=[];joinerr=[]
            for i,source in enumerate(hard):
                sg=1-2*i;sh=paid.physical.F.PhysicalRim(source,raw,i,L,o['donor_physical_extents'][i])
                patch=paid.compact.MomentReturn(sh,core,extent)
                q=np.array([ph]);rg=sh.frame(q);E=rg[2][0][0];G=rg[0][0][0]
                def proj(v):return float((raw.geometry(np.array([v]),q)[2][0,0]-G)@E)-sg*cut
                x=brentq(proj,i if i==0 else .55,.45 if i==0 else 1.,xtol=2e-15)
                bounds.append(x);uu=np.zeros(len(y))+ph
                Y=paid.physical_read(patch,sg*y,uu)
                atcut=patch.graph(sg*np.array([cut]),q)[0,0]
                joinerr.append(float(np.linalg.norm(atcut-raw.geometry(np.array([x]),q)[2][0,0])))
                caps.append(float(wy@np.linalg.norm(morph.map(Y)[1],axis=1)))
            lo,hi=bounds
            if max(joinerr)>2e-7 or not lo<hi:raise ValueError('The actual mirror and its two transverse cap graphs did not meet')
            knots=np.unique(np.r_[lo,np.linspace(lo,hi,o['arc_interior_cells']+1),hi])
            x,wx=quadrature(knots,order);u=np.full_like(x,ph);f=raw.geometry(x,u)[2]
            self.data.append(dict(x=x,u=u,weight=wx,caps=sum(caps),bounds=bounds,joinerr=joinerr,f=f))
    def prepare(self,row):
        self.row=row;errors=[];capchange=[]
        for d in self.data:
            x,u,f=d['x'],d['u'],d['f'];diff=[]
            for w in ((1.,0.),(0.,1.),(1.,1.)):
                M=bank.Joined(self.base,row,w,self.opt);diff.append(M.geometry(x,u)[2]-f)
            errors.append(float(np.max(abs(diff[2]-diff[0]-diff[1]))))
            d['dx'],d['dy']=diff[:2]
            # Nodes spanning each entire replaced physical chart test that
            # the template integrals can safely be used as an optimizer model.
            lo,hi=d['bounds'];xx=np.r_[np.linspace(0,lo,33),np.linspace(hi,1,33)];uu=np.zeros_like(xx)+u[0]
            capchange.append(float(np.max(abs(M.geometry(xx,uu)[2]-self.base.geometry(xx,uu)[2]))))
        self.approximation=dict(mixed_bank_departure=errors,changed_old_collar_samples=capchange)
    def read(self,w,direct=False):
        result=[]
        M=bank.Joined(self.base,self.row,w,self.opt) if direct else None
        for d in self.data:
            f=M.geometry(d['x'],d['u'])[2] if direct else d['f']+w[0]*d['dx']+w[1]*d['dy']
            result.append(float(d['caps']+d['weight']@np.linalg.norm(self.morph.map(f)[1],axis=1)))
        return np.array(result)
    def root(self,row):
        self.prepare(row);lo=self.read([0,0]);hi=self.read([1,1])
        target=max(row['required_lower'],float(max(lo)))+self.opt['mirror_length_reserve']
        start=np.clip((target-lo)/np.maximum(hi-lo,1e-8),.00001,.99999)
        best=least_squares(lambda w:self.read(w)-target,start,bounds=([0.,0.],[1.,1.]),
                    ftol=2e-12,xtol=2e-12,gtol=2e-12,max_nfev=50)
        self.weights=best.x
        return dict(available_low=lo.tolist(),available_high=hi.tolist(),goal=target,selected_weights=best.x.tolist(),
                    estimated_lengths=self.read(best.x).tolist(),direct_center_lengths=self.read(best.x,True).tolist(),
                    evaluations=best.nfev,model_check=self.approximation)
