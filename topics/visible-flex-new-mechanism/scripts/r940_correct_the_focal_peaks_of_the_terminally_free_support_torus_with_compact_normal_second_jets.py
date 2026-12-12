"""Install compact normal second-jet corrections at the measured focal peaks of the terminally free support torus."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
import free_terminal_support_world as src

RUN=48928164097
HASH='07e35738c15c1c3eb9903a4e357ccd14ef8b26f13b02ae76316988453fe00c9c'
CHOICE=17
DIV=1<<21
OUT='compact_normal_second_jets_at_the_measured_focal_peaks_of_the_terminally_free_support_torus.json'
PAR='attained_periodic_spatial_and_temporal_normal_second_jet_controls_on_the_support_world.npz'


def measure(T):
    return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))


def focus(F,r):
    T=F[:,1:3];G=T@T.swapaxes(1,2);W=measure(T)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=(F[:,[3,4,4,5]]@n[:,:,None])[...,0].reshape(-1,2,2)
    vals,V=np.linalg.eigh((W@B)@W.swapaxes(1,2));sel=np.argmax(abs(vals),axis=1);ids=np.arange(len(F))
    val=vals[ids,sel];v=np.einsum('ni,nij->nj',V[ids,:,sel],W)
    dual=np.einsum('nij,nj->ni',G,v)
    return r*np.abs(val),np.sign(val),dual,n


def bump(q,t,p,order=2):
    center,when,radius,duration,d,u=p[:2],p[2],p[3],p[4],p[5:7],p[7:10]
    n=6 if order==2 else 3;Z=np.zeros((len(q),n,3))
    w=max(0.,1-((t-when)/duration)**2)**4
    if not w:return Z
    x=(q-center+.5)%1-.5;s=np.sum(x*x,axis=1)/radius**2;ids=np.flatnonzero(s<1)
    if not len(ids):return Z
    x=x[ids];s=s[ids];h=1-s;l=x@d;ds=2*x/radius**2
    f=h**4;fp=-4*h**3;fpp=12*h**2
    rows=[.5*l*l*f,*(f[:,None]*l[:,None]*d+.5*(l*l*fp)[:,None]*ds).T]
    if order==2:
        for a,b in ((0,0),(0,1),(1,1)):
            rows.append(f*d[a]*d[b]+l*fp*(d[a]*ds[:,b]+d[b]*ds[:,a])
                        +.5*l*l*(fpp*ds[:,a]*ds[:,b]+fp*(2/radius**2 if a==b else 0.)))
    Z[ids]=w*np.stack(rows,axis=1)[:,:,None]*u
    return Z


def bound(p,t):
    def exact(x):return arb(float(x))
    w=1-((exact(t)-exact(p[2]))/exact(p[4]))**2
    if w<=0:return arb(0)
    # The maximum of s(1-s)^4 for 0<=s<=1 is 256/3125.
    return (arb(128)/3125)*exact(p[3])**2*sum(exact(x)**2 for x in p[5:7])*sum(abs(exact(x)) for x in p[7:10])*w**4


def endpoint(ep,unit,patch,a):
    e0=sum((abs(arb(int(v))/DIV)*bound(p,0.) for p,v in zip(patch,a)),arb(0))
    e1=sum((abs(arb(int(v))/DIV)*bound(p,1.) for p,v in zip(patch,a)),arb(0))
    unit=arb(unit);D=arb(ep['D'])+2*e0
    signs=[((arb(x)-(e0+e1)/unit)/(1+2*e0/unit)).lower() for x in ep['signed']]
    image=(arb(ep['image'])-e0-e1).lower()
    return dict(valid=bool(min(signs)>arb(3)/10 and image>0),D=str(D.upper()),signed=list(map(str,signs)),image=str(image),displacement=[str(e0.upper()),str(e1.upper())])


def key_fields(p):
    report=json.loads((p/src.OUT).read_text())
    if not report['finished'] or report['source']!=src.RUN or report.get('source_zip')!=src.HASH or CHOICE not in report['fine'] or any(i is not None for i in report['selection']):
        raise ValueError('wrong terminally free field prices')
    with np.load(p/src.PAR,allow_pickle=False) as b:
        if b['keys'][CHOICE].tolist()!=[2,4] or int(b['source'])!=src.RUN or int(b['denominator'])!=src.DEN:raise ValueError('incorrect physical Fourier field')
        k=b['modes'].copy();kn=b['knots'].copy();C=b['controls'][2].copy()
    body=src.old.Body(p)
    if not np.array_equal(kn,body.knots) or body.pick!=report['retained_support'] or np.any(C[0]):raise ValueError('physical parent mismatch')
    return body,kn,k,C,report


def choose(events,patch,q,g,peaks,r,guard,trust):
    n=len(patch);rows=[];rhs=[]
    for t,T,F in events:
        current=src.rows(F,T,peaks[0],r)
        v=np.concatenate([val for _,val,_ in current])
        geo=np.concatenate([np.full(len(val),key=='geo') for key,val,_ in current])
        old=np.concatenate([np.full(len(val),guard if key=='geo' else peaks[1][key]) for key,val,_ in current])
        A=np.zeros((len(v),n))
        for j,p in enumerate(patch):
            if abs(t-p[2])>=p[4]:continue
            Y=bump(g,t,p);Z=bump(q,t,p,1)[:,1:3]
            A[:,j]=np.concatenate([f(Y,Z) for _,_,f in current])
        rows.append(np.c_[A,-(~geo).astype(float),-geo.astype(float)]);rhs.extend(old-v)
    R=linprog(np.r_[np.zeros(n),1.,48.],A_ub=np.vstack(rows),b_ub=rhs,bounds=[(-trust,trust)]*n+[(-.25,1.),(0.,.2)],method='highs')
    if not R.success:raise ArithmeticError(R.message)
    return R.x[:n],R.x[-2:].tolist()


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=180
    body,kn,k,C,d=key_fields(p);W=body.movie.W;ep=d['ends'][CHOICE];unit=d['endpoint_absolute_unit']
    if not ep['valid'] or not d['geometry'][CHOICE][0]>1:raise ValueError('different frontier')
    r=np.nextafter(float((arb(ep['D'])/10).upper()),np.inf)
    hot=float(d['worst_times'][CHOICE]);ts=np.asarray(W.M.ts)
    train=np.unique(np.clip(np.r_[kn,(kn[1:]+kn[:-1])/2,ts[::5],hot+np.array([-.025,-.01,-.003,0,.003,.01,.025]),(np.arange(67)+.319)/67],0,1))
    q=W.q[::5];g=src.mod.model.fit.points((41,47));gf=src.mod.model.fit.points((57,65))
    def phase(t,shape):return src.old.Phase(body,t,shape)
    def ctrl(t):return src.mod.model.op.interpolate(t,kn,C)/(4*src.DEN)
    def tensor(ph,q,A,t):return ph.registered(q)[1][1]+A.jets(ctrl(t),[1,2])
    def surface(ph,q,B,t):return src.prev.six(ph,q)+B.jets(ctrl(t),range(6))
    A=src.Basis(q,k);B=src.Basis(g,k);fineB=src.Basis(gf,k)
    wh=[W.W[::5],measure(tensor(phase(0.,(51,57)),q,A,0.))]
    events=[];seeds=[]
    for t in train:
        ph=phase(t,(41,47));T=tensor(ph,q,A,t);F=surface(ph,g,B,t);events.append((t,T,F))
        qg,Y=(gf,surface(ph,gf,fineB,t)) if abs(t-hot)<.027 else (g,F)
        scores,sign,cov,normal=focus(Y,r)
        for a in np.argsort(scores)[-5:]:
            if scores[a]<.989 and not (t==hot and a==np.argmax(scores)):continue
            seeds.append((float(scores[a]),qg[a],t,sign[a],cov[a],normal[a]))
    patch=[]
    for score,qc,t,sg,v,n in sorted(seeds,key=lambda z:-z[0]):
        if len(patch)>=32:break
        if any(abs(t-z[2])<.032 and np.linalg.norm((qc-z[:2]+.5)%1-.5)<.045 for z in patch):continue
        amount=np.clip(score-.995,4e-4,.034)/r
        patch.append(np.r_[qc,t,.047,.055,v,-sg*amount*n])
    if not patch:raise ArithmeticError('no active physical focal foot on the independent chart')
    patch=np.asarray(patch);baseline=np.array(d['spectrum'][CHOICE]).reshape(2,2).max(axis=1)
    controls=[np.zeros(len(patch)),np.ones(len(patch))];metadata=[]
    for margin,tr in ((.997,1.5),(.9987,3.),(.9998,3.5)):
        alpha,meta=choose(events,patch,q,g,(wh,baseline),r,margin,tr);metadata.append(meta)
        controls.extend([alpha,alpha/2])
    del events
    U=np.unique(np.rint(np.array(controls)*DIV).astype(np.int64),axis=0)
    zero=next(i for i,u in enumerate(U) if not np.any(u));U[[0,zero]]=U[[zero,0]]
    ends=[endpoint(ep,unit,patch,u) for u in U];rad=[np.nextafter(float((arb(e['D'])/10).upper()),np.inf) for e in ends]
    np.savez_compressed(o/PAR,source=RUN,physical_choice=CHOICE,patches=patch,controls=U,denominator=DIV)
    ts=np.unique(np.r_[ts,kn,(ts[1:]+ts[:-1])[::2]/2,W.view['price_times'][::3],W.view['geometry_times'][::2],hot,
                       (np.arange(103)+.439)/103,patch[:,2]])
    ang=2*np.pi*(np.arange(15)+.37)/15;circle=np.c_[np.cos(ang),np.sin(ang)]
    gq=np.unique(np.vstack([gf,src.mod.model.fit.points((33,37)),*((x[:2]+v*x[3]*circle)%1 for x in patch for v in (0,.25,.55,.79))]),axis=0)
    q=W.q;A,B=src.Basis(q,k),src.Basis(gq,k)
    wh= W.W;T0=tensor(phase(0.,(51,57)),q,A,0.)
    initial=[]
    for u in U:
        add=sum((c/DIV*bump(q,0.,x,1)[:,1:3] for x,c in zip(patch,u) if c),np.zeros_like(T0))
        initial.append(measure(T0+add))
    lo=np.zeros((len(U),2,2));geo=np.zeros((len(U),3));where=np.zeros((len(U),3))
    S=dict(finished=False,source=RUN,source_hash=HASH,base_trial=CHOICE,focal_seed_count=len(seeds),
           retained_centers=len(patch),true_end=ends,trained_contact_margins=metadata,grid=[len(ts),len(q),len(gq)])
    def save():(o/OUT).write_text(json.dumps(S))
    for h,t in enumerate(ts):
        ph=phase(t,(51,57));T=tensor(ph,q,A,t);F=surface(ph,gq,B,t)
        support=np.flatnonzero(np.abs(t-patch[:,2])<patch[:,4])
        Y=[bump(gq,t,patch[j]) for j in support];Z=[bump(q,t,patch[j],1)[:,1:3] for j in support]
        for i,u in enumerate(U):
            a,F1=T,F
            if len(support) and np.any(u[support]):
                a=T+sum((u[j]/DIV*z for j,z in zip(support,Z)),np.zeros_like(T))
                F1=F+sum((u[j]/DIV*y for j,y in zip(support,Y)),np.zeros_like(F))
            v=src.pair.geometry(*src.pair.surface(F1),rad[i])
            where[i]=np.where(v>geo[i],t,where[i]);geo[i]=np.maximum(geo[i],v)
            lo[i,0]=np.maximum(lo[i,0],src.mod.model.core.spectrum(wh@a))
            lo[i,1]=np.maximum(lo[i,1],src.mod.model.core.spectrum(initial[i]@a))
        if (h+1)%80==0:S.update(priced=h+1,geometry=geo.tolist(),spectrum=lo.tolist(),worst_times=where.tolist());save()
    good=[i for i in range(1,len(U)) if ends[i]['valid'] and max(geo[i])<1]
    select=[min(good,key=lambda i:max(lo[i,j]),default=None) for j in (0,1)]
    closest=min((i for i in range(1,len(U)) if ends[i]['valid']),key=lambda i:max(geo[i]),default=None)
    S.update(finished=True,selected=select,closest=closest,geometry=geo.tolist(),spectrum=lo.tolist(),worst_times=where.tolist());save()
    for i in dict.fromkeys([0,*[j for j in [*select,closest] if j is not None]]):
        print('localized true physical focal corrections',i,S['grid'],lo[i],geo[i],where[i],ends[i],flush=True)


if __name__=='__main__':main()
