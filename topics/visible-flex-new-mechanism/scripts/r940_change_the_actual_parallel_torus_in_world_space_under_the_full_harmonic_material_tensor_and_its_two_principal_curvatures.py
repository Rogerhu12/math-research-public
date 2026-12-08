"""Move the complete signed parallel in a finite ambient field at nine times.

All tensor comparisons use the same positive material atlas from the
previous independent solve. At a time between knots the two ambient fields
are evaluated on the actual physical surface at that time. Area is normalized
after composition. The image and all macroscopic labels move together.
"""
from pathlib import Path
from fractions import Fraction as F
import json,time
import numpy as np
from flint import ctx
from scipy.optimize import linprog
from scipy.spatial.distance import pdist,squareform
import r940_compute_three_true_material_derivatives_of_the_composed_parallel_torus_and_check_its_three_scalar_residuals as jet
import r940_measure_the_full_harmonic_material_metric_and_all_terminal_two_mark_translations_of_the_area_normalized_parallel_torus as chart
par=jet.par
R=.954
DMAX=9.4835+2*17/625
WIDTH=1.45
NT=9
K=30
tr=np.swapaxes

def linear(values,t):
    a=float(t)*(len(values)-1);k=min(len(values)-2,int(np.floor(a)))
    return (1-(a-k))*values[k]+(a-k)*values[k+1]

def areas(W):
    return np.linalg.norm(np.cross(W[:,1],W[:,2]),axis=1)

def normals(W):
    n=np.cross(W[:,1],W[:,2])
    return n/np.linalg.norm(n,axis=1)[:,None]

class Movie:
    def __init__(self):
        self.s=chart.Scene();self.s.m.outward=self.s.gauge
        d=np.load(next(Path('positive-charts').rglob('positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz')))
        self.co=d['coefficients']/int(d['Q']);self.origins=d['origins'];self.z=chart.grid(64,40)
        shift=np.mod(np.rint(self.origins[-1]*[64,40]).astype(int),[64,40])
        ix=np.flatnonzero(np.all(d['endpoint_beta']==shift,axis=1))
        if len(ix)!=1:raise ValueError('missing fixed registered witness weights')
        self.weights=d['material_weights_2p24'][ix[0]]/2**24
        self.anchor=[];self.direction=[];self._map={};self._center={}
    def registered(self,t,z,raw=False):
        # Material derivatives are wrt original raw p, whose area weights are
        # used below; mt is the exact transformation of the tangent basis.
        p,mt,er=chart.invert(linear(self.co,t),z+linear(self.origins,t))
        if raw:
            X,T=self.s.physical(t,p);return X,mt@T
        W,_=jet.all_jets(self.s.m,t,p,float(jet.fixed.OFFSET))
        return W,mt,p
    def sites(self,t,data,score):
        W,mt,p=data;idx=[]
        for i in np.r_[np.argsort(-score),np.arange(len(W))]:
            if all(np.linalg.norm(W[i,0]-W[j,0])>1.15 for j in idx):idx.append(i)
            if len(idx)==K:break
        if len(idx)!=K:raise RuntimeError('not enough physical sites')
        return W[idx,0].copy(),normals(W[idx]).copy()
    def mapped(self,t):
        if t not in self._map:
            p=chart.grid(99,57,(.339,.163))
            raw=self.s.m.six(t,p);f=par.fundamental(raw,self.s.gauge)
            x=f['X']+float(jet.fixed.OFFSET)*f['N']
            T=f['T']+float(jet.fixed.OFFSET)*f['Nt']
            self._map[t]=(x,T)
        return self._map[t]

def columns(W,centers,directions):
    # Actual ambient nonrigid values/first/second derivatives; also permit
    # independent normal and two nonseparable broad world-direction fields.
    n=len(W);k=len(centers);out=np.empty((n,6,3,k))
    for j,(a,v) in enumerate(zip(centers,directions)):
        y=W[:,0]-a
        iv=1./WIDTH**2;q=np.exp(-.5*iv*np.einsum('pi,pi->p',y,y))
        s=np.einsum('pi,pji->pj',y,W[:,1:3])
        h=np.einsum('pi,pji->pj',y,W[:,3:])+np.stack((
             (W[:,1]*W[:,1]).sum(1),(W[:,1]*W[:,2]).sum(1),(W[:,2]*W[:,2]).sum(1)),axis=1)
        e=np.empty((n,6));e[:,0]=q;e[:,1:3]=-iv*q[:,None]*s
        e[:,3:]=q[:,None]*(iv**2*s[:,[0,0,1]]*s[:,[0,1,1]]-iv*h)
        out[:,:,:,j]=e[:,:,None]*v
    return out

def area_cols(X,T,c,n):
    y=X[:,None,:]-c;v=np.exp(-.5*np.sum(y*y,axis=2)/WIDTH**2)
    return -np.einsum('pki,pai,pk,kd->padk',y,T,v,n,optimize=True)/WIDTH**2

def neighboring(t):
    a=float(t)*(NT-1);k=min(NT-2,int(a));return [(k,1-(a-k)),(k+1,a-k)]

