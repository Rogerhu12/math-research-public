"""Solve the two periodic harmonic coordinates on the repaired physical torus, build one continuous family of globally single-valued comparison charts, and reprice the true endpoint marks."""
from pathlib import Path
import json
import numpy as np
from scipy.signal import resample
from geometry import Basis
from exact_periods import Periods
from repair_terminal_focal import Repair,bump,time_weight
from canonical_joint_normal import report,at_coeff
from coordinate_accepted_torus import fullchart
from shared_covector import signed


def knots(shape,shift=0.):
    return ((np.indices(shape).reshape(2,-1).T+shift)/np.asarray(shape)).reshape(-1,2)


def spline_controls(a,shape):
    # Invert the exact cardinal-quintic convolution at uniform nodes.
    a=resample(resample(a,shape[0],axis=0),shape[1],axis=1)
    def sym(n):
        c=2*np.pi*np.arange(n)/n
        return (66+52*np.cos(c)+2*np.cos(2*c))/120
    d=sym(shape[0])[:,None]*sym(shape[1])[None,:]
    return np.fft.ifft2(np.fft.fft2(a,axes=(0,1))/d[:,:,None],axes=(0,1)).real


def evaluated(q,c):
    w=Basis(q,*c.shape[:2],1).jets(c)
    return q+w[:,0],np.eye(2)+w[:,1:].transpose(0,2,1)


def inv(q,c):
    z=q.copy()
    for iteration in range(16):
        v,J=evaluated(z,c);res=v-q
        if np.max(abs(res))<2e-13:return z,J
        z-=np.linalg.solve(J,res[:,:,None])[:,:,0]
    raise ArithmeticError(('harmonic material clock inverse',np.max(abs(res))))


def lip(c):
    nx,ny=c.shape[:2]
    dx=nx*(np.roll(c,-1,0)-c)
    dy=ny*(np.roll(c,-1,1)-c)
    # Sum of absolute Cartesian component maxima bounds each column in the Euclidean norm.
    return sum(np.max(np.sum(abs(d),axis=-1)) for d in (dx,dy))


