"""Positive polynomial spectral factors for a genuinely changed physical waist and a complete negative-curvature shoulder."""
import argparse
import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.optimize import minimize
import r939_integrate_the_actual_angular_tangent_twice_on_the_true_fejer_shoulders_and_compare_five_original_material_cuts_at_finer_resolution as integ

gc=integ.gc
cv=gc.setup.curves
unit=gc.unit
H=1/512
GAMMA=1/32


def warp(W):
    z=W[0,...,2];v=np.abs(z)-.01;t=np.clip(v/H,0.,1.)
    f=GAMMA*H**3*t**3*(1-t)**3
    df=GAMMA*H**2*3*t**2*(1-t)**2*(1-2*t)*np.sign(z)
    dd=GAMMA*H*6*t*(1-t)*(1-5*t+5*t*t)
    Z=W.copy();X=W[0,...,:2]
    Z[0,...,:2]=(1+f)[...,None]*X
    for i in (1,2):
        Z[i,...,:2]=(1+f)[...,None]*W[i,...,:2]+(df*W[i,...,2])[...,None]*X
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        p=W[i,...,2];q=W[j,...,2]
        Z[k,...,:2]=(1+f)[...,None]*W[k,...,:2]+(df*p)[...,None]*W[j,...,:2]+(df*q)[...,None]*W[i,...,:2]+(dd*p*q+df*W[k,...,2])[...,None]*X
    return Z



class Reference:
    def __init__(self,wide):
        self.wide=wide
        self.grid=wide.grid

    def raw(self,s,u):
        return warp(self.wide.raw(s,u))


def fit_factor(wide,coeff):
    a=list(map(int,coeff));norm=sum(x*x for x in a)
    corr=[Fraction(sum(a[i]*a[i+j] for i in range(len(a)-j)),norm) for j in range(1,len(a))]
    C=gc.setup.Curve(wide,np.zeros(len(cv.library())),Fraction(0),21)
    C.c=np.zeros(2*len(corr));C.s=np.zeros_like(C.c)
    C.c[1::2]=2*(C.P-.31)*np.array(corr,dtype=float)
    return C,corr,dict(coefficients=a,peak=float(Fraction(sum(a)**2,norm)),second_harmonic=float(corr[0]))


def certified_marks(cur,corr,cum,source):
    # The lowest possible curvature radius gives an error bound on the
    # physical inverse angle at each of the 192 marked material sites.
    ids=np.arange(0,960,5);P=arb(float(cum.l[-1])).union(arb(float(cum.h[-1])))/(2*arb.pi())
    co=[2*(P-cv.AR(cv.R))*cv.AR(a) for a in corr];ks=2*np.arange(1,len(co)+1)
    phi=np.linspace(0,2*np.pi,2049);arc=cv.polar(phi,cur.P,cur.c,cur.s)[0]
    q=np.interp(cum.mid()[ids],arc,phi)
    for _ in range(4):
        vals,rate,_=cv.polar(q,cur.P,cur.c,cur.s);q-=(vals-cum.mid()[ids])/rate
    xy=[];v=cv.v;I=cv.I
    for i,ang in zip(ids,q):
        t=arb(float(ang));S=P*t
        for kk,w in zip(ks,co):
            j=int(kk);S+=w*(j*t).sin()/j
        target=arb(float(cum.l[i])).union(arb(float(cum.h[i])))
        err=abs(S-target)/cv.AR(cv.R);t=(t-err).union(t+err)
        h=P;dh=arb(0)
        for kk,w in zip(ks,co):
            j=int(kk);h+=w*(j*t).cos()/(1-j*j);dh-=j*w*(j*t).sin()/(1-j*j)
        sn=t.sin();cs=t.cos()
        xy.append([v.ar.arbI(h*cs-dh*sn),v.ar.arbI((h*sn+dh*cs)*int(cur.sign))])
    X=v.stack([I(np.array([p[j].l for p in xy]),np.array([p[j].h for p in xy])) for j in (0,1)]+[source[:,2]])
    _,weight=cv.old.rms_proposal(source.mid(),X.mid(),300)
    return cv.old.certify_rms(source,X,weight)


