"""Fix the true dense endpoint witnesses while changing the full canonical material map on the signed curvature-restored world images."""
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
from inverse_actual_world import InverseHarmonicWorld
from shared_covector import signed

def replay(z,t,layers,b,ac):
    J=np.tile(np.eye(2),(len(z),1,1))
    for scale,C in layers:z,J=increment(z,J,t,C,b,ac,scale)
    return z,J

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    inp=np.load(prev/'signed-measure-curvature-restored-physical-controls.npz');T,C=inp['times'],inp['coefficients']
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev);ref=None;cache={}
    fixed=np.load(prev/'actual-endpoint-labels-for-the-two-rotation-components.npz')['canonical']
    rec=json.loads((prev/'frozen-two-signed-dense-endpoint-measures.json').read_text())
    use=np.unique(np.concatenate([np.array(r['labels'])[np.array(r['weights'])>0] for r in rec]))
    ac=Anchors(fixed[use]);b=Fourier(5);k=b.size;cert=ChartCertificate(ac,b)
    wt=np.unique(np.r_[np.linspace(0,1,27),(np.arange(19)+.311)/19]);sh=(95,107);nt=15
    def world(t):
        nonlocal ref
        if float(t) not in cache:
            p,ref=inputs(fam,interp(t,base['times'],base['coeff']),t,sh,(9,11),fixed,float(inp['reference_cap']),ref)
            cache[float(t)]=InverseHarmonicWorld(p,interp(t,T,C))
        return cache[float(t)]
    world(0.)
    marks_before=np.array(signed(world(0.).jets(fixed)[0,0],world(1.).jets(fixed)[0,0],rec))/(float(inp['reference_cap'])*float(inp['diameter_scale']))
    print('actual fixed endpoint supports and inherited physical distances',len(use),str(ac.rq),marks_before,flush=True)
    if marks_before.min()<.30:raise ArithmeticError('restored endpoint witnesses do not reproduce the saved images')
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
    before=value(ht,held,[]);after=value(ht,held,layers);old,H0=price_all(before);new,H=price_all(after)
    fixed_error=0.;Jac=np.inf
    for t in ht:
        _,J=replay(held,t,layers,b,ac);Jac=min(Jac,np.linalg.det(J).min())
        if t in (0.,1.):
            z,J=replay(ac.z,t,layers,b,ac);fixed_error=max(fixed_error,abs((z-ac.z+.5)%1-.5).max())
    report=dict(initial=old,final=new,working_start=F0,held_time=len(ht),held_points=len(held),knots=nt,modes=k,minimum_composed_chart_det=Jac,
                minimum_harmonic_grid_det=min(w.grid_determinant for w in cache.values()),witness=marks_before.tolist(),
                witness_reproduction=fixed_error,zero_value_residual=max([0.]+[abs(v[[0,-1]]@P.T).max() for _,v in layers]),history=logs)
    np.savez_compressed(out/'positive-witness-fixed-material-map-after-actual-curvature-restoration.npz',steps=[s for s,c in layers],controls=np.array([c for s,c in layers]),anchors=ac.z,frequencies=b.wave,held=held,target=H)
    (out/'the-actual-new-canonical-common-tensor-and-endpoint-motions.json').write_text(json.dumps(report,default=lambda x:x.item()))
    print('complete returned torus after changing both material coordinates',{k:v for k,v in report.items() if k!='history'},flush=True)
if __name__=='__main__':main()
