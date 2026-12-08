"""Physically move the accepted joint quartic torus against the three certified harmonic obstructions, keeping its true tensor and geometry in the same calculation."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack
from covector_world import World,material
from covector_rows import Fourier,hodge_rows
import covector_rows as geom
from fixed_mark_charts import Anchors,clock
from anchored_common import candidates,price
from common_projectors import Chords
from complete_primal import price_all
from return_jets import Retract,PeriodAreaReturn,invariants
from shared_covector import prices,signed
from density_mob import Family
from class_reserve import interp
from signed_world import ReturnedWorld
from amplitude_rows import amplitude_rows

wave=np.array([[1,-1],[2,0],[3,1]],int)
raw_columns=geom.world_columns
def located_columns(w,z,b):
    return w.fields(z),raw_columns(w.old,z,b)[1]
def embed(A,t,nt):
    A=np.atleast_2d(A);m,k=A.shape;out=np.zeros((m,k*nt))
    for j,a in clock(t,nt):out[:,j*k:(j+1)*k]+=a*A
    return csr_matrix(out)
def local(C,t):return sum(a*C[j] for j,a in clock(t,len(C)))
def marks_rows(w0,w1,lab,rec,b,nt,cap):
    base=[];rows=[]
    for r in rec:
        i=r['labels'];w=np.array(r['weights']);w/=w.sum();x,X=located_columns(w0,lab[i],b);y,Y=located_columns(w1,lab[i],b)
        x=x[:,0];y=y[:,0];x-=w@x;y-=w@y;U,s,V=np.linalg.svd((x.T*w)@y)
        R=(U*np.array([1.,1.,r['sign']*np.linalg.det(U@V)]))@V
        d=y-x@R;v=np.sqrt(w@np.sum(d*d,axis=1));f=w[:,None]*d/(v*cap)
        a=-np.einsum('pi,phi->h',f@R.T,X[:,0,-b.size:]);c=np.einsum('pi,phi->h',f,Y[:,0,-b.size:])
        base.append(v/cap);rows.append(-embed(a,0.,nt)-embed(c,1.,nt))
    return np.asarray(base),vstack(rows)
def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    fam=Family(prev);bc=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');cap=float(bc['diameter_cap'])
    chart=np.load(prev/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz')
    layers=list(zip(chart['steps'],chart['coefficients']));ac=Anchors(chart['anchors']);basis=Fourier(4);k=basis.size
    C0=np.load(prev/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz')['coefficients']
    lab=np.load(prev/'retained-canonical-witness-labels.npz')['labels'];rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    cache={};ref=[None,None]
    def world(t):
        if float(t) not in cache:
            q=World(fam,t,interp(t,bc['times'],bc['coeff']),*ref)
            if ref[0] is None:ref[:]=[q.ref_H,q.ref_area]
            cache[float(t)]=ReturnedWorld(q,t,basis,ac,layers,C0)
        return cache[float(t)]
    nt=13;n=nt*k;times=np.unique(np.r_[np.linspace(0,1,25),(np.arange(15)+.341)/15]);sh=(55,63);z=material(sh,0.)
    gpoint=material((113,125),.417);test=np.vstack([material((29,35),.329),ac.extra_points(.613,5)])
    geom.world_columns=located_columns
    amplitudes=[];slopes=[];G=[];jac=[];A=[];rhs=[];E=[];fd=[]
    for j,t in enumerate(times):
        w=world(t);W=w.fields(z);_,o=invariants(W,sh);a,S=amplitude_rows(o,wave)
        d=w.dg(z,W[:,1:3]);amplitudes.append(a);slopes.append(np.einsum('kpij,pijh->kh',S.reshape(len(wave),len(z),2,2),d))
        E.append(embed(hodge_rows(o,d),t,nt));val,M=geom.geometric_rows(w,gpoint,basis,cap,-1 if t==0 else 1 if t==1 else 0)
        A.append(embed(M[:,-k:],t,nt));rhs.extend(np.maximum(0.,-val))
        q,J=w.chart(test);T=w.fields(q)[:,1:3];v=J.swapaxes(1,2)@T;G.append(v@v.swapaxes(1,2))
        jac.append((q,J))
        if j in (0,len(times)-1):
            h=np.random.default_rng(57931+j).normal(size=k);h/=np.linalg.norm(h);_,V=w.old_displacement(z,h)
            values=[]
            for du in (1.3e-5,4.e-6):
                plus=amplitude_rows(invariants(W+du*V,sh)[1],wave,False)[0];minus=amplitude_rows(invariants(W-du*V,sh)[1],wave,False)[0]
                values.append(float(np.max(abs((plus-minus)/(2*du)-slopes[-1]@h))))
            if min(values)>2e-6:raise ArithmeticError('true physical harmonic amplitude derivative '+str(values))
            fd.append(values)
    G=np.array(G);amp=np.array(amplitudes);ch=Chords(14);dual=candidates(ch,G);R=price(dual)
    for val,phase,v,weight,_ in dual:
        ids=np.argsort(-val)[:300];den=sum(weight[ids,l]*np.einsum('pi,pij,pj->p',v[ids,l],G[phase[ids,l],ids],v[ids,l]) for l in (2,3))
        row=np.zeros((len(ids),n))
        for j,t in enumerate(times):
            w=world(t);q,J=jac[j]
            selected=np.array(sorted(set(ids[np.any((phase[ids]==j)&(weight[ids]>1e-12),axis=1)])),int)
            if not len(selected):continue
            dg=w.dg(q[selected]);pos={k:i for i,k in enumerate(selected)}
            for l in range(4):
                sub=np.flatnonzero((phase[ids,l]==j)&(weight[ids,l]>1e-12))
                if not len(sub):continue
                h=ids[sub];ei=np.einsum('pij,pj->pi',J[h],v[h,l]);a=np.einsum('pi,pijh,pj->ph',ei,dg[[pos[ix] for ix in h]],ei)
                a*=((1. if l<2 else -val[h])*weight[h,l]/den[sub])[:,None]
                for node,p in clock(t,nt):row[sub,node*k:(node+1)*k]+=p*a
        A.append(csr_matrix(row));rhs.extend(R+2e-4-val[ids])
    motion,mrows=marks_rows(world(0.),world(1.),lab,rec,basis,nt,cap);A.append(mrows);rhs.extend(motion-.313)
    D=vstack(A,format='csr');A=[hstack([D,csr_matrix((D.shape[0],4))])]
    span=np.maximum(np.ptp(amp,axis=0),1e-5);end=amp[-1]-amp[0]
    for j,t in enumerate(times):
        for sign in (-1.,1.):
            A.append(hstack([sign*embed(slopes[j],t,nt),-sign*np.eye(3),-.5*span[:,None]]))
            rhs.extend(.5*span-sign*amp[j])
    # Explicitly keep each of the three original endpoint amplitude debts in the optimization.
    for sign in (-1.,1.):
        A.append(hstack([sign*(embed(slopes[-1],1.,nt)-embed(slopes[0],0.,nt)),np.zeros((3,3)),-abs(end[:,None])]))
        rhs.extend(abs(end)-sign*end)
    E=vstack(E,format='csr');ans=linprog(np.r_[np.zeros(n+3),1.],A_ub=vstack(A,format='csr'),b_ub=rhs,
      A_eq=hstack([E,csr_matrix((E.shape[0],4))]),b_eq=np.zeros(E.shape[0]),
      bounds=[(-.0024,.0024)]*n+[(0.,1.)]*3+[(-.9,.01)],method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    C=ans.x[:n].reshape(nt,k);print('registered starting moment ranges and true endpoint amplitude gradient',span,end,fd,ans.fun,abs(C).max(),flush=True)
    np.savez_compressed(out/'quartic-world-step-against-the-three-physical-endpoint-obstructions.npz',coefficients=C,frequencies=wave,node_times=np.linspace(0,1,nt))
    testtimes=np.unique(np.r_[times,(np.arange(43)+.729)/43]);sh=(69,77);z=material(sh,0.);gg=material((131,143),.313);test=np.vstack([material((43,53),.627),ac.extra_points(.217,7)])
    steps=[0.,.125,.375,.7,1.];amp=[[] for _ in steps];gs=[[] for _ in steps];move=[[] for _ in steps];geo=[[] for _ in steps];res=[[] for _ in steps]
    for t in testtimes:
        w=world(t);h=local(C,t);W=w.fields(z);_,V=w.old_displacement(z,h);op=PeriodAreaReturn(W,V,w.old.form.b,w.old.scale,sh)
        def data(z):
            Y=w.fields(z);_,V=w.old_displacement(z,h);_,v=Retract(Y,w.old.form.b,w.old.scale).apply(np.zeros(6),op.cdir[:,None]);return Y,V+v[0]
        Y,V=data(gg);q,J=w.chart(test);Ym,Vm=data(q)
        if t in (0.,1.):Ya,Va=data(lab)
        for j,s in enumerate(steps):
            cc,rr,_=op.return_to_target(W+s*op.V,w.old.form.b,w.old.scale)
            def act(Y,V):return Retract(Y+s*V,w.old.form.b,w.old.scale).apply(cc)
            o=invariants(act(W,op.V),sh)[1];amp[j].append(amplitude_rows(o,wave,False)[0])
            T=J.swapaxes(1,2)@act(Ym,Vm)[:,1:3];gs[j].append(T@T.swapaxes(1,2));geo[j].append(prices(act(Y,V),cap/10,t in (0.,1.)));res[j].append(np.max(np.abs(rr)))
            if t in (0.,1.):move[j].append(act(Ya,Va)[:,0])
    report=[]
    for j,s in enumerate(steps):
        a=np.array(amp[j]);g=np.array(geo[j]);v,H=price_all(np.array(gs[j]),16)
        row=dict(step=s,**v,endpoints=a[[0,-1]].tolist(),signed_endpoint_mode_difference=(a[-1]-a[0]).tolist(),all_time_mode_ranges=np.ptp(a,axis=0).tolist(),focal=g[:,0].max(),ball=g[:,1].max(),
                 D=g[g[:,2]>0,2].tolist(),signed=(np.array(signed(*move[j],rec))/cap).tolist(),H_A_residual=max(res[j]))
        print('whole three-Gram, all-time mode span and both registered physical endpoints',row,flush=True);report.append(row)
        np.savez_compressed(out/f'signed-mode-world-tensor-{j}.npz',times=testtimes,magnitude=a,target=H,material=test)
    (out/'all-physical-amplitudes-and-witnesses-after-the-joint-seven-tenths-step.json').write_text(json.dumps(dict(fd=fd,rows=report),default=lambda x:x.item()))
if __name__=='__main__':main()
