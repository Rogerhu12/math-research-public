"""Fit one coupled normal field over material time, retaining failed interior times and both signed physical motions."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,bmat,eye
import normal_density as n
import true_density as ds
import soft_marks as sm
from harmonic_world import grid
from density_mob import Family
from class_reserve import interp
from sections import signed_witness
from scipy.special import logsumexp

ds.physical=sm.soft
DIM=n.PARS+2
def mono(T,t):
    if t==0:return []
    j=np.searchsorted(T,t,side='right')-1
    if j==len(T)-1:return [(j-1,1.)]
    a=(t-T[j])/(T[j+1]-T[j])
    return [(i-1,z) for i,z in [(j,1-a),(j+1,a)] if i and z>0]
def sample(C,T,t):
    return sum((w*C[i] for i,w in mono(T,t)),np.zeros(DIM))
def map_rows(A,T,t):
    A=np.atleast_2d(A);items={}
    for k,w in mono(T,t):items[k]=w*csr_matrix(A)
    return bmat([[items.get(k,csr_matrix((len(A),DIM))) for k in range(len(T)-1)]],format='csr')
def states(fam,ct,cc,cap,at,shape,geom,z):
    ref=None;out=[]
    for t in at:
        k,ref=n.inputs(fam,interp(t,ct,cc),t,shape,geom,z,cap,ref)
        out.append(k)
    return out
def gauge(phase,C,T,rows=False):
    v=sample(C,T,phase.t)
    return phase.state(v[:-2],phase.shift+v[-2:],rows)
def marks(phase,C,T):
    v=sample(C,T,phase.t);return phase.state(v[:-2],phase.shift+v[-2:],False,True)[0]['marks']
def measured(st,C,T,first,der=False):
    q=[];ds0=[];con=[];J=[];md=None;mg=None
    for ph in st:
        if der:
            d,dd,c,A=gauge(ph,C,T,True)
            ds0.append(map_rows(dd,T,ph.t));J.append(map_rows(A,T,ph.t));con.extend(c-.9987)
        else:d,_=gauge(ph,C,T)
        q.append(d)
        if ph.t==1 and der:
            z=sample(C,T,1.);md,mg,_=sm.marked_load(ph,z[:-2],ph.shift+z[-2:],first)
        if ph.t==1 and not der:
            y=marks(ph,C,T);md=[signed_witness(first,y,h)['lower']/ph.cap for h in (1,-1)]
    u=np.array([a['energy'] for a in q]);beta=16.;z=logsumexp(beta*u)
    loss=float((z-np.log(len(u)))/beta+.1*u.mean())
    excess=max(0,max(max(v['focal'],v['ball']) for v in q)-.9987,.306-min(md))
    out=dict(loss=loss,maxlog=max(a['max_abs_log_density'] for a in q),excess=float(excess),
             focal=max(a['focal'] for a in q),ball=max(a['ball'] for a in q),macro=list(md),hres=max(a['Hres'] for a in q))
    if not der:return out,q
    from scipy.sparse import vstack
    dloss=np.asarray((np.exp(beta*u-z)+.1/len(u))@vstack(ds0)).ravel()
    J.append(map_rows(-mg,T,1.));con.extend(.306-md)
    return out,q,dloss,np.array(con),vstack(J)
def score(q):
    return q['loss']+24*q['excess']
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    fam=Family(p);ctrl=np.load(p/'geometry-reserved-canonical-conformal-controls.npz');ct,cc=ctrl['times'],ctrl['coeff'];cap=float(ctrl['diameter_cap'])
    prev=np.load(p/'true-period-projected-normal-world-density-controls.npz');pt=prev['times'];old=np.c_[prev['normal'],prev['shifts']+np.array([interp(t,ct,cc)[3:] for t in pt])]
    last=json.loads((p/'true-period-projected-normal-density-and-independent-physical-audit.json').read_text())[1]
    bad=sorted(last,key=lambda r:-max(r[1]['focal'],r[1]['ball']))
    picked=[]
    for t,q,_ in bad:
        if max(q['focal'],q['ball'])<=.9987:break
        if min([abs(t-s) for s in picked]+[2])>.017:picked.append(t)
        if len(picked)==7:break
    T=np.unique(np.r_[pt,picked,.85,.9,.95,.975]);clock=np.unique(np.r_[T,(T[:-1]+T[1:])/2])
    st=states(fam,ct,cc,cap,clock,(57,65),(121,131),grid(37,41,.193).reshape(-1,2))
    C=np.array([interp(t,pt,old) for t in T[1:]]);first=marks(st[0],C,T)
    # The previous complete four-way initialization on these 33 times selected zero physical amplitude with its carried translations.
    C[:,:-2]=0.;blend=0.;begin,_=measured(st,C,T,first)
    print('joint full-time collocation initialization',len(clock),picked,blend,begin,flush=True)
    z=sample(C,T,1.);ph=st[-1];mv,mj,recs=sm.marked_load(ph,z[:-2],ph.shift+z[-2:],first)
    rng=np.random.default_rng(7531);d=rng.normal(size=DIM);d/=np.linalg.norm(d);eps=1e-6
    # Fix real positive witness weights for the directional check. Reoptimizing the pose remains part of the value.
    def weighted(y,rec):
        ii=rec['labels'];w=np.array(rec['weights']);a=first[ii];b=y[ii]
        a=a-w@a;b=b-w@b;U,S,V=np.linalg.svd(a.T@(w[:,None]*b));hand=rec['sign']*np.sign(np.linalg.det(U@V))
        return np.sqrt(np.sum(w*((a@(U@np.diag([1.,1.,hand])@V)-b)**2).sum(1)))/ph.cap
    mvals=[]
    for sign in [-1,1]:
        trial=C.copy();trial[-1]+=sign*eps*d
        yy=marks(ph,trial,T);mvals.append([weighted(yy,r) for r in recs])
    fd=(np.array(mvals[1])-np.array(mvals[0]))/(2*eps);me=max(abs(fd-mj@d))
    if me>3e-5:raise ArithmeticError(('signed harmonic inverse mismatch',fd,mj@d,[(r['rotation_gap'],r['regularizing_mass']) for r in recs]))
    dz=[]
    for sign in [-1,1]:
        q=ph.state(z[:-2]+sign*eps*d[:-2],ph.shift+z[-2:]+sign*eps*d[-2:],False)[0];dz.append(q['energy'])
    _,grad=ph.state(z[:-2],ph.shift+z[-2:],False)
    de=abs((dz[1]-dz[0])/(2*eps)-grad@d)
    if de>2e-5:raise ArithmeticError(('unfiltered peak mismatch',de))
    print('joint density and both marked derivative checks',de,me,flush=True)
    hist=[];trust=.002;bundle=[]
    for step in range(12):
        q,raw,g,c,A=measured(st,C,T,first,True);nn=C.size
        AA=bmat([[A,csr_matrix(-np.ones((len(c),1)))]],format='csr')
        bd=[(-trust*(1.8 if j%DIM>=n.PARS else 1),trust*(1.8 if j%DIM>=n.PARS else 1)) for j in range(nn)]+[(0.,max(.01,q['excess']+.002))]
        lp=linprog(np.r_[g,24.],A_ub=AA,b_ub=-c,bounds=bd,method='highs')
        moved=False
        if lp.success:
            dC=lp.x[:-1].reshape(C.shape)
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                Q=C+alpha*dC
                try:cur,_=measured(st,Q,T,first)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                if score(cur)<score(q)-1e-8 and min(cur['macro'])>.301:
                    C=Q;moved=True;hist.append([step,alpha,cur]);trust=min(.0025,trust*1.1)
                    print('joint true density and actual physical cone step',step,alpha,cur,flush=True);break
        if not moved:trust*=.45
        np.savez_compressed(o/'exchanged-time-physical-normal-density-coefficients.npz',times=T,coefficients=np.vstack([np.zeros(DIM),C]),diameter_cap=cap)
        if trust<.00004:break
    ht=np.unique(np.r_[T,(T[:-1]+T[1:])/2,np.arange(47)/46,[u[0] for u in last]])
    sh=(83,93);gs=(151,161);ref=None;rows=[];x0=None;lm=None
    for t in ht:
        ph,ref=n.inputs(fam,interp(t,ct,cc),t,sh,gs,grid(49,51,.217).reshape(-1,2),cap,ref)
        d,_=gauge(ph,C,T);zero,_=gauge(ph,C*0,T);rows.append([t,d,zero])
        if t==0:x0=marks(ph,C,T)
        if t==1:lm=[signed_witness(x0,marks(ph,C,T),k)['lower']/cap for k in [1,-1]]
    report=dict(accepted=len(hist),new_time_parameters=len(T),held=len(ht),worst_final=max(x[1]['max_abs_log_density'] for x in rows),worst_before=max(x[2]['max_abs_log_density'] for x in rows),
       max_energy=max(x[1]['energy'] for x in rows),baseline_energy=max(x[2]['energy'] for x in rows),focal=max(x[1]['focal'] for x in rows),ball=max(x[1]['ball'] for x in rows),
       hres=max(x[1]['Hres'] for x in rows),both_signed=lm,fd=[de,me])
    print('time-exchanged actual global torus normal density and geometry',report,flush=True)
    (o/'time-exchanged-true-density-and-all-physical-gates.json').write_text(json.dumps([report,rows,hist,begin,picked],default=lambda x:x.item()))
if __name__=='__main__':main()
