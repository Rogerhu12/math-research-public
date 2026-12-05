"""Separate finite curvature and signed normal-ball supports on all retained surface samples."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r939_evaluate_both_true_finite_principal_curvature_pencils_and_all_ordered_rolling_chords_of_one_spatial_scalar_field as cone


class Pairs:
    def __init__(self,frame,parent,hard,opts):
        self.frame=frame;self.hard=hard
        rng=np.random.default_rng(81417+frame.j)
        n=len(parent['X'])
        self.ids=np.unique(np.r_[rng.choice(n,min(n,opts['contact_sites']),replace=False),
                       np.argsort(np.max(abs(parent['K']),axis=1))[-160:]])
        cloud=self.pack(parent);X=cloud['X'];N=cloud['N'];tree=cKDTree(X)
        nall=len(X);ii=[];jj=[]
        for sign in (1,-1):
            dist,sel=tree.query(X+sign*frame.r*N,k=9)
            lens=np.linalg.norm(X[sel]-X[:,None],axis=2)
            dist=np.where(lens>opts['min_chord'],dist,np.inf)
            idx=dist.argmin(axis=1);ds=dist[np.arange(nall),idx];dst=sel[np.arange(nall),idx]
            top=np.flatnonzero(np.isfinite(ds))
            worst=top[np.argsort(ds[top])[:opts['pair_count']]]
            ii.extend(worst);jj.extend(dst[worst])
        self.ids_pair=np.unique(np.column_stack((ii,jj)),axis=0);self.i,self.j=self.ids_pair.T
        d=X[self.j]-X[self.i];q=np.einsum('ni,ni->n',N[self.i],d);dist2=(d*d).sum(axis=1)
        self.r=np.minimum(frame.r,.9992*dist2/(2*np.maximum(abs(q),1e-14)))
        self.par=cloud
        self.signs=np.array((1,1,-1))

    def pack(self,Y):
        ih=self.ids;X,N=self.hard
        z=np.r_[Y['X'][ih],X];v=np.r_[Y['N'][ih],N]
        a=np.r_[Y['area_factor'][ih],np.ones(len(X))]
        ref=np.array([1,1,-1]);x=np.r_[z,z*ref];n=np.r_[v,v*ref];aa=np.r_[a,a]
        return dict(X=x,N=n,n=n*aa[:,None],area_factor=aa)

    def site(self,i):
        n=len(self.ids)+len(self.hard[0]);p=i%n
        sign=np.ones(3) if i<n else self.signs
        m=self.frame.b.size
        if p>=len(self.ids):return np.zeros(m),np.zeros((m,3))
        j=self.ids[p];f,g,_=self.frame.b.site(j);e=self.frame.e
        oldN=self.frame.F['N'][j]
        dn=(g[:-1]@e)[:,None]*oldN-(oldN@e)*g[:-1]
        return f[:-1],dn*sign

    def read(self,Y,number):
        P=self.par;Z=self.pack(Y)
        M,A=cone.ordered_margins(P,Z,self.i,self.j,self.r);cuts=[]
        for flat in np.argsort(M,axis=None)[:number]:
            k,order=np.unravel_index(flat,M.shape);val=M[k,order]
            if val>=-2e-10:break
            ii=self.i[k];jj=self.j[k];e=self.frame.e
            f,dn=self.site(ii);g,_=self.site(jj)
            d=Z['X'][jj]-Z['X'][ii];a=P['area_factor'][ii]
            c=a*(P['X'][jj]-P['X'][ii]);ell=Z['n'][ii]@P['N'][ii]
            if ell<=0:continue
            sg=-1 if order==0 else 1
            jac=(2*(c@e)*(g-f)+((c@c)/ell**2)*(dn@P['N'][ii])+
                 sg*2*self.r[k]*(dn@d+(Z['n'][ii]@e)*(g-f)))/a
            cuts.append((val,jac))
        return float(M.min()),float(A.min()),cuts


def finite(st,P,Y,pairs,budget,count):
    ms,ell,vs=cone.bend_margins(P,Y,budget,True)
    cuts=[]
    worst=np.unravel_index(ms.argmin(),ms.shape)
    if ell.min()<=0:return dict(bending=-1e3,chord=-1e3,orientation=float(ell.min())),[]
    order=np.argsort(ms,axis=None)
    bins=set()
    for k in order:
        i,sg=np.unravel_index(k,ms.shape)
        if ms[i,sg]>=-1e-8 or len(cuts)>=count:break
        site=tuple(np.floor(12*P['X'][i]).astype(int))+(sg,)
        if site in bins:continue
        bins.add(site);_,fg,hh=st.b.site(i);F=st.F;s=1 if sg else -1
        row=cone.bend_cut(P,Y,i,s,vs[i,sg],st.e,budget,fg[:-1],hh[:-1],F['T'][i],F['N'][i],F['II'][i])
        cuts.append((ms[i,sg],row))
    chord,actual,extra=pairs.read(Y,count);cuts.extend(extra)
    report=dict(bending=float(ms[worst]),chord=chord,actual_calibrated_ball=actual,
                orientation=float(ell.min()),curvature_site=[int(worst[0]),int(worst[1])],pair_count=len(pairs.i))
    return report,cuts


def solve(stages,data,C,weight,extra,trust):
    n=C.size;nf=len(stages);Ne=3*(nf+1);nv=n+Ne+n
    rows=[];rhs=[]
    for i,(st,dat) in enumerate(zip(stages,data)):
        for kind,base,local in dat[1]:
            g=np.zeros(nv);g[:n]=(st.band[:,None]*local).ravel();g[n+3*i+kind]=-1
            rows.append(g);rhs.append(-base)
        for kind in range(3):
            g=np.zeros(nv);g[n+3*i+kind]=1;g[n+3*nf+kind]=-1;rows.append(g);rhs.append(0.)
    for g,b in extra:
        rows.append(np.r_[g,np.zeros(Ne+n)]);rhs.append(b)
    eye=np.eye(n);z=np.zeros((n,Ne))
    A=np.r_[np.array(rows),np.c_[eye,z,-eye],np.c_[-eye,z,-eye]]
    obj=np.r_[np.zeros(n),np.tile(weight/nf,nf),weight,np.full(n,.002/n)]
    res=linprog(obj,A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],bounds=[(-trust,trust)]*n+[(0,None)]*(Ne+n),method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return res.x[:n].reshape(C.shape),float(res.fun)
