"""Independently check all seven accepted secant corrections, true bound budgets, and the corrected torus contact and metric extrema on new phases and finer grids."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from geometry import Basis
from saturated_two_endpoint_world import World, secant_jets, mix
from repair_terminal_focal import Repair,bump,time_weight
from canonical_joint_normal import at_coeff,material,report
from coordinate_accepted_torus import contact


class Audit:
    def __init__(self,p):
        self.base=Repair(p);w=self.base
        self.patch=np.load(p/'physical-terminal-focal-patch-for-the-eight-step-torus.npz')
        f=np.load(p/'two-ended-saturated-convex-material-secant-torus-physical-controls.npz')
        self.target=np.load(p/'full-three-component-positive-comparison-tensor-on-the-corrected-eight-step-torus.npz')
        self.t=f['time_knots'];self.c=f['coefficients'];self.shape=f['spatial_shape'];self.a=f['anchor_labels'];self.r=float(Fraction(263486453,10**9))
        self.pad=self.patch['coefficients'][:,None]*self.patch['normals']
        old=f['training_times'];bank=np.load(p/'actual-new-eight-step-torus-missed-feet-and-measured-extrema.npz')['data']
        self.times=np.unique(np.r_[np.linspace(0,1,11),old,(np.arange(91)+.371)/91,bank[np.argsort(bank[:,1])[-10:],0]])
        self.extra=np.unique(np.vstack((bank[:,4:6],bank[:,6:8],bank[:,8:10],bank[:,10:12],w.bad)),axis=0)
        ctable=np.rint(self.c*2.**40).astype(np.int64)
        if not np.array_equal(self.c,ctable/2.**40) or ctable.min()<0:raise ArithmeticError('stored control identity')
        self.bounds=[int(ctable[i].sum(axis=1).max()) for i in range(len(self.t))]
        if not(self.bounds[0]*1000<=3*2**40 and self.bounds[-1]*2000<=9*2**40 and max(self.bounds)<2**40):
            raise ArithmeticError('positive convex hull and displacement budgets')
        self.cache=self.chart(self.a)
        self.curvproof=True

    def chart(self,z):
        return self.base.f.charts(z),bump(z,self.patch['centers'],self.patch['widths'])@self.pad

    def original(self,t,q):
        C,P=q
        return self.base.frame(t,C)+time_weight(t)*P

    def sample(self,ts,shape,shift):
        z=material(shape,shift);allz=[*z]
        from scipy.spatial import cKDTree
        tree=cKDTree(z%1.,boxsize=1.)
        added=[]
        for x in self.extra:
            if tree.query(x%1.)[0]<=2e-6:continue
            if all(np.linalg.norm((x-y+.5)%1.-.5)>2e-6 for y in added):added.append(x)
        z=np.vstack((z,added));rows=[]
        n=len(z);wp=self.chart(z)
        chart=Basis(z,*self.base.ctr_shape,1);B=[u.toarray() for u in Basis(z,*self.shape,2).b]
        for i,t in enumerate(ts):
            O=self.original(t,wp);A=self.original(t,self.cache)[:,0];c=at_coeff(t,self.t,self.c)
            W=mix(O,secant_jets(O,A),B,c);Q=World.target_at(self,t,z,chart)
            S=Q@W[:,1:3];ev=np.linalg.eigvalsh(S@S.transpose(0,2,1))
            f,pr,v=contact(W,self.r);m=int(np.argmax(f));j=int(np.argmax(v));a,b,sg=pr[j]
            k,l=np.unravel_index(np.argmax(abs(ev-1)),ev.shape)
            rows.append([float(t),float(f[m]),float(v[j]),float(abs(ev[k,l]-1)),*z[m],*z[a],*z[b],*z[k],int(sg),int(l)])
            if (i+1)%50==0:print('independent two-end physical scope and observed maxima',n,i+1,np.max(np.array(rows)[:,1:4],axis=0),flush=True)
        return np.array(rows)

    def solve(self,out):
        coarse=self.sample(self.times,(67,77),.2861)
        idx=np.unique(np.concatenate([np.argsort(coarse[:,i])[-4:] for i in [1,2,3]]))
        fine=self.sample(coarse[idx,0],(139,151),.533);total=np.vstack((coarse,fine))
        y=np.array(self.bounds)/2.**40
        b1=(self.bounds[0]+self.bounds[-1])/2.**40
        cap=2.634864521179
        return_obj=dict(times=len(coarse),fine_times=len(fine),fine_grid=[139,151],
              normalized_worst=total[:,1:4].max(axis=0).tolist(),
              actual_witness_rows=[total[np.argmax(total[:,i])].tolist() for i in (1,2,3)],
              exact_weight_integer_bounds=self.bounds,integer_denominator=2**40,initial_diameter_upper=cap,
              uniform_displacements=[float(y[0]),float(y[-1])],
              signed_lower=[.3032418-b1/2.63483209,.4666755-b1/2.63483209],
              unmarked_lower=.084014-b1)
        np.savez_compressed(out/'two-free-physical-endpoints-independent-full-metric-and-contact-feet.npz',all_fields=total)
        return return_obj


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ans=Audit(p).solve(out)
    report(out,'two-freely-moved-physical-endpoints-after-seven-convex-secant-corrections.json',ans)
    print('complete true held geometry and common tensor on the moved endpoint torus',ans,flush=True)


if __name__=='__main__':main()
