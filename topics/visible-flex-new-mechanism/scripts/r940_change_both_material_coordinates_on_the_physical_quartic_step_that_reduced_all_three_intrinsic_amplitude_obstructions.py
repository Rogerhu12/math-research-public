"""Constrain both signed material measures on the real one-eighth normal step while retaining its three changed intrinsic amplitudes."""
from pathlib import Path
import json
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack
from fixed_mark_charts import Anchors,ChartCertificate,basis_fields,increment,clock
from common_projectors import Chords
from complete_primal import price_all
from anchored_common import candidates,price
from covector_rows import Fourier
from covector_world import material
from class_reserve import interp
from density_mob import Family
from normal_density import inputs
from harmonic_world import grid

from covector_world import World
from signed_world import ReturnedWorld
from return_jets import Retract,PeriodAreaReturn,jet
from scipy.ndimage import spline_filter
import geometry as E


class ModeWorld:
    def __init__(self,old,t,b,anchors,layers,first,mode):
        self.base=ReturnedWorld(old,t,b,anchors,layers,first)
        self.h=sum(a*mode[j] for j,a in clock(t,len(mode)))
        shape=(69,77); z=material(shape,0.)
        W=self.base.fields(z); _,V=self.base.old_displacement(z,self.h)
        self.op=PeriodAreaReturn(W,V,old.form.b,old.scale,shape)
        self.c,self.return_error,_=self.op.return_to_target(W+.125*self.op.V,old.form.b,old.scale)
        self.sh=(85,95)
        eye=self.actual(material(self.sh,0.))[:,0].reshape(*self.sh,3)
        self.smooth=np.stack([spline_filter(eye[:,:,i],order=5,mode='grid-wrap') for i in range(3)],axis=2).reshape(-1,3)
        self.oracle=False

    def actual(self,z):
        w=self.base; Y=w.fields(z); _,V=w.old_displacement(z,self.h)
        _,extra=Retract(Y,w.old.form.b,w.old.scale).apply(np.zeros(6),self.op.cdir[:,None])
        return Retract(Y+.125*(V+extra[0]),w.old.form.b,w.old.scale).apply(self.c)

    def jets(self,z):
        if self.oracle:return jet(self.actual(z))
        return jet(E.Basis(z,*self.sh,2).jets(self.smooth))

    def gram(self,z,J):
        W=self.actual(z) if self.oracle else E.Basis(z,*self.sh,1).jets(self.smooth)
        T=J.swapaxes(1,2)@W[:,1:3]
        return T@T.swapaxes(1,2)

from shared_covector import signed

