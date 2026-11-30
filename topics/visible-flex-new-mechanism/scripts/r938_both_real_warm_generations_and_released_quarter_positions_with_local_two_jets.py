"""Restore both actual coefficient generations, then add common point motion and localized material two-jets."""
import numpy as np
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import (
    WarmSphere,refined_reference,paired,blend,gaussian)
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import (
    basis,layout,coordinates,constant,compose,prod,smooth_jet,ball_table)
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S

def observations(recent):
    rows=recent['selected']+recent['independent']
    candidates=[];sites=set()
    for r in rows:
        terms=((r['curvature'][0],r['curvature'][1],'curvature'),
               (r['balls'][0],r['balls'][1],'source ball'),(r['balls'][0],r['balls'][2],'partner ball'),
               (r['operator'],r['gram_peak'][0],'Gram'),(1/max(1.e-9,r['minimum'][1]),r['minimum'][0],'least stretch'))
        for score,label,kind in terms:
            if label[0]=='pole':continue
            s,p=map(float,label);sites.add((s,p));candidates.append((float(score),s,p,kind))
    controls=[]
    for kind,count in (('curvature',4),('source ball',2),('partner ball',2),('Gram',3),('least stretch',2)):
        n=0
        for score,s,p,k in sorted(candidates,reverse=True):
            if k!=kind or min(s,layout()[4]-s)<.035:continue
            if any(abs(s-x)<.07 and abs(np.angle(np.exp(1j*(p-y))))<.24 for x,y,z in controls):continue
            controls.append((s,p,k));n+=1
            if n==count:break
    return controls,sorted(sites)

def full_reference(nr,na,donor,kind,centers,sites,ind):
    s,p,F,w0,w,old=refined_reference(nr,na,donor,kind,ind)
    start=len(s)-2
    points=set(sites)
    for a,b,_ in centers:
        for dr,dp in ((0,0),(.015,0),(-.015,0),(0,.047),(0,-.047),(.045,.13),(-.045,-.13)):
            r=a+dr
            if 0<r<layout()[4]:points.add((r,float((b+dp)%(2*np.pi))))
        if ind:
            for dr,dp in ((.0081,.031),(-.0114,.025),(.0302,-.088),(-.0261,-.068)):
                if 0<a+dr<layout()[4]:points.add((a+dr,float((b+dp)%(2*np.pi))))
    oldpairs=np.column_stack((s[:-2],p[:-2]));extra=[]
    for a,b in sorted(points):
        if np.any((abs(oldpairs[:,0]-a)<2e-13)&(abs(oldpairs[:,1]-b)<2e-13)):continue
        if any(max(abs(x-a),abs(y-b))<2e-13 for x,y in extra):continue
        extra.append((a,b))
    if extra:
        F=np.concatenate((F[:start],paired(extra),F[start:]))
        s=np.r_[s[:start],[v[0] for v in extra],s[start:]];p=np.r_[p[:start],[v[1] for v in extra],p[start:]]
    return s,p,F,w0,w,old+extra

def pulse(x):
    a=x[:,0];b=np.maximum(1-a*a,0.)
    return compose(x,b**4,-8*a*b**3,-8*b**3+48*a*a*b*b)

def patches(s,p,centers,keep):
    terms=[];end=layout()[4]
    for a,b,_ in centers:
        for r,w in ((.075,.23),(.18,.55)):
            r=min(r,.74*a,.74*(end-a))
            x=constant((s-a)/r);x[:,1]=1/r
            z=constant(np.angle(np.exp(1j*(p-b)))/w);z[:,2]=1/w
            h=prod(keep,prod(pulse(x),pulse(z)))
            terms.extend([h,prod(h,x),prod(h,z),prod(h,prod(x,x)/2),prod(h,prod(x,z)),prod(h,prod(z,z)/2)])
    return np.stack(terms,axis=2) if terms else np.zeros((len(s),6,0))

