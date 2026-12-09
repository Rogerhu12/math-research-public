"""Match physical harmonic area moments against the chosen common tensor's own normalized area form."""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack
from scipy.optimize import linprog
from canonical_joint_normal import report
from complete_density_world import Data


class TargetMatched(Data):
    def __init__(self,p):
        self.rootdir=p
        super().__init__(p)

    def prepare_waves(self):
        p=self.rootdir
        Data.prepare_waves(self)
        # The previous positive measure remains a separately priced witness.
        for angle in np.arange(16)*(2*np.pi/16):
            v=np.exp(1j*angle)*self.offsets/np.maximum(abs(self.offsets),1e-18)
            self.M.append(csr_matrix((v[:,None].conj()*self.waveD).real))
            self.b.append(1.-(v.conj()*self.offsets).real)
        m=self.mo
        true=np.load(p/'actual-selected-torus-density-and-all-measured-phase-moment-responses.npz')
        full=np.load(p/'complete-forty-mode-geometric-response-at-every-actual-torus-control-time.npz')
        if not np.array_equal(true['times'],m['times']) or not np.array_equal(full['times'],m['times']):
            raise ArithmeticError('physical response times differ')
        old_columns=full['directions'];basis_changes=[]
        for j in range(self.n):
            old=old_columns[:,j,:self.nm].T;new=self.world[:,j,:self.nm].T
            M=np.linalg.lstsq(old,new,rcond=5e-13)[0]
            err=float(np.max(abs(old@M-new)))
            if err>1e-12:raise ArithmeticError(('physical reduced span mismatch',j,err))
            basis_changes.append(M)
        self.shifts=true['translation'];self.bstart=self.size;self.nt=len(m['times'])
        self.size+=2*self.nt
        self.M=[hstack([csr_matrix(v),csr_matrix((v.shape[0],2*self.nt))],format='csr') for v in self.M]
        k=m['k'];sc=m['scale'];P=true['physical'];T=true['target'];dT=true['target_derivative']
        shift=np.exp(2j*np.pi*self.shifts@k.T)
        old_shift=np.exp(2j*np.pi*full['phase']@k.T)
        rotate=shift/old_shift
        actual=shift*P/sc
        R=actual-T/sc
        self.scale=float(abs(R).max())
        if not self.scale>0:raise ArithmeticError('chosen density already exactly matches sampled physical images')
        self.offsets=R.ravel()/self.scale
        D=np.zeros((self.nt,len(k),self.size),complex)
        for i in range(self.nt):
            j=int(full['knots'][i])
            for side in (0,1):
                gradients=full['derivative'][i,:,side]@basis_changes[j+side]
                for d in range(self.nd):
                    D[i,:,d*self.n+j+side]=rotate[i]*full['weights'][i,side]*gradients[:,d]
            D[i,:,self.sc:self.sc+3]=rotate[i,:,None]*self.me['derivative'][i]
            D[i,:,self.d0:self.sc]=-dT/sc[:,None]
            D[i,:,self.bstart+2*i:self.bstart+2*i+2]=2j*np.pi*actual[i,:,None]*k
        self.waveD=D.reshape(-1,self.size)/self.scale

    def solve(self,prefix):
        n=self.n;x=np.zeros(self.size);x[self.wave]=1;e0=self.threshold
        objective=np.zeros(self.size);objective[self.eps]=1;objective[self.wave]=.08
        bounds=[(-.2,.7)]*(2*n)+[(-.42,.42)]*((self.nd-2)*n)+[(-.0018/(1+np.linalg.norm(k)**2),.0018/(1+np.linalg.norm(k)**2)) for k in np.tile(self.k,(2,1))]
        bounds += [(-1/512,1/512)]*2+[(-1/256,1/256),(-.8,1.)]+[(-.0005,.0005)]*2+[(-.0015,.0015),(-.08,.001),(.5,1.)]
        bounds += [(-.022,.022)]*(2*self.nt)
        if len(bounds)!=len(x):raise AssertionError('inconsistent decision variable count')
        fixed=vstack(self.M,format='csr');fr=np.concatenate(self.b);self.M=[fixed];self.b=[fr]
        history=[];best=None
        for it in range(24):
            da,dt=self.tensor_delta(x);wave=self.offsets+self.waveD@x;actualwave=float(abs(wave).max())
            maximum=0.
            for sign in (-1.,1.):
                er=sign*(self.A+da-[1,0,1])-(sign+e0)*dt-(e0+x[self.eps])*np.array([1,0,1])
                E,V=np.linalg.eigh(er[:,[0,1,1,2]].reshape(-1,2,2));largest=E[:,1];maximum=max(maximum,float(largest.max()))
                label=np.argpartition(largest,-240)[-240:]
                for k in np.unique(self.time):
                    ii=np.flatnonzero(self.time==k);label=np.r_[label,ii[np.argmax(largest[ii])]]
                ids=np.unique(label);row,br=self.active_rows(ids,V[ids,:,1],sign,e0)
                self.M.append(csr_matrix(row));self.b.append(br)
            v=wave/np.maximum(abs(wave),1.e-18);wr=(v[:,None].conj()*self.waveD).real;wr[:,self.wave]=-1
            self.M.append(csr_matrix(wr));self.b.append(-(v.conj()*self.offsets).real)
            metric=e0+x[self.eps]+maximum;cost=metric+.08*actualwave
            rv=float(np.max(fixed@x-fr))
            history.append([it,metric,actualwave,rv])
            if it and metric<e0 and actualwave<1 and rv<3e-7 and (best is None or cost<best[0]):
                best=cost,metric,actualwave
                a=self.raw.copy();physical=np.einsum('dn,dni->ni',x[:self.d0].reshape(self.nd,n),self.world)
                a['xyz']=physical[:,:self.nm].reshape(n,3,*self.shape).transpose(0,2,3,1);a['return_derivative']=physical[:,-3:]
                a['shared_period_area_increment']=x[self.sc:self.sc+3];a['relative_cap']=x[self.capcol]
                a['extra_chart_coefficients']=a['extra_chart_coefficients']*x[self.chart]
                a['target_harmonic_translation_increment']=x[self.bstart:].reshape(self.nt,2);a['target_harmonic_time']=self.mo['times'];
                a['target_harmonic_translation_base']=self.shifts;a['density_increment']=x[self.d0:self.sc].copy();a['endpoint_translation_increment']=x[self.translation:self.translation+2]
                np.savez_compressed(prefix/'new-common-density-and-returned-physical-torus-direction.npz',**a)
            print('joint physical torus and full conformal density',history[-1],flush=True)
            if it and maximum<1e-7 and actualwave<=x[self.wave]+1e-7:break
            sol=linprog(objective,A_ub=vstack(self.M,format='csr'),b_ub=np.concatenate(self.b),bounds=bounds,method='highs',
                        options=dict(time_limit=140.,primal_feasibility_tolerance=4e-8))
            if not sol.success:
                print('actual joint solve terminated',sol.message,flush=True);break
            x=sol.x
        return dict(retained=best is not None,best=best,history=history,original=e0,
            physical_to_actual_target_alignment_at_baseline=self.scale,free_per_phase_translation_parameters=2*self.nt,
            actual_geometry_rows=len(self.geo['value']),full_density_coefficients=self.nc,independent_physical_clock_blocks=self.nd*self.n,
            fixed_intrinsic_work_curvature=self.curvature_work,full_metric_matrices=len(self.A),physical_wave_rows=len(self.waveD))



def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    d=TargetMatched(p);ans=d.solve(out)
    report(out,'actual-chosen-density-and-complete-physical-local-torus-cone.json',ans)
    print('registered physical torus matched against the true chosen analytic measure',ans['best'],flush=True)

if __name__=='__main__':main()
