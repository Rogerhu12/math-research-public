"""Advance from the selected nonuniform support bias, with true full-cap curvature directions."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import linprog
from r940_change_the_true_macro_waist_support_velocity_without_moving_its_four_axis_marks_and_continue_the_complete_clamped_cap import (
    Attained,Sites,NewGuard,Locations,mesh,price,report,scan,curvature,inverse_frame,support_modes,time_profile,cap_slice,raw,normalized)
from r940_repair_the_real_between_grid_contacts_on_the_attained_full_world_continuation_and_keep_the_longest_repriced_prefix import field
R=.206213

class Parent:
    def __init__(self,root,aux):
        self.old=Attained(root,aux);self.S=self.old.S;self.W=self.old.W
        self.packet=report(aux,'attained-nonuniform-physical-waist-at-the-true-diameter.json')
        self.oldSource=self.packet['source'];self.o=self.oldSource['outer'];self.carry=self.oldSource['carry'];self.velocity=np.array(self.oldSource['coeff'])
        self.old.macro_rate=self.oldSource['macro_rate'];self.end=self.packet['end'];self.q=self.packet['axis_coordinate'];self.bias=np.array(self.packet['support_offset'])
        self.gap=min(.0011,.35*(self.end-self.old.end))
        if self.gap<=0 or np.max(abs(self.bias-(self.end-self.old.end)*self.velocity))>1e-14:raise ValueError('wrong actual support bias')
        self.hot=sum((r['hits'] for r in self.packet['checks']),[]);self.shapes=[]
    def old_fields(self,y,u):
        return Sites(self.old,y,u,self.o,self.carry)
    def add_normal_site(self,y,u):
        if not self.S.window[0]+.004<y<.986:return
        rad=np.sqrt(1-y);hard=np.sqrt(1-self.S.window[0])
        hr=min(.065,.42*(hard-rad),.32*rad);ht=min(.13,.78*np.sqrt(max(0.,hard**2-(rad+hr)**2)),.65*rad)
        if min(hr,ht)<.001:return
        P=self.old_fields(np.array([y]),np.array([u]));X=P.value(self.end-self.old.end,self.velocity)
        _,T,H=P.P.Q.disk(X);T=T[0];N=np.cross(T[0],T[1]);N/=np.linalg.norm(N)
        L=np.linalg.cholesky(T@T.T)
        for Q in (np.diag([1.,0.]),np.array([[0.,1.],[1.,0.]]),np.diag([0.,1.])):
            self.shapes.append(dict(center=[float(rad*np.cos(u)),float(rad*np.sin(u))],radii=[float(hr),float(ht)],
                hessian=(L@Q@L.T).tolist(),normal=N.tolist(),seed=[float(y),float(u)]))
    def radius_lower(self,dt,c):
        q=self.q+self.rate*dt
        return .9999998*((1-q)/1.035698444+q*.225-np.abs(self.bias+dt*c[:6]).sum())

class Segment:
    def __init__(self,I,y,u,outer,carry):
        self.I=I;self.y=y;self.u=u;self.e=I.end;self.rate=I.rate;self.carry=carry
        self.old=I.old_fields(y,u);self.P=self.old.P;self.left=self.old.left
        self.el=I.end-I.old.end;self.base=self.old.value(self.el,I.velocity)
        self.prev=self.old.value(self.el-I.gap,I.velocity)
        self.idx=np.flatnonzero(y<outer);i=self.idx;self.w=[v[i] for v in self.P.Q.sites.w]
        self.initial=raw(self.w,self.left[i]);self.one=np.zeros((len(i),6));self.one[:,0]=1.
        self.k=(1-I.mix)*time_profile(y[i],I.S.window[0],outer,0.,1.)+I.mix*time_profile(y[i],I.S.window[0],.73*outer,0.,1.)
        self.ref=self.ref_at(self.e*self.one,I.velocity,I.old.macro_rate)
        self.past=self.ref_at(self.e*self.one-I.gap*self.k,I.velocity,I.old.macro_rate)-self.ref
        self.modes=np.stack([field(self.P,s) for s in I.shapes],axis=-1) if I.shapes else np.empty(self.base.shape+(0,))
    def ref_at(self,q,c,rate):
        if not len(self.idx):return np.empty((0,6,3))
        return cap_slice(self.I.S.p,self.initial,self.u[self.idx],q,support_modes(c),self.e,
            macro_rate=rate,macro_start=self.I.q,offset_modes=support_modes(self.I.bias))
    def value(self,dt,c):
        f=self.carry*dt/self.I.gap
        X=self.base+f*(self.base-self.prev)
        X[self.idx]+=normalized(self.w,self.ref_at(self.e*self.one+dt*self.k,c[:6],self.rate)-self.ref+f*self.past)
        if self.modes.shape[-1]:X+=dt*(self.modes@c[6:])
        return X
    def pole(self,dt):
        p=self.old.pole(self.el)
        return p+self.carry*dt/self.I.gap*(p-self.old.pole(self.el-self.I.gap))

class Bank(Locations):
    def __init__(self,I,y,u,outer,carry):
        self.I=I;self.y=y;self.u=u;self.outer=outer;self.carry=carry;self.rad=R
        self.blocks=[Segment(I,y[i:i+110],u[i:i+110],outer,carry) for i in range(0,len(y),110)]
        self.left=np.concatenate([p.left for p in self.blocks])
        self.lp=inverse_frame(I.W.I.Z.frame(0.,*I.W.I.P.c.params,self.blocks[0].P.parent.source.patch.ep))

class Verify(NewGuard):
    def evaluate(self,t,y,u):
        if t<=self.I.old.end:return self.I.old.pos(self.I.W.sample(y,u),t) if t else self.S.patch(y,u).left
        if t<=self.I.end:return self.I.old_fields(y,u).value(t-self.I.old.end,self.I.velocity)
        return Segment(self.I,y,u,self.outer,self.carry).value(t-self.I.end,self.c)

def correction(G,dt,c,contacts):
    n=len(c);M=[];rhs=[];status=[]
    for h in (.26,.61,1.):
        tick=dt*h;row,e,f,X=G.scan(tick,c)
        ids=np.unique(np.r_[np.argsort(e)[-24:],np.argsort(f)[-35:]])
        S=Segment(G.I,G.y[ids],G.u[ids],G.outer,G.carry)
        lam=.0003;D=[]
        for j in range(6):
            plus=c.copy();minus=c.copy();plus[j]+=lam;minus[j]-=lam
            D.append((S.value(tick,plus)-S.value(tick,minus))/(2*lam))
        D=np.concatenate((np.stack(D,axis=-1),tick*S.modes),axis=-1)
        L=inverse_frame(G.left[ids,1:3]);T=L@X[ids,1:3];dT=np.einsum('nij,njkc->nikc',L,D[:,1:3])
        ev,V=np.linalg.eigh(T@T.swapaxes(1,2))
        for k in (0,1):
            v=V[:,:,k];q=np.einsum('ni,nij->nj',v,T);jac=2*np.einsum('ni,nj,nijc->nc',v,q,dT)
            for sg in (-1,1):
                M.extend(np.c_[sg*jac,-np.ones(len(ids)),np.zeros(len(ids))]);rhs.extend(sg*(1-ev[:,k]))
        for j,idx in enumerate(ids):
            A,b=curvature(X[idx:idx+1],np.eye(6)[None],R)
            if len(b):
                M.extend(np.c_[A@D[j].reshape(18,n),np.zeros(len(b)),-np.ones(len(b))]);rhs.extend(b-.0006)
    bounds=[(max(-3.,-12.-x),min(3.,12.-x)) for x in c[:6]]+[(max(-5.,-20.-x),min(5.,20.-x)) for x in c[6:]]
    sol=linprog([0.]*n+[1.,4.],A_ub=M,b_ub=rhs,bounds=bounds+[(0,None),(0,None)],method='highs')
    return sol.x[:n] if sol.success else None

def look(G,c,seed,lo,hi):
    _,t,y,u=seed;t=float(np.clip(t,lo,hi));best=-1.
    for k in range(5):
        z=.51**k
        a=np.unique(np.clip(np.r_[y+z*.011*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-5e-7))
        b=np.mod(u+z*.064*np.arange(-1,2),2*np.pi);a,b=np.meshgrid(a,b,indexing='ij');a=a.ravel();b=b.ravel()
        S=Segment(G.I,a,b,G.outer,G.carry)
        for tt in np.unique(np.clip(t+z*.35*(hi-lo)*np.arange(-1,2),lo,hi)):
            X=S.value(tt-G.I.end,c);_,_,f=price(np.stack((S.left,X)),R);idx=int(f[-1].argmax())
            if f[-1,idx]>best:best,t,y,u=float(f[-1,idx]),float(tt),a[idx],b[idx]
    return [best,t,float(y),float(u)]
def inspect(G,c,dt,ph):
    rr=[];peaks=[]
    for f in ph:
        row,e,k,_=G.scan(dt*f,c);i=int(k.argmax());rr.append(row);peaks.append([float(k[i]),G.I.end+dt*f,float(G.y[i]),float(G.u[i])])
    return max(r['peak'] for r in rr),max(a[0] for a in peaks),peaks
def main(root,aux,out):
    out.mkdir(exist_ok=True);I=Parent(root,aux)
    I.rate=I.old.macro_rate;I.mix=.25
    ids=sorted(I.hot,reverse=True);y,u=mesh(I.old,17,29,.48,ids[:5])
    original=I.old_fields(y,u);X=original.value(I.end-I.old.end,I.velocity)
    _,er,fo=price(np.stack((original.left,X)),R);seeds=[]
    for inds in (np.argsort(fo[-1])[::-1],np.argsort(er)[::-1]):
        n=0
        for j in inds:
            a,b=float(y[j]),float(u[j])
            if not I.S.window[0]+.015<a<.94:continue
            if any(abs(a-z[0])<.045 and abs(np.angle(np.exp(1j*(b-z[1]))))<.20 for z in seeds):continue
            seeds.append((a,b));I.add_normal_site(a,b);n+=1
            if n>=2:break
    trials=[];selected=None;spots=list(I.hot)
    for outer,carry,rate,mix,goal in ((.91,.07,.65,.16,.012),(.84,.20,.50,.33,.014),(.95,.0,.85,.44,.01),(.79,.13,.36,.09,.018)):
        I.rate=rate;I.mix=mix
        ordered=sorted(spots,reverse=True);y,u=mesh(I.old,25,39,.32,ordered[:14]);G=Bank(I,y,u,outer,carry)
        c=np.r_[I.velocity,np.zeros(len(I.shapes))]
        zero=np.max(abs(np.concatenate([s.value(0.,c)-s.base for s in G.blocks])))
        if zero>3e-10:raise ArithmeticError(('lost saved full shape at junction',zero))
        ph=(.26,.61,1.);parent=inspect(G,c,goal,ph);work=parent
        def merit(v):return v[0]+5*max(0.,v[1]-.9975)
        history=[];previous=[]
        for j in range(4):
            d=correction(G,goal,c,spots)
            if d is None:break
            options=[]
            for a in (1.,.5,.25,.125):
                trial=c+a*d
                if I.radius_lower(goal,trial)<R+.002:continue
                obs=inspect(G,trial,goal,ph)
                previous.extend(obs[2]);options.append((merit(obs),trial,obs,a))
            if not options:break
            score,trial,obs,a=min(options,key=lambda x:x[0])
            if score>=merit(work)-4e-8:break
            c=trial;work=obs;history.append([j,a,score,work[0],work[1]])
        y,u=mesh(I.old,52,77,.537,sorted(ordered[:8]+previous+work[2],reverse=True)[:16]);H=Bank(I,y,u,outer,carry)
        guard=Verify(I,c,outer,carry);step=goal/24
        side=[];old=None;end=I.end;upper=None;peaks=[];window=I.packet['checks'][-1]['peak']
        for i in range(25):
            t=I.end+step*i;row,e,k,X=H.scan(step*i,c,True);it=int(k.argmax())
            z=[float(k[it]),float(t),float(y[it]),float(u[it])];starts=[z] if not peaks else [z,peaks[-1]]
            roots=[look(H,c,p,max(I.end,t-step),t) for p in starts];peaks.extend(roots)
            f=max(max(row['focal']),*(p[0] for p in roots));o=max(v[0] for v in row['held_ordinary_and_opposite']);v=min(v[1] for v in row['held_ordinary_and_opposite'])
            if o>=1.000003:
                if old is None:old=scan(guard,0.,H.left,y,u,guard.seam(0.),True)
                new=scan(guard,t,X,y,u,guard.seam(t),True);o=max(old['stable'],new['stable'])*R/(I.S.world.D/10)
            status=dict(t=t,macro=I.q+I.rate*(t-I.end),g=float(row['peak']),focal=float(f),ordinary=float(o),opposite=float(v),
                support=float(min(row['support'])),extrema=roots)
            side.append(status)
            if f>=1 or o>=1.000003 or v<.999997 or min(row['support'])<=0 or row['peak']>window+.013:
                upper=status;break
            end=t
        macro=I.q+rate*(end-I.end);peak=max([window]+[row['g'] for row in side if row['t']<=end]);spots.extend(peaks)
        rec=dict(parent_time=I.end,parent_q=I.q,outer=outer,carry=carry,mix=mix,macro_rate=rate,coeff=c.tolist(),goal=goal,
            old_bias=I.bias.tolist(),new_bias=(I.bias+(end-I.end)*c[:6]).tolist(),shapes=I.shapes,history=history,
            continuity_six_error=float(zero),attained_time=end,attained_q=macro,peak=peak,geometry=side,first_rejection=upper)
        trials.append(rec)
        (out/'positive-macro-biased-section-trials.json').write_text(json.dumps(trials))
        if end>I.end and (selected is None or (macro,-peak)>(selected[0],-selected[1])):
            selected=(macro,peak,len(trials)-1,end)
            (out/'selected-complete-biased-nonuniform-macro-cap-and-contacts.json').write_text(json.dumps(rec))
        print('REPRICED BIASED SUPPORT WITH FOUR PHYSICAL PATCHES',len(trials)-1,end,macro,peak,side[-1],history,flush=True)
    print('ATTAINED BIASED SUPPORT SECOND PHYSICAL SEGMENT',selected,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
