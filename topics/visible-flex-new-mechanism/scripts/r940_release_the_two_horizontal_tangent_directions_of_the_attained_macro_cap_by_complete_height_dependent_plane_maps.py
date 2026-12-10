"""Physical horizontal section maps on the attained sphere, fixed near its true waist and both poles."""
from pathlib import Path
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from scipy.interpolate import BSpline
from r940_correct_the_complete_repaired_cap_with_positive_vertical_stretches_in_exact_gram_and_convex_finite_focal_pencils import (
    Movie, Profile as Height, Table as HeightTable, independent as audit_height, Patched, scan, price, inverse_frame, pk, err, outer)
from r940_release_one_actual_initial_metric_on_the_repaired_whole_forward_cap_movie_with_integral_rolling_chord_guards import report

class Parent:
    def __init__(self,root,aux):
        self.movie=Movie(root,aux);self.S=self.movie.S;self.Z=self.movie.Z
        self.end=self.movie.end;self.r=.206213;self.height=None
        branches=list(aux.rglob('selected-positive-vertical-complete-cap.npz'))
        if len(branches)>1:raise ValueError('multiple selected height objects')
        checks=list(aux.rglob('complete-vertical-finite-pencils-and-independent-geometry.json'))
        if len(checks)!=1:raise ValueError('the independent vertical return is required')
        saved=json.loads(checks[0].read_text())
        if bool(saved['selected'])!=bool(branches):raise ValueError('height selection missing or duplicated')
        self.movie.working_radius=self.r
        audited={int(v['candidate']):v for v in saved['selections']}
        if 0 not in audited:raise ValueError('independent original spectrum missing')
        best=float(audited[0]['peak']);winner=0;fine=None
        for j,spectrum,focus,_,_ in sorted(saved['fine_states'],key=lambda v:v[1]):
            index=int(j)
            if not index or spectrum>=best-2e-8 or focus>=1:continue
            files=list(aux.rglob('actual-vertical-step-%02d.npz'%index))
            if len(files)!=1:raise ValueError('missing exact vertical coefficients')
            arr=np.load(files[0]);P=Height(arr['times']);c=arr['coeff']
            if not np.array_equal(P.knots,arr['knots']):raise ValueError('height definition mismatch')
            if index in audited:
                item=audited[index];g=item['peak'];k,sp,ordr,opp=item['geometry']
            else:
                if fine is None:fine=HeightTable(self.movie,P,43,61,saved['fine_times'],.413)
                rows,delta,match=audit_height(self.movie,P,fine,c,True)
                g=max(v['peak'] for v in rows);k=max(max(v['focal']) for v in rows);sp=min(min(v['support']) for v in rows)
                ordr=max(v['corrected_ordinary'] for v in rows);opp=min(x[1] for v in rows for x in v['held_ordinary_and_opposite'])
                print('PREVIOUSLY UNAUDITED VERTICAL STATE',index,g,k,sp,ordr,opp,delta,match,flush=True)
            if k<1 and sp>0 and ordr<1.000003 and opp>.999997 and g<best-2e-8:
                winner=index;best=g;self.height=(P,c)
        print('HEIGHT PARENT REQUIRES AN INDEPENDENT IMPROVEMENT OVER ZERO',winner,best,flush=True)
        if report(aux,'directed-initial-diameter-and-two-measured-focal-thresholds.json')['physical_initial_upper']>=10*self.r:raise ValueError('radius below initial diameter budget')
    def evaluate(self,t,y,u):
        F=self.movie.evaluate(t,y,u)
        return F if self.height is None else self.height[0].position(F,self.height[0].time(t)@self.height[1],12)
    def pole_bound(self,t,ep):
        T=self.movie.poles(t,ep);L=inverse_frame(self.movie.poles(0.,ep));A=L@T;G=A@A.T
        if self.height is None:return float(err(G))
        P,C=self.height
        return max(float(err(G+a*outer(A[:,2]))) for a in np.r_[0.,P.time(t)@C])

