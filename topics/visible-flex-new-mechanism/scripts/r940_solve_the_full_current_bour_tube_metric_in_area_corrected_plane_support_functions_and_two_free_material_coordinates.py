"""Keep each true normal section perimeter and the exact complete physical area while fitting the two remaining metric coefficients and two material coordinates."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq,least_squares
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
import unoffset as raw
import scalar_graph as g
import balanced as bal
from sections import signed_witness,log_metric,local
T=2*np.pi
def basis(u,z,sn,cs):
    # Six physical controls, two complete angular harmonics; all shapes are centrally symmetric.
    return [(-1-.12*cs(u)+z[0]*cs(2*u)+z[1]*sn(u),z[2]*cs(u)+z[3]*sn(2*u),
             .12*sn(u)-2*z[0]*sn(2*u)+z[1]*cs(u),-z[2]*sn(u)+2*z[3]*cs(2*u),2),
            (z[4]*cs(u),z[5]*sn(u),-z[4]*sn(u),z[5]*cs(u),4)]
def sums(co,th,sn,cs):
    h=0;hp=0;H=0;shift=0;wu=0;hu=0
    for a,b,ap,bp,m in co:
        c=cs(m*th);s=sn(m*th);a0=a*c+b*s;t=-a*s+b*c
        h+=a0;hp+=m*t;H+=(1-m*m)*a0;shift+=(1/m-m)*(a*s-b*c)
        wu+=(ap*s-bp*c)/m;hu+=ap*c+bp*s
    return h,hp,H,shift,wu,hu
def charts(u,x,z,sn,cs):
    A=z[6]+z[7]*sn(x)+z[8]*cs(x)+z[9]*sn(u)+z[10]*cs(2*u)
    upr=u+A
    B=z[11]+z[12]*sn(upr)+z[13]*cs(upr)+z[14]*sn(2*upr)+z[15]*cs(2*upr)+z[16]*sn(x)+z[17]*cs(x)
    return upr,x+B
class Body:
    def __init__(self,p,R,v):
        self.R=R;self.v=v
        self.raw=raw.Tube(p,v,R,0.,1024)
        f=raw.center(p,1024,[v]);u=f['u'];C=f['C'][0];N=f['N'][0];B=f['B'][0];tt=f['T'][0]
        k=np.fft.fftfreq(len(u),1/len(u));tu=raw.diff(tt[None],k,1)[0];nu=raw.diff(N[None],k,1)[0]
        self.coeff=g.curve(np.stack([f['true_speed'],(tu*N).sum(-1),(tu*B).sum(-1),(nu*B).sum(-1)],-1))
        self.integrators={}
    def grid(self,n,m):
        if (n,m) not in self.integrators:
            u=np.arange(n)[:,None]*T/n;th=np.arange(m)[None,:]*T/m
            self.integrators[n,m]=(u,th,self.coeff(u))
        return self.integrators[n,m]
    def support(self,z,n=83,m=61):
        u,th,c=self.grid(n,m);L,k1,k2,om=np.moveaxis(c,-1,0)
        k=k1*np.cos(th)+k2*np.sin(th);kp=-k1*np.sin(th)+k2*np.cos(th)
        h,hp,H,_,_,hu=sums(basis(u,z,np.sin,np.cos),th,np.sin,np.cos);R=self.R
        def delta(a):
            q=L-R*(k+a*(h*k+hp*kp));d=R*a*(hu-om*hp)
            if np.min(q)<=0 or np.min(1+a*H)<=0:raise ValueError('physical support left its regular convex domain')
            return float(T*T*np.mean(R*(1+a*H)*d*d/(np.hypot(q,d)+q)))
        return delta
    def solve(self,z,target):
        fun=self.support(z)
        return brentq(lambda a:fun(a)-target,0.,.065,xtol=1e-14)
    def metric(self,u,x,z,a):
        oldshape=np.broadcast_shapes(u.shape,x.shape);U,X=charts(u,x,z,np.sin,np.cos);th=X.copy();co=basis(U,z,np.sin,np.cos)
        for _ in range(4):
            h,hp,H,shift,wu,hu=sums(co,th,np.sin,np.cos);th-=(th+a*shift-X)/(1+a*H)
        h,hp,H,_,wu,hu=sums(co,th,np.sin,np.cos);c=self.coeff(U%T);L,k1,k2,om=np.moveaxis(c,-1,0);R=self.R
        k=k1*np.cos(th)+k2*np.sin(th);kp=-k1*np.sin(th)+k2*np.cos(th)
        h=R*(1+a*h);hp=R*a*hp
        q=L-h*k-hp*kp;S=om*h-R*a*wu;d=R*a*hu-om*hp
        E=q*q+d*d+S*S;F=R*S;G=R*R
        Au=1+z[9]*np.cos(u)-2*z[10]*np.sin(2*u);Ax=z[7]*np.cos(x)-z[8]*np.sin(x)
        bu=z[12]*np.cos(U)-z[13]*np.sin(U)+2*z[14]*np.cos(2*U)-2*z[15]*np.sin(2*U)
        Bu=bu*Au;Bx=1+z[16]*np.cos(x)-z[17]*np.sin(x)+bu*Ax
        return np.stack(np.broadcast_arrays(E*Au**2+2*F*Au*Bu+G*Bu**2,E*Au*Ax+F*(Au*Bx+Ax*Bu)+G*Bu*Bx,E*Ax**2+2*F*Ax*Bx+G*Bx**2),-1).reshape(*oldshape,3)
    def six(self,u,x,z,a):
        u,x=np.broadcast_arrays(u,x);U,X=charts(g.J(u,1,0),g.J(x,0,1),z,g.W.sn,g.W.cs)
        th=X;co=basis(U,z,g.W.sn,g.W.cs)
        for _ in range(5):
            h,hp,H,shift,wu,hu=sums(co,th,g.W.sn,g.W.cs);th=th-(th+a*shift-X)/(1+a*H)
        h,hp,H,_,_,_=sums(co,th,g.W.sn,g.W.cs);R=self.R;h=R*(1+a*h);hp=R*a*hp
        C=g.get(self.raw.C,U);Cu=g.get(self.raw.Cu,U);D=bal.length(Cu);Tv=[j/D for j in Cu]
        N=bal.cross([-self.raw.omega*C[1],self.raw.omega*C[0],self.v+U*0],Cu);D=bal.length(N);N=[j/D for j in N];B=bal.cross(Tv,N)
        ct,st=g.W.cs(th),g.W.sn(th)
        return g.asarray([c+(h*ct-hp*st)*n+(h*st+hp*ct)*b for c,n,b in zip(C,N,B)],u.shape)
def grid(n,m,eps=0.):
    return (np.arange(n)[:,None]+eps)*T/n,(np.arange(m)[None,:]+eps)*T/m
def actual(b,z,a,u,x,r=None):
    w=b.six(u,x,z,a);X=w[...,0,:].reshape(-1,3);P=w[...,1,:];Q=w[...,2,:];N=np.cross(P,Q);area=raw.norm(N);N=N.reshape(-1,3)/area.reshape(-1,1)
    G=np.stack([(P*P).sum(-1),(P*Q).sum(-1),(Q*Q).sum(-1)],-1)
    xx=X[ConvexHull(X).vertices];diam=np.max(pdist(xx));rr=diam/10 if r is None else r
    tree=cKDTree(X);balls=min(tree.query(X+sign*rr*N)[0].min()-rr for sign in (1,-1));cross=cKDTree(X+rr*N).query(X-rr*N)[0].min()-2*rr
    return w,G,dict(D=diam,area=area.mean()*T*T,focal=rr*float(local(w)[2].max()),ball=float(min(balls,cross)),
        metric_formula=float(abs(G-b.metric(u,x,z,a)).max()),r=rr,amplitude=a)
def whitening(G):
    E,F,H=np.moveaxis(G,-1,0);a=np.sqrt(E);b=F/a;c=np.sqrt(H-b*b)
    return a,b,c
def residual(g0,G):
    a,b,c=whitening(g0);e,f,g=np.moveaxis(G,-1,0);x=e/a**2-1;y=(f/a-b*(x+1))/c;z=(g-b*b*(x+1)-2*b*c*y)/c**2-1
    return np.stack([x,np.sqrt(2)*y,z],-1)
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    prev=json.loads((Path('previous')/'new-unoffset-clearance-continuation.json').read_text());p=np.array(prev['parameter']);print('actual selected p',p.tolist(),flush=True)
    R=prev['independent'][-1]['R'];i0=prev['initial'];vs=raw.pitches(p,13);vs=vs if i0==0 else vs[::-1]
    bodies=[Body(p,R,v) for v in vs];z0=np.zeros(18);target=min(b.support(z0)(.016) for b in bodies)
    u,x=grid(35,37);uh,xh=grid(97,101,.37);uc,xc=grid(51,57,.19);alphas=[b.solve(z0,target) for b in bodies]
    init=bodies[0].metric(u,x,z0,alphas[0]);W0,H0,row0=actual(bodies[0],z0,alphas[0],uh,xh)
    print('real area root initial',target,row0,flush=True)
    rad=row0['r'];outcome=dict(target=target,parameters=p.tolist(),R=R,rows=[],u0=i0,raw_radius=R);initial=[];end=[];outcomes=[]
    def dump():(out/'all-physical-support-and-material-maps.json').write_text(json.dumps(outcome,indent=1))
    for i,(b,a0) in enumerate(zip(bodies,alphas)):
        _,Gbase,base=actual(b,z0,a0,uh,xh,rad)
        z=z0.copy();a=a0;held=base;Gh=Gbase;wb=b.six(uh,xh,z,a)
        if i:
            def res(z):
                aa=b.solve(z,target)
                d=residual(init,b.metric(u,x,z,aa))
                return np.r_[d.ravel()/np.sqrt(d.size),.005*z[:6],.0008*z[6:]]
            lo=np.r_[-.45*np.ones(4),-.12*np.ones(2),[-.27,-.18,-.18,-.14,-.09,-1.0,-.6,-.6,-.35,-.35,-.25,-.25]]
            seed=outcomes[-1]*.9 if outcomes else z0
            opt=least_squares(res,seed,bounds=(lo,-lo),max_nfev=18,ftol=2e-7,gtol=2e-7,xtol=1e-7)
            err0=float(log_metric(H0,Gbase).max());best=err0
            for fac in (1.,.7,.48,.3,.15,.06,.02):
                tst=fac*opt.x;aa=b.solve(tst,target)
                _,_,quick=actual(b,tst,aa,uc,xc,rad)
                if quick['focal']>.992 or quick['ball']< -1e-6:continue
                ww,GG,he=actual(b,tst,aa,uh,xh,rad)
                err=float(log_metric(H0,GG).max())
                if he['focal']<.995 and he['ball']>=-1e-7 and err<best:
                    z,a,held,Gh,wb,best=tst,aa,he,GG,ww,err
        end.append(Gh);initial.append(Gbase);outcomes.append(z.copy())
        row=dict(v=float(b.v),z=z.tolist(),base=base,held=held,base_log=float(log_metric(H0,Gbase).max()),
                 held_log=float(log_metric(H0,Gh).max()),independent_area_excess=b.support(z,127,101)(a))
        outcome['rows'].append(row)
        if i in (0,len(bodies)-1):np.savez_compressed(out/f'actual-nonround-support-full-{i}.npz',W=wb,u=uh[:,0],x=xh[0],z=z,a=a,R=R,v=b.v,p=p)
        print('accepted whole physical support and two clocks',i,row['base_log'],row['held_log'],a,held['focal'],held['ball'],held['metric_formula'],flush=True);dump()
    def price(allG):return max(float(log_metric(aa,bb).max()) for i,aa in enumerate(allG) for bb in allG[:i])
    m0=W0[::3,::3,0,:].reshape(-1,3);m1=wb[::3,::3,0,:].reshape(-1,3);weights=[signed_witness(m0,m1,sg) for sg in (1,-1)]
    outcome.update(base_pair=price(initial),current_pair=price(end),weighted_marks=weights,
                   marked=min(t['lower'] for t in weights)/row0['D'],unmarked=abs(row0['D']-outcome['rows'][-1]['held']['D'])/2)
    print('all-phase actual common support',outcome['base_pair'],outcome['current_pair'],outcome['marked'],outcome['unmarked'],max(r['held']['focal'] for r in outcome['rows']),max(abs(r['independent_area_excess']-target) for r in outcome['rows']),flush=True);dump()
if __name__=='__main__':main()
