"""Extend the recovered physical movie from its 29-phase admitted last endpoint."""
from pathlib import Path
import json
import sys
import numpy as np
from r940_continue_the_contracted_true_initial_sphere_by_rotating_its_saved_full_world_load_and_correcting_all_height_sections import Tail,Bank,price,propose,diverse,report
from r940_repair_the_newly_measured_focal_hotspot_through_the_entire_last_interval_of_the_actual_contracted_initial_world import apply_fields
from r940_integrate_the_true_normal_and_world_tangent_together_on_every_suspect_chord_of_the_repaired_contracted_initial_sphere import Actual,scan,raw,HALF

class Recovered(Tail):
    def __init__(self,root,aux):
        super().__init__(root,aux)
        a=report(aux,'whole-last-arc-repaired-ordinary-and-physical-curvature-summary.json')
        h=report(aux,'last-actual-local-world-control-on-the-contracted-sphere.json')
        if not a['finite_gates'] or abs(a['end']-self.start)>1e-13 or abs(h['end']-self.start)>1e-13 or abs(h['anchor']-self.sh.start)>1e-13:
            raise ValueError('unmatched or unadmitted physical parent')
        self.controls=h['controls']
        if not self.controls:raise ValueError('the nonzero saved field is absent')
        self.budget=a['true_metric'];self.saved=np.r_[self.saved,0.]
        f=report(aux,'new-initial-stationary-curvature-repair-across-the-complete-last-time-segment.json')
        self.hits=diverse(self.hits+f['last_tracked_extrema']+[r['hot'] for r in f['new_independent_all_time_rows']],34)
        self.contacts=[]
    def deformed(self,t,c,source,V,y,w,order):
        X=self.actual(source,V,c[:-1],order)
        controls=[dict(h,alpha=(1.+c[-1])*h['alpha']) for h in self.controls]
        return apply_fields(X,t,y,w,controls,self.sh.start,self.start)
    def material(self,t,y,u,c):
        p=self.sh.group(y,u);weights=p.seg.P.Q.sites.w
        return self.P.position(p.left,self.old[0],14),self.deformed(t,c,p.source(t),p.V,y,weights,14)
    def moving_focus(self,seed,lo,hi,c0,c1):
        best,t,y,u=seed
        for h in (1.,.32,.085):
            radial=np.clip(np.r_[y+h*.007*np.arange(-1,2),np.floor(y*512)/512,np.ceil(y*512)/512],0.,1.-4e-7)
            ys,us=np.meshgrid(np.unique(radial),u+h*.038*np.arange(-1,2));ys=ys.ravel();us=us.ravel()
            p=self.sh.group(ys,us);w=p.seg.P.Q.sites.w
            I=self.P.position(p.left,self.old[0],14)
            for time in np.unique(np.clip(t+h*(hi-lo)*np.arange(-1,2)*.5,lo,hi)):
                a=(time-lo)/(hi-lo) if hi>lo else 1.;v=(1.-a)*c0+a*c1
                X=self.deformed(time,v,p.source(time),p.V,ys,w,14)
                z=price(np.stack((I,X)),self.r)[-1][-1];k=z.argmax()
                if z[k]>best:best,t,y,u=float(z[k]),float(time),float(ys[k]),float(us[k])
        return [best,t,y,u]

