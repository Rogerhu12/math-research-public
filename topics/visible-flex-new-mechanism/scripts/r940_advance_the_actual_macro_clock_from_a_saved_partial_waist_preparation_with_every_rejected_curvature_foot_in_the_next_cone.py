"""Advance the attained waist using the actual saved compact preparation and its failed physical feet."""
from pathlib import Path
from types import SimpleNamespace
from copy import copy
import json
import sys
import numpy as np
from r940_restore_focal_margin_on_the_attained_macro_waist_by_finite_local_physical_jets_before_advancing_its_support_time import Model as Original,Bumps,Table,Guard as OldGuard,report,price,scan,Cones,contacts,inverse_frame,R,Rays,HALF
from r940_advance_the_attained_nonuniform_macro_waist_with_its_true_support_bias_and_local_world_hessians import NewGuard
from r940_correct_a_whole_active_curvature_latitude_and_its_material_metric_on_the_saved_second_biased_macro_cap_segment import mesh

class Motion(Original):
    def __init__(self,root,aux):
        super().__init__(root,aux)
        rec=report(aux,'real-current-macro-waist-physical-relief-and-all-intermediate-worlds.json')
        if abs(rec['macro']-self.q)>1e-13 or abs(rec['attained']-self.end)>1e-13:raise ValueError('wrong attained macro object')
        self.saved=rec
        self.basis=Bumps(rec['features'],rec['axis'])
        self.co=[(0,np.zeros(self.basis.shape))]
        for i,rows in rec['records']:
            if i:
                path=next(aux.rglob('actual-stationary-waist-relief-%02d.npz'%i));a=np.load(path)
                if not np.array_equal(a['e'],self.basis.e):raise ValueError('wrong attained shape direction')
                self.co.append((i,a['coeff']))
        self.contacts=[[v['hit'][0],self.end,v['hit'][1],v['hit'][2]] for _,rows in rec['records'] for v in rows]
        self.contacts+=self.hot
    def pack(self,y,u):
        return Rays(self.F,np.asarray(y),np.asarray(u))
    def from_pack(self,B,dt):
        return B.corrected(self.end+dt,self.o,self.mix,self.c)
    def value(self,dt,y,u,P,C):
        b=self.pack(y,u);return b.left,P.at(self.from_pack(b,dt),1.,C)

def distinct(hot,n=22):
    out=[]
    for q in sorted(hot,key=lambda z:-z[0]):
        if all(abs(q[2]-d[2])>.0012 or abs(np.angle(np.exp(1j*(q[3]-d[3]))))>.018 for d in out):out.append(q)
        if len(out)>=n:break
    return out

class Bank(Table):
    def __init__(self,M,n,m,shift,hot):
        self.M=M;self.ts=[1.];y,u=mesh(M.F.prior.I.old,n,m,shift,hot)
        # Every newly exposed foot contributes a permanent fine patch including true fixed radial knots.
        local=[]
        for z in hot[:15]:
            yy=np.unique(np.clip(np.r_[z[2]+np.array([-.008,-.003,0,.003,.008]),np.floor(z[2]*512)/512,np.ceil(z[2]*512)/512],0.,1-4e-7))
            a,b=np.meshgrid(yy,z[3]+np.array([-.048,-.018,0,.018,.048]),indexing='ij')
            local.append(np.c_[a.ravel(),b.ravel()])
        points=np.unique(np.vstack([np.c_[y,u]]+local),axis=0);self.y,self.u=points.T
        self.packs=[M.pack(self.y[i:i+95],self.u[i:i+95]) for i in range(0,len(self.y),95)]
        self.left=np.concatenate([b.left for b in self.packs]);self.L=inverse_frame(self.left[:,1:3]);self.pole=M.poles();self.dt=None;self.cached={};self.at(0.)
    def at(self,dt):
        if dt==self.dt:return self
        self.dt=float(dt)
        if self.dt not in self.cached:
            if len(self.cached)>12:self.cached.clear()
            self.cached[self.dt]=np.concatenate([self.M.from_pack(b,dt) for b in self.packs])
        self.base=[self.cached[self.dt]]
        X=self.base[0];n=np.cross(X[:,1],X[:,2]);self.orientation=[1. if np.median((n*X[:,0]).sum(axis=1))>0 else -1.]
        return self