class Complete:
    def __init__(self,p):
        self.w=Repair(p)
        a=np.load(p/'physical-terminal-focal-patch-for-the-eight-step-torus.npz')
        self.center=a['centers'];self.width=a['widths'];self.co=a['coefficients'][:,None]*a['normals']
        self.t=np.linspace(0,1,33);self.shape=(19,23)
        desc=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
        self.marks=fullchart(np.asarray(desc['material_sites']),self.w.f.layers)[0];self.measures=desc['measures']

    def field(self,t,z,tab=None):
        ez=self.w.f.charts(z) if tab is None else tab
        return self.w.frame(t,ez)+time_weight(t)*(bump(z,self.center,self.width)@self.co)

    def clocks(self,s):
        z=knots(s);m=self.w.f.charts(z);out=[];stats=[]
        old=z.reshape(*s,2).copy();old[:,:,0]+=1/8
        for j,t in enumerate(self.t):
            W=self.field(float(t),z,m)
            h=Periods(W[:,1:3].reshape(*s,2,3))
            c=spline_controls(h.U-old,self.shape)
            q=knots(self.shape)
            val,_=evaluated(q,c);direct=resample(resample(h.U-old,self.shape[0],axis=0),self.shape[1],axis=1)
            err=np.max(abs((val-q)-direct.reshape(-1,2)))
            if err>4e-12:raise ArithmeticError(('quintic interpolation',err))
            out.append(c);det=np.linalg.det(h.D)
            stats.append([h.H[0,0],h.H[0,1],h.H[1,1],h.density.mean(),det.min(),max(h.stats),lip(c)])
        return np.asarray(out),np.asarray(stats)

    def endpoint(self,c):
        target,_=evaluated(self.marks,c[0]);z,J=inv(target,c[-1])
        a=self.field(0.,self.marks)[:,0];b=self.field(1.,z)[:,0]
        return np.asarray(signed(a,b,self.measures))/2.634864521179,z

    def inspect(self,c,ts,s,off):
        z=knots(s,off);ev=[];base=np.linalg.inv(self.w.f.H)
        S=np.linalg.inv(np.linalg.cholesky(base))
        for t in ts:
            ctrl=at_coeff(t,self.t,c);x,J=inv(z,ctrl);Y=self.field(t,x)
            T=np.linalg.solve(J.transpose(0,2,1),Y[:,1:3]);G=T@T.transpose(0,2,1)
            A=S@G@S.T;U=np.linalg.eigvalsh(A);ev.append(U)
        e=np.asarray(ev);lo=e[:,:,0].min(axis=0);hi=e[:,:,1].max(axis=0)
        return e,lo,hi

    def solve(self,p,out):
        C,stats=self.clocks((49,57));L=float(stats[:,-1].max())
        # Keep dyadic coefficients so the global differential hull is reproducible.
        frac=min(1.,.84/max(L,1e-20));alpha=np.floor(frac*65536)/65536
        charts=np.rint((C*alpha)*2.**36)/2.**36
        dur=2**36
        I=np.rint(charts*dur).astype(np.int64)
        actual=max(c.shape[0]*int(abs(np.roll(c,-1,0)-c).sum(-1).max())+
                   c.shape[1]*int(abs(np.roll(c,-1,1)-c).sum(-1).max()) for c in I)
        if actual>=dur:raise ArithmeticError(('positive charts',actual,dur))
        # Every time coefficient is a convex combination of neighboring dyadic knots.
        motion,end=self.endpoint(charts)
        identity=np.zeros_like(charts)
        baseline,_=self.endpoint(identity)
        shape=(33,39);ts=np.unique(np.r_[self.t,(np.arange(32)+.47)/32])
        w,lo,hi=self.inspect(charts,ts,shape,0.)
        # A positive scalar tensor, defined everywhere by a periodic spline in log-density.
        rho=(lo+hi)/2
        coeff=spline_controls(np.log(rho).reshape(*shape,1),shape)[:,:,0]
        fitted=np.exp(Basis(knots(shape),*shape,0).jets(coeff)[:,0,0])
        working=np.max(abs(w/fitted[None,:,None]-1))
        fine=(43,47);ufs=np.unique(np.r_[self.t,(np.arange(43)+.643)/43])
        v,blo,bhi=self.inspect(charts,ufs,fine,.273)
        f=np.exp(Basis(knots(fine,.273),*shape,0).jets(coeff)[:,0,0])
        held=np.max(abs(v/f[None,:,None]-1))
        original_data=np.load(p/'complete-three-eighths-torus-after-actual-compact-world-and-density-steps.npz')
        if len(original_data['knots'])<2:raise ArithmeticError('invalid parent')
        np.savez_compressed(out/'complete-harmonic-clock-and-fitted-positive-common-density-on-the-focally-corrected-actual-torus.npz',
            chart_int=I,chart_denominator=dur,times=self.t,reference_inverse_hodge=np.linalg.inv(self.w.f.H),log_controls=coeff,
            endpoint_comparison_labels=evaluated(self.marks,charts[0])[0],terminal_raw_labels=end,
            true_hodge_and_mesh_stats=stats,old_signed=baseline,new_signed=motion,
            work_lo=lo,work_hi=hi,independent_lo=blo,independent_hi=bhi)
        return dict(field_time_knots=len(C),phase_hodge_min=stats[:,:4].min(0).tolist(),
            phase_hodge_max=stats[:,:4].max(0).tolist(),raw_harmonic_min_jac=float(stats[:,4].min()),
            max_harmonic_residual=float(stats[:,5].max()),raw_lipschitz_max=L,alpha=alpha,
            global_dyadic_lipschitz_num=actual,lipschitz_denominator=dur,endpoint_signed=motion.tolist(),
            old_signed=baseline.tolist(),coarse_size=[len(ts),np.prod(shape)],held_size=[len(ufs),np.prod(fine)],
            working_peak=float(working),held_peak=float(held),
            work_best_scalar_pointwise=float(np.max((hi-lo)/(hi+lo))),
            independent_best_scalar_pointwise=float(np.max((bhi-blo)/(bhi+blo))))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    r=Complete(p).solve(p,out)
    report(out,'new-global-harmonic-clock-on-the-terminally-corrected-torus-and-its-real-endpoint-motions.json',r)
    print('complete harmonic material coordinates and endpoint motion of the corrected torus',r,flush=True)


if __name__=='__main__':main()
