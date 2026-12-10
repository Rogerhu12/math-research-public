"""Correct the physical curvature contacts on the true saved forward field, including radial seams and intermediate times."""
from pathlib import Path
import json
import sys
import numpy as np
from r940_continue_the_actual_angular_time_cap_with_integrable_registered_world_fields_and_both_curvature_signs_on_the_new_interval import Input,local_world_fields
from r940_repair_the_between_time_curvature_extremum_of_the_actual_forward_cap_with_compact_gauss_product_balanced_normal_hessians import Cycle,time_weight,field,price
from r940_compose_the_two_attained_physical_time_segments_and_the_positive_material_disks_and_track_their_true_full_cap_extrema import unique,report

class MaterialPoints:
    def __init__(self,Z,y,u):
        self.Z=Z;self.parent=Z.I.patch(y,u);self.Q=self.parent.orig
        self.W,self.ep=local_world_fields(self.Q,Z.I,Z.centers)
    def at(self,t):
        W=self.Z
        q=(t-W.start)/(W.end-W.start);C=W.coefficients(t)
        return self.parent.at(t)+self.W@(q*C[0]+4*q*(1-q)*C[1])
    def pole(self,t):
        W=self.Z;q=(t-W.start)/(W.end-W.start);C=W.coefficients(t)
        return self.parent.pole(t)+self.ep@(q*C[0]+4*q*(1-q)*C[1])

class World(Cycle):
    def __init__(self,root,aux):
        I=self.I=Input(root,aux);self.S=I.S;self.Z=self
        chosen=np.load(unique(aux,'selected-spacetime-world-extension.npz'))
        self.centers=chosen['centers'];self.C=chosen['C'];self.start=float(chosen['start'])
        self.end=float(chosen['field_end']);self.stored=float(chosen['selected_end'])
        self.other=np.load(unique(aux,'actual-world-extension-step-16.npz'))['C']
        self.a=self.stored;self.b=self.end;self.fade=.75;self.blend=0.
        self.params=();self.aux=aux
    def coefficients(self,t):
        b=np.clip((t-self.stored)/((self.b-self.stored)*self.fade),0.,1.)
        s=b**3*(10+b*(-15+6*b))
        return self.C+self.blend*s*(self.other-self.C)
    def sample(self,y,u):return MaterialPoints(self,y,u)
    def evaluate(self,t,y,u,loads):
        Q=self.sample(y,u);X=Q.at(t)
        for h in loads:X+=time_weight(t,self.a,h['t'],h['fall'])*field(Q,h)
        return Q,X

class Audit:
    def __init__(self,W,y,u,ts):
        self.W=W;self.y=y;self.u=u;self.ts=ts
        self.B=[W.sample(y[j:j+125],u[j:j+125]) for j in range(0,len(y),125)]
        self.left=np.concatenate([o.Q.left for o in self.B]);self.rad=W.S.world.D/10
    def positions(self):
        return np.stack([np.concatenate([o.at(t) for o in self.B]) for t in self.ts])
    def delta(self,h):
        q=np.concatenate([field(o,h) for o in self.B])
        return np.asarray([time_weight(t,self.W.a,h['t'],h['fall']) for t in self.ts])[:,None,None,None]*q
    def assess(self,X,balls=False):
        F=[];rows=[];hot=[]
        for t,x in zip(self.ts,X):
            row,err,f=price(np.stack((self.left,x)),self.rad,balls)
            L=np.linalg.inv(np.linalg.cholesky(self.W.I.Z.frame(0,*self.W.I.P.c.params,self.B[0].parent.source.patch.ep)@
                self.W.I.Z.frame(0,*self.W.I.P.c.params,self.B[0].parent.source.patch.ep).T))
            T=L@self.B[0].pole(t);row['peak']=max(row['peak'],abs(np.linalg.eigvalsh(T@T.T)-1).max())
            j=int(f[-1].argmax());F.append(f[-1]);hot.append([float(f[-1,j]),float(t),float(self.y[j]),float(self.u[j])])
            rows.append(row)
        F=np.asarray(F)
        debt=np.maximum(0.,F-.993)
        top=np.partition(debt.ravel(),-min(40,debt.size))[-min(40,debt.size):]
        cost=float(debt.max()+.35*top.mean()+.18*np.sqrt((debt**2).mean()))
        return cost,hot,rows

