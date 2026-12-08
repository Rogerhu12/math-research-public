"""Release both material witnesses on the accepted physical worlds and price full registered tensors."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.linalg import eigvalsh
from scipy.spatial.distance import cdist
from scipy.sparse.linalg import splu
from flint import ctx
import r940_build_one_continuous_two_shear_material_movie_through_the_released_torus_endpoint_positions_and_price_its_single_smooth_metric as family
import r940_relabel_the_accepted_released_torus_by_a_globally_invertible_material_map_and_move_both_full_three_dimensional_marker_neighborhoods as anchored

joint=anchored.joint;fit=family.fit
def tr(a):return a.swapaxes(-1,-2)
def read(n):return np.load(next(Path('.').rglob(n)))
def matfun(a,f):
    e,v=np.linalg.eigh(a);return (v*f(e)[...,None,:])@tr(v)
def measure(T):
    return T@tr(T)
def undo(z,t,pars):
    Q,f,g=pars;U=z@Q.T
    for j,c in ((1,g),(0,f)):
        k=1-j;a=2*np.pi*U[:,k]
        U[:,j]-=float(t)*(c[0]+c[1]*np.cos(a)+c[2]*np.sin(a))
    return (U@np.linalg.inv(Q).T)%1
def shape_bases(a,prefix,n):
    return [a[prefix+str(n)+'_'+str(k)] for k in range(4)]
class End:
    def __init__(self,t,model,first,second,saved,raw,m):
        self.t=F(t);self.j=t*24;self.m=m;self.model=model;self.first=first;self.second=second;self.a=saved;self.raw=raw
        self.pars=[model[k] for k in ('unimodular_chart','shear_first','shear_second')]
        self.loc=family.FixedMaterialGuide(m.phase(self.t),model['raw_labels'][self.j,:2])
        self.sites=list(zip(saved['focal_centers'],saved['focal_normals'],saved['focal_tangents']))
        ref=family.chart.grid(99,57,(.339,.163));w=m.geo(self.t,ref)
        w=family.ph.state(m,self.t,(w,np.broadcast_to(np.eye(2),(len(w),2,2)),ref),saved['coef'])['W']
        self.scale=np.sqrt(m.s.area/family.ph.areas(family.correct(w,self.sites,saved['repair_proposal'],self.t)).mean())
    def at(self,z):
        t=self.t;a=self.a;model=self.model
        mapped,J=family.transport(z,t,*self.pars)
        p,ie,_=family.chart.invert(family.ph.linear(self.m.co,t),mapped+family.ph.linear(self.m.origins,t))
        W,_=self.loc.evaluate(p)
        W=family.ph.state(self.m,t,(W,ie,p),a['coef'])['W']
        W=self.scale*family.correct(W,self.sites,a['repair_proposal'],t)
        i=int(t);C=tuple(self.raw[k+str(i)] for k in ('centers','normals','tangents'))
        W+=model['physical_steps'][i]*(family.phys.values(W,C,float(self.raw['width']))@self.raw['coeff'+str(i)])
        first=self.first;k=8*i;fields=shape_bases(first,'world_fields_',k)
        K=len(fields[0]);d=first['raw_world_delta'].reshape(9,K)[k]*float(first['accepted_step'])
        W+=joint.basis(W,fields)@d
        if 'alpha' in self.second:
            s=self.second;f=shape_bases(s,'stage_world_',k)
            cols=np.concatenate((joint.basis(W,f),anchored.ball_basis(W,s['pins'][k])),axis=-1)
            W+=cols@s['physical_coeff'][k]
        return W,J@ie
def phase_choices(X0,G0,X1,G1,n,m,req):
    ind=np.arange(n*m).reshape(n,m);prefix=np.arange(0,n*m,3)
    source=cdist(X0[prefix],X0)
    # Full genuine endpoint positions and tensors on the periodic evaluation lattice.
    target=cdist(X1,X1)
    L=np.linalg.inv(np.linalg.cholesky(G0))
    out=[]
    for i in range(n):
        for j in range(m):
            ids=np.roll(ind,(i,j),(0,1)).ravel()
            d=target[np.ix_(ids[prefix],ids)]-source
            a,b=np.unravel_index(np.argmax(abs(d)),d.shape)
            macro=abs(d[a,b])/2
            if macro<req:continue
            evals=np.linalg.eigvalsh(L@G1[ids]@tr(L));err=float(abs(np.log(evals)).max()/2)
            out.append(dict(i=i,j=j,endpoint=err,macro=float(macro),p=int(prefix[a]),q=int(b),
                            distance=[float(source[a,b]),float(target[ids[prefix[a]],ids[b]])]))
    return sorted(out,key=lambda k:(k['endpoint'],-k['macro']))
def apply_target(G,z,phs,pars,k,shift,ref,origin,train,held):
    A=[];Lall=[];Ds=[];nt=len(G)
    ui,uj=14,9
    for a,t in enumerate(phs):
        v,j=family.transport(z,float(t)*k,*pars);v=(v+float(t)*shift)%1
        jj=np.linalg.inv(j);L=fit.explicit_whitener(v,ref,origin);U=L@jj
        A.append(U@G[a]@tr(U));Ds.append(fit.design(v,ui,uj).tocsr())
    num=ui*uj;X=sparse.vstack([D[train] for D in Ds],format='csr')
    Ys=np.concatenate([fit.packed(matfun(m[train],np.log)) for m in A])
    shape=X.shape[0];weights=np.ones(shape);hist=[];best=None;S0=sparse.eye(num)
    for it in range(5):
        XM=X.multiply(weights[:,None]);M=(X.T@XM+.02*S0).tocsc()
        c=splu(M).solve(X.T@(weights[:,None]*Ys))
        peaks=[];rm=[];raw=[]
        for m,d in zip(A,Ds):
            inv=matfun(fit.unpacked(d@c),lambda a:np.exp(-a/2))
            ev=np.log(np.linalg.eigvalsh(inv@m@tr(inv)))
            peaks.append([float(abs(ev[train]).max()),float(abs(ev[held]).max())]);rm.append(np.mean(ev[held]**2))
            raw.append(abs(ev[train]).max(1))
        metrics=np.max(peaks,axis=0);rec=[float(metrics[0]),float(metrics[1]),float(np.sqrt(np.mean(rm)))]
        hist.append(rec)
        if best is None or max(rec[:2])<max(best[0][:2]):best=(rec,c.copy(),it)
        r=np.concatenate(raw);weights=1+6*np.minimum(1,r/max(r.max(),1e-12))**(2+it)
    return hist,best
def main():
    ctx.prec=128
    model=read('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')
    first=read('joint-released-marker-torus-world-and-positive-metric-step.npz')
    second=read('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz')
    a=read('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')
    raw=read('released-endpoint-parabolic-shape-controls.npz')
    m=family.old.ray.FastMovie();m.s.m.outward=m.s.gauge;m.anchor=a['world_centers'];m.direction=a['world_directions']
    ends=[End(t,model,first,second,a,raw,m) for t in (0,1)]
    W=second['world'] if 'alpha' in second else first['accepted_world']
    zz=model['material'];phs=model['phase'];D=model['material_first'];pars=ends[0].pars
    G=measure(D@W[:,:,1:3])
    reconstruction=[]
    for j,e in enumerate(ends):
        idx=np.unique(np.r_[0,1,np.arange(0,len(zz),37)]);x,inv=e.at(zz[idx])
        reconstruction.append([float(np.max(abs(x-W[24*j,idx]))),float(np.max(abs(inv-D[24*j,idx])))])
    if np.max(reconstruction)>3e-6:raise ArithmeticError(('parent reconstruction',reconstruction))
    n,b=37,19;z=family.chart.grid(n,b,(.43,.229));w,J=ends[0].at(z);X0=w[:,0];G0=measure(J@w[:,1:3])
    diam=joint.data.diameter(X0);allc=[];coordinates={}
    for k in (0.,.25,.5,.75,1.):
        p=undo(z,k,pars);q,Jac=family.transport(p,k,*pars)
        residual=float(abs(family.wrap(q-z)).max())
        if residual>2e-12:raise ArithmeticError(('exact inverse',residual))
        w,J=ends[1].at(p);T=np.linalg.inv(Jac)@J@w[:,1:3]
        rows=phase_choices(X0,G0,w[:,0],measure(T),n,b,.3*diam+.008)
        for r in rows:r['k']=k
        coordinates[k]=(p,w[:,0]);allc.append(rows[:3])
        print('TRUE PHASE CHOICES',k,len(rows),rows[:1],flush=True)
    candidates=sum(allc,[])
    if not candidates:raise ArithmeticError('no actual time translation clears macro')
    firstn=31*17;train=np.arange(2,2+firstn);held=np.arange(2+firstn,len(zz))
    ref,origin=fit.frame_coefficients(zz[train],np.linalg.inv(np.linalg.cholesky(G[0,train])))
    # Include the best admissible shift for every shear amount, then distinct good endpoint choices.
    top=[v[0] for v in allc if v]
    for q in sorted(candidates,key=lambda a:a['endpoint']):
        if q not in top:top.append(q)
        if len(top)>=9:break
    logs=[];best=None
    for q in top:
        k=q['k'];disp=family.wrap(np.array([q['i']/n,q['j']/b]))
        hist,(val,c,ic)=apply_target(G,zz,phs,pars,k,disp,ref,origin,train,held)
        out=dict(**q,translation=disp.tolist(),metrics=val,full_target_iterations=hist,selected=ic)
        logs.append(out)
        if best is None or max(val[:2])<best[0]:
            j=np.arange(n*b).reshape(n,b);ids=np.roll(j,(q['i'],q['j']),(0,1)).ravel()
            best=(max(val[:2]),dict(common_coefficients=c.reshape(14,9,3),source_frame=ref,source_origin=origin,
                 translation=disp,shear_amplitude=k,macro_material=z[[q['p'],q['q']]],
                 initial_world=X0[[q['p'],q['q']]],terminal_world=coordinates[k][1][ids[[q['p'],q['q']]]],choice_index=len(logs)-1))
    choice=logs[best[1]['choice_index']]
    out=dict(phase_count=len(phs),world_parent_alpha=float(second['alpha']) if 'alpha' in second else 0.,physical_reconstruction=reconstruction,
       independent_first_diameter_lower=diam,choices=logs,chosen=choice,certificate='Smooth definite common comparator with an explicit degree-one material diffeomorphism at every time; finite g and macro prices here.')
    np.savez_compressed('actual-complete-torus-registered-with-one-physical-origin-and-one-smooth-tensor.npz',**best[1],phase=phs,
                        source_material=zz,registered_raw_Gram=G,shear_basis=pars[0],first_shear=pars[1],second_shear=pars[2])
    Path('actual-physical-origins-and-one-repriced-complete-torus-metric.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