def state(m,t,data,c,draw=False):
    W,mt,p=data;w=W.copy();x,T=m.mapped(t);tan=T.copy()
    for k,f in neighboring(t):
        if not f or not np.any(c[k]):continue
        C=columns(W,m.anchor[k],m.direction[k]);w+=f*(C@c[k])
        tan+=f*(area_cols(x,T,m.anchor[k],m.direction[k])@c[k])
    a=np.linalg.norm(np.cross(tan[:,0],tan[:,1]),axis=1)
    sf=np.sqrt(m.s.area/a.mean());q=sf*w
    u=mt@q[:,1:3];n=normals(q);h=np.einsum('pi,pji->pj',n,q[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    S=q[:,1:3];L=np.linalg.inv(np.linalg.cholesky(S@tr(S,1,2)))
    cur=np.linalg.eigvalsh(L@h@tr(L,1,2))
    return dict(W=q,mat=u,scale=sf,cur=cur,raw=w,area_tan=tan,area=a)

def stretches(F,white):
    m=white@F['mat'];v,dirs=np.linalg.eigh(m@tr(m,1,2))
    return v,dirs,m

def phase_update(m,t,data,c,L,material_load=None,material_trust=.0008):
    k=int(t*(NT-1));W,mt,p=data;S=state(m,t,data,c)
    C=columns(W,m.anchor[k],m.direction[k]);x,T=m.mapped(t);aC=area_cols(x,T,m.anchor[k],m.direction[k])
    st=S['area_tan'];G=st@tr(st,1,2)
    ell=np.einsum('p,pij,pjd,pidk->k',S['area'],np.linalg.inv(G),st,aC,optimize=True)/S['area'].sum()
    J=S['scale']*C-S['W'][:,:,:,None]*ell/2
    eig,dirs,uw=stretches(S,L);log=np.log(eig)
    nm=0 if material_load is None else material_load.shape[-1]
    dU=np.einsum('pab,pbc,pcdk->padk',L,mt,J[:,1:3],optimize=True)
    if nm:dU=np.concatenate((dU,material_load),axis=-1)
    rows=[];rhs=[]
    for a in (0,1):
        v=dirs[:,:,a]
        d=2*np.einsum('pa,pad,pb,pbdk->pk',v,uw,v,dU,optimize=True)/eig[:,a,None]
        ids=np.unique(np.r_[np.argsort(-abs(log[:,a]))[:185],np.arange(0,len(v),max(1,len(v)//120))])
        for sg in (-1.,1.):
            rows.append(np.column_stack((sg*d[ids],-np.ones(len(ids)))))
            rhs.extend(-sg*log[ids,a])
    # The active focal rows use the full differential of both true forms.
    # This prevents a physical curvature conflict from being hidden in the norm.
    S0=S['W'];t0=S0[:,1:3];g=t0@tr(t0,1,2);inv=np.linalg.inv(g);N=normals(S0)
    B=np.einsum('pi,pji->pj',N,S0[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    Q=np.linalg.inv(np.linalg.cholesky(g));ks,V=np.linalg.eigh(Q@B@tr(Q,1,2))
    normals_drv=-np.einsum('pai,pab,pbjk,pj->pik',t0,inv,J[:,1:3],N,optimize=True)
    dB0=np.einsum('pik,pji->pjk',normals_drv,S0[:,3:])+np.einsum('pi,pjik->pjk',N,J[:,3:])
    dB=dB0[:,[0,1,1,2]].reshape(-1,2,2,len(c[k]))
    for a in (0,1):
        dl=np.einsum('pa,pab->pb',V[:,:,a],Q)
        dk=np.einsum('pi,pijk,pj->pk',dl,dB,dl,optimize=True)-2*ks[:,a,None]*np.einsum('pa,pad,pb,pbdk->pk',dl,t0,dl,J[:,1:3],optimize=True)
        ia=np.argsort(-abs(ks[:,a]))[:135]
        for sg in (1.,-1.):
            rows.append(np.column_stack((sg*dk[ia],np.zeros((len(ia),nm+1)))))
            rhs.extend(1/R-sg*ks[ia,a])
    A=np.vstack(rows);lp=linprog(np.r_[np.zeros(len(c[k])+nm),1.],A_ub=A,b_ub=rhs,bounds=[(-.018,.018)]*len(c[k])+[(-material_trust,material_trust)]*nm+[(0,None)],method='highs')
    if not lp.success:return np.zeros(len(c[k])+nm)
    return lp.x[:-1]

def costs(m,t,data,c,white,remote):
    S=state(m,t,data,c);v,dirs,uw=stretches(S,white);log=np.log(v)
    k=S['cur'];rinv=1/float(abs(k).max());out=rinv
    if remote:
        a=np.arange(len(k))[::3];W=S['W'][a];nu=m.s.gauge*normals(W)
        kval=np.sort(k[a]*m.s.gauge,axis=1)
        ri,ro=par.signed_radii(W[:,0],nu,data[2][a],kval)
        out=min(rinv,ri,ro)
    return np.array([float(abs(log).max()),float(abs(v-1).max()),float(np.mean(log**2)),out,rinv])

def summary(rows):
    x=np.asarray(rows);return [float(x[:,0].max()),float(x[:,1].max()),np.sqrt(x[:,2].mean()).item(),float(x[:,3].min()),float(x[:,4].min())]

def endpoint(m,c):
    xx=[]
    for t in (F(0),F(1)):
        X,T=m.registered(t,m.z,True);S=state(m,t,m.ends[int(t)],c);sf=S['scale']
        w=X.copy()
        for k,f in neighboring(t):
            if f and np.any(c[k]):
                q=np.exp(-.5*np.sum((X[:,None]-m.anchor[k])**2,axis=-1)/WIDTH**2)
                w+=f*(q*c[k])@m.direction[k]
        xx.append(sf*w)
    diff=abs(pdist(xx[0])-pdist(xx[1]));idx=np.unravel_index(np.argmax(squareform(diff)),(len(xx[0]),len(xx[0])))
    weights=m.weights
    a,b=[x-np.sum(weights[:,None]*x,axis=0) for x in xx]
    corr=(a*weights[:,None]).T@b
    pro=np.sqrt(max(0.,np.sum(weights*(np.sum(a*a,1)+np.sum(b*b,1)))-2*np.linalg.svd(corr,compute_uv=False).sum()))
    return dict(pair=float(diff.max()/2),material=max(float(diff.max()/2),float(pro)),weights=float(pro),indices=list(map(int,idx)),terminal_span=float(pdist(xx[1]).max()))

def main():
    tic=time.monotonic();ctx.prec=120;m=Movie()
    kn=[F(i,8) for i in range(NT)]
    def layout(fractions,nx,ny,off):
        z=chart.grid(nx,ny,off);pieces=[m.registered(t,z) for t in fractions];T0=pieces[0][1]@pieces[0][0][:,1:3]
        a,b=m.mapped(F(0));s0=np.sqrt(m.s.area/np.linalg.norm(np.cross(b[:,0],b[:,1]),axis=1).mean())
        L=np.linalg.inv(np.linalg.cholesky((T0@tr(T0,1,2))*s0**2));return pieces,L
    train,L=layout(kn,71,39,(.347,.229));cv=np.zeros((NT,K))
    m.ends={0:train[0],1:train[-1]}
    for k,(t,data) in enumerate(zip(kn,train)):
        W,row,p=data;U=L@row@W[:,1:3];q=np.linalg.eigvalsh(U@tr(U,1,2))
        C,n=m.sites(t,data,np.max(abs(np.log(q)),axis=1));m.anchor.append(C);m.direction.append(n)
    m.anchor=np.asarray(m.anchor);m.direction=np.asarray(m.direction)
    ht=[F(i,24) for i in range(25)];held,Lh=layout(ht,93,51,(.627,.413))
    def retest(parameters,times,world,wh):
        return summary([costs(m,t,x,parameters,wh,True) for t,x in zip(times,world)])
    initial=retest(cv,ht,held,Lh);history=[];accepted_steps=0;base=initial;st=endpoint(m,cv)
    for j in range(4):
        inc=np.zeros_like(cv)
        for k in range(1,NT):inc[k]=phase_update(m,kn[k],train[k],cv,L)
        accepted=0.;tests=[]
        for a in (1.,.5,.25,.125,.0625):
            q=cv+a*inc;v=retest(q,ht,held,Lh);marks=endpoint(m,q)
            tests.append([a,v,marks])
            if v[0]<base[0]-2e-5 and min(v[3],v[4])>min(R,initial[3]-.00005) and marks['material']>.3*DMAX+.001:
                base=v;cv=q;accepted=a;break
        print('TRUE SIGNED PARALLEL WORLD TENSOR STEP',j,accepted,base,flush=True)
        history.append(tests)
        if not accepted:break
        accepted_steps+=1
    xt=[F(i,40) for i in range(41)];pieces,Lx=layout(xt,109,61,(.413,.773))
    old=retest(np.zeros_like(cv),xt,pieces,Lx);new=retest(cv,xt,pieces,Lx);marks=endpoint(m,cv)
    if new[0]>=old[0] or new[3]<min(R,old[3]-.00005) or marks['material']<=.3*DMAX:use=False
    else:use=True
    chosen=cv if use else np.zeros_like(cv)
    out=dict(fine_parent=old,fine_candidate=new,accepted=use,actual_steps=accepted_steps,ambient_first_derivative_bound=float(np.exp(-.5)/WIDTH*np.sum(abs(cv),axis=1).max()),
             parent_marks=st,candidate_marks=marks,D0_upper=DMAX,centers=K*NT,seconds=time.monotonic()-tic)
    np.savez_compressed('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz',coef=chosen,proposed=cv,world_centers=m.anchor,world_directions=m.direction,chart_parent=48136110473,width=WIDTH)
    Path('held-full-physical-tensor-steps-and-the-two-real-terminal-displacements.json').write_text(json.dumps(dict(summary=out,full=history)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