class Map:
    def __init__(self,times,high):
        self.t=np.asarray(times);self.hi=float(high);self.lo=.030
        if self.hi<=.070:raise ValueError('horizontal slab has no usable depth')
        cuts=self.lo+(self.hi-self.lo)*np.array([.035,.085,.16,.25,.36,.49,.63,.77,.90])
        self.knots=np.r_[[self.lo]*4,cuts,[self.hi]*4]
        count=len(self.knots)-4
        self.B=BSpline(self.knots,np.eye(count)[:,3:-3],3);self.D=self.B.derivative();self.DD=self.D.derivative()
        self.shape=(len(self.t)-1,count-6,2,2);self.size=int(np.prod(self.shape))
    def time(self,t):
        return Height.time(self,t)
    def basis(self,z):
        s=np.clip(abs(z),self.lo,self.hi)
        return self.B(s),self.D(s)*np.sign(z)[:,None],self.DD(s)
    def local(self,X,c,jet=None):
        z=X[:,0,2];B,D,H=self.basis(z) if jet is None else jet
        A,E,Q=[np.einsum('nk,kij->nij',q,c) for q in (B,D,H)]
        out=np.zeros_like(X)
        def mul(m,p):return np.einsum('nij,nj->ni',m,p)
        x=X[:,:,:2];az=mul(E,x[:,0]);azz=mul(Q,x[:,0])
        out[:,0,:2]=mul(A,x[:,0])
        for i in (1,2):
            out[:,i,:2]=mul(A,x[:,i])+az*X[:,i,2,None]
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            zi=X[:,i,2,None];zj=X[:,j,2,None]
            out[:,k,:2]=mul(A,x[:,k])+mul(E,x[:,i])*zj+mul(E,x[:,j])*zi+azz*zi*zj+az*X[:,k,2,None]
        return out
    def at(self,X,t,coeff):return X+self.local(X,np.tensordot(self.time(t),coeff,axes=1))
    def columns(self,X):
        shape=self.shape[1:];d=int(np.prod(shape));q=self.basis(X[:,0,2])
        return np.stack([self.local(X,v.reshape(shape),q) for v in np.eye(d)],axis=-1)

class Guard(Patched):
    def __init__(self,P,rmap,C):self.M=P;self.S=P.S;self.reg=self;self.rmap=rmap;self.C=C
    def evaluate(self,t,y,u):return self.rmap.at(self.M.evaluate(t,y,u),t,self.C)
    def value(self,t,y,u,patched):return self.evaluate(t,y,u)

def geometry(X,L,r,orientation=1.):
    T=X[:,1:3];E=L@T
    normal=np.cross(T[:,0],T[:,1]);length=np.linalg.norm(normal,axis=1)
    normal*=orientation/length[:,None]
    h=np.einsum('nij,nj->ni',X[:,3:],normal)
    form=np.stack((h[:,0],h[:,1],h[:,1],h[:,2]),axis=1).reshape(-1,2,2)
    B=L@form@L.swapaxes(-1,-2);G=E@E.swapaxes(-1,-2);U=np.linalg.inv(np.linalg.cholesky(G))
    f=r*abs(np.linalg.eigvalsh(U@B@U.swapaxes(-1,-2))).max(axis=-1)
    support=np.einsum('ni,ni->n',X[:,0],normal)
    return err(G),f,support,E,normal,length,G,B

