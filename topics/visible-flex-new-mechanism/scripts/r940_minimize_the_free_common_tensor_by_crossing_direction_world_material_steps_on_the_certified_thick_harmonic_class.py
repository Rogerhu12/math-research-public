"""Reduce the full free common-tensor radius by rigorous, witness-fixing material diffeomorphisms of the thick moving images."""
from pathlib import Path
import json
import numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from covector_rows import Fourier
from covector_world import World,material
from density_mob import Family
from class_reserve import interp
from common_projectors import Chords,continuous_at_site
from fixed_mark_charts import Anchors,ChartCertificate,basis_fields,clock,increment,gram,ray_rows

def candidates(ch,G,Q0=None):
    out=[];m=len(ch.v);u=np.pi/(2*m);rot=np.array([[np.cos(u),-np.sin(u)],[np.sin(u),np.cos(u)]])
    if Q0 is None:Q0=np.linalg.inv(np.linalg.cholesky(G.mean(0)))
    for D in (Q0,rot@Q0):out.append(ch.evaluate(G,D))
    return out

def price(rows):
    return max(float(a[0].max()) for a in rows)

def max_abs_ends(b,ac,nt,n):
    # Limit high derivatives of the exact residual cardinal correction.
    p,_=basis_fields(ac.z,b);c=p.shape[1];A=[];y=[]
    for k in [0,nt-1]:
        for i in range(2):
            z=np.zeros((len(p),n));start=(2*k+i)*c;z[:,start:start+c]=p
            A.append(csr_matrix(np.vstack([z,-z])));y.extend([.003*ac.r]*2*len(p))
    return vstack(A),np.array(y)