def best_turn(X,N,Y,M,U,r=.29627):
    # Incidence directions plus a constrained angular ascent in the tangent plane
    # to S2. This comparator screens candidate hardware on finite marked pairs.
    D=Y[None]-X[:,None];dist=np.linalg.norm(D,axis=-1)
    i,j=np.nonzero((U-dist<.38)&np.isfinite(U)&(dist>1.e-8))
    if not len(i):return (-100.,[])
    d=D[i,j];L=U[i,j]*1.000001000002
    S=d/dist[i,j,None];P=N[i];Q=M[j]
    scale=lambda x,v:np.sum(x*v,axis=-1)
    a=np.where(scale(S,P)>0,1.,-1.)[:,None]*P;b=np.where(scale(S,Q)>0,1.,-1.)[:,None]*Q
    best=(-100.,[]);v=unit(S+.24*(a+b))
    for k in range(11):
        w=[S,a,b,unit(S+.25*a),unit(S+.25*b)][k] if k<5 else v
        val=scale(w,d)-L;g=d.copy()
        for normal in (P,Q):
            p=np.clip(scale(normal,w),-1.,1.);ang=np.arcsin(np.abs(p));ch=np.minimum(ang,L/(2*r))
            val+=r*(ch-np.sin(ch))
            dev=np.where(ang<L/(2*r),r*np.sign(p)*(1-np.cos(ch))/np.sqrt(np.maximum(1.-p*p,1.e-16)),0.)
            g+=dev[:,None]*(normal-p[:,None]*w)
        ix=int(np.argmax(val))
        if val[ix]>best[0]:best=float(val[ix]),[int(i[ix]),int(j[ix]),w[ix].tolist()]
        if k>=5:v=unit(w+.41*(g-scale(g,w)[:,None]*w)/np.maximum(dist[i,j,None],.2))
    return best



def ports(a,c,wide):
    mark=np.arange(48)*2*np.pi/48
    anchors=np.vstack([wide.raw(np.full(48,wide.grid[k]),mark)[0] for k in (0,23)])
    with np.load(a.input/'route_caps'/'registered-initial-upper-bounds.npz') as f:U0=f['waist'][:48]
    with np.load(a.input/'graph_return'/c['graph_return']['paths']['name']) as f:
        v=f['upper']/int(f['scale']);U23=v[np.ix_(np.arange(48),np.r_[48+np.arange(48),144+np.arange(48)])]
    q=np.asarray(c['shoulder_refinement']['fit']['q']);S=gc.setup.cap.sphere(np.full(48,.83),mark+q[10])
    cap,N=gc.setup.disk(S,q[:10]);zP=q[:3]
    U=np.r_[U0,U23]
    # The previous global reach belongs to the original initial sphere.
    # The tiny ambient change costs its proven Lipschitz constant on each path.
    def ceilings(s):
        X=wide.raw(np.full(48,s),mark)[0]
        dist=np.linalg.norm(X[:,None]-anchors[None],axis=2)+2.e-7
        capr=.29789;D=np.full_like(dist,np.inf);ok=dist<2*capr
        D[ok]=2*capr*np.arcsin(dist[ok]/(2*capr))
        V=np.min(D[:,:,None]+U[None],axis=1)
        if s==0:V=np.minimum(V,U0)
        return 1.000000011*V
    def moved(shift):
        cs,sn=np.cos(shift[2]),np.sin(shift[2]);rot=np.array([[cs,-sn,0.],[sn,cs,0.],[0.,0.,1.]])
        x=(cap-zP)@rot.T+zP+np.r_[shift[:2],0.];n=N@rot.T
        return np.r_[x,x*gc.setup.SIG],np.r_[n,n*gc.setup.SIG]
    return mark,ceilings,moved


def price(rims,curves,move,seed,optimize):
    sets=[(x,unit(np.cross(w,t)),U) for (x,t,w),U in zip(rims,curves)]
    def values(y):
        cap,N=move(y);return [best_turn(x,n,cap,N,U)[0] for x,n,U in sets]
    s=np.asarray(seed);raw=values(s);best=max(raw)
    if optimize and best>-.001:
        opt=minimize(lambda z:max(values(z)),s,method='Powell',bounds=[(-.12,.12),(-.12,.12),(-.18,.18)],
                     options={'maxiter':6,'maxfev':165,'xtol':.00008,'ftol':.00005})
        if opt.fun<best:s=opt.x
    return dict(prior=raw,actual=values(s),horizontal_yaw=s.tolist())


def save_npz(p,**items):
    np.savez_compressed(p,**items)
    return [p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()]