def features(M,bank):
    P=M.basis;fs=list(P.features);X=bank.base[0]
    for q in distinct(M.contacts,12):
        if q[0]<.989:break
        i=int(np.argmin((bank.y-q[2])**2+np.angle(np.exp(1j*(bank.u-q[3])))**2))
        x=X[i,0];n=np.cross(X[i,1],X[i,2]);n/=np.linalg.norm(n);a=X[i,1]/np.linalg.norm(X[i,1]);b=np.cross(n,a)
        for radius in (.040,.068):
            r=min(radius,.62*(abs(x[2])-HALF),.60*(.81-abs(x[2])))
            if r<.010 or any(abs(p['width']-r)<.004 and np.linalg.norm(x-p['center'])<.35*r for p in fs):continue
            fs.append(dict(center=x.tolist(),width=float(r),frame=[a.tolist(),b.tolist()],site=[float(bank.y[i]),float(bank.u[i])],old_f=float(q[0])))
        if len(fs)>=25:break
    return Bumps(fs,P.e)

class Guard(NewGuard):
    def __init__(self,M,P,dt,C):
        self.M=M;self.S=M.S;self.reg=self;self.P=P;self.dt=dt;self.C=C
    def evaluate(self,t,y,u):
        if t<0:return self.M.pack(y,u).left
        return self.M.value(self.dt,y,u,self.P,self.C)[1]

def site_max(M,P,C,dt,seed):
    val,y,u=0.,float(seed[2]),float(seed[3])
    for j in range(5):
        h=.48**j;yy=np.unique(np.clip(np.r_[y+.009*h*np.arange(-1,2),np.floor(y*512)/512,np.ceil(y*512)/512],0.,1-4e-7))
        uu=u+.043*h*np.arange(-1,2);v,w=np.meshgrid(yy,uu,indexing='ij');A,X=M.value(dt,v.ravel(),w.ravel(),P,C)
        K=price(np.stack((A,X)),R)[-1][-1];i=int(K.argmax())
        if K[i]>val:val,y,u=float(K[i]),float(v.ravel()[i]),float(w.ravel()[i])
    return [val,dt,y,u]

