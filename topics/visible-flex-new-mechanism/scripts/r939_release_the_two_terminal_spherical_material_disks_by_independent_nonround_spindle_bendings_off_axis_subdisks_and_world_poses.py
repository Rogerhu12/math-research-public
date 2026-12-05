"""Fit two actual nonround spherical-metric disks to marked distances and both ordered rolling caps."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.special import elliprf,elliprd

import r939_release_both_true_polar_cap_poses_independently_and_price_the_remaining_fractional_native_advances_on_the_certified_initial_body as old

v,I=old.v,old.I
SIG=old.SIG
CUT=.83
CONTACT_BUFFER=8.e-6


def rotations(x,y,z,exact=False):
    if exact:
        ca,cb,cc=[arb(float(t)).cos() for t in (z,y,x)]
        sa,sb,sc=[arb(float(t)).sin() for t in (z,y,x)]
    else:
        ca,cb,cc=np.cos((z,y,x));sa,sb,sc=np.sin((z,y,x))
    return [[cb*ca,-cb*sa,sb],[cc*sa+sc*sb*ca,cc*ca-sc*sb*sa,-sc*cb],
            [sc*sa-cc*sb*ca,sc*ca+cc*sb*sa,cc*cb]]


def sphere(rad,angle):
    return np.column_stack((np.sin(rad)*np.sin(angle),-np.sin(rad)*np.cos(angle),np.cos(rad)))


def disk(Qs,p,S):
    P=p[:3];h,g,d=p[6:]
    R=np.asarray(rotations(p[4],p[3],p[5]));Qm=np.asarray(rotations(g,d,0.))
    a=np.vstack((Qs,[0.,0.,1.]))@Qm.T
    x,y,z=a.T;sy=y*y;cs=np.sqrt(np.maximum(1.e-16,1-sy));delta=np.maximum(1.e-12,1-h*h*sy)
    # The optimizer may probe beyond the real parameter domain. A bounded
    # continuation there only proposes steps; admissibility is enforced below.
    E=y*elliprf(cs*cs,delta,1.)-(h*h*y**3/3)*elliprd(cs*cs,delta,1.)
    w=np.arctan2(x,z)/h;sn,co=np.sin(w),np.cos(w)
    X=S*np.column_stack((-E,h*cs*sn,h*(cs*co-1)))
    N=np.column_stack((-h*y,np.sqrt(delta)*sn,np.sqrt(delta)*co))
    return (X[:-1]-X[-1])@R.T+P,N[:-1]@R.T


def admissible(p,S,r):
    h,g,d=p[6:];b=CUT+.002+math.acos(np.clip(math.cos(g)*math.cos(d),-1.,1.));ss=math.sin(b);cc=math.cos(b)
    delta=1-h*h*ss*ss;rr=S*math.sqrt(max(1.e-12,delta))/max(.001,h*cc)
    return np.array([1.55-b,1.535-b/h,.987**2-(h*ss)**2,S/h-r,S*h-r,rr-r,S*S/rr-r])


def native(wide,levels,m,q=0):
    groups=[v.hard_native(wide,j,m,Q(int(q),240)) for j in levels]
    return np.concatenate([x.mid() for x,n in groups]),np.concatenate([n.mid() for x,n in groups])


class Model:
    def __init__(self,wide,L,H,marks,U,case,q,dense=False):
        self.q=q;self.S=sum(case['S'])/2;self.scale=arb(float(case['S'][0])).union(arb(float(case['S'][1])))
        self.r=case['r'];self.case=case;self.U=U*(1.000001/.999999)**.5
        self.initial=I(L,H)
        self.wa,_=v.hard_native(wide,0,960,Q(0));self.year=old.first.w.roll(self.wa,-q)[::5]
        self.rx,_=v.hard_native(wide,23,48,Q(0));self.rt,_=v.hard_native(wide,23,48,Q(q,240))
        dist=old.first.w.distance(self.rt,self.rt,3).sq()-v.f.wrap(Q(1000001,999999))*I(U[:48,:48]).sq()
        np.fill_diagonal(dist.l,-np.inf)
        if dist.l.max()>0:raise ArithmeticError('Retained native phase already excluded')
        self.src=old.rigid.cat(self.wa[::5],self.rx,self.rx*I(SIG),self.initial[marks[48:96]],self.initial[marks[144:]],
                               self.initial[[len(L)//2-1,len(L)-1]])
        self.old=self.src.mid();self.ng=160 if dense else 64
        X,N=native(wide,[0,3,6,9,12,15,18,20,23] if dense else [0,6,12,18,23],self.ng)
        self.nativeX=np.r_[X,X*SIG];self.nativeN=np.r_[N,N*SIG]
        self.rim=sphere(CUT*np.ones(48),np.arange(48)*2*np.pi/48)
        angles=(np.arange(self.ng)+(.317 if dense else 0.))*2*np.pi/self.ng
        rho=np.unique(np.r_[np.linspace(.003,CUT+.002,13 if dense else 7),CUT])
        rr,aa=np.meshgrid(rho,angles,indexing='ij')
        self.samples=np.vstack(([0,0,1],sphere(rr.ravel(),aa.ravel()),self.rim))
        self.y=self.rt.mid()
        self.pairs=[(0,1),(0,3),(2,1),(2,3),(1,1),(3,3),(1,3)]
        self.ranks=[]
        for a,b in self.pairs:
            ub=self.U[a*48:(a+1)*48,b*48:(b+1)*48]**2
            if a==b:ub=ub+np.eye(48)*1.e2
            self.ranks.append(ub)

    def parts(self,x,kind):
        p,q=np.asarray(x).reshape(2,9);qs=self.samples if kind=='sample' else self.rim
        a,an=disk(qs,p,self.S);b,bn=disk(qs,q,self.S)
        return [a,b*SIG],[an,bn*SIG]

    def marks(self,x):
        a,b=self.parts(x,'rim')[0];p,q=np.asarray(x).reshape(2,9)
        return np.concatenate((self.year.mid(),self.y,self.y*SIG,a,b,[p[:3],q[:3]*SIG]))

    def screen(self,x):
        p,q=x.reshape(2,9);(a,b),(na,nb)=self.parts(x,'sample')
        pts=[self.nativeX,a,b];ns=[self.nativeN,na,nb]
        rms=[self.y,a[-48:],self.y*SIG,b[-48:]]
        rows={}
        for k,((i,j),ub) in enumerate(zip(self.pairs,self.ranks)):
            delta=rms[i][:,None,:]-rms[j][None,:,:]
            margin=ub-np.sum(delta*delta,axis=-1)
            for ind in np.argsort(margin,axis=None)[:5]:
                si,sj=np.unravel_index(ind,margin.shape);rows[('path',k,int(si),int(sj))]=float(margin[si,sj])
        trees=[cKDTree(t) for t in pts]
        for i,j in ((0,1),(1,0),(0,2),(2,0),(1,2),(2,1)):
            for sg in (-1,1):
                dist,ix=trees[j].query(pts[i]+sg*self.r*ns[i])
                for h in np.argsort(dist)[:5]:
                    rows[('ball',i,j,sg,int(h),int(ix[h]))]=float(dist[h]**2-self.r**2)
        for i in (1,2):
            z=pts[i][:,2]*(1 if i==1 else -1);j=int(np.argmin(z));rows[('height',i,j)]=float(z[j]-.011)
        for i,pp in enumerate((p,q)):
            for j,val in enumerate(admissible(pp,self.S,self.r)):rows[('domain',i,j)]=float(val)
        return rows

    def fixed(self,x,keys):
        p,q=x.reshape(2,9)
        # Evaluate only the directions in the current exchange set.
        use=[set(range(len(self.samples)-48,len(self.samples))) for _ in (1,2)]
        for key in keys:
            if key[0]=='ball':
                _,i,j,sg,si,sj=key
                if i:use[i-1].add(si)
                if j:use[j-1].add(sj)
            if key[0]=='height':use[key[1]-1].add(key[2])
        ix=[np.asarray(sorted(z)) for z in use];maps=[{int(k):i for i,k in enumerate(s)} for s in ix]
        a,na=disk(self.samples[ix[0]],p,self.S);b,nb=disk(self.samples[ix[1]],q,self.S)
        X=[self.nativeX,a,b*SIG];N=[self.nativeN,na,nb*SIG];rms=[self.y,a[-48:],self.y*SIG,(b*SIG)[-48:]]
        ad=[admissible(pp,self.S,self.r) for pp in (p,q)]
        vals=[]
        for key in keys:
            if key[0]=='path':
                _,k,vv,ww=key;i,j=self.pairs[k];d=rms[i][vv]-rms[j][ww]
                vals.append(self.ranks[k][vv,ww]-d@d)
            elif key[0]=='ball':
                _,i,j,sg,si,sj=key
                if i:si=maps[i-1][si]
                if j:sj=maps[j-1][sj]
                d=X[i][si]+sg*self.r*N[i][si]-X[j][sj];vals.append(d@d-self.r**2)
            elif key[0]=='height':
                _,i,j=key;vals.append(X[i][maps[i-1][j],2]*(1 if i==1 else -1)-.011)
            else:vals.append(ad[key[1]][key[2]])
        return np.asarray(vals)


def optimize(m,x,target):
    accepted=x.copy();hist=[];keys=set();radius=.22
    for it in range(13):
        rows=m.screen(x);keys.update(rows);ks=sorted(keys)
        initial=m.marks(x);_,weight=old.rigid.rms_proposal(m.old,initial,180)
        def score(z):
            a=m.old-weight@m.old;y=m.marks(z);y-=weight@y
            C=(a*weight[:,None]).T@y
            return weight@(np.sum(a*a,axis=1)+np.sum(y*y,axis=1))-2*np.linalg.svd(C,compute_uv=False).sum()
        sv=m.fixed(x,ks)
        if max(abs(sv-np.array([rows.get(k,val) for k,val in zip(ks,sv)])))>2e-8:raise ArithmeticError('Active and complete physical screens disagree')
        min0=float(sv.min());oldscore=score(x)
        def fun(z):return (-score(z[:-1])+130*z[-1]+.0001*np.sum((z[:-1]-x)**2))
        def con(z):return m.fixed(z[:-1],ks)+z[-1]-CONTACT_BUFFER
        base=[(-1,1),(-1,1),(.62,1.65),(-.97,.97),(-.97,.97),(-1.3,2.5),(.58,1.25),(-.38,.38),(-.38,.38)]*2
        box=[(max(l,z-radius),min(h,z+radius)) for z,(l,h) in zip(x,base)]
        sol=minimize(fun,np.r_[x,max(0.,CONTACT_BUFFER-min0)],method='SLSQP',bounds=box+[(0.,3.)],
                     constraints=[dict(type='ineq',fun=con)],options=dict(ftol=2e-8,maxiter=28))
        test=sol.x[:-1];full=m.screen(test);mn=min(full.values());value,weights=old.rigid.rms_proposal(m.old,m.marks(test),280)
        hist.append(dict(iter=it,old_margin=min0,trial_margin=mn,macro=float(np.sqrt(max(value,0.))),work_slack=float(sol.x[-1]),step=float(np.linalg.norm(test-x))))
        keys.update(full);x=test
        if value>target**2 and mn>=-1e-7:break
        if hist[-1]['step']<8.e-5 and it>1:break
        if it>1 and mn<-1.e-4:radius=max(.045,radius*.83)
    return x,hist


def ar_vector(mat,p):
    return [sum(j*k for j,k in zip(row,p)) for row in mat]


def exact_disk(p,scale):
    h=arb(float(p[6]));R=rotations(p[4],p[3],p[5],True);Qm=rotations(p[7],p[8],0.,True)
    def point(x):
        X,y,z=ar_vector(Qm,x);cs=(1-y*y).sqrt();delta=1-h*h*y*y
        if not(delta>0 and z>0):raise ArithmeticError('Invalid marked subdisk')
        eta=y.asin();sn,co=eta.sin(),eta.cos();integ=eta;moment=eta;power=arb(1);c=arb(1)/2
        for j in range(1,385):
            moment=((2*j-1)*moment-sn**(2*j-1)*co)/(2*j)
            power*=h*h;integ-=c*power*moment;c*=arb(2*j-1)/(2*j+2)
        ratio=(h*y)**2;tail=abs(eta)*ratio**385/(1-ratio)
        E=(integ-tail).union(integ+tail);w=(X/z).atan()/h
        return [-scale*E,scale*h*cs*w.sin(),scale*h*(cs*w.cos()-1)]
    pole=point([arb(0),arb(0),arb(1)]);s=arb(float(CUT)).sin();c=arb(float(CUT)).cos()
    out=[]
    for j in range(48):
        t=2*arb.pi()*j/48;a=point([s*t.sin(),-s*t.cos(),c])
        vv=ar_vector(R,[a[i]-pole[i] for i in range(3)])
        out.append([v.ar.arbI(val+arb(float(x))) for val,x in zip(vv,p[:3])])
    return v.stack([I(np.array([row[i].l for row in out]),np.array([row[i].h for row in out])) for i in range(3)])


def run(a,c):
    ctx.prec=180;tic=time.perf_counter();cfg=c['full_disk_pose']
    raw=v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    doc=dict(status='running',cases=[])
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    for case in cfg['cases']:
        if case['source']=='clean':
            with np.load(a.input/'graph_return'/c['graph_return']['vertices']['name']) as z:L,H,marks=z['lo'],z['hi'],z['marks']
            with np.load(a.input/'graph_return'/c['graph_return']['paths']['name']) as z:U=z['upper']/int(z['scale'])
        else:
            with np.load(a.input/'changed_paths'/case['file']) as z:L,H,marks,U=z['lo'],z['hi'],z['marks'],z['upper']/int(z['scale'])
        model=Model(wide,L,H,marks,U,case,case['shift'])
        rec=dict(case=case['source'],shift=case['shift'],candidates=[]);doc['cases'].append(rec)
        for seed in case['seeds']:
            x=np.asarray(seed).reshape(18)
            new,history=optimize(model,x,case['goal'])
            dense=Model(wide,L,H,marks,U,case,case['shift'],True);checks=dense.screen(new)
            groups={g:min(val for k,val in checks.items() if k[0]==g) for g in ('domain','path','height','ball')}
            if groups['domain']>0:
                p,q=new.reshape(2,9);ca=exact_disk(p,model.scale);cb=exact_disk(q,model.scale)*I(SIG)
                Y=old.rigid.cat(model.year,model.rt,model.rt*I(SIG),ca,cb,I(np.array([p[:3],q[:3]*SIG])))
                _,w=old.rigid.rms_proposal(model.old,Y.mid(),800);bound=old.rigid.certify_rms(model.src,Y,w)
            else:bound=None
            rec['candidates'].append(dict(pose=new.reshape(2,9).tolist(),hard_marked_lower=bound,
                       dense=groups,active_worst=list(min(checks,key=checks.get)),history=history));flush()
    doc['status']='complete';flush()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