def maximize(W,loads,point):
    val,t,y,u=point
    for k in range(7):
        s=.55**k
        ys=np.unique(np.clip(np.r_[y+.009*s*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0,1-5e-7))
        us=(u+.066*s*np.arange(-1,2))%(2*np.pi);yy,uu=np.meshgrid(ys,us,indexing='ij')
        yy=yy.ravel();uu=uu.ravel()
        Q=W.sample(yy,uu)
        for tt in np.unique(np.clip(t+.0008*s*np.arange(-1,2),W.start,W.end)):
            X=Q.at(tt)
            for h in loads:X+=time_weight(tt,W.a,h['t'],h['fall'])*field(Q,h)
            _,_,f=price(np.stack((Q.Q.left,X)),W.S.world.D/10)
            i=f[-1].argmax()
            if f[-1,i]>val:val,t,y,u=float(f[-1,i]),float(tt),float(yy[i]),float(uu[i])
    return [val,t,y,u]

def grid(W,n,m,nt,shift,seeds):
    y,u=np.meshgrid(np.unique(np.r_[0.,(np.arange(n)+shift)/n,np.arange(1,512,9)/512,1-5e-7]),
        2*np.pi*(np.arange(m)+.4*shift)/m,indexing='ij')
    ys=list(y.ravel());us=list(u.ravel());t0=[]
    for val,t,yy,uu in seeds:
        knots=np.arange(np.floor(512*yy)-2,np.ceil(512*yy)+3)/512
        a,b=np.meshgrid(np.clip(np.r_[knots,yy],0.,1-5e-7),uu+np.array([-.024,0,.024]),indexing='ij')
        ys.extend(a.ravel());us.extend(b.ravel());t0.append(t)
    ts=np.unique(np.clip(np.r_[W.start,W.stored,np.linspace(W.start,W.end,nt),t0],W.start,W.end))
    return Audit(W,np.asarray(ys),np.asarray(us)%(2*np.pi),ts)

def main(root,aux,out):
    out.mkdir(exist_ok=True);W=World(root,aux)
    old=report(aux,'registered-physical-extension-and-its-new-time-contacts.json')
    j=old['selected'][2];seeds=old['candidates'][j]['hot']+old['candidates'][-1]['hot']
    A=grid(W,31,45,13,.237,seeds)
    routes=[]
    for blend in (0.,.48,1.):
        W.blend=blend;X=A.positions();cost,hot,row=A.assess(X)
        actual=[maximize(W,[],p) for p in sorted(hot,reverse=True)[:3]]
        routes.append((max(v[0] for v in actual)+.4*cost+.12*max(q['peak'] for q in row),blend,actual,hot))
    _,W.blend,actual,hot=min(routes,key=lambda x:x[0])
    at_start=[v for v in hot if v[1]<=W.stored+1e-14]
    beginning=[maximize(W,[],p) for p in sorted(at_start,reverse=True)[:3]]
    if any(v[0]>=1. and v[1]<=W.stored+1e-14 for v in beginning):W.a=W.start
    cuts=seeds+actual+beginning+sorted(hot,reverse=True)[:5]
    W.status=dict(raw_parent=W.stored,correction_start=W.a,blend=W.blend,routes=routes,initial_extrema=beginning)
    loads=[];history=[]
    for outer in range(3):
        A=grid(W,34+5*outer,49+8*outer,13+2*outer,.29+.11*outer,cuts)
        X=A.positions()
        for h in loads:X+=A.delta(h)
        score,hot,rows=A.assess(X)
        for it in range(7):
            candidates=sorted(hot,reverse=True)[:6]
            hits=[maximize(W,loads,c) for c in candidates[:3]]
            hits=[h for h in hits if h[1]>W.a+1e-12]
            if not hits:break
            if max(v[0] for v in hits)<.9965:break
            options=[]
            for loc in hits[:2]:
                for width in (.024,.052,.088,.13):
                    for clip in (.972,.986):
                        f=W.propose(*loc[1:],loads,width,clip,max(W.b-W.a,.003))
                        if f is None:continue
                        d=A.delta(f);cost,pk,rr=A.assess(X+d)
                        if max(x['peak'] for x in rr)>max(x['peak'] for x in rows)+.0015:continue
                        if cost<score-1e-8:options.append((cost,f,pk,rr,loc))
            if not options:
                cuts+=hits;break
            score,h,hot,rows,site=min(options,key=lambda opt:opt[0]);X+=A.delta(h);loads.append(h)
            history.append((site,max(hot),score));cuts+=hits
            (out/'actual-forward-physical-hessians-in-current-chart.json').write_text(json.dumps(dict(**W.status,loads=loads,history=history)))
            print('TRUE FORWARD SEAM HESSIAN',len(loads),history[-1],flush=True)
    fine=grid(W,65,91,33,.667,cuts[-24:]+seeds);X=fine.positions()
    for h in loads:X+=fine.delta(h)
    _,hot,rows=fine.assess(X,True);locations=[]
    for k in np.array_split(np.arange(len(hot)),8):
        for ix in k[np.argsort([hot[j][0] for j in k])[-2:]]:locations.append(maximize(W,loads,hot[ix]))
    times=fine.ts;last=-1;maxima=[]
    for j,(t,rr) in enumerate(zip(times,rows)):
        peaks=[z for z in locations if z[1]<=t+1e-14]
        val=max([max(rr['focal'])]+[z[0] for z in peaks])
        if val>=1. or min(rr['support'])<=0 or max(z[0] for z in rr['held_ordinary_and_opposite'])>=1.000003 or min(z[1] for z in rr['held_ordinary_and_opposite'])<.999997:break
        last=j;maxima.append(val)
    result=dict(**W.status,loads=loads,history=history,tests=locations,rows=rows,times=times.tolist(),hot=hot,
        field_end=W.b,accepted_end=None if last<0 else float(times[last]),spectral_peak=None if last<0 else max(v['peak'] for v in rows[:last+1]),
        focus=None if last<0 else max(maxima))
    (out/'selected-forward-curvature-repair-and-its-true-extrema.json').write_text(json.dumps(result))
    print('TRUE CONTACT-CONTROLLED FORWARD EXTENSION',result['accepted_end'],result['spectral_peak'],result['focus'],len(loads),locations,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
