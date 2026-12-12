"""Change the true initial metric on a certified curvature collar by odd Gauss supports at exactly the old diameter."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import time
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
import protected_terminal_world as stored

old=stored.old
parent=old.parent
UNIT=1<<30
RUN=48946723559
HASH='4882bc26a284c8afe8452a96444a1da3f8d2e42ca391ac749223184017b87e9b'
CHOICE=2
OUT='true_new_initial_metric_from_odd_gauss_supports_at_the_same_diameter_on_the_accepted_terminal_torus.json'
PAR='odd_initial_gauss_support_coefficients_on_the_stronger_first_curvature_interval.npz'
axes=[(1,0,0,1),(0,1,0,1),(0,0,1,1),(3,4,0,5),(3,-4,0,5),(3,0,4,5),(3,0,-4,5),(0,3,4,5),(0,3,-4,5),(1,2,2,3)]
AX=np.array([[i/s,j/s,k/s] for i,j,k,s in axes])


def start_budget(K,tk,den,ep,cap,cells,nodes,scales,Basis,o):
    cover=old.base.repair.cover;cover.OUT=o;cover.DEN=den
    n,m=K.shape[1:3];g=np.stack(np.meshgrid((np.arange(3*n)+.5)/(3*n),(np.arange(3*m)+.5)/(3*m),indexing='ij'),axis=-1).reshape(-1,2)
    price=np.max(abs(old.frame(Basis(g,n,m,2).jets(K[0].astype(float)/den))[3]))*float(cap/10)
    guess=max(1,min(1536,int(np.floor((1./price-1)*4096*.63))))
    stop=int(os.environ['BOUR_SCIENCE_START'])+260*60;cover.prove(K,ep,[],stop,{},lambda:None)
    source=Path('c4reach.cpp').read_text();mark='        hier.clear();tiles.resize(n*m);'
    if source.count(mark)!=1:raise ValueError('unknown complete focal verifier')
    source=source.replace(mark,'        stat<<t<<" "<<scaleq<<" "<<fvisit<<" "<<fastpass<<" "<<affpass<<" "<<fleft<<" 0 0 0 0 0 0 0\\n";stat.flush();continue;\n'+mark)
    Path('initial_focal.cpp').write_text(source)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','initial_focal.cpp','-o','c4reach'],check=True)
    binary=o/'world-time-spline-sites.bin';stat=o/'continuous-new-full-step-slab-counts.txt'
    j,left,right,_=cells[0]
    if j!=0 or left!=0 or nodes[0]!=0:raise ValueError('unexpected initial clock')
    # Only the first pair of quintic controls is read by this focal-only test.
    notes=[]
    try:
        for b in sorted(set(max(1,guess//k) for k in (1,2,4,8,16,64)),reverse=True):
            if time.time()>stop-120:break
            for div in (2,8,32):
                f=right/div;v=f.denominator;a=f.numerator
                if np.max(abs(K[:2]))*int(v)>=2**53:continue
                end=(v-a)*K[0]+a*K[1]
                with binary.open('wb') as fp:
                    (K[0].astype('<f8')/den).tofile(fp);(end.astype('<f8')/(v*den)).tofile(fp)
                scale=int(min(scales[:2]));delta=F(b,4096)
                row=old.base.repair.run_cell(0,cap*(1+delta),scale,stat,stop)
                notes.append([b,f.numerator,f.denominator,row])
                if row[5]==0:
                    return delta,f,F(float(tk[1]))*f,float(price),notes
    finally:binary.unlink(missing_ok=True)
    return F(0),F(0),F(0),float(price),notes


def raw(K,tk,den,scales,nodes,B,t):
    s=np.interp(t,nodes,scales)/old.UNIT
    jets=s*B.jets(old.source_at(K,t,tk)/den)
    T,N,G,_,_=old.frame(jets)
    Bv=(jets[:,3:]@N[:,:,None])[...,0];II=np.empty_like(G)
    II[:,0,0]=Bv[:,0];II[:,0,1]=II[:,1,0]=Bv[:,1];II[:,1,1]=Bv[:,2]
    DN=-II@np.linalg.solve(G,T)
    return T,N,DN


def modes(N,DN,r):
    C=[]
    for e in AX:
        z=N@e;dz=DN@e
        row=(6*z[:,None,None]*e-6*z[:,None,None]**2*N[:,None,:])*dz[:,:,None]-2*z[:,None,None]**3*DN
        C.append(r*row)
    return np.array(C)


def taper(t,end):
    return max(0.,1-float(t)/end)**3 if end>0 else 0.


def qarb(x):
    x=F(x);return arb(int(x.numerator))/int(x.denominator)


def end_data(K,den,guards,ep,scales,cap):
    cover=old.base.repair.cover;cover.DEN=den
    cert=parent.clock.old.cert;cert.DEN=den
    info=[]
    for g in guards:
        xs=[cover.exact_jet(K[0],p,0,0) for p in g['q']];W=[]
        for p in g['q']:
            u=np.asarray(cover.exact_jet(K[0],p,1,0),dtype=object);v=np.asarray(cover.exact_jet(K[0],p,0,1),dtype=object)
            w=np.cross(u,v);d=qarb(w@w).sqrt();N=np.array([qarb(x)/d for x in w],dtype=object);vec=[]
            for i,j,k,scale in axes:
                e=np.array([qarb(F(a,scale)) for a in (i,j,k)],dtype=object);z=e@N
                vec.append(e*(3*z*z-qarb(F(3,4)))-N*(2*z**3))
            W.append(vec)
        Y=[[F(int(scales[-1]),old.UNIT)*v for v in cert.exact_point(K[-1],q)] for q in g['q']]
        info.append((np.asarray(xs,dtype=object),np.asarray(W,dtype=object),np.asarray(Y,dtype=object),np.asarray(g['weights'],dtype=np.int64),int(g['sign'])))
    def evaluate(coef):
        ans=[];err=[];quant=1<<42
        for X,W,Y,m,sg in info:
            Z=X.copy();rounding=F(0)
            for i in range(len(X)):
                for j in range(3):
                    ij=qarb(X[i,j])+qarb(cap/10)*sum((qarb(F(int(a),UNIT))*v for a,v in zip(coef,W[i,:,j])),arb(0))
                    Z[i,j]=F(round(float((ij*quant).mid())),quant)
                loss=sum((abs(qarb(X[i,j])+qarb(cap/10)*sum((qarb(F(int(a),UNIT))*v for a,v in zip(coef,W[i,:,j])),arb(0))-qarb(Z[i,j])) for j in range(3)),arb(0))
                rounding=max(rounding,F(float(np.nextafter(float(loss.upper()),np.inf))))
            price=(parent.clock.old.macros.rigorous(Z,Y,m,sg)-rounding)/cap
            ans.append([sg,price.numerator,price.denominator]);err.append([rounding.numerator,rounding.denominator])
        return dict(valid=all(10*a>3*b for _,a,b in ans),signed=ans,rounding=err)
    linear=[];rhs=[]
    for X,W,Y,m,sg in info:
        x=np.asarray(X,dtype=float);y=np.asarray(Y,dtype=float);weight=m/m.sum()
        x-=weight@x;y-=weight@y;U,sv,V=np.linalg.svd((x*weight[:,None]).T@y)
        rot=U@np.diag([1.,1.,sg*np.sign(np.linalg.det(U@V))])@V
        res=x-y@rot.T;dist=np.sqrt(np.sum(weight[:,None]*res**2))
        grad=np.einsum('p,pj,pij->i',weight,res,np.vectorize(float)(W))*float(cap/10)/dist
        linear.append(-grad/float(cap));rhs.append(max(0.,dist/float(cap)-.30005))
    return evaluate,np.asarray(linear),np.asarray(rhs)


def train(K,tk,den,scales,nodes,B,q,end,r,budget,M,mb):
    B1=parent.core.parent.geom.Basis(q,*K.shape[1:3],1)
    T0,N0,dN0=raw(K,tk,den,scales,nodes,B,0.);C0=modes(N0,dN0,r)
    W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));X=W@T0;Z0=W@C0
    rows=[];rhs=[];p=len(AX)
    for t in np.unique(np.r_[tk[::11],(np.arange(49)+.371)/49,tk[-12:],end*.5,1.]):
        if t<end:T,N,DN=raw(K,tk,den,scales,nodes,B,t)
        else:T=np.interp(t,nodes,scales)/old.UNIT*B1.jets(old.source_at(K,t,tk)/den)[:,1:3]
        Z=W@T;ev,V=np.linalg.eigh(Z@Z.swapaxes(1,2))
        C=taper(t,end)*(W@modes(N,DN,r)) if t<end else None
        for i,sg in [(0,-1),(1,1)]:
            cost=sg*(ev[:,i]-1);ix=np.argsort(-cost)[:26];v=V[ix,:,i];y=np.einsum('pi,pij->pj',v,Z[ix]);x=np.einsum('pi,pij->pj',v,X[ix])
            grad=-2*ev[ix,i,None]*np.einsum('pj,pi,mpij->pm',x,v,Z0[:,ix])
            if C is not None:grad+=2*np.einsum('pj,pi,mpij->pm',y,v,C[:,ix])
            rows.extend(np.c_[sg*grad,np.zeros((len(ix),p)),-np.ones(len(ix))]);rhs.extend(-cost[ix])
    rows.extend(np.c_[M,np.zeros((len(M),p+1))]);rhs.extend(mb)
    I=np.eye(p);rows.extend(np.c_[I,-I,np.zeros(p)]);rows.extend(np.c_[-I,-I,np.zeros(p)]);rhs.extend(np.zeros(2*p))
    rows.append(np.r_[np.zeros(p),np.ones(p),0.]);rhs.append(float(budget)/2)
    sol=linprog(np.r_[np.zeros(2*p),1.],A_ub=rows,b_ub=rhs,bounds=[(-1.,1.)]*p+[(0.,1.)]*p+[(0.,4.)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return np.trunc(UNIT*sol.x[:p]).astype(np.int64),float(sol.fun)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    K,tk,den,ep,R,cap,guards,cells,nodes,scales,data=stored.read(p)
    Basis=parent.core.parent.geom.Basis;site=parent.core.parent.points
    delta,frac,end0,price,notes=start_budget(K,tk,den,ep,cap,cells,nodes,scales,Basis,o);end=float(end0)
    D=dict(finished=False,source=RUN,zip=HASH,choice=CHOICE,true_D_unchanged=ep['D_rational'],radius=[(cap/10).numerator,(cap/10).denominator],
           world_definition='X_t + r*(1-t/T)_+^3 sum_j a_j*(W_ej(N_t)-3e_j/4)',stronger_initial_focal_tests=notes,spacing=[frac.numerator,frac.denominator],collar_end=[end0.numerator,end0.denominator],
           admissible_normal_radius_budget=[delta.numerator,delta.denominator],sample_initial_normalized_focal=price)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    if not delta:D.update(finished=True,selected=None);save();print('no strictly larger focal radius certified in the tested initial collar',price,flush=True);return
    end_price,M,mb=end_data(K,den,guards,ep,scales,cap)
    q=np.unique(np.vstack([site((41,47),.635),site((37,43),.319),data['worst'][CHOICE][0][1:],data['worst'][CHOICE][1][1:]]),axis=0)
    B=Basis(q,*K.shape[1:3],2);dirs=[];lin=[]
    for amount in (delta,delta/2):
        d0,y=train(K,tk,den,scales,nodes,B,q,end,float(cap/10),amount,M,mb);dirs.append(d0);lin.append(y)
    laws=[np.zeros(len(AX),dtype=np.int64)]
    for v in dirs:
        for d in (1,2,4,8):
            x=np.trunc(v/d).astype(np.int64)
            if not any(np.array_equal(x,w) for w in laws):laws.append(x)
    if any(F(2*sum(abs(int(v)) for v in x),UNIT)>delta for x in laws):raise ArithmeticError('wrong full curvature budget')
    signed=[end_price(x) for x in laws]
    D.update(endpoints=signed,linearized=lin,invariant_unmarked_diameter_witness=[640558026082233,4096000000000000])
    np.savez_compressed(o/PAR,parent=RUN,hash=HASH,choice=CHOICE,unit=UNIT,coefficients=np.array(laws),first_time=[end0.numerator,end0.denominator],axes=np.array(axes))
    qf=np.unique(np.vstack([q,site((67,71),.748),site((59,61),.213),site((43,47),.517)]),axis=0)
    B=Basis(qf,*K.shape[1:3],2);T,N,DN=raw(K,tk,den,scales,nodes,B,0.);C=modes(N,DN,float(cap/10))
    whites=[]
    for a in laws:
        J=T+np.tensordot(a/UNIT,C,axes=1);whites.append(np.linalg.inv(np.linalg.cholesky(J@J.swapaxes(1,2))))
    ts=np.unique(np.r_[tk,nodes,(tk[:-1]+tk[1:])/2,(np.arange(159)+.693)/159,(np.arange(131)+.341)/131,np.linspace(0.,end,7)])
    low=np.full(len(laws),np.inf);high=-low.copy();loc=np.zeros((len(laws),2,3))
    oldprice=np.zeros(len(laws));B1=Basis(qf,*K.shape[1:3],1)
    for i,t in enumerate(ts):
        if t<end:
            T,N,DN=raw(K,tk,den,scales,nodes,B,t);C=modes(N,DN,float(cap/10))
        else:
            T=np.interp(t,nodes,scales)/old.UNIT*B1.jets(old.source_at(K,t,tk)/den)[:,1:3];C=None
        for j,a in enumerate(laws):
            T1=T+taper(t,end)*np.tensordot(a/UNIT,C,axes=1) if C is not None else T
            g=whites[j]@T1;m,M=old.contraction.generalized(g);imin=m.argmin();imax=M.argmax()
            if m[imin]<low[j]:low[j]=m[imin];loc[j,0]=[t,*qf[imin]]
            if M[imax]>high[j]:high[j]=M[imax];loc[j,1]=[t,*qf[imax]]
            base_m,base_M=old.contraction.generalized(whites[j]@T)
            oldprice[j]=max(oldprice[j],1-base_m.min(),base_M.max()-1)
        if (i+1)%160==0:D.update(priced=i+1,lower=low.tolist(),upper=high.tolist());save()
    peaks=np.maximum(1-low,high-1);good=[j for j in range(1,len(laws)) if signed[j]['valid'] and peaks[j]<peaks[0]-1.e-8]
    chosen=min(good,key=lambda j:peaks[j],default=None)
    shape=(35,39);qh=site(shape,.489);b=Basis(qh,*K.shape[1:3],2);lattice=old.wave.half_lattice(5)
    intrinsic={}
    for j in sorted({0,*([chosen] if chosen is not None else [])}):
        hist=[]
        for t in np.unique(np.r_[tk[::13],1.,(np.arange(19)+.393)/19,end/2]):
            T,N,DN=raw(K,tk,den,scales,nodes,b,t)
            if t<end:T+=taper(t,end)*np.tensordot(laws[j]/UNIT,modes(N,DN,float(cap/10)),axes=1)
            form=old.wave.Section(T.reshape(*shape,2,3),qh,lattice)
            if not hist:init=form;W=np.linalg.inv(np.linalg.cholesky(form.h.H))
            wv=old.wave.price(form,init)[0];ev=np.linalg.eigvalsh(W@form.h.H@W.T)
            hist.append([float(t),float(wv['unsmoothed']),float(np.log(ev[-1])),float(form.h.area)])
        intrinsic[j]=hist
        print('harmonic area and periods against the actual changed initial section',j,max(v[1] for v in hist),max(v[2] for v in hist),flush=True)
    D.update(finished=True,selected=chosen,intrinsic=intrinsic,grid=[len(ts),len(qf)],lower=low.tolist(),upper=high.tolist(),own_initial_peaks=peaks.tolist(),
             unchanged_world_against_each_real_initial_tensor=oldprice.tolist(),worst=loc.tolist());save()
    print('initial Gauss support at unchanged true diameter',float(delta),frac,end,price,chosen,D['grid'],low,high,oldprice,flush=True)
    for j in ([0,chosen] if chosen is not None else [0]):print('true initial support and two final signs',j,laws[j],signed[j],loc[j],flush=True)


if __name__=='__main__':main()
