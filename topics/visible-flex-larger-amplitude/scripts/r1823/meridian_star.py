"""World-slope radial shape, true two-ended meridional clocks, and ordered hard-sphere rays."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import jax
jax.config.update('jax_enable_x64',True)
import jax.numpy as jn
import star_port_geometry as g
import star_port_fit as prev

TR=.997
NCO=39
dot=prev.dot
nrm=prev.nrm


def radial_jets(Z,t):
    P,S,T,SS,ST,TT=Z
    r2=(P*P).sum(axis=1);rh2=(P[:,:2]**2).sum(axis=1)
    ths=g.cross(P,S)/rh2;thq=g.cross(P,T)/rh2
    def ta(X,Y,XY,thx):
        return (g.cross(Y,X)+g.cross(P,XY)-2*thx*(P[:,:2]*Y[:,:2]).sum(axis=1))/rh2
    dq=-ths/thq
    ddq=-(ta(S,S,SS,ths)+2*dq*ta(S,T,ST,ths)+dq*dq*ta(T,T,TT,thq))/thq
    V=S+dq[:,None]*T
    W=SS+2*dq[:,None]*ST+dq[:,None]**2*TT+ddq[:,None]*T
    L=.5*np.log(r2);Ld=(P*V).sum(axis=1)/r2
    Ldd=((V*V+P*W).sum(axis=1)/r2)-2*Ld**2
    eps=max(1-4*t,0.)**4/4.981
    c=eps*np.exp(L)
    if c.max()>=1:raise ValueError('hard initial ceiling')
    z=L-np.log1p(-c);dz=Ld/(1-c);ddz=Ldd/(1-c)+c*Ld**2/(1-c)**2
    p,v,w=g.slopejet(Z)
    return p,v,w,z,dz/v,(ddz-(dz/v)*w)/(v*v)


def features(t,ls,qs,L):
    ls,qs=np.broadcast_arrays(ls,qs);q=qs.ravel();raw=ls.ravel()
    l=np.clip(raw,0,L);s=l/L;b=s**3*(10-15*s+6*s*s)
    O=g.belt(t,1.04+.002*np.tanh(l/.002),q)[0]
    I=g.disk(t,.002*np.tanh((l-L)/.002),q,False)[0]
    th=(1-b)*g.lift(O,q)+b*g.lift(I,q)
    A=radial_jets(g.inverse(lambda z:g.belt(t,1.04,z),th),t)
    B=radial_jets(g.inverse(lambda z:g.disk(t,0.,z,False),th),t)
    pb=A[0].copy();gap=B[0]-pb;u=g.slope(l,L,A[:3],B[:3])
    za,zb=A[3].copy(),B[3].copy()
    on=((raw>=0)&(raw<=L)).astype(float)
    eps=max(1-4*t,0.)**4/4.981
    for mask,f in [(raw<0,lambda m:g.belt(t,1.04+raw[m],q[m])[0]),
                   (raw>L,lambda m:g.disk(t,raw[m]-L,q[m],False)[0])]:
        if mask.any():
            P=f(mask);r=g.norm(P)
            th[mask]=g.lift(P,q[mask]);pb[mask]=P[:,2]/g.norm(P[:,:2])
            gap[mask]=1.;u[mask]=0;za[mask]=zb[mask]=np.log(r/(1-eps*r))
    return np.stack([s,th,pb,gap,u,on,za,zb,gap*A[4],gap*B[4],gap**2*A[5],gap**2*B[5]],axis=-1)


def cum(f,ds):
    z=jn.cumsum((f[...,:-1]+f[...,1:])*(.5*ds),axis=-1)
    return jn.concatenate([jn.zeros_like(f[...,:1]),z],axis=-1)


def measure(speeds,ds):
    return cum(speeds,ds)[...,-1:]


def reinstall_clock(G,aq,ds,b):
    # All arrays use phase, angle, radial sample order.
    E,F,H=G
    a=jn.sqrt(E)
    A=cum(a,ds);Aq=cum(aq,ds)
    total=A[...,-1:];v0=a[:1];v0q=aq[:1]
    def step(_,lam):
        v=v0*jn.exp(lam*b);res=measure(v,ds)-total
        return jn.clip(lam-jn.clip(res/measure(v*b,ds),-4.,4.),-26.,26.)
    lam=jax.lax.fori_loop(0,15,step,jn.zeros_like(total))
    e=jn.exp(lam*b);v=v0*e;B=cum(v,ds)
    lamq=(Aq[...,-1:]-measure(v0q*e,ds))/measure(v*b,ds)
    bq=cum(e*(v0q+v0*b*lamq),ds)
    # Evaluate in cumulative physical length, with the same positive quadrature on both sides.
    idx=jn.clip(jn.sum(A[...,None,:]<=B[...,:,None],axis=-1)-1,0,A.shape[-1]-2)
    left=jn.take_along_axis(A,idx,axis=-1);right=jn.take_along_axis(A,idx+1,axis=-1)
    frac=jn.clip((B-left)/(right-left),0.,1.)
    def at(h):
        u=jn.take_along_axis(h,idx,axis=-1);w=jn.take_along_axis(h,idx+1,axis=-1)
        return (1-frac)*u+frac*w
    av=at(a)
    s_q=(bq-at(Aq))/av;s_s=v/av
    ff=at(F);gg=at(H)
    return (v*v,s_s*(ff+av**2*s_q),gg+2*ff*s_q+(av*s_q)**2),total[...,0],lam[...,0],jn.max(abs(B[...,-1:]-total))


class Grid:
    def __init__(self,L,ns,nq,nt,micro,gamma,short):
        self.L=L;self.q=g.TAU*np.arange(nq)/nq;self.ts=np.linspace(0,1,nt)
        self.s=np.unique(np.r_[np.linspace(0,L,ns),micro,L-np.array(micro)])
        self.ns=len(self.s);self.nq=nq;self.n=self.ns*nq;self.gamma=gamma
        self.hs,self.hq=(3e-5,1.5e-5) if short else (8e-5,3e-5)
        s,q=np.meshgrid(self.s,self.q,indexing='ij');s=s.ravel();q=q.ravel()
        st=np.array([(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)])
        ls=s[None]+st[:,0,None]*self.hs;qs=q[None]+st[:,1,None]*self.hq
        A=[];C=[];N=[];limits=[]
        for t in self.ts:
            A.append(features(t,ls,qs,L).reshape(9,self.n,12))
            p,n=g.raw_cloud(t,max(64,nq),False)
            h=g.height(t,False);p=np.vstack((p,[0,0,h],[0,0,-h]));n=np.vstack((n,[0,0,1],[0,0,-1]))
            C.append(p);N.append(n);h0=g.ref.constants(float(t),0)[1]
            limits.append([(1.0002+1.04*h0)/1.52,(h-.16)/1.2])
        self.a=jn.asarray(np.stack(A));self.c=jn.asarray(np.stack(C));self.nh=jn.asarray(np.stack(N))
        self.ins=self.c-TR*self.nh;self.out=self.c+TR*self.nh
        self.limits=jn.asarray(limits);self.eps=jn.asarray(np.maximum(1-4*self.ts,0.)**4/4.981)[:,None,None]
        self.time=jn.asarray(CubicSpline(np.linspace(0,1,5),np.eye(5),axis=0,bc_type='natural')(self.ts))
        self.ds=jn.asarray(np.diff(self.s));self.b=jn.asarray(np.sin(np.pi*self.s/L)**2)
        self.j=jn.asarray(np.array([[0.,-1,0],[1.,0,0],[0,0,-1.]]))
        self.world=jax.jit(self.geometry);self.vg=jax.jit(jax.value_and_grad(self.loss))

    def positions(self,x):
        c=self.time@x.reshape(5,NCO)
        s,th,pb,gap,u,on,za,zb,da,db,dda,ddb=jn.moveaxis(self.a,-1,0)
        B=prev.field(th)
        for j,(lo,hi) in enumerate(((0,1),(0,.62),(.38,1))):
            v=jn.clip((u-lo)/(hi-lo),0.,1.)
            h=jn.tanh(jn.einsum('tjnk,tk->tjn',B,c[:,20+5*j:25+5*j]))
            u=u+(hi-lo)*40*v**4*(1-v)**4*h*on
        p=pb+gap*u
        b=u**3*(10-15*u+6*u*u);z=u-1
        ga=self.gamma
        w0=za+ga*jn.tanh((da*u+.5*dda*u*u)/ga)
        w1=zb+ga*jn.tanh((db*z+.5*ddb*z*z)/ga)
        w=(1-b)*w0+b*w1
        v=jn.clip((p-self.limits[:,0,None,None])/(self.limits[:,1]-self.limits[:,0])[:,None,None],0.,1.)
        env=256*v**4*(1-v)**4*on
        for i,m in enumerate((2,2,4,4)):
            osc=jn.sin(m*th) if i%2==0 else jn.cos(m*th)
            th=th+.66*env*jn.tanh(c[:,35+i,None,None])*osc/m
        bern=jn.stack([(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3],axis=-1)
        w+=64*u**3*(1-u)**3*1.7*jn.tanh(jn.einsum('tjnk,tjnb,tbk->tjn',B,bern,c[:,:20].reshape(len(c),4,5)))
        r=jn.exp(w)/(1+self.eps*jn.exp(w))/jn.sqrt(1+p*p)
        return r[...,None]*jn.stack([jn.cos(th),jn.sin(th),p],axis=-1)

    def geometry(self,x):
        P9=self.positions(x)
        P=P9[:,0];S=(P9[:,1]-P9[:,2])/(2*self.hs);T=(P9[:,3]-P9[:,4])/(2*self.hq)
        SS=(P9[:,1]+P9[:,2]-2*P)/self.hs**2;TT=(P9[:,3]+P9[:,4]-2*P)/self.hq**2
        ST=(P9[:,5]-P9[:,6]-P9[:,7]+P9[:,8])/(4*self.hs*self.hq)
        E,F,H=dot(S,S),dot(S,T),dot(T,T)
        cr=jn.cross(T,S);area=nrm(cr);N=cr/area[:,:,None]
        l,m,n=dot(N,SS),dot(N,ST),dot(N,TT)
        hv=(H*l-2*F*m+E*n)/(2*area**2);kv=(l*n-m*m)/area**2
        sq=jn.sqrt(jn.maximum(hv**2-kv,0.)+1.e-16)
        curv=jn.stack([hv-sq,hv+sq],axis=-1)
        cv=lambda y:y.reshape(len(P),self.ns,self.nq).transpose(0,2,1)
        reverse=lambda y:y.transpose(0,2,1).reshape(len(P),-1)
        G=tuple(cv(y) for y in (E,F,H))
        aq=cv(dot(S,ST)/jn.sqrt(E))
        raw=jn.stack(G,axis=-1)
        # Exact analytic port trace values for the one-dimensional quadrature.
        G=(G[0].at[:,:,jn.array([0,-1])].set(1.),G[1].at[:,:,jn.array([0,-1])].set(0.),
           G[2].at[:,:,0].set(g.HC**2).at[:,:,-1].set(g.R**2))
        aq=aq.at[:,:,jn.array([0,-1])].set(0.)
        GG,total,lam,aserr=reinstall_clock(G,aq,self.ds,self.b)
        E,F,H=[reverse(z) for z in GG]
        A,B,D=E.mean(axis=0),F.mean(axis=0),H.mean(axis=0)
        det=jn.maximum(A*D-B**2,1e-18);aa=A**-.5;cc=jn.sqrt(A/det);bb=-B*cc/A
        white=jn.stack([aa*aa*E-1,aa*(bb*E+cc*F),bb*bb*E+2*bb*cc*F+cc*cc*H-1],axis=-1)
        return (jn.concatenate([P,P@self.j.T],axis=1),jn.concatenate([N,N@self.j.T],axis=1),
                white,curv,jn.stack([E,F,H],axis=-1),area,total,lam,aserr,raw)

    def choose(self,world):
        P,N=map(np.asarray,world[:2]);U=np.asarray(self.ins);V=np.asarray(self.out)
        inputs=[];allinfo=[]
        for p,n,i,o in zip(P,N,U,V):
            metrics=[]
            tree=cKDTree(p);dist,idx=tree.query(np.concatenate([p-TR*n,p+TR*n]))
            metrics.append(float(np.maximum(TR-dist,0).max()))
            hp=p[:self.n];rho=g.norm(hp);omega=hp/rho[:,None]
            ids=[];flags=[]
            for lower,centers in [(True,i),(False,o)]:
                origin=(centers*centers).sum(axis=1)
                a=omega@centers.T
                d=TR**2-origin[None]+a*a;inter=(d>=0)&(a+np.sqrt(np.maximum(d,0))>=0)
                root=a+(1 if lower else -1)*np.sqrt(np.maximum(d,0))
                if not lower:inter&=(root>=0)
                raw=np.where(inter,root,-1e9 if lower else 1e9)
                ind=(np.argmax if lower else np.argmin)(raw,axis=1)
                u=np.arange(len(ind))
                hit=inter[u,ind]
                debt=(1 if lower else -1)*(root[u,ind]-rho)
                metrics.append(float(np.maximum(np.where(hit,debt,0.),0.).max()))
                ids.append(ind);flags.append(hit)
            inputs.append((idx,*ids,*flags));allinfo.append(metrics)
        return tuple(jn.asarray(np.stack(v)) for v in zip(*inputs)),allinfo

    def loss(self,x,select,kw,bw):
        P,N,met,c,_,_,lengths,_,_,_=self.geometry(x)
        idx,ii,oo,im,om=select
        cen=jn.concatenate([P-TR*N,P+TR*N],axis=1)
        nearest=jn.take_along_axis(P,idx[:,:,None],axis=1)
        dd=jn.maximum(TR-nrm(nearest-cen),0.)
        p=P[:,:self.n];r=nrm(p);w=p/r[...,None]
        rays=[]
        for centers,ind,mask,sg in [(self.ins,ii,im,1.),(self.out,oo,om,-1.)]:
            z=jn.take_along_axis(centers,ind[:,:,None],axis=1)
            a=dot(w,z);d=TR**2-dot(z,z)+a*a
            root=a+sg*jn.sqrt(jn.maximum(d,1.e-12))
            rays.append(jn.maximum(sg*(root-r),0.)*mask)
        gap=sum((v*v).mean()+.08*jn.sqrt((v**4).mean()+1.e-20) for v in rays)
        excess=jn.maximum(abs(c)-1/TR,0.);lens=lengths/lengths.mean(axis=0)-1.
        return ((met**2).mean()+.08*jn.sqrt((met**4).mean()+1e-20)
                +.35*(lens*lens).mean()+kw*(2*(jn.sqrt(1+excess**2)-1)).mean()
                +bw*(3*gap+(dd*dd).mean())+1e-8*(x*x).mean())

    def fit(self,x,its,kw,bw):
        rec=[]
        def fun(x):
            W=self.world(jn.asarray(x));se,d=self.choose(W)
            l,v=self.vg(jn.asarray(x),se,kw,bw)
            a=float(l);z=np.asarray(v)
            if not np.isfinite(a) or not np.isfinite(z).all():raise ValueError('nonfinite derivative')
            rec.append([a,float(abs(np.asarray(W[2])).max()),np.max(d,axis=0).tolist(),float(np.linalg.norm(z))])
            return a,z
        a=minimize(fun,x,method='L-BFGS-B',jac=True,bounds=[(-3.,3.)]*len(x),
                   options=dict(maxiter=its,maxls=17,maxcor=16,ftol=1e-12,gtol=1e-8))
        return a.x,dict(it=int(a.nit),eval=int(a.nfev),why=str(a.message),hist=rec)

    def check(self,x):
        w=self.world(jn.asarray(x));P,N,mat,curv,metric,area,le,lam,ae,raw=map(np.asarray,w)
        _,deb=self.choose(w)
        E,F,G=metric[0].T
        er=abs((metric-metric[:1])/np.stack([E,np.sqrt(E*G),G],axis=-1))
        Es,Fs,Gs=raw[0].transpose(2,0,1)
        rr=abs((raw-raw[:1])/np.stack([Es,np.sqrt(Es*Gs),Gs],axis=-1))
        return dict(rows=er.max(axis=(0,1)).tolist(),raw_rows=rr.max(axis=(0,1,2)).tolist(),
                    raw_boundary=rr[:,:,[0,-1]].max(axis=(0,1,3)).tolist(),
                    arc_root_error=float(ae),length_difference=float(abs(le-le[:1]).max()),
                    lambda_max=float(abs(lam).max()),curv=float(abs(curv).max()),
                    debts=np.max(deb,axis=0).tolist(),phase_debts=deb,
                    max_radius=float(nrm(P).max()),initial_radius=float(nrm(P[0]).max()),
                    min_star=float(abs(dot(P,N)).min()),min_area=float(area.min()))


def main():
    g.calibration();name=os.environ['MERIDIAN_STAR']
    L,cap,kw,bw={'short':(4.6,.65,.08,.9),'middle':(5.2,.65,.08,.9),
                 'soft_shape':(5.2,.38,.08,.9),'rolling':(5.2,.65,.25,2.4)}[name]
    x=np.zeros(5*NCO);ret=[];saved={}
    for level,(ns,nq,nt,nit) in enumerate(((17,24,5,40),(25,40,7,62))):
        fit=Grid(L,ns,nq,nt,[.02,.07],cap,False)
        if level==0:print('MERIDIAN_REFERENCE',json.dumps(fit.check(x),allow_nan=False),flush=True)
        x,log=fit.fit(x,nit,kw,bw)
        audit=Grid(L,2*ns-1,2*nq,2*nt-1,[.009,.039,.11],cap,True)
        d=audit.check(x);d.update(level=level,L=L,cap=cap,kw=kw,bw=bw)
        print('MERIDIAN_RETURN',json.dumps(d,allow_nan=False),flush=True)
        d['iterates']=log;ret.append(d);saved['x'+str(level)]=x.copy()
        Path('meridian_star.json').write_text(json.dumps(ret,allow_nan=False)+'\n')
        np.savez_compressed('meridian_star.npz',**saved)
if __name__=='__main__':main()
