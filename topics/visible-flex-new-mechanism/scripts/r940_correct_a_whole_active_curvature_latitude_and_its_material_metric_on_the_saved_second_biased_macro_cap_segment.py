"""Continue the actual biased waist with complete annular dilations and matched local first/second jets."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import linprog
from r940_advance_the_attained_nonuniform_macro_waist_with_its_true_support_bias_and_local_world_hessians import (
    Parent,Segment,Verify,mesh,R,price,scan,report,inverse_frame,raw,normalized)
from r940_repair_the_between_time_curvature_extremum_of_the_actual_forward_cap_with_compact_gauss_product_balanced_normal_hessians import disk_jets,normalized as cartesian
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import deriv

def local(P,h):
    z,p,q,xx,xy,yy=disk_jets(P.Q.sites,P.Z.S.world.d,slice(None))
    c=np.asarray(h['center']);rad=np.asarray(h['radii']);rot=np.array([[c[0],-c[1]],[c[1],c[0]]])/np.linalg.norm(c)
    A=(rot/rad**2)@rot.T;v=z-c;B=v@A;cap=np.maximum(0.,1.-(B*v).sum(axis=1));cut=cap**4
    dc=-8*cap[:,None]**3*B
    ddc=48*cap[:,None,None]**2*B[:,:,None]*B[:,None,:]-8*cap[:,None,None]**3*A
    D=np.asarray(h['linear']);Q=np.asarray(h['quadratic'])
    vQ=np.einsum('ni,ija->nja',v,Q);val=v@D+.5*np.einsum('ni,nia->na',v,vQ);first=D+vQ
    g=cut[:,None,None]*first+dc[:,:,None]*val[:,None,:]
    hess=cut[:,None,None,None]*Q+ddc[:,:,:,None]*val[:,None,None,:]+dc[:,:,None,None]*first[:,None,:,:]+dc[:,None,:,None]*first[:,:,None,:]
    return cartesian(cut[:,None]*val,g,hess,np.stack((p,q),1),np.stack((xx,xy,yy),1))

class Model:
    def __init__(self,root,aux):
        self.I=Parent(root,aux);self.state=report(aux,'selected-complete-biased-nonuniform-macro-cap-and-contacts.json')
        self.S=self.I.S;self.anchor=self.state['attained_time'];self.initial_q=self.state['attained_q']
        self.I.rate=self.state['macro_rate'];self.I.mix=self.state['mix'];self.I.shapes=self.state['shapes']
        self.c=np.asarray(self.state['coeff']);self.o=self.state['outer'];self.carry=self.state['carry']
        self.definitions=[];self.height_center=None;self.times=[self.anchor];self.controls=[np.zeros(5)]
        self.seeds=sum((x['extrema'] for x in self.state['geometry']),[])
    def macro(self,t):return self.initial_q+self.I.rate*(t-self.anchor)
    def make_points(self,y,u):return Group(self,np.asarray(y),np.asarray(u))
    def add_local(self,t,y,u,C,kind):
        if not self.S.window[0]+.003<y<.986:return False
        for h in self.definitions:
            a,b=h['seed']
            if h['kind']==kind and abs(y-a)<.014 and abs(np.angle(np.exp(1j*(u-b))))<.10:return False
        P=self.make_points(np.array([y]),np.array([u]));X=P.at(t,C);disk=P.seg.P.Q
        _,T,H=disk.disk(X);_,T0,_=disk.disk(P.left);T=T[0];T0=T0[0];H=H[0]
        L=np.linalg.cholesky(T@T.T);L0=np.linalg.cholesky(T0@T0.T);V=np.linalg.solve(L,T);N=np.cross(T[0],T[1]);N/=np.linalg.norm(N)
        D=L0@V-T if kind=='metric' else np.zeros_like(T)
        Li=np.linalg.inv(L);old=H@N;ev,O=np.linalg.eigh(Li@old@Li.T);new=ev.copy()
        j=int(abs(ev).argmax());k=1-j
        if abs(new[j])*R>.95:
            new[j]=np.sign(ev[j])*.94/R
            if abs(ev[k]*ev[j]/new[j])*R<.96:new[k]=ev[k]*ev[j]/new[j]
        target=np.linalg.cholesky((T+D)@(T+D).T)
        delta=target@(O*new)@O.T@target.T-old
        radius=np.sqrt(1-y);hard=np.sqrt(1-self.S.window[0]);hr=min(.095,.46*(hard-radius),.34*radius)
        ht=min(.165,.86*np.sqrt(max(0.,hard*hard-(radius+hr)**2)),.65*radius)
        if min(hr,ht)<1e-4:return False
        self.definitions.append(dict(seed=[float(y),float(u)],kind=kind,center=[radius*np.cos(u),radius*np.sin(u)],radii=[hr,ht],
            linear=D.tolist(),quadratic=(delta[:,:,None]*N[None,None,:]).tolist()))
        self.controls=[np.r_[c,0.] for c in self.controls];return True

def mask(y,a,b):
    s=np.clip((y-a)/(b-a),0.,1.)
    return s**3*(10-15*s+6*s*s),30*s*s*(1-s)**2/(b-a),60*s*(1-s)*(1-2*s)/(b-a)**2

class Group:
    def __init__(self,M,y,u):
        self.M=M;self.y=y;self.u=u;self.seg=Segment(M.I,y,u,M.o,M.carry);self.left=self.seg.left
        self.local=[local(self.seg.P,h) for h in M.definitions];self.L=inverse_frame(self.left[:,1:3])
    def data(self,t):
        X=self.seg.value(t-self.M.I.end,self.M.c);YY=[]
        ctr=np.array([0.,0.,self.M.height_center if self.M.height_center is not None else 0.])
        for a,b,ax in ((.13,.54,[1.,1.,1.]),(.22,.61,[1.,1.,1.]),(.08,.48,[1.,1.,1.]),(.13,.54,[1.,1.,-1.]),(.13,.54,[1.,-1.,0.])):
            F=X.copy();F[:,0]-=ctr;g,g1,g2=mask(self.y,a,b)
            V=F*g[:,None,None];ids=np.flatnonzero((self.y>a)&(self.y<b))
            if len(ids):
                w=[q[ids] for q in self.seg.P.Q.sites.w];rawF=raw(w,F[ids]);v=g[ids,None,None]*rawF
                v[:,1]+=g1[ids,None]*rawF[:,0];v[:,3]+=2*g1[ids,None]*rawF[:,1]+g2[ids,None]*rawF[:,0];v[:,4]+=g1[ids,None]*rawF[:,2]
                V[ids]=normalized(w,v)
            YY.append(V*np.asarray(ax))
        YY.extend(self.local)
        return X,np.stack(YY,axis=-1)
    def at(self,t,C):
        X,J=self.data(t);return X+J@C

class Bank:
    def __init__(self,M,n,m,shift,spots):
        self.M=M;self.y,self.u=mesh(M.I.old,n,m,shift,spots)
        self.parts=[M.make_points(self.y[i:i+112],self.u[i:i+112]) for i in range(0,len(self.y),112)]
        self.left=np.concatenate([p.left for p in self.parts]);self.L=inverse_frame(self.left[:,1:3]);self.cache={}
        ep=self.parts[0].seg.P.parent.source.patch.ep
        self.pole0=inverse_frame(M.I.W.I.Z.frame(0.,*M.I.W.I.P.c.params,ep))
    def source(self,t):
        k=round(t,14)
        if k not in self.cache:
            tmp=[p.data(t) for p in self.parts]
            if len(self.cache)>7:self.cache.clear()
            self.cache[k]=(np.concatenate([q[0] for q in tmp]),np.concatenate([q[1] for q in tmp]))
        return self.cache[k]
    def rates(self,t,c,balls=False):
        X,J=self.source(t);Y=X+J@c;row,e,k=price(np.stack((self.left,Y)),R,balls)
        T=self.parts[0].seg.pole(t-self.M.I.end)
        # Every mask is constant one at the pole; all local jets vanish in its open neighborhood.
        a=np.asarray([1+sum(c[:3])+c[3]+c[4],1+sum(c[:3])+c[3]-c[4],1+sum(c[:3])-c[3]])
        T=self.pole0@(T*a)
        row['peak']=max(row['peak'],float(abs(np.linalg.eigvalsh(T@T.T)-1).max()))
        return Y,J,row,e,k[-1]

class Guard(Verify):
    def __init__(self,M,t0,t1,c0,c1):
        self.model=M;self.I=M.I;self.reg=self;self.S=M.S;self.c=M.c;self.outer=M.o;self.carry=M.carry
        self.t0=t0;self.t1=t1;self.c0=c0;self.c1=c1
    def value(self,t,y,u,patched):return self.evaluate(t,y,u)
    def evaluate(self,t,y,u):
        if t<=self.I.end:return super().evaluate(t,y,u)
        g=self.model.make_points(y,u)
        if t<=self.model.anchor:return g.seg.value(t-self.I.end,self.model.c)
        if t>=self.t0:c=self.c0+(self.c1-self.c0)*np.clip((t-self.t0)/(self.t1-self.t0),0,1)
        else:
            j=np.clip(np.searchsorted(self.model.times,t)-1,0,len(self.model.times)-2)
            a,b=self.model.times[j:j+2];c=self.model.controls[j]+(self.model.controls[j+1]-self.model.controls[j])*((t-a)/(b-a))
        return g.at(t,c)

def solve(W,at,tt,c0,c1):
    rows=[];rhs=[];n=len(c0)
    for q in (.35,.72,1.):
        t=at+(tt-at)*q;c=(1-q)*c0+q*c1;X,J,row,e,f=W.rates(t,c)
        ids=np.unique(np.r_[np.argsort(e)[-24:],np.argsort(f)[-30:]])
        sgn=1 if np.median(np.einsum('ni,ni->n',np.cross(X[:,1],X[:,2]),X[:,0]))>0 else -1
        G,B,dG,dB,E,sp,ds=deriv(X[ids],W.L[ids],q*J[ids],R,sgn)
        for sign in (-1,1):
            a,V=np.linalg.eigh(sign*(G-np.eye(2)));v=V[:,:,-1]
            p=np.einsum('ni,nijk,nj->nk',v,sign*dG,v);rows.extend(np.c_[p,-np.ones(len(v)),np.zeros(len(v))]);rhs.extend(-a[:,-1])
            a,V=np.linalg.eigh(.9985*G+sign*R*B);v=V[:,:,0]
            p=np.einsum('ni,nijk,nj->nk',v,.9985*dG+sign*R*dB,v)
            rows.extend(np.c_[-p,np.zeros(len(v)),-np.ones(len(v))]);rhs.extend(a[:,0])
    trust=np.r_[[.018]*5,[.8]*(n-5)];limit=np.r_[[.085]*5,[2.5]*(n-5)]
    bounds=[(max(-d,-lim-a),min(d,lim-a)) for a,d,lim in zip(c1,trust,limit)]+[(0,None),(0,None)]
    ans=linprog([0.]*n+[1.,9.],A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
    return None if not ans.success else ans.x[:n]

def local_peaks(M,guard,seed,lo,hi):
    _,t,y,u=seed;peak=-1.;t=float(np.clip(t,lo,hi))
    for j in range(5):
        k=.52**j
        a=np.unique(np.clip(np.r_[y+k*.011*np.arange(-1,2),np.floor(y*512)/512,np.ceil(y*512)/512],0.,1-4e-7));b=(u+k*.058*np.arange(-1,2))%(2*np.pi)
        a,b=np.meshgrid(a,b,indexing='ij');a=a.ravel();b=b.ravel();g=M.make_points(a,b)
        for h in np.unique(np.clip(t+k*.47*(hi-lo)*np.arange(-1,2),lo,hi)):
            f=(h-guard.t0)/(guard.t1-guard.t0);Y=g.at(h,(1-f)*guard.c0+f*guard.c1);_,_,kappa=price(np.stack((g.left,Y)),R)
            i=int(kappa[-1].argmax())
            if kappa[-1,i]>peak:peak,t,y,u=float(kappa[-1,i]),float(h),float(a[i]),float(b[i])
    return [peak,t,y,u]
def exact_fraction(x):
    from fractions import Fraction
    return Fraction.from_float(float(x))
def ball(q):
    from flint import arb
    return arb(q.numerator)/q.denominator
def signed_support_window(I,t):
    from fractions import Fraction
    from flint import arb,ctx
    ctx.prec=120
    span=exact_fraction(t)-exact_fraction(I.end)
    q=exact_fraction(I.q)+exact_fraction(I.rate)*span
    if q<0 or q>1:raise ValueError('support baseline outside its convex interpolation')
    combined={}
    for j,b,c in zip((1,3,4,5,6,7),I.bias,I._nominal[:6]):
        h={}
        for k,v in ((2*j,Fraction(1,2)),(2*(j+2),-Fraction(1,4)),(abs(2*(j-2)),-Fraction(1,4))):h[k]=h.get(k,0)+v
        weight=exact_fraction(b)+span*exact_fraction(c);norm=sum(abs((1-k*k)*v) for k,v in h.items())
        for k,v in h.items():combined[k]=combined.get(k,0)+weight*(1-k*k)*v/norm
    if not hasattr(signed_support_window,'table'):
        N=256
        signed_support_window.table=(N,{k:[(arb.pi()*j*k/(2*N)).cos() for j in range(N+1)] for k in range(0,19,2)})
    N,table=signed_support_window.table
    low=min(sum(ball(v)*table[k][j] for k,v in combined.items()).lower() for j in range(N+1))
    curvature=sum(k*k*abs(v) for k,v in combined.items())
    # All modes are even cosines. Even at an endpoint of the quadrant the derivative vanishes.
    dam=ball(curvature)*(arb.pi()/(4*N))**2/2
    baseline=(1-ball(q))/arb('1.035698444')+ball(q)*arb('.225')
    total=arb('.9999998')*(baseline+low-dam)
    lower=float(np.nextafter(float(total.lower()),-np.inf))
    while not ball(exact_fraction(lower))<total:lower=float(np.nextafter(lower,-np.inf))
    return lower

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Model(root,aux);active=M.seeds.copy();c0=M.controls[-1]
    anchor=M.anchor;worst=M.state['first_rejection'];t0=worst['t'];focus=sorted(worst['extrema'],reverse=True)[0]
    M.height_center=float(M.make_points(np.array([focus[2]]),np.array([focus[3]])).seg.value(anchor-M.I.end,M.c)[0,0,2])
    M.add_local(t0,focus[2],focus[3],M.controls[-1],'curvature')
    spots=list(active);W=Bank(M,22,35,.384,sorted(active,reverse=True)[:8])
    _,_,base,e,f=W.rates(t0,M.controls[-1]);i=int(e.argmax());M.add_local(t0,W.y[i],W.u[i],M.controls[-1],'metric')
    print('REAL FIRST BLOCK AND PRESERVED MACRO',M.initial_q,anchor,t0,focus,M.height_center,flush=True)
    M.I._nominal=M.c.copy();steps=[];attempts=[];gap=.003;work_front=float(M.state['peak'])
    birth=signed_support_window(M.I,M.I.end);certs=[]
    print('SIGNED ENTIRE SUPPORT AT PRESERVED END',birth,signed_support_window(M.I,anchor),flush=True)
    for iteration in range(17):
        at=M.times[-1];tt=at+gap;c0=M.controls[-1];n=len(c0)
        strict=signed_support_window(M.I,tt);certs.append([float(at),float(tt),birth,strict])
        if min(birth,strict)<=R:
            (out/'signed-hard-waist-search.json').write_text(json.dumps(certs));gap*=.5
            if gap<.0001:break
            continue
        spots=sorted(spots,reverse=True)
        W=Bank(M,25,41,.352,spots[:18]);H=Bank(M,37,53,.586,spots[:22])
        T=[.29,.63,1.]
        def cost(B,c):
            v=[B.rates(at+q*(tt-at),(1-q)*c0+q*c) for q in T]
            return max(x[2]['peak'] for x in v),max(max(x[2]['focal']) for x in v),min(min(x[2]['support']) for x in v)
        def rank(k):return k[0]+15*max(0.,k[1]-.9988)+10*max(0.,R-k[2])
        c=c0.copy();candidates=[c.copy()]
        raw=cost(W,c)
        dil=max(0.,raw[1]/.9977-1.)
        for val in (dil*1.1,dil*1.8,.006):
            v=c0.copy();v[0]+=val;candidates.append(v)
        c=min(candidates,key=lambda a:rank(cost(W,a))).copy()
        for j in range(5):
            d=solve(W,at,tt,c0,c)
            if d is None:break
            opts=[(rank(cost(W,c+a*d)),c+a*d) for a in (1.,.5,.25,.125)]
            val,new=min(opts,key=lambda x:x[0])
            if val>=rank(cost(W,c))-1e-7:break
            c=new;candidates.append(c.copy())
        # Every candidate is a real world field, and geometrically better value on the separate grid determines the first audit.
        ordered=sorted(candidates,key=lambda a:rank(cost(H,a)));entry=None;observed=[]
        for c in ordered[:4]:
            rec=[];guard=Guard(M,at,tt,c0,c);init=None
            for q in np.linspace(0,1,10):
                t=at+q*(tt-at);Y,J,row,e,k=H.rates(t,(1-q)*c0+q*c,True);idx=int(k.argmax())
                seed=[float(k[idx]),float(t),float(H.y[idx]),float(H.u[idx])]
                closest=local_peaks(M,guard,seed,max(at,t-gap/9),t);observed.append(closest)
                f=max(max(row['focal']),closest[0]);ordr=max(s[0] for s in row['held_ordinary_and_opposite']);opp=min(s[1] for s in row['held_ordinary_and_opposite'])
                if ordr>=1.000003:
                    if init is None:init=scan(guard,0.,H.left,H.y,H.u,guard.seam(0.),True)
                    now=scan(guard,t,Y,H.y,H.u,guard.seam(t),True);ordr=max(now['stable'],init['stable'])*R/(M.S.world.D/10)
                metric=int(e.argmax());rec.append(dict(t=float(t),q=float(M.macro(t)),g=float(row['peak']),f=float(f),ordinary=float(ordr),opposite=float(opp),support=float(min(row['support'])),piece=closest,metric=[float(H.y[metric]),float(H.u[metric])]))
                if f>=1. or ordr>=1.000003 or opp<.999997 or min(row['support'])<=R:break
            fatal=rec[-1]['f']>=1 or rec[-1]['ordinary']>=1.000003 or rec[-1]['opposite']<.999997 or rec[-1]['support']<=R
            count=len(rec)-int(fatal);accepted_t=rec[count-1]['t'] if count else at
            g=max([work_front]+[v['g'] for v in rec[:count]])
            record=dict(from_time=at,requested=tt,coeff=c.tolist(),geometry=rec,attained=accepted_t,global_peak=g)
            attempts.append(record)
            if accepted_t>at+1e-10 and (entry is None or (accepted_t,-g)>(entry[0],-entry[1])):
                aff=(accepted_t-at)/(tt-at);entry=(accepted_t,g,c0+aff*(c-c0),record)
            if count==10:break
        if entry:
            proposed,g,c,record=entry
            F=Bank(M,53,79,.739,sorted(spots+observed,reverse=True)[:25])
            audit=Guard(M,at,proposed,c0,c);last=at;final=[];g=work_front;init=None
            for q in np.linspace(0,1,13):
                t=at+q*(proposed-at);Y,_,row,e,k=F.rates(t,(1-q)*c0+q*c,True);idx=int(k.argmax())
                contact=local_peaks(M,audit,[float(k[idx]),t,F.y[idx],F.u[idx]],max(at,t-(proposed-at)/12),t)
                observed.append(contact);focus=max(max(row['focal']),contact[0]);ordr=max(a[0] for a in row['held_ordinary_and_opposite']);opp=min(a[1] for a in row['held_ordinary_and_opposite'])
                if ordr>=1.000003:
                    if init is None:init=scan(audit,0.,F.left,F.y,F.u,audit.seam(0.),True)
                    now=scan(audit,t,Y,F.y,F.u,audit.seam(t),True);ordr=max(init['stable'],now['stable'])*R/(M.S.world.D/10)
                i=int(e.argmax());final.append(dict(t=float(t),q=float(M.macro(t)),g=float(row['peak']),f=float(focus),ordinary=float(ordr),opposite=float(opp),support=float(min(row['support'])),piece=contact,metric=[float(F.y[i]),float(F.u[i])]))
                if focus>=1 or ordr>=1.000003 or opp<.999997 or min(row['support'])<=R:break
                last=t;g=max(g,row['peak'])
            record['independent_finer']=final
            if last>at+1e-10:
                q=(last-at)/(proposed-at);entry=(last,g,c0+q*(c-c0),record)
            else:entry=None
        spots+=observed
        if entry:
            e,g,c,record=entry;M.times.append(e);M.controls.append(c);work_front=g;steps.append(record)
            gap=min(.009,gap*(1.3 if e==tt else .78))
        else:gap*=.51
        errors=[v for v in attempts[-4:] if v['from_time']==at and v['geometry'][-1]['f']>=.9997]
        if errors and len(M.definitions)<13:
            bad=max((v['geometry'][-1] for v in errors),key=lambda x:x['f'])
            _,t,y,u=bad['piece']
            M.add_local(t,y,u,M.controls[-1],'curvature')
            y,u=bad['metric'];M.add_local(t,y,u,M.controls[-1],'metric')
        payload=dict(parent=M.state,source_nominal_velocity=M.c.tolist(),center_height=M.height_center,controls=[a.tolist() for a in M.controls],
            times=M.times,sites=M.definitions,signed_waist=certs,steps=steps,attempts=attempts,macro=M.macro(M.times[-1]),global_peak=work_front)
        (out/'attained-macro-with-band-dilations-and-physical-first-second-jets.json').write_text(json.dumps(payload))
        print('EXACT ANNULAR AND MATERIAL END STEP',iteration,at,tt,M.times[-1],M.macro(M.times[-1]),work_front,len(M.definitions),
              attempts[-1]['geometry'][-1] if attempts else None,flush=True)
        if gap<.00010:break
    print('NEW WHOLE BIASED MOVIE',M.times[-1],M.macro(M.times[-1]),work_front,len(steps),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
