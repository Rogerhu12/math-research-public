"""Fit the complete periodic normal fields and one freely changing density on the entire torus."""
from pathlib import Path
import json
import numpy as np
from scipy.fft import dct,idct
from scipy.sparse.linalg import LinearOperator,lsmr
from canonical_joint_normal import CanonicalWorld,material,SH,Station,NormalResponse,GeometryConstraints,invariants,as_coeff,report
from normal_loads import WorldJetLoad,contact_load,invariant_load,endpoint_loads


class SimultaneousResponse:
    def __init__(self,responses,log_density,focus):
        self.ops=responses;self.shape=log_density.shape
        self.nt=len(responses)
        delta=log_density-.5*(log_density.min(0)+log_density.max(0))
        width=max(1e-5,float(abs(delta).max()))
        self.weight=np.sqrt(1+9*(abs(delta)/width)**focus)
        self.unit=self.weight/np.sqrt((self.weight**2).sum(0))
        self.spatial=np.array([(1+(o.ky**2).sum(-1)/15.)**-1.65 for o in responses])
        self.temporal=(1+(np.arange(self.nt)/5.)**2)**-.6
        self.centred=lambda y:y-self.unit*(self.unit*y).sum(0)
        self.base=self.centred(self.weight*log_density)
        n=log_density.size;self.op=LinearOperator((n,n),matvec=self.forward,rmatvec=self.adjoint,dtype=float)

    def time(self,v):
        return idct(self.temporal[:,None,None]*dct(v,axis=0,norm='ortho'),axis=0,norm='ortho')

    def space(self,v):
        return np.fft.ifft2(self.spatial*np.fft.fft2(v,axes=(1,2)),axes=(1,2)).real

    def smooth(self,v):return self.space(self.time(v.reshape(self.shape)))

    def forward(self,v):
        h=self.smooth(v)
        d=np.array([o.apply(x) for o,x in zip(self.ops,h)])
        return self.centred(self.weight*d).ravel()

    def adjoint(self,v):
        y=self.weight*self.centred(v.reshape(self.shape))
        g=np.array([o.adjoint(p) for o,p in zip(self.ops,y)])
        return self.time(self.space(g)).ravel()


def ordered_subsets(g):
    a=len(g.ix);b=len(g.i)
    out=[]
    for offset,values,count in ((0,g.values[:a],14),(a,g.values[a:a+b],14),(a+b,g.diameter,4)):
        # Keep the maxima of each type and their independent neighboring contacts.
        ids=np.flatnonzero(values>=.94)
        out.extend(offset+ids[np.argsort(values[ids])[-count:]])
    return np.array(out,int)


