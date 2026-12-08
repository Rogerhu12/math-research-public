"""Finite positive Fejer density, with both physical and harmonic-origin loads."""
import numpy as np
import scipy.sparse as sp
from scipy.interpolate import CubicSpline
import clarabel

import r940_couple_actual_world_and_positive_material_controls_to_the_free_common_torus_tensor_and_all_rolling_constraints as joint

post=joint.post
material=joint.material
phys=joint.phys
SHIFT_UNIT=.012

class TranslationTable:
    def __init__(self,measures,knots,order=12,side=40):
        self.measures,self.knots,self.order,self.side=measures,knots,order,side
        self.basis=CubicSpline(knots,np.eye(len(knots)),axis=0)(measures.hs)
        init=np.array([post.heat.HeatImage(p,np.zeros(2),order,side).rho for p in measures.P])
        self.f=np.fft.fft2(init,axes=(1,2))
        k=2*np.pi*np.fft.fftfreq(side,d=1/side)
        self.k=np.array(np.meshgrid(k,k,indexing='ij'))
    def field(self,b):
        shift=self.basis@b
        f=self.f*np.exp(-1j*np.einsum('ti,ijk->tjk',shift,self.k))
        mass=np.fft.ifft2(f,axes=(1,2)).real
        if mass.min()<=0:raise ArithmeticError('translated positive kernel lost positivity')
        deriv=np.stack([np.fft.ifft2(-1j*q[None]*f,axes=(1,2)).real for q in self.k],axis=-1)
        v,g=post.score(mass,40.,22.,True)
        grad=self.basis.T@np.einsum('txy,txyi->ti',g,deriv)
        ell=np.log(mass)
        return dict(value=float(v),peak_true_mesh_log_range=float(np.ptp(ell,axis=0).max()),
                    minimum_smoothed_density=float(mass.min()),maximum_smoothed_density=float(mass.max())),ell,deriv/mass[...,None],grad
    def pairs(self,b,ordered=2):
        report,logs,dlog,gradient=self.field(b)
        sort=np.argsort(logs,axis=0);n=self.side
        x,y=np.indices((n,n));x=x.ravel();y=y.ravel()
        pairs=[];base=[];matrix=[]
        for up,down in [(1,1)]+([(1,2),(2,1)] if ordered>1 else []):
            hi=sort[-up].ravel();lo=sort[down-1].ravel()
            v=logs[hi,x,y]-logs[lo,x,y]
            keep=v>report['peak_true_mesh_log_range']-.045
            h,l,xx,yy=(t[keep] for t in (hi,lo,x,y))
            if not len(xx):continue
            # The first translation is fixed. Cubic shift and physical clock
            # are distinct, so we differentiate their two bases separately.
            gh=self.basis[h,1:,None]*dlog[h,xx,yy,None,:]
            gl=self.basis[l,1:,None]*dlog[l,xx,yy,None,:]
            pairs.append(np.column_stack([h,l,xx,yy]));base.append(v[keep])
            matrix.append((gh-gl).reshape(len(xx),-1))
        return report,gradient[1:].ravel(),np.vstack(pairs),np.concatenate(base),np.vstack(matrix)
    def feasible(self,base,offered,limit,iterations=4):
        J=limit['value']+3e-6;P=limit['peak_true_mesh_log_range']+.00012
        def rank(info):
            return (max(0.,info['value']-J,info['peak_true_mesh_log_range']-P),info['value'])
        take=base.copy();best=self.field(take)[0];trials=[]
        for alpha in (1.,.5,.25,.75):
            trial=base+alpha*(offered-base);rr=self.field(trial)[0]
            if rank(rr)<rank(best):take,best=trial,rr
        for j in range(iterations):
            if rank(best)[0]<=0:break
            r,g,pp,v,M=self.pairs(take);k=len(g)
            C=np.column_stack([np.vstack((g,M)),-np.ones(len(v)+1)])
            b=np.r_[J-r['value'],P-v]
            I=np.eye(k+1);trust=.014*(.70**j)
            A=sp.csc_matrix(np.vstack((C,I,-I)));rhs=np.r_[b,np.full(k,trust),1.,np.full(k,trust),0.]
            setting=clarabel.DefaultSettings();setting.verbose=False;setting.max_iter=100;setting.max_threads=1
            obj=clarabel.DefaultSolver(sp.diags(np.r_[np.full(k,.2),1e-8],format='csc'),np.r_[np.zeros(k),1.],
                A,rhs,[clarabel.NonnegativeConeT(len(rhs))],setting).solve()
            if str(obj.status) not in ('Solved','AlmostSolved'):break
            d=np.vstack((np.zeros(2),np.asarray(obj.x)[:k].reshape(-1,2)))
            old=rank(best);base_step=take.copy()
            for s in (1.,.5,.25,.125):
                rr=self.field(base_step+s*d)[0]
                if rank(rr)<rank(best):take,best=base_step+s*d,rr
            trials.append([j,r['peak_true_mesh_log_range'],best['peak_true_mesh_log_range']])
            if rank(best)>=old:break
        checked=self.measures.price(self.knots,take,self.order,self.side)
        if max(abs(checked[k]-best[k]) for k in ('value','peak_true_mesh_log_range'))>2e-10:
            raise ArithmeticError('FFT retranslation and independent harmonic-origin evaluation disagree')
        return take,checked,trials

