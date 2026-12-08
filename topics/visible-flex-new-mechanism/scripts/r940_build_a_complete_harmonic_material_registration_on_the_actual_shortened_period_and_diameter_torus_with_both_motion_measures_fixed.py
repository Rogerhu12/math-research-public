"""Construct a label-preserving global material map directly from the actual short physical world's harmonic lifts."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from material_parent import RetainedFamily
from local_world import PhysicalBumpStation,PeriodicBumps
from released_rows import ReleasedStation
from return_jets import Retract
from covector_world import material
from complete_primal import price_all
from harmonic_world import wrapcoef,pull
from local_monotone import LocalCardinal
from fixed_mark_charts import Anchors
from shared_covector import signed
import exact_periods as hp
import geometry as geom


class ShortWorld:
    def __init__(self,p):
        model=json.loads((p/'shortened-released-period-physical-line-search.json').read_text())
        self.index=next(i for i,x in enumerate(model['held']) if abs(x['step']-1/16)<1e-15)
        self.row=model['held'][self.index];self.step=self.row['step'];self.cap=self.row['D0_cap']
        if max(self.row['focal'],self.row['ball'])>=1 or min(self.row['signed'])<=.3:
            raise ArithmeticError('reference physical geometry or motion fails')
        self.fam=RetainedFamily(p,json.loads(Path('selected_primal_parent.json').read_text()))
        src=np.load(p/'accepted-linear-model-of-released-periods-and-diameter.npz')
        self.C,self.beta,self.centers,self.rates,self.ref=(src[k] for k in ('C','beta','centers','rates','reference'))
        self.shape=(75,83);self.mesh=material(self.shape,0.);self.cache={};self.return_error=0.

    def get(self,t):
        if t not in self.cache:
            base=self.fam.station(t);w=PeriodicBumps(base.chart(self.centers)[0],self.rates)
            st=ReleasedStation(PhysicalBumpStation(base,t,w,self.fam.anchor,len(self.C),lambda z,unused:base.chart(z),self.shape),self.ref)
            W,V=st.shared.direction(self.mesh,self.C,self.beta)
            a,info=st.shared.correction(W,V,self.beta,self.step)
            self.return_error=max(self.return_error,info['residual']);self.cache[t]=(base,st,a)
        return self.cache[t]

    def field(self,t,z):
        base,st,a=self.get(t);q,J=base.chart(z);W,V=st.shared.direction(q,self.C,self.beta)
        Y=Retract(W+self.step*V,st.shared.b,st.shared.scale).apply(a)
        return Y[:,0],J.swapaxes(1,2)@Y[:,1:3]


def fit(local,z,displacements,endpoint,previous_x=None):
    sample=z if previous_x is None else np.column_stack(((z[:,0]+previous_x)%1,z[:,1]))
    P=local.tables(sample,False,False)[0]
    normal=(P.T@P).toarray()+.003*np.eye(local.n)
    fac=cho_factor(normal);v=cho_solve(fac,P.T@displacements)
    if endpoint:
        A=local.anchor_matrix.toarray();y=cho_solve(fac,A.T);S=A@y
        v-=y@np.linalg.lstsq(S,A@v,rcond=2e-13)[0]
    return v


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    world=ShortWorld(p);shape=(65,73);zg=material(shape,0.);train=material((47,53),.469)
    nt=23;ts=np.linspace(0,1,nt);anchors=Anchors(world.fam.fixed);local=LocalCardinal((19,21),anchors)
    original=None;shifts=[];C=np.zeros((nt,2,local.nx,local.ny));harm=[]
    for j,t in enumerate(ts):
        _,T=world.field(t,zg);o=hp.Periods(T.reshape(*shape,2,3))
        delta=wrapcoef(o.U.reshape(-1,2)-zg,*shape)
        if original is None:original=delta.copy()
        base_z=train+geom.Basis(train,*shape,0).jets(original)[:,0]
        x,DU=pull(delta,base_z);desired=x-train
        if j==0 and abs(desired).max()>5e-9:raise ArithmeticError('initial harmonic gauge does not reproduce its own material')
        if j:
            cx=fit(local,train,desired[:,0],j+1==nt)
            P=local.tables(train,j+1==nt,False)[0]
            cy=fit(local,train,desired[:,1],j+1==nt,P@cx)
            C[j,0]=cx.reshape(local.nx,local.ny);C[j,1]=cy.reshape(local.nx,local.ny)
        shifts.append(abs(desired).max());harm.append([*o.H[0],o.H[1,1],o.density.mean(),np.linalg.det(DU).min()])
    slopes=local.slope_floor(C);minimum=min(map(float,slopes))
    hmax=1. if minimum>=0 else min(1.,-.95/minimum)
    factors=np.array([0.,.125,.375,.70,1.])*hmax
    positive=[list(map(str,local.certify(C,float(h)))) for h in factors]
    np.savez_compressed(out/'anchored-harmonic-shear-of-the-one-sixteenth-physical-world.npz',coeff=C,knots=ts,
                        sites=world.fam.fixed,control_shape=[local.nx,local.ny],harmonic=harm,step=factors)
    print('whole-time exact two-shear lower factors for the new world',positive,'full-harmonic-displacement',max(shifts),flush=True)
    # The held evaluation includes the saved table and new material and time nodes.
    saved=np.load(p/f'shortened-free-period-physical-candidate-{world.index}.npz')
    ts0,sites,H0=saved['time'],saved['sites'],saved['tensor'];Q=np.linalg.inv(np.linalg.cholesky(H0))
    times=np.unique(np.r_[ts0,(np.arange(27)+.273)/27]);sites=np.vstack([sites,material((29,31),.643),anchors.extra_points(.391,6)])
    eye=np.broadcast_to(np.eye(2),(len(sites),2,2));G=[[] for _ in factors];ends=[[] for _ in factors]
    replay=0.;same_mark=0.
    for jt,t in enumerate(times):
        for j,h in enumerate(factors):
            mapped,J=local.apply(sites,eye,C,t,h);_,T=world.field(t,mapped)
            V=J.swapaxes(1,2)@T;now=V@V.swapaxes(1,2);G[j].append(now)
            if j==0 and t in ts0:
                ew=np.linalg.eigvalsh(Q@now[:len(Q)]@Q.swapaxes(1,2));replay=max(replay,ew.max()-1,1-ew.min())
            if t in (0.,1.):
                z,_=local.apply(world.fam.fixed,np.broadcast_to(np.eye(2),(len(world.fam.fixed),2,2)),C,t,h)
                same_mark=max(same_mark,abs((z-world.fam.fixed+.5)%1-.5).max());ends[j].append(world.field(t,z)[0])
        if (jt+1)%24==0:print('full nonlinear registered world under the harmonic material corrections',jt+1,len(times),flush=True)
    if abs(replay-world.row['tensor']['whole_table_primal_epsilon'])>3e-8:raise ArithmeticError(('physical archive and its own held tensor',replay))
    result=[]
    for j,h in enumerate(factors):
        val,H=price_all(np.array(G[j]),20)
        m=np.array(signed(*ends[j],world.fam.record))/world.cap
        if max(abs(m-world.row['signed']))>3e-8 or same_mark>2e-10:raise ArithmeticError('physical endpoint identity changed')
        row=dict(fraction=h,physical_step=world.step,certified_degree_factors=positive[j],signed=m.tolist(),full_tensor=val,
                 held=[len(times),len(sites)],initial_diameter_bound=world.cap,same_geometry=[world.row['focal'],world.row['ball']],
                 maximum_true_return_residual=world.return_error,maximum_anchor_displacement=same_mark)
        result.append(row);print('harmonic registration on the physical one-sixteenth step',row,flush=True)
        np.savez_compressed(out/f'harmonic-short-step-tensor-{j}.npz',time=times,sites=sites,target=H)
        (out/'all-positive-harmonic-short-step-material-comparisons.json').write_text(json.dumps(result,default=lambda v:v.item()))


if __name__=='__main__':main()
