"""Change the actual positive cap's reciprocal spatial radius and material clock under full nonlinear geometric checks."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import CubicHermiteSpline
from r940_close_the_actual_chiral_parabolic_radial_metric_with_a_positive_rotational_disk_and_certify_its_reference_tube import Reference
from r940_fill_the_actual_chiral_gauss_domain_from_its_moving_spherical_contact_point_and_an_ordered_material_chart import ContactSupport,PI,TAU,dot,sphere
from r940_register_the_same_positive_chiral_support_cap_by_spatial_rays_from_its_rolling_center import RayClock,quad

def bump(x,center,width):
    z=(x-center)/width;t=np.maximum(0.,1-z*z)
    return t**4,-8*z*t**3/width,(-8*t**3+48*z*z*t**2)/width**2
def window(x,width):
    z=np.clip(x/width,0,1)
    return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2/width**1,-60*z*(1-z)*(2*z-1)/width**2
def sphere_fields(a,v,C):
    z=np.sin(v);co=np.cos(v);tv=np.tan(v);bl=C.beta(a);b1=C.beta(a,1);b2=C.beta(a,2)
    zb=np.sin(bl);za=np.cos(bl)*b1;zaa=np.cos(bl)*b2-zb*b1*b1
    H,H1,H2=window(z-zb,.075);vv=H2*co*co-H1*z;va=-H2*co*za;aa=H2*za*za-H1*zaa
    h_v=H1*co;h_a=-H1*za;cols=[]
    for center in [-.09,.07,.255,.45,.665,.88,1.02]:
        B,B1,B2=bump(z,center,.24);g=H*B;gv=h_v*B+H*B1*co;ga=h_a*B
        gvv=vv*B+2*h_v*B1*co+H*(B2*co**2-B1*z)
        gva=va*B+h_a*B1*co;gaa=aa*B
        for m in range(5):
            for cs in ([True] if m==0 else [True,False]):
                ang=np.cos(m*a) if cs else np.sin(m*a);ap=m*(-np.sin(m*a) if cs else np.cos(m*a))
                f=co**m*ang;fa=co**m*ap;fv=-m*tv*f;faa=-m*m*f
                fvv=m*((m-1)*tv*tv-1)*f;fva=-m*tv*fa
                w=g*f;wv=gv*f+g*fv;wa=ga*f+g*fa
                wvv=gvv*f+2*gv*fv+g*fvv;wva=gva*f+gv*fa+ga*fv+g*fva;waa=gaa*f+2*ga*fa+g*faa
                cols.append(np.stack((w,wv,wa/co,wvv+w,(wva+tv*wa)/co,waa/co**2-tv*wv+w),axis=1))
    return np.stack(cols,axis=2)
def clock_fields(s,u,L):
    entries=[]
    for center,width in [(0.045,.039),(.15,.13),(.34,.22),(.56,.25),(.77,.21),(.91,.083)]:
        b,d,_=bump(s/L,center,width);d/=L
        for m in range(4):
            for sign in ([1] if m==0 else [1,-1]):
                f=np.cos(m*u) if sign==1 else np.sin(m*u);fp=m*(-np.sin(m*u) if sign==1 else np.cos(m*u))
                entries.append(np.stack((b*f,d*f,b*fp),axis=1))
    return np.stack(entries,axis=2)
def full_clock_lower(x,y,L):
    # Local support bounds include the critical numbers 0 and ±1/sqrt(7) of the quartic bump and its slope.
    h=1./256;lo=np.arange(256)*h;hi=lo+h
    bounds=np.zeros((4,256));i=0
    for c,w in [(0.045,.039),(.15,.13),(.34,.22),(.56,.25),(.77,.21),(.91,.083)]:
        a=(lo-c)/w;b=(hi-c)/w
        z=np.stack([a,b,np.clip(0.,a,b),np.clip(1/np.sqrt(7.),a,b),np.clip(-1/np.sqrt(7.),a,b)])
        f=np.maximum(0.,1-z*z);B=(f**4).max(axis=0);D=(8*abs(z)*f**3/w).max(axis=0)
        for m in range(4):
            for _ in range(1 if m==0 else 2):
                bounds+=np.stack([abs(x[i])/L*D,abs(x[i])/L*m*B,abs(y[i])*D,abs(y[i])*m*B]);i+=1
    b1,b2,b3,b4=bounds
    if max(b1.max(),b4.max())>=1:return -1.
    return float(((1-b1)*(1-b4)-b2*b3).min()-1e-12)

def radial_basis(s,L):
    return np.stack([bump(s/L,c,w)[0] for c,w in [(.022,.021),(.075,.068),(.2,.14),(.375,.20),(.57,.21),(.755,.185),(.90,.095)]],axis=1)
def initialize_reference():
    ref=Reference(1.25);x0=np.linspace(0,ref.h,501);t,j,_,_=ref.first(x0)
    q=np.linspace(0,ref.B-ref.t,4501)[1:];jj,_,_,ll=ref.rot(q)
    return ref,CubicHermiteSpline(np.r_[x0,ll],np.r_[j,jj],np.r_[np.cos(t),np.cos(ref.t+q)])
REF,J_SPL=initialize_reference()
def radial_metric(s,L,coeff):
    psi,dp,_=window(s-.10*L,.8*L);warp=s+(REF.length-L)*psi;ws=1+(REF.length-L)*dp
    far=warp>=REF.Lb;J=J_SPL(np.minimum(REF.Lb,warp));J[far]=REF.rp*np.sin((REF.length-warp[far])/REF.rp)
    d=1-s/L;hat=np.divide(J,d,out=np.full_like(J,L),where=abs(d)>1e-8)
    H=np.stack((ws*ws,0.*s,hat*hat),axis=1)
    return H+radial_basis(s,L)@coeff
def curvature_metric(L,c):
    s=np.linspace(0,L,1537);h=radial_metric(s,L,c);a,b,d=h.T
    if d.min()<=0:return np.full(len(s)-3,1e6)
    E=a-b*b/d
    if E.min()<=0:return np.full(len(s)-3,1e6)
    J=(1-s/L)*np.sqrt(d);speed=np.sqrt(E)
    K=-np.gradient(np.gradient(J,s,edge_order=2)/speed,s,edge_order=2)/(np.maximum(1e-12,J)*speed)
    return K[1:-2]

class Bank:
    def __init__(self,S,C,cfg,grid):
        nv,n,off=grid;self.C=C;self.L=C.L;self.O=C.O
        phi=(np.arange(n)+off)*TAU/n;b=S.boundary(phi);base=[]
        for t in np.unique(np.r_[0.,np.geomspace(1e-15,.009,10),np.linspace(.001,.997,nv),1-1e-5]):
            y=t*(PI/2-b["b"]);X,N,R,e,f=S.world(phi,y,b,regular=bool(t==0))
            r=np.linalg.norm(X-self.O,axis=1);om=(X-self.O)/r[:,None];U=1/r;zs=np.clip(om[:,2],-1,1)
            a=np.arctan2(om[:,1],om[:,0]);v=np.arcsin(zs);_,ev,ep=sphere(a,v);E=np.stack((ev,ep),axis=1)
            cn=dot(N,om);nt=(E@N[:,:,None])[:,:,0];du=U[:,None]*nt/cn[:,None]
            DX=(E-nt[:,:,None]*om[:,None,:]/cn[:,None,None])/U[:,None,None]
            if t==0:
                h=b["T"]+b["q"][:,None]*b["V"];d=(DX@h[:,:,None])[:,:,0];II=b["k"][:,None,None]*d[:,:,None]*d[:,None,:]
            else:
                M=DX@np.stack((e,f),axis=2);II=M@np.linalg.inv(quad(R))@M.transpose(0,2,1)
            A=U[:,None,None]**2/(cn[:,None,None])*II
            ss,uu,_,audit=C.metric(X,N)
            _,al,au=C.angles(ss,uu);_,vl,va=C.latitude(ss,a);rem=np.maximum(1-ss/C.L,1e-8)
            JJ=np.stack((np.stack((vl+va*al,np.cos(v)*al),axis=1),np.stack((va*au/rem,np.cos(v)*au/rem),axis=1)),axis=1)
            state=np.stack((U,du[:,0],du[:,1],A[:,0,0],A[:,0,1],A[:,1,1]),axis=1)
            good=(ss<C.L*(1-1e-5))&(audit[:,4]>0)&(audit[:,3]<2e-6)
            base.append(tuple(val[good] for val in (ss,uu,om,E,state,JJ,a,v)))
        self.s,self.u,self.omega,self.E,self.z,self.J,a,v=map(np.concatenate,zip(*base))
        self.B=sphere_fields(a,v,C);self.clock=clock_fields(self.s,self.u,C.L)
        self.nx=self.B.shape[-1];self.nc=self.clock.shape[-1];self.nh=radial_basis(self.s,self.L).shape[-1]
    def evaluate(self,x,ret=False):
        nx,nc=self.nx,self.nc;U,gv,gp,aa,ab,bb=(self.z+self.B@x[:nx]).T
        if U.min()<.06:return None
        g=np.stack((gv,gp),axis=1);A=quad(np.stack((aa,ab,bb),axis=1));W=np.sqrt(U*U+np.sum(g*g,axis=1))
        G=np.eye(2)/U[:,None,None]**2+g[:,:,None]*g[:,None,:]/U[:,None,None]**4
        B=A/(U*W)[:,None,None]
        N=(U[:,None]*self.omega+(g[:,None,:]@self.E)[:,0])/W[:,None]
        check=np.arange(0,len(U),max(1,len(U)//256))
        cU=U[check];cg=g[check];om=self.omega[check];et=self.E[check]
        radial=(2*cg[:,:,None]*cg[:,None,:]/cU[:,None,None]**3-A[check]/cU[:,None,None]**2)
        tang=cg[:,:,None,None]*et[:,None,:,:]+cg[:,None,:,None]*et[:,:,None,:]
        D2X=radial[:,:,:,None]*om[:,None,None,:]-tang/cU[:,None,None,None]**2
        residual=float(np.max(abs(-np.einsum('nijk,nk->nij',D2X,N[check])-B[check])))
        if residual>2.e-8:raise ArithmeticError(('spatial Cartesian second jet',residual))
        X=self.O+self.omega/U[:,None];pos=2*np.linalg.norm(X,axis=1)
        support=np.sum(N*(X-.282701*N)*[1.,1.,.01],axis=1)
        clock_low=full_clock_lower(x[nx:nx+nc],x[nx+nc:nx+2*nc],self.L)
        if clock_low<=0:return None
        Z=self.clock@x[nx:nx+nc];V=self.clock@x[nx+nc:nx+2*nc]
        sn=self.s+Z[:,0];ratio=1-self.s/self.L;rn=1-sn/self.L
        jq=np.stack((np.stack((1+Z[:,1],rn*V[:,1]),axis=1),np.stack((Z[:,2]/ratio,rn*(1+V[:,2])/ratio),axis=1)),axis=1)
        det=np.linalg.det(jq)
        hc=x[nx+2*nc:].reshape(-1,3)
        if det.min()<.05 or sn.min()<-1e-6 or sn.max()>self.L+1e-6:return None
        H=quad(radial_metric(sn,self.L,hc))
        if np.linalg.eigvalsh(H).min()<.04:return None
        T=jq@H@jq.transpose(0,2,1);GM=self.J@G@self.J.transpose(0,2,1)
        inv=np.linalg.inv(np.linalg.cholesky(T));eig,vec=np.linalg.eigh(inv@GM@inv.transpose(0,2,1))
        w=np.linalg.inv(np.linalg.cholesky(G));k,kv=np.linalg.eigh(w@B@w.transpose(0,2,1))
        cost=np.maximum(abs(np.log(eig[:,0])),abs(np.log(eig[:,1])))
        KG=curvature_metric(self.L,hc)
        res=dict(log=float(cost.max()),spectrum=[float(eig[:,0].min()),float(eig[:,1].max())],focal=float(.282701*abs(k).max()),
            jet_residual=residual,min_k=float(k.min()),D=float(pos.max()),support=float(support.min()),jac=float(det.min()),whole_clock_lower=clock_low,K_g=float(abs(KG).max()),K_g_min=float(KG.min()),nodes=len(U))
        if not ret:return res
        cov=inv.transpose(0,2,1)@vec;kc=w.transpose(0,2,1)@kv
        return res,(U,g,W,N,X,G,B,k,eig,cov,kc,jq,H,hc,sn,rn,V,support,pos)
    def direction(self,x,cfg):
        data=self.evaluate(x,True);res,(U,g,W,N,X,G,B,k,eig,cov,kc,jq,H,hc,sn,rn,V,support,pos)=data
        nx,nc=self.nx,self.nc;nvar=len(x);rows=[];rhs=[]
        def add(A,b,t):
            rows.append(np.c_[A,np.ones(len(A))*t]);rhs.append(np.asarray(b))
        def chosen(v,count):
            n=min(count,len(v));ids=list(np.argpartition(v,-n)[-n:])
            label=np.minimum(15,(self.s/self.L*16).astype(int))*12+np.minimum(11,(self.u/TAU*12).astype(int))
            for a in np.unique(label):
                j=np.flatnonzero(label==a);ids.append(j[v[j].argmax()])
            return np.unique(ids)
        for side,sign in [(0,-1.),(1,1.)]:
            score=sign*np.log(eig[:,side]);idx=chosen(score,125);E=eig[idx,side];v=cov[idx,:,side];i=idx
            p=(self.J[i].transpose(0,2,1)@v[:,:,None])[:,:,0];q=np.sum(p*g[i],axis=1);tU=self.B[i,0];tg=self.B[i,1:3]
            dG=(-2*np.sum(p*p,axis=1)/U[i]**3-4*q*q/U[i]**5)[:,None]*tU+2*(q/U[i]**4)[:,None]*(p[:,None,:]@tg)[:,0]
            z=(jq[i].transpose(0,2,1)@v[:,:,None])[:,:,0];h=(H[i]@z[:,:,None])[:,:,0]
            ds=self.clock[i];ratio=1-self.s[i]/self.L
            base=v[:,0,None]*ds[:,1]+(v[:,1]/ratio)[:,None]*ds[:,2]
            dh=(quad(radial_metric(sn[i]+1e-5,self.L,hc))-quad(radial_metric(sn[i]-1e-5,self.L,hc)))/2e-5
            dHs=np.einsum('ni,nij,nj->n',z,dh,z)[:,None]*ds[:,0]+2*h[:,0,None]*base-2*(h[:,1]*z[:,1]/(self.L*rn[i]))[:,None]*ds[:,0]
            dHu=2*(h[:,1]*rn[i])[:,None]*base
            hh=np.stack((z[:,0]**2,2*z[:,0]*z[:,1],z[:,1]**2),axis=1)
            dH=(radial_basis(sn[i],self.L)[:,:,None]*hh[:,None,:]).reshape(len(i),-1)
            add(sign*np.c_[dG/E[:,None],-dHs,-dHu,-dH],-score[i],-1.)
        for side,sgn,limit in [(0,-1.,.000001),(1,1.,.991/.282701)]:
            i=chosen(sgn*k[:,side],70);v=kc[i,:,side];ku=k[i,side];q=np.sum(v*g[i],axis=1);t=self.B[i];v0,v1=v.T
            dG=(-2*np.sum(v*v,axis=1)/U[i]**3-4*q*q/U[i]**5)[:,None]*t[:,0]+2*(q/U[i]**4)[:,None]*(v[:,None,:]@t[:,1:3])[:,0]
            dA=v0[:,None]**2*t[:,3]+(2*v0*v1)[:,None]*t[:,4]+v1[:,None]**2*t[:,5]
            dlog=t[:,0]/U[i,None]+(U[i,None]*t[:,0]+(g[i,None,:]@t[:,1:3])[:,0])/W[i,None]**2
            dK=dA/(U[i]*W[i])[:,None]-ku[:,None]*(dlog+dG)
            D=np.zeros((len(i),nvar));D[:,:nx]=sgn*dK
            add(D,np.maximum(limit-sgn*ku,0.),0.)
        i=chosen(pos,45);dpos=-2*dot(X[i],self.omega[i])/np.linalg.norm(X[i],axis=1)/U[i]**2
        D=np.zeros((len(i),nvar));D[:,:nx]=dpos[:,None]*self.B[i,0];add(D,np.maximum(2.8269-pos[i],0),0.)
        KG=curvature_metric(self.L,hc)
        dk=[]
        for ii in range(hc.size):
            da=np.zeros_like(hc);da.flat[ii]=4e-6
            dk.append((curvature_metric(self.L,hc+da)-curvature_metric(self.L,hc-da))/(8e-6))
        idg=np.arange(0,len(KG),3);dga=np.zeros((len(idg),nvar));dga[:,nx+2*nc:]=np.array(dk).T[idg]
        add(dga,np.maximum(11.8-KG[idg],0),0.);add(-dga,np.maximum(KG[idg]+.00005,0.),0.)
        bounds=[(-.009,.009)]*nx+[(-.010,.010)]*nc+[(-.045,.045)]*nc+[(-.055,.055)]*(3*self.nh)+[(0,None)]
        ans=linprog(np.r_[np.zeros(nvar),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,method="highs")
        return (ans.x[:-1],ans.x[-1]) if ans.success else (None,ans.message)

class IntegralClock(RayClock):
    """Positive latitude speed integrates the inlet jets and the prescribed pole latitude."""
    def __init__(self,S,cfg):
        super().__init__(S,cfg)
        A,B=self.arc.c.T;bc=self.beta.c;ap=self.az.derivative().c
        if A.min()<=0:raise ValueError("nonpositive incident speed control")
        lb=min(1.,1.+self.lift.derivative().c.min())
        if lb<=0:raise ValueError("nonpositive rim azimuth control")
        self.a1=min(.19,.12*lb/max(1.,abs(ap[:,0]).max()))
        self.a2=min(.12,np.sqrt(.12*lb/max(1.,abs(ap[:,1]).max())))
        self.d=cfg["velocity_width"]*min(.12,.19*A.min()/max(1.,abs(B).max()))
        self.v0=(PI/2-(bc.min()+bc.max())/2)/self.L
        self.aend=.92*self.L;self.az_lower=.80*lb
        h=self.d
        mc=PI/2-bc-self.v0*self.L-(A-self.v0)*h*(2/7)-B*h*h*(3/56)
        self.lat_lower=min(min(self.v0,A.min())-h*abs(B).max(),
            self.v0+min(0.,mc.min())*1.875/(self.aend-h))
        if self.lat_lower<=0:raise ValueError("nonpositive integrated latitude-speed control")
    def latitude(self,s,a):
        h=self.d;t=np.clip(s/h,0,1);B=self.beta(a);Ba=self.beta(a,1)
        A,C=self.arc(a).T;Aa,Ca=self.arc(a,1).T
        ch=(1+5*t)*(1-t)**5
        I=h*t*(1+t*t*(-5+t*(10+t*(-9+t*(4-5*t/7)))))
        J=h*h*t*t*(.5+t*t*(-15/4+t*(8+t*(-7.5+t*(24/7-5*t/8)))))
        v=self.v0;D=PI/2-B-v*self.L-(A-v)*h*2/7-C*h*h*3/56
        Da=-Ba-Aa*h*2/7-Ca*h*h*3/56
        T,T1,_=window(s-h,self.aend-h)
        return (B+v*s+(A-v)*I+C*J+D*T,
                v+(A-v+C*s)*ch+D*T1,Ba+Aa*I+Ca*J+Da*T)

def combine(a,b):
    from copy import copy
    out=copy(a)
    for key in ("s","u","omega","E","z","J","B","clock"):
        setattr(out,key,np.concatenate((getattr(a,key),getattr(b,key))))
    return out
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    f=[next(p.rglob(n)) for n in ("actual-chiral-parabolic-port-for-the-positive-disk.npz","actual-complete-spherical-support-cap-and-parabolic-boundary.npz")]
    pa,old=map(np.load,f);S=ContactSupport(pa,old,cfg);C=RayClock(S,cfg)
    if "continue_from" in cfg:
        parent=next(p.rglob("attained-physical-reciprocal-radius-material-clock-and-comparison-spd.npz"))
        x=np.load(parent)["coefficients"].copy()
        clocks=[]
        for width in cfg["velocity_widths"]:
            c2=IntegralClock(S,{**cfg,"velocity_width":width})
            if any(abs(c2.d-l[2].d)<1.e-12 for l in clocks):continue
            one=Bank(S,c2,cfg,cfg["training"]);scan=one.evaluate(x)
            print(json.dumps(dict(velocity_width=width,effective=c2.d,angular_lower=c2.az_lower,
                latitude_speed_lower=c2.lat_lower,whole_material_price=scan)),flush=True)
            if scan is not None:clocks.append((scan["log"],one,c2))
        _,train,C=min(clocks,key=lambda q:q[0])
        test=Bank(S,C,cfg,cfg["guard"]);direction_bank=combine(train,test)
    else:
        train=Bank(S,C,cfg,cfg["training"]);test=Bank(S,C,cfg,cfg["guard"])
        x=np.zeros(train.nx+2*train.nc+3*train.nh);direction_bank=train
    history=[];a=train.evaluate(x);b=test.evaluate(x);print(json.dumps(dict(initial=[a,b],dimensions=[train.nx,train.nc,3*train.nh])),flush=True)
    def checkpoint():
        np.savez_compressed(out/"attained-physical-reciprocal-radius-material-clock-and-comparison-spd.npz",coefficients=x,center=C.O,
            effective_width=getattr(C,"d",0.),initial_sha=hashlib.sha256(f[0].read_bytes()).hexdigest(),config=json.dumps(cfg))
        (out/"complete-physical-polar-support-corrections.json").write_text(json.dumps(dict(final=[a,b],history=history),indent=2))
    checkpoint()
    for it in range(cfg["steps"]):
        d,pred=direction_bank.direction(x,cfg)
        if d is None:print(str(pred),flush=True);break
        trials=[];accepted=False
        for alpha in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625,.00048828125]:
            yr=train.evaluate(x+alpha*d);gr=test.evaluate(x+alpha*d)
            trials.append([alpha,yr,gr])
            if yr is None or gr is None:continue
            if all(q["focal"]<=max(1.,p0["focal"]+2e-7) and q["min_k"]>=min(0.,p0["min_k"])-1e-6
               and q["D"]<2.827005 and q["support"]>0 and q["K_g"]<1/.282701**2 and q["K_g_min"]>=min(-.0001,p0["K_g_min"])-2e-6 for q,p0 in [(yr,a),(gr,b)]):
                if max(yr["log"],gr["log"])<max(a["log"],b["log"])-2e-6:
                    x+=alpha*d;a,b=yr,gr;accepted=True;break
        history.append(dict(step=it+1,prediction=pred,accepted=accepted,trials=trials))
        checkpoint();print(json.dumps(dict(step=it+1,alpha=alpha,accepted=accepted,prices=[a,b],first_trial=trials[0])),flush=True)
        if not accepted:break
    if "independent_grid" in cfg:
        ind=Bank(S,C,cfg,cfg["independent_grid"]);stats=ind.evaluate(x)
        name="attained-physical-reciprocal-radius-material-clock-and-comparison-spd.npz"
        print(json.dumps(dict(independent=stats,effective_velocity_width=C.d,
            global_latitude_speed_lower=C.lat_lower,global_azimuth_lower=C.az_lower,
            parent_member_sha=hashlib.sha256(parent.read_bytes()).hexdigest(),
            attained_member_sha=hashlib.sha256((out/name).read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":main()
