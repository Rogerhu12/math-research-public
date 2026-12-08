"""Move the initial and later physical surfaces together with their common two-period chart and actual endpoint motions."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix,bmat,vstack
import normal_density as n
import time_exchange as timeold
import free_harmonic_density as fd
from harmonic_world import grid
from class_reserve import interp
from density_mob import Family
DIM=n.PARS+2

def mix(T,t):
    i=max(0,min(len(T)-2,np.searchsorted(T,t,side='right')-1));w=(t-T[i])/(T[i+1]-T[i])
    return [(j,s) for j,s in [(i,1-w),(i+1,w)] if s>0]
def local(C,T,t):
    return sum(w*C[i] for i,w in mix(T,t))
def expand(g,T,t):
    g=np.atleast_2d(g);a={i:csr_matrix(w*g) for i,w in mix(T,t)};zeros=csr_matrix((len(g),DIM))
    return bmat([[a.get(i,zeros) for i in range(len(T))]],format='csr')
def diameter(st,h,sample,derivative):
    o,T,L,dL=sample.o,sample.T,sample.L,sample.dL;scale=np.sqrt(st.ref.A/o.density.mean())
    W=st.g.field(h)[:,0];X=(W@L.T)*scale;hull=ConvexHull(X).vertices
    x=X[hull];a=[];b=[];dd=[]
    for sl in np.array_split(np.arange(len(hull)),max(1,len(hull)//180)):
        dist=cdist(x[sl],x,'sqeuclidean');q=np.argpartition(dist.ravel(),-48)[-48:];i,j=np.unravel_index(q,dist.shape)
        a.extend(hull[sl[i]]);b.extend(hull[j]);dd.extend(dist[i,j])
    ids=np.argsort(dd)[-60:];ia=np.asarray(a)[ids];ib=np.asarray(b)[ids];dist=np.sqrt(np.asarray(dd)[ids])
    if not derivative:return float(np.max(dist)/st.cap)
    chord=X[ia]-X[ib];delta=W[ia]-W[ib]
    diff=(st.g.basis.b[0][ia]-st.g.basis.b[0][ib]).toarray()[:,:,None]*st.n
    dx=(diff@L.T+np.einsum('aj,hij->ahi',delta,dL))*scale
    fa=o.density[...,None,None]*(o.inverse@o.T)/(o.density.mean()*o.density.size)
    dl=-.5*st.deriv(fa,L,dL,T)
    grad=(np.einsum('ai,ahi->ah',chord,dx)/dist[:,None]+dist[:,None]*dl)/st.cap
    return np.max(dist)/st.cap,dist/st.cap,np.c_[grad,np.zeros((len(dist),2))]
def collect(phases,C,T,z,der=False,rows=False):
    hs=[];J=[];cc=[];geom=[];dd0=0;dd1=0
    for i,p in enumerate(phases):
        v=local(C,T,p.t);s=fd.HarmonicSamples(p,v[:-2],p.shift+v[-2:],z);hs.append(s)
        if der:
            state,_,c,A=p.state(v[:-2],p.shift+v[-2:],True)
            J.append(expand(A,T,p.t));cc.extend(c-.9989)
        else:state=p.state(v[:-2],p.shift+v[-2:],False)[0]
        geom.append([state['focal'],state['ball'],state['Hres'],state['chartdet']])
        if p.t==0:
            if der:
                dd0,c,A=diameter(p,v[:-2],s,True);J.append(expand(A,T,p.t));cc.extend(c-.99965)
            else:dd0=diameter(p,v[:-2],s,False)
        if p.t==1:
            if der:
                dd1,c,A=diameter(p,v[:-2],s,True);a=int(np.argmax(c));J.append(expand(-A[a],T,p.t));cc.append(1.018-c[a])
            else:dd1=diameter(p,v[:-2],s,False)
    loss,grad,center=fd.range_objective(hs,loads=der)
    mv,mg,recs=fd.two_motions(hs[0],hs[-1],phases[0].cap,der)
    geom=np.array(geom);exc=max(0,geom[:,:2].max()-.9989,dd0-.99965,1.018-dd1,.305-min(mv))
    stat=dict(**loss,diameter_fraction=float(dd0),terminal_chord_fraction=float(dd1),focal=float(geom[:,0].max()),ball=float(geom[:,1].max()),
              min_chart=float(geom[:,3].min()),period_residual=float(geom[:,2].max()),macro=mv.tolist(),excess=float(exc))
    if not der:return (stat,np.array([a.ell for a in hs]),geom,center) if rows else stat
    for j,v in enumerate(mg):J.append(expand(-v[0],T,0)+expand(-v[1],T,1));cc.append(.305-mv[j])
    dg=sum(expand(value,T,p.t) for value,p in zip(grad,phases)).toarray().ravel()
    return stat,dg,np.array(cc),vstack(J)
def score(q):return q['loss']+37*q['excess']
def main():
    path=Path('previous');out=Path('world');out.mkdir(exist_ok=True);fam=Family(path)
    p=np.load(path/'geometry-reserved-canonical-conformal-controls.npz');ct,cc,cap=p['times'],p['coeff'],float(p['diameter_cap'])
    seed=np.load(path/'exchanged-time-physical-normal-density-coefficients.npz');oldT,old=seed['times'],seed['coefficients']
    a=json.loads((path/'time-exchanged-true-density-and-all-physical-gates.json').read_text())[1]
    # Include the actual worst previously omitted times. Do not retain thousands of copies of nearly the same time station.
    candidates=sorted(a,key=lambda r:-max(r[1]['focal'],r[1]['ball']))
    failed=[]
    for t,q,_ in candidates:
        if max(q['focal'],q['ball'])<.9988:break
        if min([abs(t-u) for u in failed]+[2])>.028:failed.append(t)
        if len(failed)==5:break
    T=np.unique(np.r_[oldT,failed]);C=np.array([interp(t,oldT,old) for t in T])
    ts=np.unique(np.r_[T,(T[:-1]+T[1:])/2]);z=grid(43,47,.271).reshape(-1,2)
    st=timeold.states(fam,ct,cc,cap,ts,(61,69),(129,137),z)
    raw=C.copy();options=[]
    for alpha in (0.,.5,1.):
        trial=raw.copy();trial[:,:-2]*=alpha
        q=collect(st,trial,T,z);options.append((score(q),trial,q,alpha))
    _,C,initial,alpha=min(options,key=lambda q:q[0]);oldC=C.copy()
    print('free initial shape and target chart density initialization',len(ts),len(T),alpha,initial,flush=True)
    small=[st[0],st[len(st)//2],st[-1]];q,g,_,_=collect(small,C,T,z,True)
    rng=np.random.default_rng(924813);d=np.zeros_like(C);d[0]=rng.normal(size=DIM);d[-1]=rng.normal(size=DIM);d/=np.linalg.norm(d)
    eps=1.e-6;fp=collect(small,C+eps*d,T,z)['loss'];fm=collect(small,C-eps*d,T,z)['loss'];df=(fp-fm)/(2*eps);err=abs(df-g@d.ravel())
    if err>3e-5:raise ArithmeticError(('actual coupled density differential',df,g@d.ravel(),err))
    print('free initial physical density and opposite endpoint rate check',df,g@d.ravel(),err,flush=True)
    trust=.0017;hist=[]
    for step in range(11):
        q,g,c,A=collect(st,C,T,z,True);nn=C.size;AA=bmat([[A,csr_matrix(-np.ones((len(c),1)))]],format='csr')
        bd=[(-trust*(1.7 if j%DIM>=n.PARS else 1),trust*(1.7 if j%DIM>=n.PARS else 1)) for j in range(nn)]+[(0.,max(.015,q['excess']+.002))]
        lp=linprog(np.r_[g,37.],A_ub=AA,b_ub=-c,bounds=bd,method='highs');move=False
        if lp.success:
            dc=lp.x[:-1].reshape(C.shape)
            for a0 in (1.,.5,.25,.125,.0625):
                trial=C+a0*dc
                try:v=collect(st,trial,T,z)
                except (ArithmeticError,np.linalg.LinAlgError,ValueError):continue
                if score(v)<score(q)-1e-7 and min(v['macro'])>.30:
                    C=trial;move=True;trust=min(.00225,trust*1.12);hist.append([step,a0,v]);print('two-sided true physical density step',step,a0,v,flush=True);break
        if not move:trust*=.45
        np.savez_compressed(out/'whole-free-initial-density-and-physical-coefficients.npz',times=T,coefficients=C,diameter_cap=cap)
        if trust<3e-5:break
    tt=np.unique(np.r_[np.arange(57)/56,T,[row[0] for row in a]]);shape=(87,97);gs=(153,163);ref=None
    z=grid(67,73,.329).reshape(-1,2);ell=[];baseline=[];hard=[];oldhard=[];motion=[];d0=[];keys=[]
    for t in tt:
        ph,ref=n.inputs(fam,interp(t,ct,cc),float(t),shape,gs,z,cap,ref)
        for j,co in enumerate((C,oldC)):
            v=local(co,T,t);s=fd.HarmonicSamples(ph,v[:-2],ph.shift+v[-2:],z)
            (ell if j==0 else baseline).append(s.ell)
            g,_=ph.state(v[:-2],ph.shift+v[-2:],False)
            (hard if j==0 else oldhard).append([g['focal'],g['ball'],g['Hres'],g['chartdet']])
            if j==0 and t in (0,1):
                keys.append(s)
                if t==0:d0=[diameter(ph,v[:-2],s,False),float(np.max(abs(v[:-2])))]
                if t==1:d0.append(diameter(ph,v[:-2],s,False))
    motion=fd.two_motions(keys[0],keys[-1],cap,False)[0].tolist()
    def metrics(l):
        s=np.array(l);w=s.max(0)-s.min(0);return [float(w.max()),float(np.tanh(.5*w.max())),float(np.mean(w*w)**.5)]
    h=np.array(hard);summary=dict(new=metrics(ell),baseline=metrics(baseline),old_H_geometry=np.max(oldhard,0).tolist(),
           held=len(tt),accepted=len(hist),focal=float(h[:,0].max()),ball=float(h[:,1].max()),H=float(h[:,2].max()),min_chart=float(h[:,3].min()),
           bounded_diameter_and_actual_initial_amplitude=d0,macro=motion,canonical_center_differential_error=float(err))
    print('full released-initial true physical and harmonic density outcome',summary,flush=True)
    np.savez_compressed(out/'actual-complete-time-canonical-density-fields-and-common-center.npz',times=tt,z=z,logrho=np.array(ell),baseline=np.array(baseline),center=(np.max(ell,0)+np.min(ell,0))/2,geometry=h)
    (out/'released-initial-physical-shape-and-target-full-price.json').write_text(json.dumps([summary,hist,initial,failed],default=lambda v:v.item()))
if __name__=='__main__':main()