def cone(rows,G,times,z,J,world,b,ac,nt,trust):
    k=b.size;n=2*nt*k;peak=price(rows);pieces=[];rhs=[];check=[]
    for rr in rows:
        val,ph,v,weight,_=rr;ids=np.argsort(-val)[:min(530,len(val))]
        high=val[ids];A=np.zeros((len(ids),n));den=np.zeros(len(ids))
        for col in (2,3):
            av=v[ids,col];matter=G[ph[ids,col],ids]
            den+=weight[ids,col]*np.einsum('pi,pij,pj->p',av,matter,av)
        for pi,t in enumerate(times):
            for col in range(4):
                use=np.flatnonzero((ph[ids,col]==pi)&(weight[ids,col]>1e-12))
                if not len(use):continue
                sites=ids[use];w=weight[sites,col]/den[use]
                if col>=2:w*=-high[use]
                vv=np.einsum('pab,pb->pa',J[pi,sites],v[sites,col])
                for j,d in clock(t,nt):
                    B=ray_rows(world(t),z[pi,sites],vv,b,ac if j in (0,nt-1) else None)
                    A[use,j*2*k:(j+1)*2*k]+=(d*w)[:,None]*B
        pieces.append(csr_matrix(A));rhs.append(peak-high)
        examples=[0];four=np.flatnonzero(np.min(weight[ids],axis=1)>1e-4)
        if len(four):examples.append(four[0])
        for a in examples:
            i=ids[a];check.append((i,ph[i],v[i],weight[i],A[a]))
    S=vstack(pieces,format='csr');rhs=np.concatenate(rhs);E,er=max_abs_ends(b,ac,nt,n)
    A=vstack([hstack([S,csr_matrix(-np.ones((len(rhs),1)))]),hstack([E,csr_matrix((len(er),1))])],format='csr')
    lp=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=np.r_[rhs,er],bounds=[(-trust,trust)]*n+[(-1.,0.)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    C=lp.x[:-1].reshape(nt,2,k);errors=[]
    for i,ph,v,weight,row in check:
        def test(s):
            val=[]
            for j in range(4):
                h=ph[j];u,J0=increment(z[h,i:i+1],J[h,i:i+1],times[h],C,b,ac,s)
                g=gram(world(times[h]),u,J0)[0];val.append(weight[j]*(v[j]@g@v[j]))
            return sum(val[:2])/sum(val[2:])
        eps=1.e-5;fd=(test(eps)-test(-eps))/(2*eps)
        errors.append(float(abs(fd-row@C.ravel())))
    if max(errors)>3e-6:raise ArithmeticError(str(errors))
    return C,float(lp.fun),errors

def apply(Z,J,times,C,b,ac,s,world):
    z=[];j=[];g=[]
    for i,t in enumerate(times):
        zz,jj=increment(Z[i],J[i],t,C,b,ac,s);z.append(zz);j.append(jj);g.append(gram(world(t),zz,jj))
    return np.array(z),np.array(j),np.array(g)

def state(times,z,world):
    Z=np.tile(z[None],(len(times),1,1));J=np.broadcast_to(np.eye(2),(*Z.shape[:2],2,2)).copy()
    G=np.array([gram(world(t),Z[i],J[i]) for i,t in enumerate(times)])
    return Z,J,G

def audit(G,ch):
    rows=candidates(ch,G);value=np.maximum(rows[0][0],rows[1][0]);ids=np.argsort(-value)[:60]
    r=[];Q0=rows[0][-1]
    for i in ids:
        lo,hi,h,it=continuous_at_site(Q0[i]@G[:,i]@Q0[i].T);r.append([int(i),lo,hi,it])
    high=max(x[1] for x in r);upper=max(x[2] for x in r)
    return dict(finite_grid_worst=float(value.max()),free_tensor_lower=float(high),free_tensor_lower_epsilon=float((high-1)/(high+1)),
                upper_only_on_selected_material_sites=float(upper),four_angle_supports=sum(np.count_nonzero(x[3][np.argmax(x[0])]>1e-9)==4 for x in rows),selected_rows=r)

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True);fam=Family(prev);raw=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz')
    kt,cc=raw['times'],raw['coeff'];labels=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    marks=np.unique(np.concatenate([np.asarray(x['labels'])[np.array(x['weights'])>0] for x in rec]));ac=Anchors(labels[marks])
    b=Fourier(4);cert=ChartCertificate(ac,b);nt=13;times=np.unique(np.r_[np.linspace(0,1,2*nt-1),(np.arange(14)+.374)/14])
    worlds={};ref=[None,None]
    def world(t):
        if float(t) not in worlds:
            w=World(fam,t,interp(t,kt,cc),*ref);worlds[float(t)]=w
            if ref[0] is None:ref[:]=[w.ref_H,w.ref_area]
        return worlds[float(t)]
    pts=np.vstack([material((37,45),.283),ac.extra_points(.237,7)]);z,J,G=state(times,pts,world)
    ch=Chords(14);initial=audit(G,ch);libs=[];sizes=[];logs=[];trust=.003
    print('actual original thick carrier at the signed material anchors',len(marks),ac.r,{k:v for k,v in initial.items() if k!='selected_rows'},flush=True)
    for it in range(9):
        rows=candidates(ch,G);p=price(rows);C,pred,fd=cone(rows,G,times,z,J,world,b,ac,nt,trust);L=cert.bound(C)
        if not L:break
        initial_step=min(1.,float(Q(3,4)/L));initial_step=2.**min(0,int(np.floor(np.log2(initial_step))))
        accepted=False;trials=[]
        for s in [initial_step,initial_step/2,initial_step/4,initial_step/8,initial_step/16]:
            assert Q.from_float(s)*L<1
            nz,nj,ng=apply(z,J,times,C,b,ac,s,world);new=price(candidates(ch,ng))
            trials.append([float(s),float(new)])
            if new<p-2e-6:
                z,J,G=nz,nj,ng;libs.append(C);sizes.append(float(s));accepted=True;break
        record=dict(iteration=it,starting=p,predicted_change=pred,world_dual_derivative_errors=fd,exact_rational_bound_upper=float(L)*(1+1e-12),
                    accepted=accepted,trials=trials,working_minimum_determinant=float(np.linalg.det(J).min()))
        logs.append(record);print('genuine degree-one chart and complete free metric',record,flush=True)
        trust=min(.005,trust*1.18) if accepted else trust*.43
        if trust<.00010:break
    ht=np.unique(np.r_[times,(np.arange(46)+.473)/46]);P=np.vstack([material((61,69),.473),ac.extra_points(.693,11)])
    hz,hj,hG=state(ht,P,world);before=audit(hG,Chords(18))
    for s,C in zip(sizes,libs):hz,hj,hG=apply(hz,hj,ht,C,b,ac,s,world)
    after=audit(hG,Chords(18));merr=0.
    for t in (0.,1.):
        q=ac.z.copy();j=np.tile(np.eye(2),(len(q),1,1))
        for s,C in zip(sizes,libs):q,j=increment(q,j,t,C,b,ac,s)
        merr=max(merr,float(np.abs((q-ac.z+.5)%1-.5).max()))
    report=dict(working_times=len(times),held_times=len(ht),working_sites=len(pts),held_sites=len(P),angles=18,marks=len(marks),
        exact_support_radius=str(ac.rq),checked_mark_reproduction=merr,layers=len(sizes),working=logs,
        minimum_held_determinant=float(np.linalg.det(hj).min()),before=before,after=after)
    print('independent free common tensor spectra after the witness-fixing full registration',
        {k:v for k,v in report.items() if k not in ('working','before','after')},
        [{k:v for k,v in r.items() if k!='selected_rows'} for r in (before,after)],flush=True)
    np.savez_compressed(out/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz',coefficients=np.array(libs),
        steps=np.array(sizes),modes=b.wave,anchors=ac.z,node_times=np.linspace(0,1,nt))
    (out/'free-common-tensor-duals-before-and-after-complete-degree-one-maps.json').write_text(json.dumps(report,default=lambda x:x.item()))
if __name__=='__main__':main()