class Table:
    def __init__(self,M,P,n,m,ts,shift):
        self.M=M;self.P=P;self.ts=np.array(ts)
        y,u=np.meshgrid(np.unique(np.r_[0.,(np.arange(n)+shift)/n,np.arange(4,512,17)/512,.029998956703125,.3559217059375,1-4e-7]),
            np.unique(np.r_[(np.arange(m)+shift*.37)*2*np.pi/m,4.377176546121357,1.7989391243709782,4.747598626718759]),indexing='ij')
        self.y=y.ravel();self.u=u.ravel()
        if getattr(M,'hot',None):
            extra=np.unique(np.asarray(M.hot)[:,2:4],axis=0);self.y=np.r_[self.y,extra[:,0]];self.u=np.r_[self.u,extra[:,1]]
        data=[[] for t in ts]
        for j in range(0,len(self.y),125):
            for i,t in enumerate(ts):data[i].append(M.evaluate(t,self.y[j:j+125],self.u[j:j+125]))
        self.base=[np.concatenate(v) for v in data];self.L=inverse_frame(self.base[0][:,1:3])
        if any(min(abs(X[self.y==self.y.max(),0,2]))<P.hi+.004 for X in self.base):raise ValueError('new horizontal slab touches the sampled polar collar')
        ep=M.Z.sample(np.array([.5]),np.zeros(1)).parent.source.patch.ep
        self.orientation=[]
        for X in self.base:
            cross=np.cross(X[:,1],X[:,2]);self.orientation.append(1. if np.median(np.einsum('na,na->n',X[:,0],cross))>0 else -1.)
        self.pole=np.array([M.pole_bound(t,ep) for t in ts])
    def price(self,C):
        g=[];f=[];s=[]
        for X,t,sgn in zip(self.base,self.ts,self.orientation):
            e,k,sm,*_=geometry(self.P.at(X,t,C),self.L,self.M.r,sgn)
            g.append(e);f.append(k);s.append(sm-self.M.r)
        return np.array(g),np.array(f),np.array(s)
    def extrema(self,C,count):
        e,f,s=self.price(C)
        return [set(np.argsort(a)[-count:])|set(np.argsort(b)[-count:])|{int(c.argmin())} for a,b,c in zip(e,f,s)]
    def peak(self,price):
        g,f,s=price
        return max(float(g.max()),float(self.pole.max())),float(f.max()),float(s.min())

def deriv(X,L,Q,rate,orientation):
    _,_,support,T,n,length,G,B=geometry(X,L,rate,orientation)
    E=np.einsum('nij,njak->niak',L,Q[:,1:3])
    dG=np.einsum('nia,njak->nijk',T,E);dG+=dG.swapaxes(1,2).copy()
    a=X[:,1];b=X[:,2];dn=np.cross(Q[:,1].transpose(0,2,1),b[:,None,:])+np.cross(a[:,None,:],Q[:,2].transpose(0,2,1))
    dn-=n[:,None,:]*np.einsum('nka,na->nk',dn,n)[:,:,None];dn*=orientation/length[:,None,None]
    dh=np.einsum('nhak,na->nhk',Q[:,3:],n)+np.einsum('nha,nka->nhk',X[:,3:],dn)
    dII=np.stack((dh[:,0],dh[:,1],dh[:,1],dh[:,2]),axis=1).reshape(len(X),2,2,-1)
    dB=np.einsum('nai,nijk,nbj->nabk',L,dII,L)
    ds=(np.einsum('nak,na->nk',Q[:,0],n)+np.einsum('na,nka->nk',X[:,0],dn))
    return G,B,dG,dB,E,support-rate,ds