def inspect(M,B,P,a,b,C,D,hot):
    records=[];new=[]
    for s in np.linspace(0.,1.,9):
        dt=a+(b-a)*s;c=C+(D-C)*s;B.at(dt);gm,f,sv,X=B.rows(P,c)
        i=int(f.argmax());seeds=distinct([[float(f[i]),dt,B.y[i],B.u[i]]]+hot,5)
        hits=[site_max(M,P,c,dt,h) for h in seeds]
        hits+=[[float(f[i]),dt,float(B.y[i]),float(B.u[i])]]
        new+=hits;focus=max(h[0] for h in hits)
        info,_,_=price(np.stack((B.left,X)),R,True);ordinary=max(v[0] for v in info['held_ordinary_and_opposite']);opp=min(v[1] for v in info['held_ordinary_and_opposite'])
        if ordinary>=1.000003:
            g=Guard(M,P,dt,c)
            if not hasattr(B,'ordinary0'):B.ordinary0=scan(g,-1.,B.left,B.y,B.u,g.seam(-1.),True)['stable']
            z=scan(g,0.,X,B.y,B.u,g.seam(0.),True);ordinary=max(z['stable'],B.ordinary0)*R/(M.S.world.D/10)
        N=np.cross(X[:,1],X[:,2]);mir=float(np.min(X[:,0,2]-R*abs(N[:,2])/np.linalg.norm(N,axis=1)))
        row=dict(dt=float(dt),fraction=float(s),q=float(M.q+dt),g=float(max(info['peak'],B.pole)),focus=float(max(focus,max(info['focal']))),
                 ordinary=float(ordinary),opposite=float(opp),support=float(min(info['support'])),mirror=mir,hit=max(hits))
        row['passed']=bool(row['focus']<1. and ordinary<1.000003 and opp>.999997 and row['support']>R and mir>=0.)
        records.append(row)
        if not row['passed']:break
    return records,new

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Motion(root,aux);hot=distinct(M.contacts,24);F=Bank(M,58,85,.518,hot);P=features(M,F)
    zero=np.zeros(P.shape);traces=[];opts=[(1e5,0,0.,zero)]
    def extend(c):
        C=zero.copy();C[:,:c.shape[1]]=c;return C
    # Price the actual stored complete and partial fields at all newly identified rejected stations before accepting a root.
    qrecords={i:r for i,r in M.saved['records']}
    for i,c in M.co:
        if i==0:continue
        cs=extend(c);rs=qrecords[i]
        good=[v['s'] for v in rs if v['focus']<1. and v['ordinary']<1.000003 and v['opposite']>.999997 and v['mirror']>=0.]
        before=max(good or [0.])
        for s in (before,before*.67,before*.35):
            if s<=0:continue
            e,k,sup,_=F.at(0.).rows(P,s*cs);v=float(k.max())
            if v<1 and P.line_bound(s*cs)>.1:opts.append((v+.25*max(0.,float(e.max())-M.global_peak),i,s,cs*s))
    best=None
    for _,i,s,c in sorted(opts,key=lambda v:v[0]):
        if i==0:
            if best:break
            rr,h=inspect(M,F,P,0.,0.,zero,zero,hot);traces.append(dict(preparation=0,w=0.,rows=rr));hot=distinct(hot+h)
            if rr[-1]['passed']:best=(i,s,c,rr)
            break
        rr,h=inspect(M,F,P,0.,0.,zero,c,hot);traces.append(dict(preparation=i,w=float(s),rows=rr));hot=distinct(hot+h)
        if len(rr)==9 and rr[-1]['passed']:
            best=(i,s,c,rr);break
    save=dict(parent_q=M.q,parent_clock=M.end,saved_stationary_parent=best and [best[0],best[1]],new_features=P.features,axis=P.e.tolist(),traces=traces,steps=[])
    name=out/'continued-macro-with-the-actual-partial-shape-and-every-new-focal-foot.json'
    if best is None:name.write_text(json.dumps(save));print('NO ADMISSIBLE RIM UNDER REJECTED FOOT REPLAY',traces[-1],flush=True);return
    i,s,C,rm=best;peak=max(M.global_peak,max(v['g'] for v in rm));at=0.;gap=.004
    print('TRUE SAVED PARTIAL STATIONARY WORLD',i,s,rm[0],rm[-1],P.line_bound(C),flush=True)
    W=Bank(M,25,39,.365,hot);H=Bank(M,38,59,.681,hot)
    save['coefficients']=[C.tolist()];save['macro_times']=[M.q];name.write_text(json.dumps(save))
    for it in range(10):
        dt=min(gap,1-M.q-at);to=at+dt;choices=[C.copy()]
        if dt<3e-6:break
        for target in (.996,.9985,.99955):
            cone=Cones(P,C,.026)
            for B in (W,H):
                B.at(to);gs,fs,sup,X=B.rows(P,C)
                ss=np.unique(np.r_[np.argsort(gs)[-18:],np.argsort(fs)[-54:],int(sup.argmin())]);pairs=contacts(B,0,ss,X,R)
                useful=np.linalg.norm(P.pieces(B.base[0][ss]).reshape(len(ss),-1),axis=1)>1e-10
                view=copy(B);view.M=SimpleNamespace(r=R/target)
                if np.any(useful):cone.add(view,0,ss[useful],pairs)
            d=cone.solve()
            if d is not None:choices.extend(C+f*d for f in (1.,.5,.25,.125))
        ranked=[]
        for c in choices:
            if P.line_bound(c)<.1:continue
            ms=0.;gg=0.
            for B in (W,H):
                for h in (.333,.667,1.):
                    g,k,x,_=B.at(at+h*dt).rows(P,C+h*(c-C))
                    ms=max(ms,k.max());gg=max(gg,g.max(),B.pole)
            ranked.append((ms+1.5*max(0.,gg-peak-.0012),gg,ms,c))
        chosen=None
        for _,gg,ms,c in sorted(ranked,key=lambda v:v[0])[:2]:
            rr,new=inspect(M,F,P,at,to,C,c,hot);hot=distinct(hot+new,28)
            traces.append(dict(start=at,requested=to,trial_coeff=c.tolist(),rows=rr))
            prefix=[]
            for v in rr:
                if not (v['passed'] and v['g']<=peak+.0025):break
                prefix.append(v)
            if len(prefix)<2:continue
            last=prefix[-1];pos=last['dt'];val=max(peak,max(v['g'] for v in prefix))
            if chosen is None or (pos,-val)>(chosen[0],-chosen[1]):chosen=(pos,val,C+last['fraction']*(c-C),last)
            if pos==to:break
        if chosen:
            at,peak,C,priced=chosen;save['steps'].append(priced);save['macro_times'].append(M.q+at);save['coefficients'].append(C.tolist())
            gap=min(.04,dt*(1.45 if at==to else .62));np.savez_compressed(out/'actual-last-rolling-guarded-plane-cap.npz',coeff=C,q=M.q+at,e=P.e)
        else:gap=dt*.46
        save.update(new_q=M.q+at,peak=peak,features=P.features);name.write_text(json.dumps(save))
        print('NEW MOTION FROM PHYSICALLY REPLAYED STATIONARY PREFIX',it,M.q+at,peak,gap,save['steps'][-1] if chosen else traces[-1]['rows'][-1],flush=True)
        if it and it%2==0:
            W=Bank(M,25,39,.365,hot);H=Bank(M,38,59,.681,hot);F=Bank(M,58,85,.518,hot)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
