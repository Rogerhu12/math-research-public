"""Change the actual support-function path inside the fixed macro endpoints, and reprice every new physical cap."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import linprog
from r940_repair_the_real_between_grid_contacts_on_the_attained_full_world_continuation_and_keep_the_longest_repriced_prefix import World,report,field,time_weight
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import cap_slice,support_modes,time_profile,raw,normalized,TAU
from r940_correct_the_actual_extended_cap_in_both_finite_tangent_gram_cones_with_local_focal_loads_and_its_whole_area_response import price,curvature,inverse_frame

from r940_repair_the_earliest_actual_curvature_contact_in_the_saved_macro_cap_movie_and_integrate_every_suspect_short_ball_chord import Front,Guard
from r940_evaluate_the_actual_six_registered_position_derivatives_after_connecting_both_macro_cap_world_segments import Registered
from r940_locate_the_actual_registered_spherical_ball_feet_and_integrate_their_second_order_normal_chord_without_position_subtraction import Patched,scan

class Attained:
    def __init__(self,root,aux):
        self.W=Front(root,aux);self.S=self.W.S;self.r=Registered(root,aux);self.first=Patched(self.r,aux)
        v=report(aux,'attained-earliest-contact-complete-cap.json')
        if v['attained'] is None:raise ValueError('no independently admitted physical starting slice')
        self.end=float(v['attained']);self.loads=v['loads'];self.W.a=v['base_correction_start']
        self.W.blend=v['blend'];self.W.original=v['base_loads'];self.macro_rate=1.
        self.gap=.0011
        self.hot=[q for r in v['details'] for q in r[4] if q[1]<=self.end+1e-14]
        if not self.hot:raise ValueError('missing independent terminal front')
    def pos(self,P,t):
        if t<self.W.anchor:return self.first.value(t,P.Q.sites.y,P.Q.sites.u,True)
        return self.W.actual(t,P,self.loads)
    def pole(self,P,t):
        if t<self.W.anchor:return self.r.pole(t,P.parent.source.patch.ep)
        return P.pole(t)

class Sites:
    def __init__(self,I,y,u,outer,carry):
        self.I=I;self.P=I.W.sample(y,u);self.left=self.P.Q.left;self.u=u;self.y=y
        self.e=I.end;self.gap=I.gap;self.carry=carry
        self.base=I.pos(self.P,self.e);self.old=I.pos(self.P,self.e-self.gap)
        self.idx=np.flatnonzero(y<outer);idx=self.idx
        self.weights=[v[idx] for v in self.P.Q.sites.w]
        self.initial=raw(self.weights,self.left[idx])
        self.one=np.zeros((len(idx),6));self.one[:,0]=1
        self.k=time_profile(y[idx],I.S.window[0],outer,0.,1.)
        self.ref=self.sample(self.e*self.one,None)
        self.past=self.sample(self.e*self.one-self.gap*self.k,None)-self.ref
    def sample(self,q,c):
        if not len(self.idx):return np.zeros((0,6,3))
        mode=None if c is None else support_modes(c)
        return cap_slice(self.I.S.p,self.initial,self.u[self.idx],q,mode,self.e,macro_rate=self.I.macro_rate if c is not None else 1.)
    def value(self,dt,c):
        a=self.carry*dt/self.gap
        X=self.base+a*(self.base-self.old)
        Y=self.sample(self.e*self.one+dt*self.k,c)-self.ref+a*self.past
        X[self.idx]+=normalized(self.weights,Y)
        return X
    def pole(self,dt):
        p=self.I.pole(self.P,self.e);return p+self.carry*dt/self.gap*(p-self.I.pole(self.P,self.e-self.gap))

def exact_checks(I):
    ys=np.array([.1132,.23371,.32912,.46139]);us=np.array([.31,1.142,3.144,4.2231])
    coeff=np.array([2.,-1.4,.46,.71,-1.33,1.01]);dt=.0051
    def direct(y,u):
        P=I.S.patch(y,u);q=time_profile(y,I.S.window[0],.77,I.end,I.end+dt)
        a=raw(P.sites.w,P.left)
        return cap_slice(I.S.p,a,u,q,support_modes(coeff),I.end)-cap_slice(I.S.p,a,u,q)
    a=direct(ys,us);h=5e-5
    def f(y,u):return direct(y,u)[:,0]
    yp=f(ys+h,us);ym=f(ys-h,us);up=f(ys,us+h);um=f(ys,us-h);v=a[:,0]
    yu=(f(ys+h,us+h)-f(ys+h,us-h)-f(ys-h,us+h)+f(ys-h,us-h))/(4*h*h)
    ix=np.stack((v,(yp-ym)/(2*h),(up-um)/(2*h),(yp-2*v+ym)/h**2,yu,(up-2*v+um)/h**2),axis=1)
    err=float(abs(a-ix).max())
    # Exactly zero in the formula. Numerical evaluation also checks the actual two ellipse gauges.
    along=direct(np.zeros(4),np.arange(4)*np.pi/2)
    mark=float(abs(along[:,0]).max())
    if err>1e-4 or mark>2e-6:raise ArithmeticError(('new support spatial derivatives and axis marks',err,mark))
    # At fixed arclength the inverse-angle term cancels chi' exactly.
    u=np.linspace(.19,TAU+.19,11,endpoint=False);y=np.zeros_like(u);site=I.S.patch(y,u)
    X=raw(site.sites.w,site.left);q=np.zeros((len(u),6));q[:,0]=I.end+dt
    _,theta=cap_slice(I.S.p,X,u,q,support_modes(coeff),I.end,return_normal_angle=True)
    n=np.exp(1j*theta);dh=4e-5;error=0.
    for direction in np.eye(6):
        modes,c=support_modes(direction)
        exact=I.S.p.scale[0]*dt*n*((np.cos(theta[:,None]*modes)@c)-1j*(np.sin(theta[:,None]*modes)@(c/modes)))
        a=cap_slice(I.S.p,X,u,q,support_modes(coeff+dh*direction),I.end)
        b=cap_slice(I.S.p,X,u,q,support_modes(coeff-dh*direction),I.end)
        measured=(a[:,0,0]-b[:,0,0]+1j*(a[:,0,1]-b[:,0,1]))/(2*dh)
        error=max(error,float(abs(measured-exact).max()))
    if error>4e-8:raise ArithmeticError(('fixed arclength physical support derivative',error))
    return err,mark,error

class NewGuard(Patched):
    def __init__(self,I,c,outer,carry):
        self.reg=self;self.S=I.S;self.I=I;self.c=c;self.outer=outer;self.carry=carry
    def evaluate(self,t,y,u):
        if t==0:return self.S.patch(y,u).left
        return Sites(self.I,y,u,self.outer,self.carry).value(t-self.I.end,self.c)
    def value(self,t,y,u,patched):return self.evaluate(t,y,u)

class Locations:
    def __init__(self,I,y,u,outer,carry):
        self.I=I;self.y=y;self.u=u;self.outer=outer;self.carry=carry
        self.blocks=[Sites(I,y[i:i+110],u[i:i+110],outer,carry) for i in range(0,len(y),110)]
        self.left=np.concatenate([p.left for p in self.blocks]);self.rad=I.S.world.D/10
        self.lp=inverse_frame(I.W.I.Z.frame(0.,*I.W.I.P.c.params,self.blocks[0].P.parent.source.patch.ep))
    def scan(self,dt,c,balls=False):
        X=np.concatenate([p.value(dt,c) for p in self.blocks])
        row,e,f=price(np.stack((self.left,X)),self.rad,balls)
        T=self.lp@self.blocks[0].pole(dt);row['peak']=max(row['peak'],abs(np.linalg.eigvalsh(T@T.T)-1).max())
        return row,e,f[-1],X

def mesh(I,n,m,shift,seeds):
    yy,uu=np.meshgrid(np.unique(np.r_[0.,(np.arange(n)+shift)/n,np.arange(3,512,14)/512,1-4e-7]),
        (np.arange(m)+.41*shift)*TAU/m,indexing='ij')
    y=list(yy.ravel());u=list(uu.ravel())
    for q in seeds:
        yy=q[2];uu=q[3]
        a,b=np.meshgrid(np.clip(np.r_[yy,(np.floor(512*yy)+np.arange(-2,3))/512],0.,1-4e-7),uu+np.array([-.04,0.,.04]),indexing='ij')
        y.extend(a.ravel());u.extend(b.ravel())
    return np.array(y),np.array(u)%TAU

def direction(G,dt,c):
    mats=[];rhs=[]
    for phase in (.29,.63,.86,1.):
        row,e,f,X=G.scan(dt*phase,c)
        ix=np.unique(np.r_[np.argsort(e)[-22:],np.argsort(f)[-29:]])
        P=Sites(G.I,G.y[ix],G.u[ix],G.outer,G.carry);lam=1e-4
        D=np.stack([(P.value(dt*phase,c+lam*d)-P.value(dt*phase,c-lam*d))/(2*lam) for d in np.eye(6)],axis=-1)
        L=inverse_frame(G.left[ix,1:3]);T=L@X[ix,1:3];dT=np.einsum('nij,njkc->nikc',L,D[:,1:3])
        eig,V=np.linalg.eigh(T@T.swapaxes(1,2))
        for i in (0,1):
            v=V[:,:,i];q=np.einsum('ni,nij->nj',v,T)
            derivative=2*np.einsum('ni,nj,nijc->nc',v,q,dT)
            for sign in (1,-1):
                mats.extend(np.column_stack((sign*derivative,-np.ones(len(ix)),np.zeros(len(ix)))))
                rhs.extend(sign*(1-eig[:,i]))
        for j,i in enumerate(ix):
            A,b=curvature(X[i:i+1],np.eye(6)[None],G.rad)
            if len(b):
                mats.extend(np.column_stack((A@D[j].reshape(18,6),np.zeros(len(b)),-np.ones(len(b)))))
                rhs.extend(b+.006)
    trust=4.
    bounds=[(max(-trust,-10-v),min(trust,10-v)) for v in c]+[(0,None),(0,None)]
    sol=linprog([0.]*6+[1.,1.75],A_ub=mats,b_ub=rhs,bounds=bounds,method='highs')
    return sol.x[:6] if sol.success else None

def summarize(G,dt,c,phases,balls):
    rows=[];hot=[]
    for t in phases:
        row,e,f,X=G.scan(dt*t,c,balls);i=f.argmax()
        hot.append([float(f[i]),G.I.end+dt*t,float(G.y[i]),float(G.u[i])]);rows.append(row)
    return dict(spectrum=max(v['peak'] for v in rows),focus=max(v[0] for v in hot),hot=hot,rows=rows)

def rare(G,c,dt,point):
    val,t,y,u=point
    for k in range(7):
        scale=.54**k;ys=np.unique(np.clip(np.r_[y+.01*scale*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-4e-7))
        us=(u+.063*scale*np.arange(-1,2))%TAU;yy,uu=np.meshgrid(ys,us,indexing='ij')
        S=Sites(G.I,yy.ravel(),uu.ravel(),G.outer,G.carry)
        for tt in np.unique(np.clip(t+.13*dt*scale*np.arange(-1,2),G.I.end,G.I.end+dt)):
            X=S.value(tt-G.I.end,c);_,_,f=price(np.stack((S.left,X)),G.rad,False);i=f[-1].argmax()
            if f[-1,i]>val:val,t,y,u=float(f[-1,i]),float(tt),float(yy.ravel()[i]),float(uu.ravel()[i])
    return [val,t,y,u]

def main(root,aux,out):
    out.mkdir(exist_ok=True);I=Attained(root,aux);checked=exact_checks(I);print('FIXED MATERIAL AXIS SUPPORT CHECK',checked,flush=True)
    trials=[];best=None
    for outer,carry,rate in ((.83,.18,1.),(.71,.37,1.),(.85,.03,.5),(.76,.0,0.)):
        I.macro_rate=rate
        y,u=mesh(I,27,43,.31,I.hot[:6]);G=Locations(I,y,u,outer,carry)
        for dt in ((.012,.006,.003,.0015) if rate else (.009,.003)):
            c=np.zeros(6);exam=summarize(G,dt,c,[.29,.63,.86,1.],False)
            merit=lambda v:v['spectrum']+2*max(0,v['focus']-.993)
            for k in range(5):
                d=direction(G,dt,c)
                if d is None:break
                options=[]
                for alpha in (1.,.5,.25,.125):
                    v=c+alpha*d
                    curvature_radius=.9999998*((1-I.end-rate*dt)/1.035698444+(I.end+rate*dt)*.225-dt*abs(v).sum())
                    if curvature_radius<=G.rad+.001:continue
                    Z=summarize(G,dt,v,[.29,.63,.86,1.],False);options.append((merit(Z),v,Z))
                if not options:break
                loss,v,Z=min(options,key=lambda a:a[0])
                if loss>=merit(exam)-1e-8:break
                c,exam=v,Z
            obj=dict(outer=outer,carry=carry,dt=dt,macro_rate=rate,coeff=c.tolist(),work=exam)
            trials.append(obj);(out/'actual-moving-support-cap-parameters.json').write_text(json.dumps(trials))
            if exam['focus']>1.014:continue
            y,u=mesh(I,54,79,.641,sorted(exam['hot']+I.hot,reverse=True)[:12])
            fine=Locations(I,y,u,outer,carry);ph=np.linspace(0.,1.,23)
            Z=summarize(fine,dt,c,ph,True)
            tests=[rare(fine,c,dt,q) for q in sorted(Z['hot'],reverse=True)[:5]]
            audit=NewGuard(I,c,outer,carry);ball_fixes=[]
            last=-1
            for j,row in enumerate(Z['rows']):
                t=I.end+dt*ph[j]
                f=max([max(row['focal'])]+[x[0] for x in tests if x[1]<=t+1e-15])
                ordinary=max(x[0] for x in row['held_ordinary_and_opposite'])
                if ordinary>=1.000003:
                    X=np.concatenate([q.value(dt*ph[j],c) for q in fine.blocks])
                    old=scan(audit,0.,fine.left,fine.y,fine.u,audit.seam(0.),True)
                    now=scan(audit,float(t),X,fine.y,fine.u,audit.seam(float(t)),True)
                    ordinary=max(old['stable'],now['stable']);ball_fixes.append((float(t),old,now))
                if f>=1. or min(row['support'])<=0 or ordinary>=1.000003 or min(x[1] for x in row['held_ordinary_and_opposite'])<.999997:break
                last=j
            tip=None if last<0 else I.end+dt*ph[last]
            macro=None if last<0 else I.end+rate*dt*ph[last]
            cost=None if last<0 else max(row['peak'] for row in Z['rows'][:last+1])
            obj.update(tip=tip,axis_waist_coordinate=macro,registered_peak=cost,independent=Z,tracked=tests,integrated_ball_feet=ball_fixes,
                radius_lower=.9999998*((1-I.end-rate*dt)/1.035698444+(I.end+rate*dt)*.225-dt*abs(c).sum()))
            (out/'actual-moving-support-cap-parameters.json').write_text(json.dumps(trials))
            print('TRUE CHANGED HARD MACRO PATH',tip,cost,max(x[0] for x in tests),obj['radius_lower'],c.tolist(),flush=True)
            real_step=rate>0 or (np.linalg.norm(c)>1e-8 and last>0 and Z['rows'][last]['peak']<Z['rows'][0]['peak']-1e-6)
            if last>0 and real_step and (best is None or (macro,-cost)>(best[0],-best[1])):
                best=(macro,cost,len(trials)-1,tip)
            if last==len(ph)-1:break
    ans=dict(start=I.end,selected=best,checks=checked)
    (out/'selected-moving-waist-sphere-continuation.json').write_text(json.dumps(ans))
    print('ACTUAL NONLINEAR SUPPORT RETURN',json.dumps(ans),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