def step(P,C,tables,trust):
    n=C.size;extra=any(hasattr(t,"darboux") for t,_ in tables);dim=n+3+int(extra);rows=[];right=[];cones=[]
    def append(matrix,b,cone):
        rows.append(sparse.csc_matrix(matrix));right.extend(np.ravel(b));cones.append(cone)
    def put(matrix,b,cone):append(-matrix,b,cone)
    for tab,sites in tables:
        for j,(t,which) in enumerate(zip(tab.ts,sites)):
            if t==0:continue
            ids=np.array(sorted(which),int);Y=tab.base[j][ids]
            X=P.at(Y,t,C);cols=P.columns(Y);w=P.time(t);r=tab.M.r
            G,B,dG,dB,E,sm,dsm=deriv(X,tab.L[ids],cols,r,tab.orientation[j])
            def full(v):return (v[...,None,:]*w.reshape((1,)*(v.ndim-1)+(-1,1))).reshape(v.shape[:-1]+(n,))
            def psd(value,derivative,err=0.,fslack=0.,quad=0.):
                K=np.zeros((3,dim));K[:,:n]=full(pk(derivative.transpose(2,0,1)).T);K[0,n:n+3]=[err,fslack,quad]
                put(K,pk(value),clarabel.SecondOrderConeT(3))
            if extra and hasattr(tab,'darboux'):
                actual,jac=tab.darboux(j,ids,X,cols)
                active=np.linalg.norm(jac,axis=1)>1e-8
                for sign in (-1,1):
                    if not np.any(active):continue
                    D=np.zeros((active.sum(),dim));D[:,:n]=-sign*full(jac[active]);D[:,-1]=1.
                    put(D,-sign*actual[active],clarabel.NonnegativeConeT(int(active.sum())))
            for i in range(len(ids)):
                diff=G[i]-np.eye(2)
                psd(diff,dG[i],err=1.);psd(-diff,-dG[i],err=1.,quad=-1.)
                for sign in (-1,1):psd(G[i]+sign*r*B[i],dG[i]+sign*r*dB[i],fslack=1.)
                k=np.zeros((8,dim));k[0,n+2]=1.;k[-1,n+2]=-1.;k[1:-1,:n]=2*full(E[i].reshape(6,-1))
                put(k,[1.,0.,0.,0.,0.,0.,0.,1.],clarabel.SecondOrderConeT(8))
                k=np.zeros((1,dim));k[0,:n]=full(dsm[i]);k[0,n+1]=1.
                put(k,[sm[i]],clarabel.NonnegativeConeT(1))
    for sg in (-1,1):
        append(sparse.hstack((sg*sparse.eye(n),sparse.csc_matrix((n,dim-n)))),
            np.minimum(trust,.075-sg*C.ravel()),clarabel.NonnegativeConeT(n))
    Q=np.zeros((dim-n,dim));Q[:,n:]=np.eye(dim-n);put(Q,np.zeros(dim-n),clarabel.NonnegativeConeT(dim-n))
    S=clarabel.DefaultSettings();S.verbose=False;S.max_iter=100
    obj=np.r_[np.zeros(n),1.,8.,.015]
    if extra:obj=np.r_[obj,P.darboux_weight]
    prob=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.0003),np.zeros(dim-n)],format='csc'),obj,
        sparse.vstack(rows,format='csc'),np.asarray(right),cones,S)
    sol=prob.solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return None
    return np.asarray(sol.x[:n]).reshape(P.shape)

def test_columns(M,P,X):
    rng=np.random.default_rng(119);n=len(X);t=P.t[-1];J=P.columns(X)
    c=rng.normal(size=P.shape[1:])*.0007
    step1=P.local(X,c);step2=np.einsum('niak,k->nia',J,c.ravel())
    L=inverse_frame(X[:,1:3]);D=deriv(X,L,J,M.r,1.)
    delta=2e-4
    plus=geometry(X+delta*step1,L,M.r);minus=geometry(X-delta*step1,L,M.r)
    errors=[float(np.max(abs(step1-step2)))]
    for i,k in ((6,2),(7,3),(2,6)):
        centered=(plus[i]-minus[i])/(2*delta);analytic=D[k]@c.ravel()
        errors.append(float(abs(centered-analytic).max()/max(1.,abs(analytic).max())))
    if max(errors)>2e-6:raise ValueError(('physical six-jet and pencil column audit',errors))
    return errors

def local_prices(M,P,C,t,ys,us):
    X=M.evaluate(t,ys,us);L=inverse_frame(M.evaluate(0.,ys,us)[:,1:3]);Y=P.at(X,t,C)
    return geometry(Y,L,M.r)[:2]
