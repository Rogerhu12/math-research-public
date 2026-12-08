"""Solve along real physical normal and harmonic-translation directions after eliminating the common density at each target point."""
from pathlib import Path
import json
import numpy as np
from scipy.special import softmax
from scipy.sparse import csr_matrix,bmat,eye,vstack,csc_matrix,triu
import osqp
import normal_density as n
import free_density_world as prior
import free_harmonic_density as fd
import density_jac as dj
from density_mob import Family
from class_reserve import interp
from harmonic_world import grid
DIM=n.PARS+2
def matrices(states,C,T,z):
    ops=[];L=[]
    for st in states:
        v=prior.local(C,T,st.t);sample=fd.HarmonicSamples(st,v[:-2],st.shift+v[-2:],z)
        ops.append(dj.columns(sample));L.append(sample.ell)
    return ops,np.array(L)
def normal_matrix(ops,L,clock,T):
    nt,nz=L.shape;nn=len(T)*DIM;beta=12.
    time=.20/nt+.40*softmax(beta*L,axis=0)+.40*softmax(-beta*L,axis=0)
    width=L.max(0)-L.min(0);space=.18/nz+.82*softmax(7*width)
    Z=np.zeros((nz,nn));Q=np.zeros((nn,nn));slices=lambda i:slice(i*DIM,(i+1)*DIM)
    for j,(t,A) in enumerate(zip(clock,ops)):
        w=time[j];K=A.T@((w*space)[:,None]*A)
        for a,wa in prior.mix(T,t):
            ia=slices(a);Z[:,ia]+=(wa*w)[:,None]*A
            for b,wb in prior.mix(T,t):Q[ia,slices(b)]+=wa*wb*K
    Q-=Z.T@(space[:,None]*Z)
    # Uniform constants of the common density have already been eliminated, leaving a positive semidefinite physical metric.
    Q=.5*(Q+Q.T);mx=float(np.max(np.diag(Q)));Q+=np.eye(nn)*max(.06,.012*mx)
    # Smooth neighboring time changes at the scale of the actual material clock.
    for j in range(len(T)-1):
        g=.00018/max(T[j+1]-T[j],1.e-3);a=slices(j);b=slices(j+1);v=np.eye(DIM)*g
        Q[a,a]+=v;Q[b,b]+=v;Q[a,b]-=v;Q[b,a]-=v
    return Q
def solve_qp(Q,g,c,A,trust,exc):
    nn=len(g);r=Q.shape[0];assert r==nn
    qp=osqp.OSQP();P=bmat([[csc_matrix(3.5*Q),None],[None,csc_matrix([[.5]])]],format='csc')
    B=vstack([bmat([[A,csr_matrix(-np.ones((len(c),1)))]],format='csr'),eye(nn+1,format='csr')],format='csc')
    bd=np.array([trust*(1.75 if i%DIM>=n.PARS else 1) for i in range(nn)])
    l=np.r_[np.full(len(c),-np.inf),-bd,0.];u=np.r_[-c,bd,max(.03,exc+.004)]
    kw=dict(P=triu(P,format='csc'),q=np.r_[g,37.],A=B,l=l,u=u,verbose=False,eps_abs=2.e-6,eps_rel=2.e-6,max_iter=10000)
    qp.setup(**kw);r=qp.solve();return r
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);fam=Family(p)
    par=np.load(p/'geometry-reserved-canonical-conformal-controls.npz');ct,cc,cap=par['times'],par['coeff'],float(par['diameter_cap'])
    src=np.load(p/'whole-free-initial-density-and-physical-coefficients.npz');T,C=src['times'],src['coefficients']
    archived=np.load(p/'actual-complete-time-canonical-density-fields-and-common-center.npz')
    times0=archived['times'];geom=archived['geometry'];ind=np.argsort(-geom[:,:2].max(1));chosen=[]
    for i in ind:
        if geom[i,:2].max()<.9989:break
        if min([abs(times0[i]-s) for s in chosen]+[2])>.028:chosen.append(times0[i])
        if len(chosen)==4:break
    clock=np.unique(np.r_[T,(T[:-1]+T[1:])/2,chosen])
    z=grid(43,49,.385).reshape(-1,2);st=prior.timeold.states(fam,ct,cc,cap,clock,(57,65),(133,143),z)
    initial=prior.collect(st,C,T,z);old=C.copy();events=[];trust=.0027
    print('full density-Jacobian working initial',len(clock),len(T),initial,flush=True)
    for step in range(4):
        current,g,c,A=prior.collect(st,C,T,z,True)
        ops,L=matrices(st,C,T,z);Q=normal_matrix(ops,L,clock,T);qp=solve_qp(Q,g,c,A,trust,current['excess'])
        if qp.x is None or qp.info.status_val not in [1,2,7]:trust*=.5;continue
        d=qp.x[:-1].reshape(C.shape);moved=False
        for a in (1.,.5,.25,.125,.0625):
            try:trial=prior.collect(st,C+a*d,T,z)
            except (ArithmeticError,np.linalg.LinAlgError,ValueError):continue
            if prior.score(trial)<prior.score(current)-1e-7 and min(trial['macro'])>.30:
                C+=a*d;moved=True;events.append([step,a,trial,qp.info.status])
                print('true full rectangular constrained physical step',step,a,trial,flush=True);trust=min(.0034,1.15*trust);break
        if not moved:trust*=.5
        np.savez_compressed(out/'entire-physical-density-gauss-newton-controls.npz',times=T,coefficients=C,diameter_cap=cap)
    ht=np.unique(np.r_[T,chosen,np.arange(61)/60,times0]);shape=(89,99);gs=(153,167);ref=None;raw=[];new=[];geo=[];ends=[];di=[]
    z=grid(69,75,.293).reshape(-1,2)
    for t in ht:
        ph,ref=n.inputs(fam,interp(t,ct,cc),t,shape,gs,z,cap,ref)
        for j,co in enumerate([C,old]):
            v=prior.local(co,T,t);s=fd.HarmonicSamples(ph,v[:-2],ph.shift+v[-2:],z)
            (new if j==0 else raw).append(s.ell)
            if j==0:
                r,_=ph.state(v[:-2],ph.shift+v[-2:],False);geo.append([r['focal'],r['ball'],s.herr,r['chartdet']])
                if t==0 or t==1:ends.append(s);di.append(prior.diameter(ph,v[:-2],s,False))
    def score(s):
        a=np.ptp(s,axis=0);return [float(a.max()),float(np.tanh(.5*a.max())),float(np.mean(a*a)**.5)]
    h=np.array(geo);mv=fd.two_motions(ends[0],ends[1],cap,False)[0]
    result=dict(steps=len(events),parameter_count=C.size,held=len(ht),old=score(raw),new=score(new),
        focal=float(h[:,0].max()),ball=float(h[:,1].max()),period=float(h[:,2].max()),chartdet=float(h[:,3].min()),diameters=di,signed=mv.tolist())
    print('held complete free common density Gauss-Newton',result,flush=True)
    np.savez_compressed(out/'held-joint-density-gauss-newton-prices.npz',times=ht,z=z,logrho=new,reference=raw,geometry=h)
    (out/'complete-physical-density-gauss-newton-summary.json').write_text(json.dumps([result,events,initial],default=lambda x:x.item()))
if __name__=='__main__':main()
