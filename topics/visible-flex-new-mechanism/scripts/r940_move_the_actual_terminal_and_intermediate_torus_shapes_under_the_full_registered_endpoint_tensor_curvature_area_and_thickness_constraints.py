"""Change the surfaces themselves, including the terminal image, while
testing their registered endpoint-mean tensor and intrinsic curvature
moment. The initial surface is completely fixed."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.optimize import linprog
from anchored_positive_physical_pairs import Physical,map_at
from geometry import Basis
from canonical_joint_normal import material,report
from moving_quadratic_world_recovery import frame
from wide_physical_endpoints import time_pair
from actual_direct_cartesian_density_exchange import orient
from co_moving_rational_torus import get_phase

def scalar_jets(W,kind,center,axis,width):
    X=W[:,0]-center;T=W[:,1:3];H=W[:,3:]
    d=np.maximum(0,1-np.sum(X*X,axis=1)/width**2);a=X@axis
    if kind==0:z=a;gp=np.broadcast_to(axis,X.shape);ha=0.
    else:z=a*a/(2*width);gp=a[:,None]*axis/width;ha=1/width
    b=d**4;gb=-8*d[:,None]**3*X/width**2;gradient=b[:,None]*gp+z[:,None]*gb
    y=np.zeros((len(W),6));y[:,0]=z*b;y[:,1:3]=np.einsum('ni,nji->nj',gradient,T)
    sx=np.einsum('ni,nji->nj',X,T);gx=np.einsum('ni,nji->nj',gp,T);nx=T@axis
    for h,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        aa=48*d*d*sx[:,i]*sx[:,j]/width**4-8*d**3*np.sum(T[:,i]*T[:,j],axis=1)/width**2
        bb=-8*d**3*(sx[:,i]*gx[:,j]+sx[:,j]*gx[:,i])/width**2
        y[:,3+h]=z*aa+bb+b*ha*nx[:,i]*nx[:,j]+np.sum(gradient*H[:,h],axis=1)
    return y

class Family(Physical):
    def __init__(self,p):
        super().__init__(p);a=np.load(p/'exactly_anchored_material_shears_and_one_endpoint_midpoint_tensor_on_the_positive_physical_pairs.npz')
        self.layers=list(zip(a['axes'],a['decimal_controls']));s=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
        self.mark=np.array(s['exact_material_labels']);self.measures=s['signed_measures']
        r=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
        self.chords=r['raw_chord_labels'];self.x0=self.raw(0.,self.mark)[:,0];self.ym=self.raw(1.,self.mark)[:,0]
        self.chordjet=self.raw(1.,self.chords);self.tau=np.linspace(0,1,7);self.spec=[]
    def positions(self,t,p):
        z,J=map_at(t,p,self.layers);W=self.raw(t,z);return W,J
    def add(self,center,axis,direction,kind,width):
        dist=np.linalg.norm(self.ym-center,axis=1);near=dist.argmin()
        if dist[near]<.21:
            center=self.ym[near].copy();dist=np.linalg.norm(self.ym-center,axis=1);dist[near]=np.inf
        width=min(width,.81*dist.min())
        if width<.15:return
        axis=axis/max(1e-15,np.linalg.norm(axis));direction=direction/max(1e-15,np.linalg.norm(direction))
        if any(k==kind and np.linalg.norm(c-center)<.18 and abs(axis@v)>.86 for k,c,v,w,di in self.spec):return
        self.spec.append((kind,center,axis,width,direction))
    def select(self,p0):
        W0,J0=self.positions(0.,p0);W1,J1=self.positions(1.,p0)
        T0=J0.transpose(0,2,1)@W0[:,1:3];T1=J1.transpose(0,2,1)@W1[:,1:3]*self.scales.get(1.,1.)
        h=(T0@T0.transpose(0,2,1)+T1@T1.transpose(0,2,1))/2
        Q=np.linalg.inv(np.linalg.cholesky(h))
        for t in (1.,.5,.09,.89,.29,.70,.984):
            W,J=self.positions(t,p0);N,rho,g,k,V=frame(W);T=J.transpose(0,2,1)@W[:,1:3];S=Q@T
            ev,vec=np.linalg.eigh(S@S.transpose(0,2,1));vec=Q.transpose(0,2,1)@vec
            for h0 in (0,1):
                score=(-1 if not h0 else 1)*(ev[:,h0]-1);seen=0
                for i in np.argsort(-score):
                    d=vec[i,:,h0]@T[i];n=len(self.spec);self.add(W[i,0],d,d,0,.56);seen+=len(self.spec)>n
                    if seen==5:break
            seen=0
            for i in np.argsort(-abs(k).max(axis=1)):
                ix=np.argmax(abs(k[i]));d=V[i,:,ix]@W[i,1:3];n=len(self.spec);self.add(W[i,0],d,N[i],1,.57);seen+=len(self.spec)>n
                if seen==4:break
        self.dir=np.array([v[-1] for v in self.spec]);self.size=len(self.spec);self.control_shape=(len(self.tau),self.size)
    def fields(self,W):
        return np.stack([scalar_jets(W,k,c,v,h) for k,c,v,h,d in self.spec],axis=1)
    def scatter(self,t,row):
        i,h=time_pair(t,self.tau);out=np.zeros(self.control_shape);out[i]+=(1-h)*row;out[i+1]+=h*row;return out.ravel()

def map_hessian(t,p,layers):
    z=p.copy();J=np.broadcast_to(np.eye(2),(len(p),2,2)).copy();C=np.zeros((len(p),2,3));s=t*t*(3-2*t)
    for axis,ctrl in layers:
        v=Basis(z,*ctrl.shape,2).jets(ctrl)[:,:,0];H=v[:,[3,4,4,5]].reshape(-1,2,2)
        h=J.transpose(0,2,1)@H@J
        M=np.broadcast_to(np.eye(2),J.shape).copy();M[:,axis,:]+=s*v[:,1:3]
        C=M@C;C[:,axis,:]+=s*h.reshape(-1,4)[:,[0,1,3]]
        J=M@J;z[:,axis]+=s*v[:,0];z%=1
    return J,C
def reg_jet(z,st):
    W=st['W'];J=z.J;s=st['s'];second=[]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        wx=J[:,0,i]*J[:,0,j];wy=J[:,1,i]*J[:,1,j];wxy=J[:,0,i]*J[:,1,j]+J[:,1,i]*J[:,0,j]
        H=wx[:,None]*W[:,3]+wxy[:,None]*W[:,4]+wy[:,None]*W[:,5]+np.einsum('ni,nic->nc',z.C[:,:,k],W[:,1:3])
        second.append(H)
    return s*(J.transpose(0,2,1)@W[:,1:3]),s*np.stack(second,axis=1)
def product_curvature(z0,s0,z1,s1):
    t0,h0=reg_jet(z0,s0);t1,h1=reg_jet(z1,s1)
    T=np.concatenate((t0,t1),axis=2)/np.sqrt(2);S=np.concatenate((h0,h1),axis=2)/np.sqrt(2)
    H=T@T.transpose(0,2,1);det=np.linalg.det(H);dual=np.linalg.solve(H,T);gamma=S@dual.transpose(0,2,1)
    P=S-gamma@T;k=(np.sum(P[:,0]*P[:,2],axis=1)-np.sum(P[:,1]*P[:,1],axis=1))/det
    L=P[:,[2,1,0]].copy();L[:,1]*=-2;L/=det[:,None,None]
    LT=-gamma.transpose(0,2,1)@L-2*k[:,None,None]*dual
    return k,LT[:,:,3:]/np.sqrt(2),L[:,:,3:]/np.sqrt(2),t1,h1
def target_row(z,st,loads,i):
    k,LT,L,TT,HH=loads;g=z.J[i];bf=z.b[i]
    tang=(bf[:,1:3]@g)*st['s'];q=[]
    for m,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        q.append(st['s']*((g[0,a]*g[0,b])*bf[:,3]+(g[0,a]*g[1,b]+g[1,a]*g[0,b])*bf[:,4]+g[1,a]*g[1,b]*bf[:,5]+bf[:,1:3]@z.C[i,:,m]))
    val=np.sum(tang*(z.f.dir@LT[i].T),axis=1)+np.sum(np.array(q).T*(z.f.dir@L[i].T),axis=1)
    scale=.5*(np.sum(LT[i]*TT[i])+np.sum(L[i]*HH[i]))
    return z.f.scatter(z.t,val-scale*st['dlog'])

class Station:
    def __init__(self,f,t,p,n):
        self.f,self.t,self.n=f,t,n;self.W,self.J=f.positions(t,p)
        if t in (0,1):
            jj,self.C=map_hessian(t,p,f.layers)
            if abs(jj-self.J).max()>1e-11:raise ArithmeticError("material second jet")
        self.b=f.fields(self.W);self.det=np.abs(np.linalg.det(self.J))
    def eval(self,x,grad):
        f=self.f;t=self.t;n=self.n;i,a=time_pair(t,f.tau);c=(1-a)*x[i]+a*x[i+1]
        W=self.W+np.einsum('nks,k,kc->nsc',self.b,c,f.dir,optimize=True)
        N,rho,g,k,v=frame(W);T=W[:,1:3];rho=rho*self.det;area=rho[:n].mean();s=(f.A0/area)**.5 if t else 1.
        TT=self.J.transpose(0,2,1)@T;G=s*s*(TT@TT.transpose(0,2,1));res=dict(W=W,T=T,N=N,rho=rho,k=k,v=v,s=s,G=G,area=area)
        K=np.prod(k,axis=1);fac=(4*np.pi)**2
        res['moment']=area*np.mean(rho[:n]*K[:n]**2)/fac
        if grad:
            dual=np.linalg.solve(g,T);tr=np.sum(self.b[:,:,1:3]*(dual@f.dir.T).transpose(0,2,1),axis=-1)
            dl=(rho[:n]@tr[:n])/(area*n)
            hz=np.einsum('ni,nji->nj',N,W[:,3:]);cc=hz[:,[2,1,0]].copy();cc[:,1]*=-2
            cc/=np.linalg.det(g)[:,None];alpha=dual@np.einsum('ni,nic->nc',cc,W[:,3:])[:,:,None];alpha=alpha[:,:,0]
            DK=(N@f.dir.T)*(np.einsum('ni,nki->nk',cc,self.b[:,:,3:])-np.einsum('ni,nki->nk',alpha,self.b[:,:,1:3]))-2*K[:,None]*tr
            deriv=area/fac*(rho[:n]@(2*K[:n,None]*DK[:n]+K[:n,None]**2*tr[:n]))/n+res['moment']*dl
            res.update(dual=dual,dlog=dl,dmoment=deriv)
        return res
    def metric(self,st,i,v):
        av=self.J[i]@v;u=av@st['T'][i];b=self.b[i,:,1:3]@av;val=st['s']**2*(u@u)
        z=2*st['s']**2*(self.f.dir@u)*b-val*st['dlog']
        return self.f.scatter(self.t,z)
class Deck:
    def __init__(self,f,times,shape,off,extra):
        self.f=f;regular=material(shape,off);self.n=len(regular);self.p=np.vstack((regular,extra,f.mark))
        self.times=np.unique(np.r_[0.,times,1.]);self.ph=[Station(f,t,self.p,self.n) for t in self.times]
        self.cb=f.fields(f.chordjet);self.reg=np.floor(self.p*[13,17]).astype(int)@np.array([17,1])
    def price(self,x,grad=False,geom=False,metriccap=2.,momentcap=None,forced=None,kcap=None):
        f=self.f;P=[z.eval(x,grad) for z in self.ph];H=(P[0]['G']+P[-1]['G'])/2;Q=np.linalg.inv(np.linalg.cholesky(H))
        tc=product_curvature(self.ph[0],P[0],self.ph[-1],P[-1]);tk=tc[0]*(f.cap/10)**2
        rows=[];rhs=[];choices=[];vals=[];points=[];motion=[]
        def add(row,cur,cap,slack):rows.append(np.r_[row,slack]);rhs.append(cap-cur)
        for it,(t,z,st) in enumerate(zip(self.times,self.ph,P)):
            W=st['W'];N=st['N'];kk=st['k'];s=st['s'];X=W[:,0];radius=f.cap/(10*s)
            ev,U=np.linalg.eigh(Q@st['G']@Q.transpose(0,2,1));U=Q.transpose(0,2,1)@U
            tree=cKDTree(X);ball=[];pair=[]
            for sg in (-1,1):
                _,ii=tree.query(X+sg*radius*N,k=17);d=X[ii]-X[:,None];ds=(d*d).sum(axis=-1)
                v=2*sg*radius*np.einsum('nij,nj->ni',d,N)/np.maximum(1e-18,ds);v[ds<1e-10]=-np.inf
                j=v.argmax(axis=1);pair.append(ii[np.arange(len(X)),j]);ball.append(v[np.arange(len(X)),j])
            foc=radius*kk;ball=np.array(ball).T;pair=np.array(pair).T
            im=np.unravel_index(np.argmax(abs(foc)),foc.shape);ib=np.unravel_index(np.argmax(ball),ball.shape)
            vals.append([t,s,ev[:,0].min(),ev[:,1].max(),abs(foc).max(),ball.max(),st['moment'],st['area'],abs(tk).max()])
            points.append([t,*self.p[im[0]],*self.p[ib[0]],*self.p[pair[ib]],*self.p[ev[:,0].argmin()],*self.p[ev[:,1].argmax()]])
            if t==1:
                Y=s*X[-len(f.mark):];C=f.chordjet[:,0]+np.einsum('nk,k,kc->nc',self.cb[:,:,0],x[-1],f.dir);v=C[1]-C[0];cd=np.linalg.norm(v)
                motion=[orient(f.x0,Y,rec)[0]**.5/f.cap for rec in f.measures]+[(s*cd-f.cap)/2]
            if not grad:continue
            sel=[]
            if forced is None:
                for h,sg in ((0,-1),(1,1)):
                    for typ,arr in [('metric',sg*(ev[:,h]-1)),('focal',sg*foc[:,h]),('ball',ball[:,h])]:
                        seen=set()
                        for i in np.argsort(-arr):
                            if self.reg[i] in seen:continue
                            seen.add(self.reg[i]);sel.append((typ,i,h,sg,pair[i,h]))
                            if len(seen)==5:break
            else:sel=forced[it]
            choices.append(sel)
            for typ,i,h,sg,j in sel:
                if typ=='metric':
                    e=U[i,:,h];val=ev[i,h];row=z.metric(st,i,e)-.5*val*self.ph[-1].metric(P[-1],i,e)
                    add(sg*row,sg*(val-1),metriccap if geom else 0.,0. if geom else -1.)
                elif typ=='focal':
                    e=st['v'][i,:,h];hz=np.array([e[0]**2,2*e[0]*e[1],e[1]**2]);a=st['dual'][i]@(hz@W[i,3:])
                    b=z.b[i];row=(f.dir@N[i])*(b[:,3:]@hz-b[:,1:3]@a)-2*kk[i,h]*(b[:,1:3]@e)*(f.dir@(e@st['T'][i]))
                    val=foc[i,h];row=radius*row+.5*val*st['dlog'];add(sg*f.scatter(t,row),sg*val,0. if geom else .999965,-1. if geom else 0.)
                else:
                    d=X[j]-X[i];ds=d@d;val=ball[i,h];a=st['dual'][i]@d
                    row=(z.b[j,:,0]-z.b[i,:,0])*(f.dir@(N[i]-2*(N[i]@d)*d/ds))-(z.b[i,:,1:3]@a)*(f.dir@N[i])
                    row=2*sg*radius*row/ds+.5*val*st['dlog'];add(f.scatter(t,row),val,0. if geom else .999965,-1. if geom else 0.)
            if momentcap is not None and t:
                vv=st['moment']-P[0]['moment']
                for sg in (-1,1):add(sg*f.scatter(t,st['dmoment']),sg*vv,momentcap,0.)
            if t==1:
                for rec in f.measures:
                    sq,ix,l=orient(f.x0,Y,rec);b=z.b[-len(f.mark):][ix,:,0]
                    row=s*np.einsum('nk,nc,kc->k',b,l,f.dir)-.5*(l*Y[ix]).sum()*st['dlog']
                    add(-f.scatter(t,row)/f.cap**2,-sq/f.cap**2,-.3006**2,0.)
                dx=s*(self.cb[1,:,0]-self.cb[0,:,0])*(f.dir@(v/cd))-.5*s*cd*st['dlog']
                add(-f.scatter(t,dx),-s*cd,-f.cap-.048,0.)
        if grad and kcap is not None:
            idlist=forced[-1] if forced is not None else np.argsort(-abs(tk))[:12]
            choices.append(idlist)
            for ii in idlist:
                sg=1 if tk[ii]>=0 else -1
                add(sg*(f.cap/10)**2*target_row(self.ph[-1],P[-1],tc,ii),sg*tk[ii],kcap,0.)
        return np.array(vals),np.array(points),motion,csr_matrix(np.array(rows)) if rows else None,np.array(rhs),choices

def score(z):
    a=z[0];return np.array([max(1-a[:,2].min(),a[:,3].max()-1),a[:,4].max(),a[:,5].max(),max(abs(a[:,6]-a[0,6])),a[:,8].max()])
def inverse(f,t,z):
    y=z.copy()
    for axis,c in f.layers[::-1]:
        x=y.copy()
        for _ in range(45):x[:,axis]=y[:,axis]-t*t*(3-2*t)*Basis(x%1,*c.shape,0).jets(c)[:,0,0]
        y=x%1
    z1,_=map_at(t,y,f.layers);err=(z1-z+.5)%1-.5
    if np.max(np.abs(err))>2e-9:raise ArithmeticError('inverse of the genuine registered chart')
    return y
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Family(p);f.at(1.,f.mark);f.select(material((31,37),.461))
    hot=json.loads((p/'localized-continuous-geometry-high-points-on-the-unbowed-positive-rational-torus.json').read_text())
    extra=[];ht=[]
    for key in ('focal','ball'):
        a=hot[key];j=a['segment'];k=a['pair'];u=a['fraction_numerator']/a['fraction_denominator'];v=(k+u)/4;t=a['true_time_display']
        Y,cc=f.pieces(j);s,_,_=get_phase(f.sh[j],f.quat[j],cc,v,f.shape);q=np.array(a['parameters']).reshape(-1,2)
        extra.extend(inverse(f,t,(q+s)%1));ht.append(t)
    first=Deck(f,np.r_[np.linspace(0,1,12),ht,.004464,.995535],(31,37),.364,np.array(extra))
    x=np.zeros(f.control_shape);a=first.price(x);extra=np.unique(np.vstack((extra,a[1][:,1:].reshape(-1,2))),axis=0)
    second=Deck(f,np.r_[(np.arange(10)+.649)/10,ht],(37,43),.776,extra);decks=[first,second]
    baseline=[d.price(x) for d in decks];icaps=[score(k)[3]*1.001+2e-6 for k in baseline];kcaps=[max(.995,score(k)[4]*(1+2.e-5)) for k in baseline]
    rng=np.random.default_rng(633);fddeck=Deck(f,[.37],(13,17),.35,extra[:5]);ref=fddeck.price(x,True,momentcap=10.,kcap=12.);d=.0005*rng.normal(size=x.shape);d[0]=0;h=2**-17
    def check(v):return fddeck.price(x+v*d,True,momentcap=10.,forced=ref[5],kcap=12.)[4]
    fd=abs((check(h)-check(-h))/(2*h)+ref[3][:,:-1]@d.ravel()).max()
    if fd>2e-5:raise ArithmeticError(('full endpoint mean, intrinsic curvature moment and geometry derivative',fd))
    hist=[];trust=1.;n=x.size
    for it in range(9):
        old=np.max([score(d.price(x)) for d in decks],axis=0);geom=max(old[1:3])>1.00002;mc=old[0]+.0003
        gg=[d.price(x,True,geom,mc,ic,kcap=kc) for d,ic,kc in zip(decks,icaps,kcaps)]
        J=vstack([g[3] for g in gg]);rhs=np.concatenate([g[4] for g in gg]);A=hstack((J[:,:-1],-J[:,:-1],J[:,-1:]),format='csr')
        lm=np.full(f.control_shape,.006*trust);lm[0]=0.;lp=linprog(np.r_[np.full(2*n,.00008),1.],A_ub=A,b_ub=rhs,bounds=[(0,z) for z in np.r_[lm.ravel(),lm.ravel()]]+[(.95,2.) if geom else (0.,4.)],method='highs')
        if not lp.success:hist.append([it,False,lp.message]);trust*=.6;continue
        dx=(lp.x[:n]-lp.x[n:2*n]).reshape(f.control_shape);ok=False;tr=[]
        for rate in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((x+rate*dx)*2**36)/2**36;zz=[d.price(y) for d in decks];now=np.max([score(z) for z in zz],axis=0);motion=np.min([z[2] for z in zz],axis=0);tr.append([rate,*now,*motion])
            if min(motion[:2])<.30045 or motion[2]<.045 or max(score(z)[3]-ic for z,ic in zip(zz,icaps))>5e-6 or max(score(z)[4]-kc for z,kc in zip(zz,kcaps))>2e-6:continue
            if (geom and max(now[1:3])<max(old[1:3])-2e-6 and now[0]<=mc) or (not geom and now[0]<old[0]-2e-6 and max(now[1:3])<=1.):
                x=y;ok=True;break
        hist.append([it,ok,bool(geom),tr])
        if not ok:trust*=.57
    last=np.unique(np.vstack([d.price(x)[1][:,1:].reshape(-1,2) for d in decks]),axis=0)
    del decks,first,second,fddeck
    # Independent times are processed in small packets so storing the
    # compact-bump derivatives never grows linearly with all audit times.
    tt=np.unique(np.r_[f.time,(f.time[:-1]+f.time[1:])/2,(np.arange(31)+.493)/31,ht])
    def held(y):
        aa=[];ff=[];mm=[]
        for st in np.array_split(tt,14):
            g=Deck(f,st,(53,67),.841,last);z=g.price(y);ii=np.isin(z[0][:,0],st);aa.extend(z[0][ii]);ff.extend(z[1][ii]);mm=z[2]
        return np.array(aa),np.array(ff),mm
    old=held(x*0);new=held(x);anchors=f.fields(f.raw(1.,f.mark))[:,:,0]
    np.savez_compressed(out/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz',time=f.tau,control=x,kind=[z[0] for z in f.spec],center=[z[1] for z in f.spec],
        axis=[z[2] for z in f.spec],width=[z[3] for z in f.spec],direction=f.dir,original_and_changed=[old[0],new[0]],active_sites=new[1],endpoint_raw_anchor_response=anchors)
    rr=dict(accepted=sum(int(q[1]) for q in hist),physical_variables=n,true_endpoint_nonzero_controls=int(np.count_nonzero(x[-1])),initial_controls_zero=bool(np.all(x[0]==0)),
       anchored_terminal_raw_displacement=float(abs(np.einsum('nk,k,kc->nc',anchors,x[-1],f.dir)).max()),
       all_three_metric_focal_ball_curvature_moment_and_true_target_Gauss_ratio_before=score(old).tolist(),after=score(new).tolist(),actual_macro_and_unmarked=new[2],fd=float(fd),held_times=len(tt),held_sites=53*67+len(last),history=hist)
    report(out,'joint-physical-registered-endpoint-metric-curvature-and-thickness-steps.json',rr)
    print('actual-terminal-shape-and-common-metric',{k:v for k,v in rr.items() if k!='history'},flush=True)
if __name__=='__main__':main()