def track(M,P,C,seeds):
    ans=[]
    for seed in seeds:
        val,t,y,u=seed
        for k in range(5):
            s=.53**k
            a=np.unique(np.clip(np.r_[y+.009*s*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-4e-7))
            b=(u+.071*s*np.arange(-1,2))%(2*np.pi);a,b=np.meshgrid(a,b,indexing='ij');a=a.ravel();b=b.ravel()
            for h in np.unique(np.clip(t+.002*s*np.arange(-1,2),0.,M.end)):
                _,f=local_prices(M,P,C,float(h),a,b);i=int(f.argmax())
                if f[i]>val:val,t,y,u=float(f[i]),float(h),float(a[i]),float(b[i])
        ans.append([val,t,y,u])
    return ans

def audit(M,P,C,H,basefocus):
    guard=Guard(M,P,C);bad=[];seeds=[];initial=None;G=[];minSup=10.;maxOrd=0.;minOpp=10.
    for j,t in enumerate(H.ts):
        X=P.at(H.base[j],t,C);v,e,f=price(np.stack((H.base[0],X)),M.r,True)
        support=min(v['support']);ordinary=max(x[0] for x in v['held_ordinary_and_opposite'])
        if ordinary>=1.000003:
            if initial is None:initial=scan(guard,0.,H.base[0],H.y,H.u,guard.seam(0.),True)
            stable=scan(guard,float(t),X,H.y,H.u,guard.seam(t),True)
            ordinary=max(initial['stable'],stable['stable'])*M.r/(M.S.world.D/10)
        opposite=min(x[1] for x in v['held_ordinary_and_opposite'])
        G.append(max(v['peak'],H.pole[j]));i=int(f[-1].argmax())
        seeds.append([float(f[-1,i]),float(t),float(H.y[i]),float(H.u[i])])
        maxOrd=max(maxOrd,ordinary);minOpp=min(minOpp,opposite);minSup=min(minSup,support)
        if max(v['focal'])>=1 or ordinary>=1.000003 or opposite<=.999997 or support<=0:bad.append([float(t),max(v['focal']),ordinary,opposite,support])
    distinct=[]
    for z in sorted(seeds+basefocus,reverse=True):
        if all(abs(z[1]-x[1])>.001 or abs(z[2]-x[2])>.013 or abs(np.angle(np.exp(1j*(z[3]-x[3]))))>.12 for x in distinct):distinct.append(z)
        if len(distinct)>=7:break
    advanced=track(M,P,C,[[local_prices(M,P,C,z[1],np.array([z[2]]),np.array([z[3]]))[1][0],*z[1:]] for z in distinct])
    peak=max(z[0] for z in seeds+advanced)
    return dict(peak=max(G),focal=float(peak),ordinary=maxOrd,opposite=minOpp,support=minSup,extrema=advanced,bad=bad,accepted=bool(not bad and peak<1))
def height_circle_equations(M,t,zstar,n=23):
    from scipy.optimize import linprog
    us=2*np.pi*(np.arange(n)+.217)/n;yy=np.linspace(0.,1-5e-7,37)
    a,b=np.meshgrid(yy,us,indexing='ij');pos=[]
    for k in range(0,a.size,85):pos.extend(M.evaluate(t,a.ravel()[k:k+85],b.ravel()[k:k+85])[:,0,2])
    z=np.array(pos).reshape(a.shape)-zstar
    i,j=np.where(z[:-1]*z[1:]<0);lo=yy[i].copy();hi=yy[i+1].copy();u=us[j]
    if not len(u):return dict(time=float(t),height=float(zstar),roots=0)
    direction=np.sign(z[i+1,j]);mid=(lo+hi)/2
    for _ in range(32):
        mid=(lo+hi)/2;test=(M.evaluate(t,mid,u)[:,0,2]-zstar)*direction
        hi=np.where(test>=0,mid,hi);lo=np.where(test<0,mid,lo)
    mid=(lo+hi)/2;F=M.evaluate(0.,mid,u);X=M.evaluate(t,mid,u);T=F[:,1:3];L=inverse_frame(T)
    G=T@T.swapaxes(1,2);nrm=np.cross(T[:,0],T[:,1]);nrm/=np.linalg.norm(nrm,axis=1)[:,None]
    gam=(F[:,3:]@T.swapaxes(1,2))@np.linalg.inv(G)
    II=(F[:,3:]*nrm[:,None,:]).sum(axis=2);Z=X[:,1:3,2];der=X[:,3:,2]-np.einsum('nji,ni->nj',gam,Z)
    def sym(h):return np.stack((h[:,0],h[:,1],h[:,1],h[:,2]),axis=1).reshape(-1,2,2)
    K=np.linalg.det(L@sym(II)@L.swapaxes(-1,-2));H=L@sym(der)@L.swapaxes(-1,-2)
    v=np.einsum('nij,nj->ni',L,Z);grad=(v*v).sum(axis=1);tang=np.stack((-v[:,1],v[:,0]),axis=1)
    row1=np.linalg.det(H)+K*grad;row2=.5*np.einsum('ni,nij,nj->n',tang,H,tang)
    normal=np.maximum(1.,abs(K));A=np.column_stack((row1,row2))/normal[:,None];k=K/normal
    roof=np.c_[np.r_[A,-A],-np.ones(2*len(u))]
    lp=linprog([0.,0.,1.],A_ub=roof,b_ub=np.r_[k,-k],bounds=[(0.,1/max(1e-20,float(grad.max()))),(None,None),(0,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    return dict(time=float(t),height=float(zstar),roots=len(u),height_error=float(abs(X[:,0,2]-zstar).max()),
        original_height_residual=float(abs(A[:,0]-k).max()),w=float(lp.x[0]),wz=float(lp.x[1]),residual=float(lp.x[2]))

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Parent(root,aux)
    knots=np.unique(np.r_[0.,.036,.073,.096,.128,.148,.1575,M.end])
    ts=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,.15975,.160194809375,.16125,.16275,M.end])
    probe=[abs(M.evaluate(t,np.full(4,1-2e-7),np.arange(4)*np.pi/2)[:,0,2]).min() for t in ts]
    P=Map(knots,.73*min(probe));C=np.zeros(P.shape)
    W=Table(M,P,18,28,knots,.341);H=Table(M,P,24,36,ts,.631)
    gate=test_columns(M,P,W.base[-1][::max(1,len(W.y)//29)])
    h1=W.extrema(C,5);h2=H.extrema(C,2)
    def combine(A,B):
        a=W.peak(A);b=H.peak(B)
        return [max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2])]
    base=combine(W.price(C),H.price(C));cur=base;trust=.009;series=[C.copy()];log=[]
    print('ACTUAL HORIZONTAL SURFACE PARENT',M.height is not None,base,P.hi,'FULL RESPONSE',gate,flush=True)
    for j in range(14):
        d=step(P,C,[(W,h1),(H,h2)],trust)
        if d is None:
            trust*=.55
            continue
        best=None
        for k in range(8):
            trial=C+2.**-k*d
            pw=W.price(trial);ph=H.price(trial);v=combine(pw,ph)
            for sets,result in ((h1,pw),(h2,ph)):
                for a,b,c,ss in zip(*result,sets):ss.update([int(a.argmax()),int(b.argmax()),int(c.argmin())])
            if v[1]>=max(base[1],.99994)+5e-9 or v[2]<=0 or v[0]>=cur[0]-4e-8:continue
            if best is None or v[0]<best[0][0]:best=(v,trial,k)
        if best is None:
            trust*=.48
            if trust<.00008:break
            continue
        cur,C,k=best;series.append(C.copy());log.append([j,k,*cur]);trust=min(.019,trust*1.17)
        np.savez_compressed(out/('actual-horizontal-section-step-%02d.npz'%(len(series)-1)),coeff=C,time=P.t,spline=P.knots,height_parent=M.height is not None)
        print('ACTUAL SECTION UPDATE',log[-1],flush=True)
    ts=np.unique(np.r_[ts,np.linspace(0,M.end,29),.15831,.16008,.16168,.16248,.1631])
    F=Table(M,P,47,67,ts,.417)
    order=sorted(range(len(series)),key=lambda i:F.peak(F.price(series[i]))[0])
    records=[];seeds=[];chosen=None;oldg=None
    for i in [0]+[i for i in order if i][:6]:
        v=audit(M,P,series[i],F,seeds);records.append((i,v));seeds+=v['extrema']
        if not i:oldg=v['peak']
        if i and v['accepted'] and v['peak']<oldg-2e-8 and (chosen is None or v['peak']<chosen[1]):
            chosen=[i,v['peak']]
            np.savez_compressed(out/'selected-horizontal-section-movie.npz',coeff=series[i],time=P.t,spline=P.knots,height_parent=M.height is not None)
        print('INDEPENDENT TWO-SIDED TRUE HORIZONTAL SECTION',i,v,flush=True)
    (out/'horizontal-section-whole-world-audits.json').write_text(json.dumps(dict(parent_height=M.height is not None,gate=gate,work=log,base=base,records=records,selected=chosen)))
    print('SELECTED HORIZONTAL SECTION',chosen,'ACTUAL PHASES AND SITES',len(ts),len(F.y),flush=True)
    circles=[height_circle_equations(M,float(t),float(z)) for t in [0.,.092,M.end] for z in [.16*P.hi,.43*P.hi,.77*P.hi]]
    (out/'true-height-circle-two-column-darboux-equations.json').write_text(json.dumps(circles))
    print('RELEASED HORIZONTAL PLANE HEIGHT CIRCLE EQUATIONS',circles,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