def replay(z,t,layers,b,ac):
    z,J=replay.world(t).base.chart(z)
    for scale,C in layers:z,J=increment(z,J,t,C,b,ac,scale)
    return z,J

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev);ref=[None,None];cache={}
    cap=float(base['diameter_cap'])
    chart=np.load(prev/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz')
    oldlayers=list(zip(chart['steps'],chart['coefficients']));ac=Anchors(chart['anchors']);base_b=Fourier(4)
    first=np.load(prev/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz')['coefficients']
    mode=np.load(prev/'quartic-world-step-against-the-three-physical-endpoint-obstructions.npz')['coefficients']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    fixed=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    b=Fourier(5);k=b.size;cert=ChartCertificate(ac,b);nt=15
    wt=np.unique(np.r_[np.linspace(0,1,27),(np.arange(19)+.311)/19])
    def world(t):
        if float(t) not in cache:
            old=World(fam,t,interp(t,base['times'],base['coeff']),*ref)
            if ref[0] is None:ref[:]=[old.ref_H,old.ref_area]
            cache[float(t)]=ModeWorld(old,t,base_b,ac,oldlayers,first,mode)
        return cache[float(t)]
    replay.world=world
    ends=[]
    for t in (0.,1.):
        w=world(t);zz,J=w.base.chart(fixed);ends.append(w.actual(zz)[:,0])
    marks_before=np.array(signed(*ends,rec))/cap
    if abs(marks_before[0]-.3350984813)>1e-7:raise ArithmeticError(('fixed actual weighted marks disagree',marks_before))
    print('unchanged two O3 witnesses of the real three-mode-decreasing one-eighth physical step',marks_before,flush=True)
    # The exact defining maps still use the true zero-at-point cardinal correction.
    # In the linear optimizer, additionally annihilate the value of each uncorrected endpoint Fourier field.
    # This keeps that correction roundoff-small and frees the entire neighborhood from steep data bumps.
    P=basis_fields(ac.z,b)[0];Eq=np.zeros((4*len(P),nt*2*k))
    for i,j in enumerate((0,1,2*nt-2,2*nt-1)):
        Eq[i*len(P):(i+1)*len(P),j*k:(j+1)*k]=P
    Eq=csr_matrix(Eq)
    pts=np.vstack([material((37,43),.374),ac.extra_points(.437,7)])
    layers=[];logs=[];ch=Chords(14);trust=.006
    def value(times,points,layers):
        G=[]
        for t in times:
            zz,j=replay(points,t,layers,b,ac);G.append(world(t).gram(zz,j))
        return np.array(G)
    G=value(wt,pts,layers)
    F0=price(candidates(ch,G))
    for it in range(12):
        rows=candidates(ch,G);R=price(rows);pieces=[];bounds=[];checks=[]
        for val,phase,v,weight,_ in rows:
            ids=np.argsort(-val)[:min(520,len(val))];A=np.zeros((len(ids),nt*2*k))
            den=sum(weight[ids,l]*np.einsum('pa,pab,pb->p',v[ids,l],G[phase[ids,l],ids],v[ids,l]) for l in (2,3))
            for h,t in enumerate(wt):
                for l in range(4):
                    sub=np.flatnonzero((phase[ids,l]==h)&(weight[ids,l]>1e-12))
                    if len(sub)==0:continue
                    targets=ids[sub];zz,J=replay(pts[targets],t,layers,b,ac)
                    e=np.einsum('pab,pb->pa',J,v[targets,l]);Z=world(t).jets(zz)
                    tang=np.stack([Z[1,0],Z[0,1]],1);H=np.stack([2*Z[2,0],Z[1,1],Z[1,1],2*Z[0,2]],1).reshape(-1,2,2,3)
                    ray=np.einsum('pa,pai->pi',e,tang)
                    pos=np.einsum('pa,pabi,pi->pb',e,H,ray);der=np.einsum('pi,pbi->pb',ray,tang)
                    fac=weight[targets,l]/den[sub]
                    if l>=2:fac*=-val[targets]
                    for node,coeff in clock(t,nt):
                        phi,dphi=basis_fields(zz,b,ac if node in (0,nt-1) else None)
                        vphi=np.einsum('pa,pak->pk',e,dphi)
                        r=2*(pos[:,:,None]*phi[:,None]+der[:,:,None]*vphi[:,None])
                        A[sub,node*2*k:(node+1)*2*k]+=r.reshape(len(sub),2*k)*(coeff*fac[:,None])
            checks.append((ids[0],phase[ids[0]],v[ids[0]],weight[ids[0]],A[0]))
            pieces.append(csr_matrix(A));bounds.extend(R-val[ids])
        M=vstack(pieces);n=M.shape[1]
        r=linprog(np.r_[np.zeros(n),1.],A_ub=hstack([M,-np.ones((M.shape[0],1))]),b_ub=bounds,
            A_eq=hstack([Eq,csr_matrix((Eq.shape[0],1))]),b_eq=np.zeros(Eq.shape[0]),bounds=[(-trust,trust)]*n+[(-1.,0.)],method='highs')
        if not r.success:raise ArithmeticError(r.message)
        d=r.x[:-1].reshape(nt,2,k);L=cert.bound(d)
        if not L:break
        err=[]
        for i,ii,v,w,row in checks:
            def f(a):
                y=[]
                for j in range(4):
                    t=wt[ii[j]];zz,J=replay(pts[i:i+1],t,layers,b,ac);zz,J=increment(zz,J,t,d,b,ac,a)
                    g=world(t).gram(zz,J)[0];y.append(w[j]*(v[j]@g@v[j]))
                return sum(y[:2])/sum(y[2:])
            ep=1e-5;err.append(abs((f(ep)-f(-ep))/(2*ep)-row@d.ravel()))
        if max(err)>4e-6:raise ArithmeticError('inverse-world physical two-jet derivative '+str(err))
        scale=2.**min(0,int(np.floor(np.log2(.80/float(L)))));got=[];accepted=False
        for a in scale*np.array([1.,.5,.25,.125,.0625,.03125]):
            a=float(a);assert Q.from_float(a)*L<1
            next_layers=layers+[(a,d)]
            gg=value(wt,pts,next_layers);x=price(candidates(ch,gg));got.append([a,x])
            if x<R-1e-6:
                G=gg;layers=next_layers;accepted=True;break
        logs.append(dict(i=it,start=R,predicted=r.fun,degree_bound=float(L)*(1+1e-13),fd=err,trials=got,accepted=accepted))
        print('canonical witness-fixed material update',logs[-1],flush=True)
        trust=min(.012,trust*1.12) if accepted else trust*.49
        if trust<.00015:break
    ht=np.unique(np.r_[wt,(np.arange(61)+.671)/61]);held=np.vstack([material((57,65),.512),ac.extra_points(.347,9)])
    th=np.load(prev/'signed-mode-world-tensor-1.npz')
    wt0=th['times'];pts0=th['material'];alltimes=np.unique(np.r_[ht,wt0])
    for t in alltimes:world(t).oracle=True
    old_table,H0=price_all(value(wt0,pts0,[]),16); same_new,H1=price_all(value(wt0,pts0,layers),16)
    if abs(old_table['whole_table_primal_epsilon']-.47153460515729106)>1e-7:
        raise ArithmeticError(('reproduction of the true one-eighth physical world and chart',old_table))
    before=value(ht,held,[]);after=value(ht,held,layers);old,H0=price_all(before);new,H=price_all(after)
    print('direct comparison on exactly the prior 83-phase 2741-site true world table',old_table,same_new,flush=True)
    fixed_error=0.;Jac=np.inf
    for t in ht:
        _,J=replay(held,t,layers,b,ac);Jac=min(Jac,np.linalg.det(J).min())
        if t in (0.,1.):
            z,J=replay(ac.z,t,layers,b,ac);fixed_error=max(fixed_error,abs((z-ac.z+.5)%1-.5).max())
    report=dict(initial=old,final=new,working_start=F0,held_time=len(ht),held_points=len(held),knots=nt,modes=k,minimum_composed_chart_det=Jac,
                same_parent_table=old_table,same_revised_table=same_new,return_residual=max(abs(w.return_error).max() for w in cache.values()),witness=marks_before.tolist(),
                witness_reproduction=fixed_error,zero_value_residual=max([0.]+[abs(v[[0,-1]]@P.T).max() for _,v in layers]),history=logs)
    np.savez_compressed(out/'positive-material-map-after-the-returned-three-mode-physical-step.npz',steps=[s for s,c in layers],controls=np.array([c for s,c in layers]),anchors=ac.z,frequencies=b.wave,held=held,target=H)
    (out/'the-three-mode-physical-world-with-an-improved-registered-full-tensor.json').write_text(json.dumps(report,default=lambda x:x.item()))
    print('complete returned torus after changing both material coordinates',{k:v for k,v in report.items() if k!='history'},flush=True)
if __name__=='__main__':main()
