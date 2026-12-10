"""Repair earliest actual inter-time contacts after reading the exact previously rejected rows."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.spatial import cKDTree
from r940_repair_the_real_between_grid_contacts_on_the_attained_full_world_continuation_and_keep_the_longest_repriced_prefix import World,MaterialPoints,field,time_weight,price,report
from r940_locate_the_actual_registered_spherical_ball_feet_and_integrate_their_second_order_normal_chord_without_position_subtraction import Patched,scan,pointset

class Sites(MaterialPoints):
    def at(self,t):
        if t<=self.Z.start:return self.parent.at(t)
        return super().at(t)
    def pole(self,t):
        if t<=self.Z.start:return self.parent.pole(t)
        return super().pole(t)

class Front(World):
    def __init__(self,root,aux):
        super().__init__(root,aux);res=report(aux,'selected-forward-curvature-repair-and-its-true-extrema.json')
        self.old=res;self.blend=res['blend'];self.a=res['correction_start'];self.original=res['loads']
        self.anchor=self.S.extended;self.loads=[]
    def sample(self,y,u):return Sites(self,y,u)
    def actual(self,t,S,loads):
        X=S.at(t)
        for h in self.original:X+=time_weight(t,self.a,h['t'],h['fall'])*field(S,h)
        for h in loads:X+=time_weight(t,h['start'],h['t'],h['fall'])*field(S,h)
        return X
    def evaluate(self,t,y,u,loads):
        S=self.sample(y,u);return S,self.actual(t,S,loads)

class Guard(Patched):
    def __init__(self,F,loads):
        self.F=F;self.reg=self;self.S=F.S;self.loads=loads
    def evaluate(self,t,y,u):
        if t==0:return self.S.patch(y,u).left
        return self.F.evaluate(t,y,u,self.loads)[1]
    def value(self,t,y,u,patched):return self.evaluate(t,y,u)

def budget(z):
    return max(z['focal']),max(c[0] for c in z['held_ordinary_and_opposite']),min(c[1] for c in z['held_ordinary_and_opposite']),min(z['support'])

def stations(n,m,shift,hots):
    y,u=np.meshgrid(np.unique(np.r_[0.,(np.arange(n)+shift)/n,np.arange(4,512,13)/512,1-4e-7]),
        TAU*(np.arange(m)+.3*shift)/m,indexing='ij')
    rows=[np.column_stack((y.ravel(),u.ravel()))]
    for _,t,yy,uu in hots:
        yy=np.unique(np.clip(np.r_[yy,np.arange(np.floor(512*yy)-3,np.ceil(512*yy)+4)/512],0,1-4e-7))
        y,u=np.meshgrid(yy,(uu+np.array([-.035,0.,.035]))%TAU,indexing='ij');rows.append(np.column_stack((y.ravel(),u.ravel())))
    pts=np.unique(np.concatenate(rows),axis=0)
    return pts[:,0],pts[:,1]

TAU=2*np.pi
class Table:
    def __init__(self,F,n,m,shift,times,spots):
        self.F=F;self.y,self.u=stations(n,m,shift,spots);self.times=np.asarray(times)
        self.sites=[F.sample(self.y[i:i+120],self.u[i:i+120]) for i in range(0,len(self.y),120)]
        self.left=np.concatenate([x.Q.left for x in self.sites]);self.r=F.S.world.D/10
        self.base=np.stack([np.concatenate([F.actual(t,S,[]) for S in self.sites]) for t in self.times])
        ep=self.sites[0].parent.source.patch.ep;T=F.I.Z.frame(0.,*F.I.P.c.params,ep)
        L=np.linalg.inv(np.linalg.cholesky(T@T.T));self.poles=[]
        for t in self.times:
            T=L@self.sites[0].pole(t);self.poles.append(float(abs(np.linalg.eigvalsh(T@T.T)-1).max()))
    def delta(self,h):
        d=np.concatenate([field(S,h) for S in self.sites])
        return np.asarray([time_weight(t,h['start'],h['t'],h['fall']) for t in self.times])[:,None,None,None]*d
    def price(self,X,balls=False):
        rows=[];F=[];hot=[]
        for j,(t,x) in enumerate(zip(self.times,X)):
            row,_,k=price(np.stack((self.left,x)),self.r,balls)
            row['peak']=max(row['peak'],self.poles[j]);i=int(k[-1].argmax())
            rows.append(row);F.append(k[-1]);hot.append([float(k[-1,i]),float(t),float(self.y[i]),float(self.u[i])])
        return rows,np.array(F),hot

def explore(F,loads,point,lo,hi):
    _,t,y,u=point;best=-1.;t=float(np.clip(t,lo,hi))
    for k in range(7):
        s=.55**k;ys=np.unique(np.clip(np.r_[y+s*.009*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-4e-7))
        us=(u+s*.07*np.arange(-1,2))%TAU;yy,uu=np.meshgrid(ys,us,indexing='ij');yy=yy.ravel();uu=uu.ravel();S=F.sample(yy,uu)
        for tt in np.unique(np.clip(t+.00052*s*np.arange(-1,2),lo,hi)):
            X=F.actual(tt,S,loads);_,_,f=price(np.stack((S.Q.left,X)),F.S.world.D/10)
            i=f[-1].argmax()
            if f[-1,i]>best:best,t,y,u=float(f[-1,i]),float(tt),float(yy[i]),float(uu[i])
    return [best,t,y,u]

def contact_sites(F,t,X,y,u,normal_guard):
    scale=normal_guard.seam(t)
    P,N,q=pointset(X,y,u,scale);r=F.S.world.D/10
    # The exact cylinder half-length is read from the same evaluator as pointset.
    from r940_locate_the_actual_registered_spherical_ball_feet_and_integrate_their_second_order_normal_chord_without_position_subtraction import HALF
    def coords(addr):
        length,angle=q[addr];return [float(np.clip((abs(length)-HALF)/scale,0.,1-4e-7)),float(angle)]
    cplus=P+r*N;cminus=P-r*N
    dist,idx=cKDTree(cminus).query(cplus,k=1)
    i=int(np.argmin(dist));op=float(dist[i]/(2*r))
    keys=[('opposite',op,coords(i),coords(idx[i]))]
    sup=np.einsum('ij,ij->i',P,N);i=int(np.argmin(sup))
    keys.append(('support',float(sup[i]),coords(i),coords(i)))
    st=scan(normal_guard,t,X,y,u,scale,True)
    for item in st['top'][1::2]:
        raw,stable,dist,sgn,left,right=item
        keys.append(('ordinary',stable,[float(np.clip((abs(left[0])-HALF)/scale,0.,1-4e-7)),left[1]],[float(np.clip((abs(right[0])-HALF)/scale,0.,1-4e-7)),right[1]]))
    return keys,st['stable'],op

def local_cost(F,last):
    f=F[:last+1];v=np.maximum(f-.9935,0);hi=np.partition(v.ravel(),-min(30,v.size))[-min(30,v.size):]
    return float(hi.max()+.55*hi.mean())

def main(root,aux,out):
    out.mkdir(exist_ok=True);F=Front(root,aux);old=F.old
    raw=[(t,*budget(z)) for t,z in zip(old['times'],old['rows'])]
    print('FIRST SAVED UNMODIFIED RETURN',raw[:7],flush=True)
    spots=old['initial_extrema']+old['tests']+old['hot'][:8]+old['routes'][0][2]
    prefix=F.anchor;goal=F.end
    times=np.unique(np.r_[F.anchor,np.linspace(F.anchor,F.start,6),np.linspace(F.start,goal,26),F.stored])
    loads=[];history=[];contacts=[]
    for cycle in range(3):
        A=Table(F,29+4*cycle,43+6*cycle,.29+.13*cycle,times,spots)
        X=A.base.copy()
        for h in loads:X+=A.delta(h)
        rr,ff,hot=A.price(X)
        for it in range(6):
            bad=np.flatnonzero(ff.max(axis=1)>.9978)
            if not len(bad):break
            first=int(bad[0]);last=min(len(times)-1,first+2)
            if first==0:last=min(len(times)-1,2)
            lo=float(times[max(0,first-2)]);hi=float(times[last]);onset=max(F.anchor,lo-.0007)
            candidates=sorted(hot[max(0,first-1):last+1],reverse=True)[:3]
            exact=[explore(F,loads,x,lo,hi) for x in candidates]
            slots=[x for x in exact if x[1]>onset+1e-7]
            if not slots:spots+=exact;break
            c0=local_cost(ff,last);opts=[]
            for _,t,y,u in slots[:2]:
                for hrad in (.025,.06,.10):
                    for target in (.978,.99):
                        h=F.propose(t,y,u,loads,hrad,target,.006)
                        if h is None:continue
                        h['start']=onset
                        d=A.delta(h);rows,fs,hots=A.price(X+d)
                        cost=local_cost(fs,last)
                        if cost<c0-2e-8 and max(z['peak'] for z in rows[:last+1])<=max(z['peak'] for z in rr[:last+1])+.001:
                            opts.append((cost,h,rows,fs,hots,exact[0]))
            if not opts:spots+=exact;break
            _,h,nr,nf,nh,loc=min(opts,key=lambda x:x[0]);trial=loads+[h]
            extra=[explore(F,trial,q,lo,hi) for q in nh[max(0,first-1):last+1]]
            rejected=False;extra_contacts=[]
            for q in extra:
                ok0=max(p[0] for p in exact)
                if q[0]>max(1.,ok0+2e-5):rejected=True
            step_delta=A.delta(h)
            for j in sorted(set((first,last))):
                xt=X[j]+step_delta[j];tt=float(times[j])
                cg=Guard(F,trial)
                row,_,_=price(np.stack((A.left,xt)),A.r,True)
                geom=budget(row)
                if geom[1]>=1.000003 or geom[2]<.999997 or geom[3]<=0:
                    keys,ordinary,opp=contact_sites(F,tt,xt,A.y,A.u,cg)
                    for kind,val,p,q in keys:
                        if (kind=='ordinary' and val>=1.000003) or (kind=='opposite' and val<.999997) or (kind=='support' and val<=0):
                            extra_contacts.extend(([1.,tt,*p],[1.,tt,*q]))
                    if ordinary>=1.000003 or opp<.999997 or geom[3]<=0:rejected=True
                    contacts.append(dict(time=tt,keys=keys))
            spots+=exact+extra+extra_contacts
            if rejected:
                times=np.unique(np.r_[times,[p[1] for p in extra]])
                history.append(dict(rejected=True,retained_points=extra+extra_contacts))
                break
            loads.append(h);X+=A.delta(h);rr,ff,hot=nr,nf,nh
            history.append((first,last,loc,float(ff[:last+1].max())))
            (out/'true-temporal-front-physical-updates.json').write_text(json.dumps(dict(loads=loads,work=history)))
            print('ACTUAL EARLIEST CONTACT REPAIR',history[-1],flush=True)
    times=np.unique(np.r_[np.linspace(F.anchor,F.start,9),np.linspace(F.start,goal,37),F.stored])
    fine=Table(F,58,79,.607,times,spots)
    X=fine.base.copy()
    for h in loads:X+=fine.delta(h)
    rr,ff,hot=fine.price(X,True);guard=Guard(F,loads);repaired=[];details=[];accepted=-1
    for j,(t,row) in enumerate(zip(times,rr)):
        geom=budget(row);actual=geom[0]
        if j and t>F.anchor:
            tests=[explore(F,loads,q,float(times[j-1]),float(t)) for q in [hot[j-1],hot[j]]]
            actual=max([actual]+[x[0] for x in tests])
        else:tests=[explore(F,loads,hot[j],float(t),float(t))];actual=max(actual,tests[0][0])
        stable=geom[1]
        if geom[1]>=1.000003:
            scale=guard.seam(t);g=scan(guard,t,X[j],fine.y,fine.u,scale,True)
            p=scan(guard,0.,fine.left,fine.y,fine.u,scale,True) if not repaired else repaired[0]
            if not repaired:repaired.append(p)
            repaired.append(g);stable=max(g['stable'],p['stable'])
        details.append((float(t),actual,stable,geom,tests))
        if actual>=1 or stable>=1.000003 or geom[2]<.999997 or geom[3]<=0:break
        accepted=j
    end=None if accepted<0 else float(times[accepted]);peak=None if accepted<0 else max(row['peak'] for row in rr[:accepted+1])
    data=dict(original_saved_rows=raw,initial_geometry=details[:1],inherited_start=F.anchor,field_end=F.end,retained_contacts=contacts,
        attained=end,peak=peak,blend=F.blend,base_correction_start=F.a,base_loads=F.original,loads=loads,history=history,
        details=details,old_selection=F.stored,stable_feet=repaired)
    (out/'attained-earliest-contact-complete-cap.json').write_text(json.dumps(data))
    print('TRUE EARLIEST CONTACT RESULT',end,peak,len(loads),details[:1],details[-1:],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
