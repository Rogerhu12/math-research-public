"""Fit a physical support function and a free radial metric to both normal-frame columns on a complete cap."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.special import betainc
from scipy.optimize import linprog

TAU = 2*np.pi
def per(x,f):
    return CubicSpline(np.r_[x,x[0]+TAU],np.concatenate((f,f[:1])),axis=0,bc_type="periodic")
def scalar(x):return float(np.asarray(x))
def dot(x,y):return np.sum(x*y,axis=-1)

class Mouth:
    def __init__(self,z):
        N=z['N'];X=z['X'];u=np.arange(len(X))*TAU/len(X)
        az=np.unwrap(np.arctan2(N[:,1],N[:,0]))
        if np.min(np.diff(az))<=0:raise ValueError("terminal normal longitude folds")
        self.phase=az[0];a=az-self.phase
        k=z['k'];m=z['m'];lat=np.arcsin(np.clip(N[:,2],-1,1))
        M=np.c_[-np.sin(lat)*np.cos(az),-np.sin(lat)*np.sin(az),np.cos(lat)]
        self.pb=per(a,1-N[:,2]);self.pint=self.pb.antiderivative()
        self.A=float(self.pb.integrate(0,TAU)/TAU);self.up=per(a,u-a)
        self.sh=per(a,m/k);self.lat=per(a,lat)
        self.rad=scalar(z['J'])*scalar(z['du'])*len(u)/TAU
        self.X=per(u,X);self.N=per(u,N)
        self.H=per(a,dot(X,N));self.Hb=per(a,dot(X,M))
        L=np.pi/2-lat;sc=np.hypot(1,self.lat(a,1)/np.cos(lat))
        seed=json.loads(str(z['fixed_seed']))
        # Last negative K is -d1^2(1-t^2) on a layer of width 2^-17.
        slope=2*seed['radial'][2]**2*131072
        c=2*np.sqrt(2)/3*np.sqrt(k/slope)*(1+(m/k)**2)**.75*(L/sc)**1.5
        self.c=per(a,c)
        v=np.arange(4096)*TAU/4096
        self.p0=np.mean(self.pint(v)-self.pint(0)-self.A*v)

def step(x):return betainc(6,6,np.clip(x,0,1))
def stepd(x):
    z=np.clip(x,0,1);return 2772*z**5*(1-z)**5
def mix(k,x):return np.einsum("...j,j->...",x,k)
class NormalMap:
    def __init__(self,r,delta,length):
        self.r=r;self.delta=delta;self.L=length
        self.za,self.zw=np.polynomial.legendre.leggauss(10)
        self.it=self.primitive(1.)
    def radial(self,s):
        D=self.delta;b=(s-(1-D))/D;v=(s-.08)/.13
        h=step(b);j=step(v);hp=stepd(b)/D;jp=stepd(v)/.13
        return np.stack([h,j*(1-h),(s-1)*h],-1),np.stack([hp,jp*(1-h)-j*hp,h+(s-1)*hp],-1)
    def primitive(self,s):
        out=np.zeros(3);r=self.r
        a=0.
        for end in sorted(set([.08,.21,1-self.delta,1.])):
            b=min(end,s)
            if b>a:
                t=(a+b)/2+(b-a)/2*self.za
                out+=(b-a)/2*np.sum((self.zw*6*r.A*t*(1-t))[:,None]*self.radial(t)[0],axis=0)
            a=b
            if a>=s:break
        return out
    def angular(self,x,d):
        r=self.r;t=self.it;w=x%TAU
        a=r.up(w,d);c=self.L/r.rad*r.sh(w,d)
        if d==0:h=r.pint(w)-r.pint(0)-r.A*w-r.p0
        elif d==1:h=r.pb(w)-r.A
        else:h=r.pb(w,1)
        return np.stack([a,(h-t[0]*a-t[2]*c)/t[1],c],-1)
    def mesh(self,sv,u):
        r=self.r;res=[];ref=np.arange(4096)*TAU/4096
        for s in sv:
            t=r.A*s*s*(3-2*s);ts=6*r.A*s*(1-s)
            b,bd=self.radial(s);ib=self.primitive(s)
            phi_u=ref+mix(b,self.angular(ref,0));base=phi_u[0]
            target=(u-base)%TAU+base
            v=np.interp(target,np.r_[phi_u,base+TAU],np.r_[ref,TAU])+(u-target)
            for _ in range(5):v-=(v+mix(b,self.angular(v,0))-u)/(1+mix(b,self.angular(v,1)))
            f=self.angular(v,0);fd=self.angular(v,1)
            uv=1+mix(b,fd);us=mix(bd,f);p=t+mix(ib,fd);pv=mix(ib,self.angular(v,2))
            if uv.min()<=.008 or p.min()<=0 or p.max()>=2:raise ValueError("unusable normal coordinates")
            z=1-p;cb=np.sqrt(p*(2-p));be=np.arcsin(z)
            alpha=(1-t)*(u-v)+mix(ib,f);co=np.cos(alpha);si=np.sin(alpha)
            # Coordinates in e_phi,e_beta, and angle of the connection frame.
            nu=np.stack([cb/uv,-pv/(cb*uv)],-1);ns=-us[:,None]*nu;ns[:,1]-=ts*uv/cb
            res.append(dict(phi=v,beta=be,E=np.stack([co,si],-1),nu=nu,ns=ns))
        return {k:np.stack([d[k] for d in res]) for k in res[0]}

def product(a,b):
    f,x,y,xx,xy,yy=a;g,u,v,uu,uv,vv=b
    return (f*g,x*g+f*u,y*g+f*v,xx*g+2*x*u+f*uu,
            xy*g+x*v+y*u+f*uv,yy*g+2*y*v+f*vv)
def chain(t,v,d,e):
    f,x,y,xx,xy,yy=t
    return (v,d*x,d*y,e*x*x+d*xx,e*x*y+d*xy,e*y*y+d*yy)
def angular(f,d,e):
    o=np.zeros_like(f);return (f,d,o,e,o,o)
def vertical(f,d,e):
    o=np.zeros_like(f);return (f,o,d,o,o,e)
def smooth_cap_cut(w):
    t=np.clip((w-.24)/.72,0,1)
    return chainjet_cut(w,t,.72)
def chainjet_cut(w,t,wid):
    return 1-step(t),-stepd(t)/wid,-13860*t**4*(1-t)**4*(1-2*t)/wid**2
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def table(f,v):return angular(*[f(v,d) for d in range(3)])

class PhysicalSupport:
    def __init__(self,r,radial,modes):self.r=r;self.radial=radial;self.modes=modes
    def design(self,phi,beta):
        r=self.r;v=phi.reshape(-1,1)%TAU;b=beta.reshape(-1,1);az=v+r.phase
        B,B1,B2=[r.lat(v,j) for j in range(3)];ell=np.pi/2-B
        w=(b-B)/ell
        if w.min()<=0 or w.max()>=1:raise ValueError(("support colatitude",w.min(),w.max()))
        wx=(w-1)*B1/ell
        W=(w,wx,1/ell,(w-1)*(B2/ell+2*(B1/ell)**2),B1/ell**2,np.zeros_like(w))
        sb=np.sin(b);cb=np.cos(b);ca=np.cos(az);sa=np.sin(az);Z=np.zeros_like(b)
        n=np.hstack([cb*ca,cb*sa,sb]);P=np.hstack([-sa,ca,Z]);M=np.hstack([-sb*ca,-sb*sa,cb])
        C=chain(W,*smooth_cap_cut(w))
        # Exact value and normal derivative at the actual mouth, modulo stored rim compatibility.
        baseR=.70;baseZ=.38
        Hb=vertical(baseR+baseZ*sb,baseZ*cb,-baseZ*sb)
        Bjet=angular(B,B1,B2);sB=chain(Bjet,np.sin(B),np.cos(B),-np.sin(B))
        cB=chain(Bjet,np.cos(B),-np.sin(B),-np.cos(B))
        c0=minus(table(r.H,v),tuple(baseZ*z+(baseR if i==0 else 0) for i,z in enumerate(sB)))
        bjet=vertical(b,1+Z,Z)
        c1=product(minus(bjet,Bjet),minus(table(r.Hb,v),tuple(baseZ*z for z in cB)))
        cusp=product(table(r.c,v),chain(W,w**1.5,1.5*np.sqrt(w),.75/np.sqrt(w)))
        base=add(Hb,product(C,add(add(c0,c1),cusp)))
        bank=[base]
        knots=np.r_[np.zeros(4),np.linspace(0,1,self.radial-2)[1:-1],np.ones(4)]
        spl=BSpline(knots,np.eye(len(knots)-4),3)
        rad=product(product(C,chain(W,w*w,2*w,2+Z)),chain(W,*[spl(w[:,0],d) for d in range(3)]))
        # The radial spline chart covers the rim. Spherical polynomial columns free all polar jets.
        j=np.arange(self.modes+1)[None,:];arg=v*j
        aa=np.concatenate([np.cos(arg),np.sin(arg[:,1:])],axis=1)
        dd=np.concatenate([-j*np.sin(arg),j[:,1:]*np.cos(arg[:,1:])],axis=1)
        ee=-np.concatenate([j*j*np.cos(arg),j[:,1:]**2*np.sin(arg[:,1:])],axis=1)
        aa=angular(aa,dd,ee)
        pairs=product(tuple(x[:,:,None] for x in rad),tuple(x[:,None,:] for x in aa))
        bank.append(tuple(x.reshape(len(w),-1) for x in pairs))
        t=np.clip((sb-.03)/.45,0,1)
        active=chain(vertical(sb,cb,-sb),step(t),stepd(t)/.45,
                     13860*t**4*(1-t)**4*(1-2*t)/.45**2)
        for m in range(4):
            for j in range(3 if m<3 else 1):
                norder=m+2*j
                f=cb**norder/(1+sb)**j
                logd=-norder*sb/cb-j*cb/(1+sb)
                d=f*logd;e=f*(logd**2-norder/cb**2+j/(1+sb))
                rw=product(active,vertical(f,d,e))
                for angle in ([0.] if m==0 else [0.,-np.pi/2]):
                    amp=np.cos(m*v+angle);da=-m*np.sin(m*v+angle)
                    bank.append(product(rw,angular(amp,da,-m*m*amp)))
        h,hp,hb,hpp,hpb,hbb=(np.concatenate(q,axis=1) for q in zip(*bank))
        X=h[:,None,:]*n[:,:,None]+(hp/cb)[:,None,:]*P[:,:,None]+hb[:,None,:]*M[:,:,None]
        Q=np.stack([hpp/cb**2-sb/cb*hb+h,(hpb+sb/cb*hp)/cb,hbb+h],axis=1)
        return X,Q,n,P,M

def support_fields(shape,normal,sv,u):
    a=normal.mesh(sv,u);r=shape.r;ns=len(sv);m=len(u)
    X,Q,n,P,M=shape.design(a['phi'],a['beta'])
    co=a['E'][:,:,0].ravel();si=a['E'][:,:,1].ravel()
    def frame(c):
        vv=c.reshape(-1,2);x=Q[:,0,:]*vv[:,0,None]+Q[:,1,:]*vv[:,1,None]
        y=Q[:,1,:]*vv[:,0,None]+Q[:,2,:]*vv[:,1,None]
        return np.stack([co[:,None]*x+si[:,None]*y,-si[:,None]*x+co[:,None]*y],axis=1).reshape(ns,m,2,-1)
    col=np.concatenate([frame(a['ns']),frame(a['nu'])],axis=2)
    rad=normal.L;fac=np.sqrt(np.maximum(1e-10,1-(1-r.A*sv**2*(3-2*sv))**2))
    scale=np.column_stack([np.full((ns,2),rad),np.tile((r.rad*fac)[:,None],(1,2))])
    diff=((col-col.mean(axis=1,keepdims=True))/scale[:,None,:,None]).reshape(len(n),4,-1)
    return X,Q,n,col,diff

def state(data,coef,report=True):
    X,Q,n,col,diff=data
    a=np.r_[1.,coef]
    x=X@a;b=Q@a;v=col@a;d=diff@a
    eig=(b[:,0]+b[:,2]-np.hypot(b[:,0]-b[:,2],2*b[:,1]))/2
    rad=np.linalg.norm(x,axis=1);flow=dot((x-.296*n)*[1,1,.025],n)
    if not report:return x,b,d,eig,rad,flow
    V=v.reshape(*v.shape[:2],2,2)
    G=V@V.swapaxes(-1,-2);H=G.mean(axis=1);C=np.linalg.inv(np.linalg.cholesky(H))[:,None]
    lam=np.linalg.eigvalsh(C@G@C.swapaxes(-1,-2))
    return dict(minimum_radius=float(eig.min()),positive_radius_fraction=float((eig>0).mean()),
        focal_on_positive=float(.296/np.min(eig[eig>0])) if np.any(eig>0) else None,
        cap_double_radius=float(2*rad.max()),minimum_rolling_flow=float(flow.min()),
        column_error=float(abs(d).max()),rms_column_error=float(np.sqrt(np.mean(d*d))),
        actual_gram_peak=float(abs(lam-1).max()),actual_gram_rms=float(np.sqrt(np.mean((lam-1)**2))))

def top(x,n):
    if len(x)<=n:return np.arange(len(x))
    return np.argpartition(x,-n)[-n:]
def fit(data,m,iteration_count):
    X,Q,n,col,D=data;p=X.shape[-1]-1
    coef=np.zeros(p);banks=[];history=[];v=np.zeros((0,p+3));rhs=np.zeros(0)
    extra=3;skips=set()
    def grow(rows,cap,kind):
        nonlocal v,rhs
        row=np.asarray(rows).reshape(-1,p+1)
        h=np.broadcast_to(np.asarray(cap),len(row))-row[:,0]
        coeff=np.zeros((len(row),p+extra));coeff[:,:p]=row[:,1:];coeff[:,p+kind]=-1
        keep=[]
        for i in range(len(row)):
            import hashlib
            key=hashlib.blake2s(np.r_[coeff[i],h[i]].round(9).tobytes(),digest_size=12).digest()
            if key not in skips:keep.append(i);skips.add(key)
        v=np.vstack([v,coeff[keep]]);rhs=np.r_[rhs,h[keep]]
    def priced(coef):
        x,b,d,e,rr,fl=state(data,coef,False)
        geo=max(0.,.302-e.min(),rr.max()-1.4725,.003-fl.min())
        return float(geo*180+np.max(abs(d)))
    best=(priced(coef),coef.copy())
    for it in range(iteration_count):
        x,b,d,e,rr,fl=state(data,coef,False)
        for arr,k in [(abs(d[:,j]),j) for j in range(4)]:
            ix=np.unique(np.r_[top(arr,20),np.arange(it*5%max(1,m),len(arr),3*m+1)])
            grow(D[ix,k]*np.sign(d[ix,k,None]),0.,0)
        ix=np.unique(np.r_[top(-e,45),np.arange((it*3)%m,len(e),m+3)])
        angle=.5*np.arctan2(2*b[ix,1],b[ix,0]-b[ix,2])+np.pi/2
        cs=np.cos(angle);sn=np.sin(angle)
        grow(-np.einsum("nc,ncJ->nJ",np.c_[cs**2,2*cs*sn,sn**2],Q[ix]),-.302,1)
        ix=top(rr,25);grow(np.einsum("nc,ncJ->nJ",x[ix]/rr[ix,None],X[ix]),1.4725,1)
        ix=top(-fl,25);norm=n[ix]*[1,1,.025]
        grow(-np.einsum("nc,ncJ->nJ",norm,X[ix]),-.003-.296*dot(norm,n[ix]),1)
        if it==0:
            mat=np.zeros((2*p,p+extra))
            mat[:p,:p]=np.eye(p);mat[p:,:p]=-np.eye(p);mat[:,-1]=-1.
            v=np.vstack([v,mat]);rhs=np.r_[rhs,np.zeros(2*p)]
        result=linprog(np.r_[np.zeros(p),1.,180.,.0002],A_ub=v,b_ub=rhs,
                      bounds=[(-5.,5.)]*p+[(0,None),(0,None),(0,5.)],method="highs")
        if not result.success:break
        delta=result.x[:p]-coef;test=[]
        for alpha in (1,.75,.5,.25,.125,.0625,.03125,.015625):
            trial=coef+alpha*delta
            test.append((priced(trial),alpha,trial))
        value,alpha,current=min(test,key=lambda a:a[0])
        if value<best[0]:best=(value,current.copy())
        history.append([it,len(rhs),float(value),float(alpha),float(result.fun)])
        # Exchange a violated full-field direction even when its predecessor had the lower full objective.
        coef=current if value<=priced(coef) else result.x[:p].copy()
    return best[1],history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    src=next(Path(sys.argv[3]).rglob(cfg['member']))
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['sha']
    r=Mouth(np.load(src));shape=PhysicalSupport(r,cfg['radial'],cfg['modes']);rows=[];choices=[]
    for layer,length in cfg['charts']:
        normal=NormalMap(r,layer,length);na=cfg['angles'];u=np.arange(na)*TAU/na
        sv=np.unique(np.r_[.005,.015,np.linspace(.035,.965,cfg['rows']),.98,.991,.997])
        try:data=support_fields(shape,normal,sv,u)
        except ValueError as er:
            rows.append(dict(layer=layer,length=length,error=str(er)));continue
        c,h=fit(data,na,cfg['exchanges']);row=dict(layer=layer,length=length,initial=state(data,c*0),actual=state(data,c),history=h)
        rows.append(row);g=row['actual'];score=g['column_error']+180*max(0,.302-g['minimum_radius'],g['cap_double_radius']/2-1.4725,.003-g['minimum_rolling_flow'])
        choices.append((score,c,layer,length))
    if not choices:raise ValueError(str(rows))
    _,coef,layer,length=min(choices,key=lambda a:a[0]);normal=NormalMap(r,layer,length)
    # Recompute the whole support and its angular means on a disjoint angle grid in bounded memory.
    u=(np.arange(cfg['check_angles'])+.37)*TAU/cfg['check_angles']
    sv=np.unique(np.r_[.0021,np.linspace(.009,.9905,cfg['check_rows']),.995,.9982])
    allq=[];allx=[];allv=[];alln=[];samples=[]
    for s in np.array_split(sv,16):
        data=support_fields(shape,normal,s,u);samples.append(state(data,coef))
        a=np.r_[1.,coef];allx.append((data[0]@a).reshape(len(s),len(u),3));allq.append((data[1]@a).reshape(len(s),len(u),3))
        allv.append(data[3]@a);alln.append(data[2].reshape(len(s),len(u),3))
    edge=normal.mesh([.99997],u)
    x0,q0,*_=shape.design(edge['phi'],edge['beta'])
    edge_gap=float(np.max(np.linalg.norm(x0@a-r.X(u),axis=1)))
    file=out/'full-rim-matched-support-position-and-two-physical-registered-columns.npz'
    np.savez_compressed(file,s=sv,u=u,position=np.concatenate(allx),normal=np.concatenate(alln),radii_tensor=np.concatenate(allq),
        two_frame_columns=np.concatenate(allv),coefficients=coef,normal_chart=[layer,length],source_member=cfg['sha'])
    best=dict(chart=[layer,length],minimum_radius=min(v['minimum_radius'] for v in samples),
            minimum_flow=min(v['minimum_rolling_flow'] for v in samples),double_radius=max(v['cap_double_radius'] for v in samples),
            actual_gram_peak=max(v['actual_gram_peak'] for v in samples),max_column=max(v['column_error'] for v in samples),
            near_rim_position_gap=edge_gap,member=hashlib.sha256(file.read_bytes()).hexdigest())
    (out/'actual-complete-cap-support-exchanges.json').write_text(json.dumps(dict(designs=rows,independent=samples,final=best)))
    print(json.dumps(dict(scores=[r.get('actual',r) for r in rows],final=best)),flush=True)
if __name__=='__main__':main()
