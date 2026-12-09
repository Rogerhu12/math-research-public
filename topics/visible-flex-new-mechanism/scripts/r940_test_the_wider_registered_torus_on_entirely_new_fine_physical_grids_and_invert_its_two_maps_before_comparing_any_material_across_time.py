"""Check the wider two-ended physical torus and its protected material chart on new times and increasingly fine material grids, saving the actual active directions and pointwise metric conflicts."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from geometry import Basis
from repair_terminal_focal import Repair
from canonical_joint_normal import material,at_coeff,report
from coordinate_accepted_torus import contact
from independent_two_endpoint_physics import Audit
from registered_wide_world import basis,gfield
from saturated_two_endpoint_world import secant_jets,mix
from fractions import Fraction


def pair_radius(G):
    worst=[0.,None]
    for i,g in enumerate(G):
        q=np.linalg.inv(np.linalg.cholesky(g));v=np.linalg.eigvalsh(q@G@q.T)[:,1]
        j=int(np.argmax(v));e=(v[j]-1.)/(v[j]+1.)
        if e>worst[0]:worst=[float(e),[int(i),j]]
    return worst


class Wide(Audit):
    def __init__(self,p):
        super().__init__(p);q=np.load(p/'wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz')
        self.t=q['time_knots'];self.c=q['coefficients'];self.shape=q['spatial_shape']
        self.a=q['anchor_labels'];self.cache=self.chart(self.a)
        reg=np.load(p/'wider-physical-torus-with-a-protected-global-material-clock.npz')
        if not np.array_equal(reg['physical_controls'],self.c):raise ArithmeticError('wrong physical parent in material chart')
        self.coeff=reg['chart'];self.centers=reg['centers'];self.width=reg['widths'];self.ct=reg['times']
        self.gpar=dict(frequencies=self.target['frequencies'],S=self.target['S'],logdensity=self.target['logdensity'],
                       f0=self.base.f.A/(.5*sum(self.base.f.Z)),shape=tuple(self.target['control_shape']))
        old=np.load(p/'two-free-physical-endpoints-independent-full-metric-and-contact-feet.npz')['all_fields']
        self.extra=np.vstack((self.extra,old[:,4:6],old[:,6:8],old[:,8:10],old[:,10:12]))
        self.times=np.unique(np.r_[self.times,(np.arange(32)+.193)/32])
        self.r=float(Fraction(263486453,10**9))

    def atlas(self,t,z,old):
        w=self.base;x=t*len(w.chart);i=min(int(x),len(w.chart)-1);u=x-i;u=u*u*(3-2*u)
        tt=old.jets((1-u)*w.chart[i]+u*w.chart[(i+1)%len(w.chart)])
        y=z+tt[:,0];J=np.eye(2)+tt[:,1:].transpose(0,2,1)
        c=at_coeff(t,self.ct,self.coeff);b,d=basis(y,self.centers,self.width)
        R=np.eye(2)+(d@c).transpose(0,2,1);new=y+b@c
        H,_=gfield(new,self.target['deviation'],self.gpar,False)
        A=R@J;h=A.transpose(0,2,1)@H@A
        return np.linalg.inv(np.linalg.cholesky(h)),A

    def prices(self,t,z,old,wp,B):
        par=self.original(t,wp);an=self.original(t,self.cache)[:,0]
        v=secant_jets(par,an);W=mix(par,v,B,at_coeff(t,self.t,self.c))
        Q,J=self.atlas(t,z,old);T=Q@W[:,1:3];e=np.linalg.eigvalsh(T@T.transpose(0,2,1))
        return W,e,J

    def sample(self,ts,shape,off):
        z=material(shape,off);tree=cKDTree(z%1.,boxsize=1.);extra=[]
        for x in np.unique(self.extra,axis=0):
            if tree.query(x%1.)[0]>2e-6 and all(np.linalg.norm((x-y+.5)%1.-.5)>2e-6 for y in extra):extra.append(x)
        if extra:z=np.vstack((z,extra))
        old=Basis(z,*self.base.ctr_shape,1);wp=self.chart(z);B=[a.toarray() for a in Basis(z,*self.shape,2).b]
        rows=[]
        for i,t in enumerate(ts):
            W,e,_=self.prices(t,z,old,wp,B);f,pr,v=contact(W,self.r)
            m=int(np.argmax(f));j=int(np.argmax(v));a,b,sg=pr[j];k,l=np.unravel_index(np.argmax(abs(e-1)),e.shape)
            rows.append([t,f[m],v[j],abs(e[k,l]-1),*z[m],*z[a],*z[b],*z[k],sg,l])
        return np.array(rows)

    def at_common(self,t,q):
        # q is now the immutable registered material point, so invert both levels to the raw physical coordinates.
        from coordinate_accepted_torus import inverse_map
        c=at_coeff(t,self.ct,self.coeff)
        def pos(x):
            b,d=basis(x,self.centers,self.width)
            return x+b@c,np.eye(2)+(d@c).transpose(0,2,1),None
        y=inverse_map(q,pos);_,R,_=pos(y)
        w=self.base;x=t*len(w.chart);i=min(int(x),len(w.chart)-1);u=x-i;u=u*u*(3-2*u);cc=(1-u)*w.chart[i]+u*w.chart[(i+1)%len(w.chart)]
        def original(x):
            jets=Basis(x,*w.ctr_shape,1).jets(cc)
            return x+jets[:,0],np.eye(2)+jets[:,1:].transpose(0,2,1),None
        z=inverse_map(y,original);_,J,_=original(z)
        W=self.original(t,self.chart(z));anchors=self.original(t,self.cache)[:,0]
        v=secant_jets(W,anchors);B=[a.toarray() for a in Basis(z,*self.shape,2).b]
        W=mix(W,v,B,at_coeff(t,self.t,self.c))
        T=np.linalg.solve((R@J).transpose(0,2,1),W[:,1:3])
        return T@T.transpose(0,2,1)

    def canonical(self,t,z):
        w=self.base;x=t*len(w.chart);j=min(int(x),len(w.chart)-1);u=x-j;u=u*u*(3-2*u)
        old=Basis(z,*w.ctr_shape,0).jets((1-u)*w.chart[j]+u*w.chart[(j+1)%len(w.chart)])
        y=z+old[:,0];b,_=basis(y,self.centers,self.width)
        return y+b@at_coeff(t,self.ct,self.coeff)

    def check(self,out):
        all=self.sample(self.times,(71,83),.414)
        ii=np.unique(np.concatenate([np.argsort(all[:,i])[-5:] for i in (1,2,3)]))
        fine=self.sample(all[ii,0],(143,157),.721);body=np.vstack((all,fine))
        worst=body[np.argsort(body[:,3])[-18:]]
        y=np.unique(np.vstack([self.canonical(t[0],t[10:12][None,:]) for t in worst]),axis=0)
        H=np.array([self.at_common(t,y) for t in self.times])
        actual=[pair_radius(h) for h in H.transpose(1,0,2,3)]
        qt=np.argmax([a[0] for a in actual]);v,ij=actual[qt]
        np.savez_compressed(out/'wide-two-ended-physical-and-registered-torus-after-held-contact-and-metric-exchange.npz',
                            actual=body,common_labels=y,actual_metrics=H,phase=self.times,exact_clock_coefficients=self.coeff)
        return dict(actual_times=len(all),fine_times=len(fine),fine_grid=[143,157],
                peak=body[:,1:4].max(axis=0).tolist(),registered_pair_lower_sampled=v,
                pair_times=self.times[ij].tolist(),registered_label=y[qt].tolist(),selected_labels=len(y),
                worst_true_labels=[body[np.argmax(body[:,i])].tolist() for i in (1,2,3)])


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ans=Wide(p).check(out)
    report(out,'independent-full-physical-and-registered-metric-check-on-the-wider-two-ended-torus.json',ans)
    print('actual wider initial and terminal body under the protected chart on independent materials',ans,flush=True)


if __name__=='__main__':main()