class MaterialArc(Actual):
    def jets(self,initial,t,y,u):
        M=self.M;p=M.sh.group(y,u);w=p.seg.P.Q.sites.w
        X=M.P.position(p.left,M.old[0],14) if initial else M.deformed(t,self.c,p.source(t),p.V,y,w,14)
        return raw(w,X)
    def states(self,t,coords):
        q=np.asarray(coords);z=self.jets(False,t,np.maximum(0.,abs(q[:,0])-HALF),q[:,1])
        X=z[:,0].copy();N=np.cross(z[:,1],z[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
        N*=np.sign(np.sum(N*X,axis=1))[:,None];south=q[:,0]<-HALF
        X[south,2]*=-1.;N[south,2]*=-1.;on=abs(q[:,0])<=HALF;X[on,2]=q[on,0]
        return X,N
    def previous_contacts(self,t):
        res=[];M=self.M
        for mode,sign,p,q in M.contacts:
            X,N=self.states(t,[p,q]);d=X[1]-X[0];n=d@d
            if mode=='opposite':
                res.append(1-np.linalg.norm(-d+M.r*(N[0]+N[1]))/(2*M.r))
            elif n>(9e-5)**2:res.append(2*M.r*sign*(N[0]@d)/n-1)
            else:res.append(float(self.integrals(False,t,np.array([p]),np.array([q]),sign,8)[0])-1)
        return np.array(res)

class Checked(Bank):
    def __init__(self,M,n,k,shift,seeds):
        super().__init__(M,n,k,shift,seeds)
        self.weights=[np.concatenate([p.seg.P.Q.sites.w[i] for p in self.parts]) for i in range(4)]
    def world(self,t,c,ids=None,order=10):
        d=slice(None) if ids is None else ids
        return self.M.deformed(t,c,self.source(t)[d],self.V[d],self.y[d],[v[d] for v in self.weights],order)
    def pole(self,t,c):return super().pole(t,c[:-1])
    def rows(self,t,c,margin):
        A,b=super().rows(t,c,margin)
        if not self.M.contacts:return A,b
        def val(cc):return MaterialArc(self.M,cc).previous_contacts(t)
        z=val(c);jac=[]
        for j in range(len(c)):
            d=np.zeros_like(c);d[j]=2e-6
            jac.append((val(c+d)-val(c-d))/(4e-6))
        return np.vstack((A,np.c_[np.stack(jac,axis=1),np.zeros(len(z)),-np.ones(len(z))])),np.r_[b,-z-margin]
    def assessment(self,t,c):
        row,_,_=self.evaluate(t,c,False);x=self.world(t,c,order=14)
        G,S,N=self.physical(x,self.L);k=price(np.stack((self.A,x)),self.M.r)[-1][-1];i=int(k.argmax())
        row['f']=float(k[i]);row['hit']=[row['f'],float(t),float(self.y[i]),float(self.u[i])]
        row['g']=float(max(self.pole(t,c),abs(np.linalg.eigvalsh(G)-1).max()))
        row['support']=float(abs(np.sum(x[:,0]*N,axis=1)).min())
        row['mirror']=float(np.min(x[:,0,2]-self.M.r*abs(N[:,2])))
        a=scan(MaterialArc(self.M,c),t,x,self.y,self.u)
        row.update(ordinary=a['stable'],opposite=a['opposite'],quadrature_change=a['independent_quadrature_change'],
                   ordinary_feet=a['worst_ordinary'],opposite_feet=a['worst_opposite'])
        return row

def remember(M,r):
    if r['ordinary']>=1.000003:
        s,p,q=r['ordinary_feet'];w=('ordinary',s,p,q)
        if w not in M.contacts:M.contacts.append(w)
    if r['opposite']<=.999997:
        p,q=r['opposite_feet'];w=('opposite',1,p,q)
        if w not in M.contacts:M.contacts.append(w)

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Recovered(root,aux);at=M.start;c=M.saved.copy();hot=M.hits
    # Verify the inherited physical six jets against the original returned window, without recomputing its 29 phase checks.
    yy=np.array([.011,.024,.025390625,.031,.081,.17,.48,.86,.975]);uu=4.340618515306766+.035*np.arange(len(yy))
    old_x=Actual(M,M.controls).jets(False,at,yy,uu);new_x=MaterialArc(M,c).jets(False,at,yy,uu)
    parent_err=float(np.max(abs(old_x-new_x)/(1+abs(old_x))))
    if parent_err>8e-11:raise ValueError(('different six-jet parent',parent_err))
    name=out/'actual-nonzero-repaired-world-followed-on-its-fixed-contracted-initial-metric.json'
    doc=dict(parent_time=at,parent_six_jet_relative_difference=parent_err,initial_D=M.D,initial_metric_profile=M.old[0].tolist(),
             source_local_controls=M.controls,phase_parameterization='time-linear between accepted vectors; last coordinate multiplies saved local fields by 1+x',steps=[],trials=[])
    def save():name.write_text(json.dumps(doc))
    cap=min(.068,M.budget+.006);delta=.0055
    for it in range(11):
        W=Checked(M,17,31,.347,hot[:19]);H=Checked(M,26,43,.753,hot)
        B=Checked(M,49,79,.511,hot);t1=min(M.stop,at+delta)
        if t1-at<1.8e-6:break
        options=[c]
        for sc,mg in ((.85,.0012),(.37,.0005)):
            d=propose((W,H),t1,c,sc,mg)
            if d is not None:options.extend(c+a*d for a in (1.,.5,.22))
        def rank(x):
            rows=[b.evaluate(at+f*(t1-at),c+f*(x-c))[0] for b in (W,H) for f in (.5,1.)]
            return max(z['g']+12*max(0.,z['f']-.9991)+max(0.,-z['mirror']) for z in rows)
        best=None;new=[];base_t=at;base=c.copy()
        for x in sorted(options,key=rank)[:3]:
            trail=[];legal=[]
            for f in np.arange(1,9)/8:
                t=base_t+(t1-base_t)*f;cc=base+f*(x-base)
                row=B.assessment(t,cc);old_t=base_t if not legal else legal[-1]['t']
                old_c=base if not legal else base+(old_t-base_t)/(t1-base_t)*(x-base)
                h=M.moving_focus(row['hit'],old_t,t,old_c,cc);row['f']=max(row['f'],h[0]);row['hit']=h
                new.append(h);trail.append(row);remember(M,row)
                if not (row['g']<cap and row['f']<1 and row['support']>M.r and row['mirror']>=0 and row['ordinary']<1.000003 and row['opposite']>.999997 and row['quadrature_change']<2e-5):break
                legal.append(row)
            doc['trials'].append(dict(start=base_t,goal=t1,controls=x.tolist(),rows=trail));save()
            if legal:
                end=legal[-1]['t'];cc=base+(end-base_t)/(t1-base_t)*(x-base)
                merit=(end,-max(v['g'] for v in legal))
                if best is None or merit>best[0]:best=(merit,cc,legal)
                if end==t1:break
        if best is not None:
            (at,_),c,rows=best
            doc['steps'].append(dict(start=base_t,t=at,q=M.sh.coord(at),p0=base.tolist(),p=c.tolist(),rows=rows,marks=M.marks(at,c)))
            np.savez_compressed(out/'actual-repaired-physical-end-with-saved-local-fields-and-rotation.npz',t=at,q=M.sh.coord(at),c=c,initial=M.old[0],D=M.D)
            delta=min(.06,delta*(1.4 if at==t1 else .64))
        else:delta*=.47
        hot=diverse(hot+new,38);doc['last_time']=at;doc['macro']=M.sh.coord(at);doc['persistent_contacts']=M.contacts;save()
        print('FULL WORLD EXTENSION PAST THE VERIFIED NONZERO HESSIAN PARENT',it,at,doc['macro'],len(doc['steps']),delta,doc['trials'][-1]['rows'][-1],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