def main():
    previous=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    key=json.loads(Path('canonical_world_selection.json').read_text())['source']
    world=CanonicalWorld(previous,key);cap=world.cap*world.lam
    bank=np.load(previous/'canonical-normal-density-physical-shape-directions.npz')
    if str(bank['source'])!=key:raise ValueError('wrong physical parent')
    ts=bank['time'];raw=bank['base_six'];z=material(SH,0.)
    mark=world.labels;ends=[world.jets(t,mark)[:,0] for t in (0.,1.)]
    signed=endpoint_loads(*ends,world.rec)
    station=[];density=[];records=[];rng=np.random.default_rng(66048)
    for jt,(t,W) in enumerate(zip(ts,raw)):
        _,o=invariants(W,SH);R=NormalResponse(W.reshape(*SH,6,3),np.linalg.inv(o.H),o.D)
        cart=Station(world,t)
        actual=WorldJetLoad(R,cart.Z,1)
        extra=[actual.pull(load) for load in invariant_load(cart.W,cart.harmonic,cart.shape)]
        probes=material((71,79),.291)
        gp=GeometryConstraints(world.jets(t,probes),cap/10,cap if jt==0 else None,90)
        selected=ordered_subsets(gp);sampler=WorldJetLoad(R,probes)
        extra.extend(sampler.pull(contact_load(gp,j)) for j in selected)
        if jt in (0,len(ts)-1):
            ev=WorldJetLoad(R,mark,0)
            extra.extend(ev.pull(load) for load in signed[int(jt!=0)])
        # Verify the spline transpose, both shape invariants, physical curvature,
        # ordered chords, and diameter against the independent forward derivatives.
        from return_jets import variation
        from geometry import Basis
        h=R.project(rng.normal(size=SH));raw_v=R.apply(h,True)[1];coeff=as_coeff(raw_v)
        gc=gp.column(Basis(probes,*SH).jets(coeff))[selected]
        inv=variation(cart.harmonic,Basis(cart.Z,*SH).jets(coeff),cart.shape)
        tested=np.r_[inv,gc]
        if jt in (0,len(ts)-1):
            vv=Basis(mark,*SH,0).jets(coeff)
            tested=np.r_[tested,[np.sum(load*vv) for load in signed[int(jt!=0)]]]
        calc=np.array([(u*h).sum() for u in extra])
        mismatch=float(np.max(abs(tested-calc)/np.maximum(1.,abs(tested))))
        if mismatch>2e-7:raise ArithmeticError(('actual normal constraint cotangents',t,mismatch))
        R.set_constraints(extra);station.append(R);density.append(np.log(R.rho))
        records.append(dict(t=float(t),rank=R.rank,constraints=len(extra)+3,adjoint=mismatch,
                            baseline_focal=gp.max_curvature,baseline_ball=gp.full_sampled_chord_upper))
        print('actual full normal variations constrained at period area motion and contact directions',records[-1],flush=True)
    fields=[];summary=[];logd=np.array(density)
    for focus,damping,maxiter in ((2,.075,95),(8,.045,145)):
        op=SimultaneousResponse(station,logd,focus)
        v=rng.normal(size=logd.size);p=rng.normal(size=logd.size)
        left=v@op.adjoint(p);right=p@op.forward(v)
        err=abs(left-right)/(1+abs(left)+abs(right))
        if err>3e-10:raise ArithmeticError(('complete spacetime normal adjoint',err))
        sol=lsmr(op.op,-op.base.ravel(),damp=damping,maxiter=maxiter,atol=5e-5,btol=5e-5)
        hs=op.smooth(sol[0]);Y=[];dg=[];cviol=[]
        for r,h in zip(station,hs):
            projected=r.project(h);dr,V,deriv,G=r.apply(h,True)
            Y.append(V);dg.append(dr)
            cviol.append(float(abs(r.proj@projected.ravel()).max()))
        Y=np.array(Y);dg=np.array(dg)
        radial_before=np.ptp(logd,axis=0).max()
        fraction=.035/max(1e-12,np.linalg.norm(Y,axis=-1).max())
        fields.append(np.array([as_coeff(x*fraction) for x in Y]))
        final=logd+fraction*dg
        stats=dict(focus=focus,damping=damping,iterations=int(sol[2]),stop=int(sol[1]),
                   first_max_density_range=float(radial_before),linearized_scaled_range=float(np.ptp(final,axis=0).max()),
                   unconstrained_scale=float(fraction),max_world_increment=.035,whole_adjoint=float(err),
                   projected_constraint_residual=max(cviol),weighted_original_RMS=float(np.sqrt(np.mean(op.base**2))),
                   weighted_linear_RMS=float(np.sqrt(np.mean((op.base.ravel()+fraction*op.forward(sol[0]))**2))))
        summary.append(stats);print('complete constrained simultaneous-density normal field from all spatial degrees',stats,flush=True)
        np.savez_compressed(out/'complete-simultaneous-density-normal-world-steps.npz',source=key,time=ts,coeff=fields)
        report(out,'complete-simultaneous-density-normal-world-steps.json',dict(source=key,phases=records,results=summary,
                    physical_dimensions=logd.size,common_material_density_dimensions=logd[0].size))


if __name__=='__main__':main()