def stage(a,W,candidates,c,level,read):
    n,steps,shift=level;u=2*np.pi*(np.arange(n)+shift)/n;F=integ.Harmonic(u)
    sites=np.unique(np.r_[np.linspace(0.,W.grid[23],steps+1),W.grid[:24]])
    sites=sites[np.r_[True,np.diff(sites)>1.e-12]]
    def geometry(s):return gc.geometric(W.raw(np.full(n,s),u))
    left=geometry(0.)
    active=[]
    for curve,t,ref in candidates:
        w=left['W'];changed=curve.apply(w,t,.018,.82);g=gc.geometric(changed)
        active.append(dict(curve=curve,t=t,ref=ref,q=np.stack([g['II'][2]-left['II'][2],g['II'][1]-left['II'][1]]),
                           rot=gc.frame(changed)@gc.frame(w).transpose(0,2,1),Y=changed[0],delta=changed-w,
                           controls=[np.zeros_like(w[:3])],cfl=0.,div=1.e6))
    ss=[0.]
    for i,dt in enumerate(np.diff(sites)):
        mid=geometry((sites[i]+sites[i+1])/2);right=geometry(sites[i+1])
        keep=(i%4==2 or i==len(sites)-2 or np.min(abs(W.grid[:24]-sites[i+1]))<1.e-12)
        for f in active:
            ncur=left['II'][2]+f['q'][0];mcur=left['II'][1]+f['q'][1]
            fc=float(np.max((abs(mcur)+np.sqrt(np.maximum(-left['det'],0.)))/abs(ncur))*dt*n/(2*np.pi))
            if fc>.68:raise ArithmeticError(('CFL',n,fc,f['ref']['coefficients'],sites[i]))
            f['cfl']=max(f['cfl'],fc);f['div']=min(f['div'],float(min(abs(ncur))))
            ref,R,Y=gc.one(left,mid,right,dt,F,f['q'],f['rot'],f['Y'])
            f.update(q=ref,rot=R,Y=Y)
            if keep:f['controls'].append(integ.row(right,R,ref,Y,f['delta'],F)[1])
        if keep:ss.append(sites[i+1])
        left=right
    ss=np.asarray(ss);theta=(np.arange(n//2+17)+.293)*2*np.pi/(n//2+17)
    radii=np.unique(np.r_[np.linspace(0.,ss[-1],31),W.grid[:24],.481*ss[:-1]+.519*ss[1:]])
    mark,limit,move=read;rings=[0,6,12,18,23];rs=W.grid[rings]
    limits=[limit(s) for s in rs]
    result=[]
    for f in active:
        C=np.asarray(f['controls']);t=f['t'];curve=f['curve'];ref=f['ref']
        Y=gc.evaluate(W,curve,t,F,ss,C,radii,theta);stat=gc.report(Y)
        G=Y[1,1:3].transpose(1,2,0,3);nn=gc.unit(np.cross(G[:,:,1],G[:,:,0]))
        A=np.einsum('ruj,kruj->ruk',nn,Y[1,3:])[:,:,[0,1,1,2]].reshape((*G.shape[:2],2,2))
        chol=np.linalg.inv(np.linalg.cholesky(G@G.swapaxes(-1,-2)));k=np.linalg.eigvalsh(chol@A@chol.swapaxes(-1,-2))
        ip,jp,sg=np.unravel_index(abs(k).argmax(),k.shape)
        row=dict(time=t,factor=ref['coefficients'],directed_waist_mark=ref['marked'],completed=len(sites)-1,
                 upper_cfl=f['cfl'],minimum_divisor=f['div'],actual=stat,
                 true_curvature_peak=[float(radii[ip]),float(theta[jp]),float(k[ip,jp,sg])])
        if t==1:
            marks=gc.evaluate(W,curve,t,F,ss,C,rs,mark)[1,:3].transpose(1,0,2,3)
            row['endpoint_tests']=price(marks,limits,move,c['shoulder_refinement']['seed_pose'],n>800)
        suffix='-'.join(map(str,ref['coefficients']))+'-'+str(t)+'-'+str(n)
        row['controls']=save_npz(a.out/('true-shoulder-controls-'+suffix+'.npz'),s=ss,u=u,controls=C,t=t,factor=ref['coefficients'])
        if n>800:
            row['held_jets']=save_npz(a.out/('true-shoulder-held-'+suffix+'.npz'),s=radii,u=theta,W=Y[1])
        result.append(row)
    return result


def run(a,c):
    start=time.perf_counter();ctx.prec=168;T=c['shoulder_refinement'];sets=T['factors']
    raw=cv.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=cv.v.yaw.receiver.old.ports.world.Wide(raw,2);W=Reference(wide)
    source=cv.v.hard_native(wide,0,960,Fraction(0))[0][::5];cum=cv.curve_lengths(wide)
    read=ports(a,c,wide);doc=dict(status='computing',factors=[],levels=[])
    def flush():
        doc['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    for coeff in sets:
        curve,corr,rec=fit_factor(wide,coeff);rec['marked']=certified_marks(curve,corr,cum,source)
        doc['factors'].append(rec);flush()
    working=[(fit_factor(wide,rec['coefficients'])[0],1.,rec) for rec in doc['factors']]
    trial=stage(a,W,working,c,T['levels'][0],read);doc['levels'].append(trial);flush()
    def priority(x):
        r=x['actual'];k=max(abs(z) for z in r['principal'])
        return max(0.,.3*2.962799032-x['directed_waist_mark'])*30+max(0.,k-1/.29628)+8*max(0.,max(x['endpoint_tests']['actual']))
    candidates=sorted(range(len(sets)),key=lambda i:priority(trial[i]))[:2]
    ref=doc['factors'][candidates[0]]
    stages=[(fit_factor(wide,ref['coefficients'])[0],t,ref) for t in (.25,.5,.75,1.)]
    ref2=doc['factors'][candidates[1]]
    stages.append((fit_factor(wide,ref2['coefficients'])[0],1.,ref2))
    fine=stage(a,W,stages,c,T['levels'][1],read);doc['levels'].append(fine);doc['status']='complete';flush()


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for name in ('config','input','out'):ap.add_argument('--'+name,required=True,type=Path)
    args=ap.parse_args();args.out.mkdir(exist_ok=True);run(args,json.loads(args.config.read_bytes()))