class Localized(WarmSphere):
    def __init__(self,nr,na,donor,recent,kind,centers,sites,independent=False):
        self.s,self.p,self.f,w0,self.w,self.added=full_reference(nr,na,donor,kind,centers,sites,independent)
        self.kind=kind;self.old_ts=np.asarray(donor['time_nodes']);self.old_q=np.asarray(donor['node_coefficients'])
        self.coords=coordinates(self.f);U,H,_=self.coords
        self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        X,Y,Z=np.moveaxis(self.f,-1,0);rs=constant(self.s);rs[:,1]=1.
        c=constant(np.ones(len(rs)))
        self.keep=c-prod(smooth_jet((constant(-.19)-X)/.22),smooth_jet((rs-constant(layout()[3]))/.18))
        self.old_B=basis(self.f,self.s,w0)
        self.base_B=self.old_B if kind=='old' else basis(self.f,self.s,self.w)
        cardinal=[]
        for i in self.w:
            delta=[x-constant(x[i,0]) for x in (X,Y,Z)]
            norm2=sum(prod(d,d) for d in delta)/(.23**2)
            e=np.exp(-norm2[:,0]/2)
            cardinal.append(prod(self.keep,compose(norm2,e,-e/2,e/4)))
        L=np.stack(cardinal,axis=2);self.L=L@np.linalg.inv(L[self.w,0])
        self.warm_adjustment=self.old_B[self.w,0]@self.old_q[-1]
        if kind!='old':self.old_B=self.null(self.old_B)
        self.static=[]
        # Each scalar multiplies an independent free Cartesian vector. The turn at
        # both ends has its narrow and broad physical scales represented explicitly.
        eps=.05 if kind=='wide' else 1/256
        radius=.275 if kind=='wide' else .28
        for middle in (-.4+eps/2,-.4+radius*np.pi+eps/2):
            for width in (eps,.045,.15,.36):
                g=gaussian((U-constant(middle))/width)
                for a in (c,Y,H,prod(Y,H)):self.static.append(prod(self.keep,prod(g,a)))
        self.static=self.null(np.stack(self.static,axis=2))
        self.windows=[self.keep,prod(self.keep,H),prod(self.keep,Y),
            prod(self.keep,smooth_jet((U-constant(-.50))/.25)),
            prod(self.keep,smooth_jet((constant(.57)-U)/.25))]
        self.nvar=self.base_B.shape[-1]+self.static.shape[-1]+2*len(self.windows)
        self.parent_count=self.nvar
        self.patches=patches(self.s,self.p,centers,self.keep)
        self.patches-=self.L@self.patches[self.w,0]
        self.nvar+=self.patches.shape[2]+3
        self.recent_times=np.array(recent['time_nodes']);self.recent_q=np.array(recent['node_coefficients'])
        if self.recent_q.shape!=(len(self.recent_times),self.parent_count,3):raise ValueError('real survivor basis shape mismatch')
        self.cache=None;self.primitives={};self.phase=None
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]

    def select(self,t):
        if self.phase==t:return
        super().select(t)
        if self.b.shape[-1]!=self.parent_count:raise ValueError('restored moving basis mismatch')
        self.primitives[t]+=self.b@blend(self.recent_times,self.recent_q,t)
        common=self.L[:,:,0]+self.L[:,:,1];relative=(self.L[:,:,0]-self.L[:,:,1])*(1.-S(t))
        self.b=np.concatenate((self.b,self.patches,np.stack((common,self.L[:,:,2],relative),axis=2)),axis=2)
    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        moves=packet[0][self.w,0]-self.primitives[self.phase][self.w,0]
        row.pop('marked_fixed_error',None)
        row['actual_two_point_relative_increment']=float(np.linalg.norm(moves[0]-moves[1]))
        row['common_increment_at_quarter_pair']=((moves[0]+moves[1])/2).tolist()
        row['actual_tip_increment']=moves[2].tolist()
        return row,packet