class CoupledPeaks(joint.Coupled):
    def __init__(self,shape,ev,baseline,area,window,shift):
        super().__init__(shape,ev,baseline,area,window,shift)
        self.ordinary_size=self.size
        self.transdim=2*(len(shift)-1);self.size+=self.transdim
        self.linear=np.r_[self.linear,np.zeros(self.transdim)]
        self.penalty=np.r_[self.penalty,np.full(self.transdim,.0012)]
    def inequalities(self):
        A,b,top,low=super().inequalities()
        measure=self.ev.measure(self.c)
        tab=TranslationTable(measure,material.TIME)
        rep,grad,indices,v,mat=tab.pairs(self.shift)
        Z=np.zeros((A.shape[0],self.transdim));Z[-1]=SHIFT_UNIT*grad
        A=sp.hstack([A,sp.csr_matrix(Z)],format='csr')
        shift=tab.basis@self.shift
        imgs=[post.heat.HeatImage(p,d,12,40) for p,d in zip(measure.P,shift)]
        memo={};rows=[];rhs=[]
        def physical(t,x,y):
            key=(int(t),int(x),int(y))
            if key not in memo:
                img=imgs[t];w=np.zeros((40,40));w[x,y]=1/img.rho[x,y]
                load,ds=img.adjoint(w);st=self.ev.station[t]
                local=np.einsum('pib,pid->bd',st.DP,load.reshape(-1,2,3)).ravel()
                world=(joint.weights(self.ev.hs[t])[:,None]*local[None]*phys.SCALE).ravel()
                memo[key]=world,ds
            return memo[key]
        chosen=[]
        for z in np.argsort(-v):
            h,l,x,y=int(indices[z,0]),int(indices[z,1]),int(indices[z,2]),int(indices[z,3])
            if any(h==u and l==a and (min(abs(x-i),40-abs(x-i))**2+min(abs(y-j),40-abs(y-j))**2)<4
                   for u,a,i,j in chosen):continue
            H,dh=physical(h,x,y);L,dl=physical(l,x,y)
            sd=(tab.basis[h,1:,None]*dh-tab.basis[l,1:,None]*dl).ravel()
            if np.max(abs(sd-mat[z]))>2e-8:raise ArithmeticError('peak translation adjoint disagrees with direct FFT')
            row=np.zeros(self.size);row[:phys.NPHYS]=H-L;row[self.ordinary_size:]=SHIFT_UNIT*sd
            rows.append(row);rhs.append(rep['peak_true_mesh_log_range']-v[z]+.00005)
            chosen.append((h,l,x,y))
            if len(chosen)>=16:break
        self.peak_meta=dict(rows=chosen,baseline=rep)
        return sp.vstack((A,sp.csr_matrix(np.array(rows))),format='csr'),np.r_[b,rhs],np.r_[top,np.ones(self.transdim)],np.r_[low,np.ones(self.transdim)]
