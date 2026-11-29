"""Conformal finite core, one ordinary inverse radial metric and all-mode endpoint windows."""
import numpy as np
from scipy.interpolate import CubicSpline,CubicHermiteSpline
from scipy.optimize import brentq
import codazzi_global_potential as base
import darboux_two_valley_material as old


A,B,L=base.A,base.B,base.L
FAMILIES={"conformal-core":"balanced-rays","opposite-rays":"collar-rays","curvature-charge":"valley-rays"}


def cum(x,t):
    return base.cum(x,t)


def ramp(t):
    return old.ramp(t)


def bump(t,m,w):
    x=(t-m)/w;q=np.maximum(1-x*x,0.)
    return q**5,-10*x*q**4/w,(-10*q**4+80*x*x*q**3)/w**2


def count(sp):
    return base.nword(sp)+(sp["cells"]-1)+5


def init(sp,design,u):
    return np.r_[base.coeff0(sp,design,u),np.zeros(sp["cells"]+4)]


def prolong(z,o,n):
    j=base.nword(o);x=np.linspace(0,L,5*n["cells"]+27)
    v=np.linalg.lstsq(base.spline(n["cells"])(x),base.spline(o["cells"])(x)@z[j:-5],rcond=1e-13)[0]
    return np.r_[base.prolong(z[:j],o,n),v,z[-5:]]


def solve_segment(t,g,gp,V,Vp,rho0,B0,n,iters):
    # Volterra Picard on a physical conformal interval. Its actual last update
    # is charged and the frozen field is independently reevaluated.
    c=np.cos(g);sg=np.sin(g);rho=np.full(len(t),rho0);last=np.inf
    n2=n*n;vx2=.5*np.sum((V*n)**2,axis=1)
    for k in range(iters):
        eta=rho*c;bb=B0[None,:]+cum(-V*n2+eta[:,None]*Vp+eta[:,None]**2*V,t)
        S=vx2-.5*np.sum((Vp+eta[:,None]*V)*bb,axis=1)
        new=rho0+cum(c*S,t);last=float(np.max(abs(new-rho)))
        if not np.isfinite(new).all() or np.max(abs(new))>1e7:
            raise FloatingPointError("unbounded conformal mean IVP")
        rho=new
        if last<5e-13:break
    if np.min(rho)<=0:raise FloatingPointError("nonpositive inverse radial density")
    eta=rho*c;db=-V*n2+eta[:,None]*Vp+eta[:,None]**2*V
    bb=B0[None,:]+cum(db,t);S=vx2-.5*np.sum((Vp+eta[:,None]*V)*bb,axis=1)
    a0=gp+sg*S/rho;etap=c*c*S-rho*sg*gp
    return dict(t=t,rho=rho,eta=eta,etap=etap,m=rho*sg,a0=a0,
           a=Vp+eta[:,None]*V,b=bb,y=-V*n,V=V,Vp=Vp,iteration_error=last)


def align_window(t,gamma,rho0,B0,target,n,iters,held_A=None):
    h=t[-1]-t[0];u=(t-t[0])/h
    chi,cp,_=bump(t,t[0]+h*.5,h*.495)
    C=np.trapz(chi,t);eta0=rho0*np.cos(gamma);centre=C*eta0**2
    lo=C*min(-.1,eta0**2-.5);hi=C*.993
    delta=target-B0
    hchi=cum(chi,t);cg=np.cos(gamma)
    def integrate(q,finish=False):
        den=q-C*n*n
        if np.min(abs(den))<1e-14:raise FloatingPointError("singular all-mode rim denominator")
        f=delta/den
        fa=-f/den;l0=.5*(f@f);l1=.5*((f*n)@(f*n));lb=.5*(f@B0)
        l0a=f@fa;l1a=(f*n)@(fa*n);lba=.5*(fa@B0)
        rho=np.full(len(t),rho0);ra=np.zeros(len(t))
        for j in range(iters):
            eta=cg*rho;k=cum(eta*cp+eta**2*chi,t)
            ss=chi**2*l1-(cp+eta*chi)*(lb+k*l0-hchi*l1)
            ea=cg*ra;ka=cum(ea*(cp+2*eta*chi),t)
            sa=chi**2*l1a-ea*chi*(lb+k*l0-hchi*l1)-(cp+eta*chi)*(lba+ka*l0+k*l0a-hchi*l1a)
            na=cum(cg*sa,t);nr=rho0+cum(cg*ss,t)
            if not np.isfinite(nr).all() or nr.min()<=0 or nr.max()>1e7:
                raise FloatingPointError("all-mode rim IVP outside its positive finite chart")
            distance=np.max(abs(nr-rho));rho=nr;ra=na
            if distance<5e-13:break
        eta=cg*rho
        actual=np.trapz(eta*cp+eta**2*chi,t)
        derivative=float(np.trapz(cg*ra*(cp+2*eta*chi),t))
        if not finish:return float(actual-q)
        seg=solve_segment(t,np.full(len(t),gamma),0*t,chi[:,None]*f,
                    cp[:,None]*f,rho0,B0,n,iters)
        return float(actual-q),seg,derivative
    chosen=held_A
    if chosen is None:
        span=max(hi-lo,.02*C);tested={}
        def tryat(q):
            q=float(q)
            if q not in tested:
                try:tested[q]=integrate(q)
                except (ArithmeticError,ValueError):tested[q]=None
            return tested[q]
        q=min(hi-.0001*span,max(lo+.0001*span,centre))
        for j in range(6):
            er=tryat(q)
            if er is None or abs(er)<2e-12:break
            nextq=np.clip(q+.85*er,lo,hi)
            if nextq==q:break
            q=nextq
        if not any(e is not None and abs(e)<2e-9 for e in tested.values()):
            for dx in (.04,-.04,.17,-.17,.4,-.4,.8,-.8):tryat(np.clip(centre+dx*span,lo,hi))
            good=sorted((q,e) for q,e in tested.items() if e is not None)
            for (ql,el),(qr,er) in zip(good,good[1:]):
                if el*er<0:
                    try:
                        root=brentq(lambda a:integrate(a),ql,qr,xtol=3e-13);tryat(root)
                    except (ArithmeticError,ValueError):pass
                    break
        good=[(abs(e),q) for q,e in tested.items() if e is not None]
        if not good:raise ArithmeticError("no finite all-mode rim trajectory in the stated scalar interval")
        chosen=min(good)[1]
    err,seg,derivative=integrate(chosen,True)
    return seg,dict(A=float(chosen),C=float(C),spectral_gap=float(np.min(abs(chosen-C*n*n))),
              scalar_consistency=float(err),scalar_k_derivative=derivative,implicit_denominator=1-derivative,all_rim_error=float(np.max(abs(seg["b"][-1]-target))),
              incoming_B=float(np.linalg.norm(B0)),required_jump=float(np.linalg.norm(delta)))


def pulse_templates(t,rho0):
    u=(t-t[0])/(t[-1]-t[0]);h=t[-1]-t[0]
    # Stationary endpoint slopes retain C2 at both adjoining constant-angle windows.
    g=.33+.085*np.sin(2*np.pi*u)**3
    gu=.255*2*np.pi*np.sin(2*np.pi*u)**2*np.cos(2*np.pi*u)
    guu=.255*(2*np.pi)**2*(2*np.sin(2*np.pi*u)*np.cos(2*np.pi*u)**2-np.sin(2*np.pi*u)**3)
    gp=gu/h;gpp=guu/h**2
    e=rho0*np.cos(g);ep=-rho0*np.sin(g)*gp
    epp=-rho0*(np.cos(g)*gp**2+np.sin(g)*gpp)
    c=e*e-ep;cp=2*e*ep-epp
    packs=[]
    for n,kind in ((3,"angle"),(2,"angle"),(4,"positive"),(6,"negative")):
        tries=[]
        for m0 in (.15,.24,.34,.43,.57,.66,.77,.86):
            J,Jp,Jpp=bump(t,t[0]+m0*h,.115*h)
            den=c-n*n;active=J>0
            if not np.any(active) or np.min(abs(den[active]))<.09:continue
            den=np.where(active,den,1.)
            f=np.where(active,Jp/den,0.)
            fp=np.where(active,Jpp/den-Jp*cp/(den*den),0.)
            scale=max(np.max(abs(f)),1e-12);f/=scale;fp/=scale
            ang=np.trapz(e*f,t)
            fee=-.5*n*n*np.trapz(np.where(active,cp*(J/scale)**2/den**2,0.),t)
            score=abs(ang) if kind=="angle" else (fee if kind=="positive" else -fee)
            tries.append((score,f,fp,ang,fee,m0))
        take=max(tries,key=lambda a:a[0]);packs.append((n,*take[1:]))
    return g,gp,packs


class Core:
    def __init__(self,mat,sp,family,scale=1.,tail=1.,fixed_grid=None):
        self.mat=mat;self.sp=sp;self.fam=family;self.N=max(18,round(sp["angular_tail"]*tail));self.n=np.arange(1,self.N+1)
        self.cfg=sp["clock"];self.T,self.C1,self.Tp,self.C2,self.Te=self.cfg
        x=base.radial_nodes(mat,sp,scale) if fixed_grid is None else fixed_grid.copy()
        self.x=x;self.t=x/L*self.T;d=L/self.T
        e,eta,ex,etax,w,wx,c=base.metric(mat,x)
        mix,mp,mpp=ramp((x/L-.79)/.20);mp*=d/(L*.20)
        original=.67*np.arcsin(w)
        self.gamma=(1-mix)*original+mix*.33
        self.gp=(1-mix)*.67*wx/e**-1*d+mp*(.33-original)
        self.rs=base.spline(sp["cells"])(x);self.rst=d*base.spline(sp["cells"])(x,nu=1)
        fam=FAMILIES[family];fw,dfw=base.family_weight(x,fam)
        self.rb=fw[:,None]*self.rs;self.rbt=fw[:,None]*self.rst+d*dfw[:,None]*self.rs
        self.ang=np.stack([base.angular(self.n,k,fam) for k in range(1,sp["modes"]+1)])
        rr=np.clip(A*np.exp(x),A,B);self.seed=[]
        for f in mat.modes:
            val=f(rr);fr=f(rr,nu=1);frr=f(rr,nu=2)
            self.seed.append((fr-val/rr,d*(rr*frr-fr+val/rr)))
        i=int(np.argmax(self.gamma));width=.026*self.T
        self.returnb,self.returnp,_=bump(self.t,self.t[i],width)
        self.reference_eta=np.cos(self.gamma);etp=-np.sin(self.gamma)*self.gp
        den=(self.reference_eta**2-etp)[:,None]-self.n**2
        self.k=den;self.den=np.trapz(den*self.returnb[:,None],self.t,axis=0)
        if np.min(abs(self.den))<=1e-13:raise ArithmeticError("singular linear reference moment")
        # Two finite angle lifts on the core carry the macro demand before the
        # endpoint corrector is asked to repair its measured finite remainder.
        self.lifts={}
        for n in (1,2):
            trials=[]
            for center in (.15,.27,.41,.55,.71,.84):
                f,fp,_=bump(self.t,center*self.T,.15*self.T)
                v=np.trapz(self.k[:,n-1]*f,self.t)/self.den[n-1]
                f=f-v*self.returnb;fp=fp-v*self.returnp
                ang=np.trapz(self.reference_eta*f,self.t)
                trials.append((abs(ang)/(np.max(abs(f))+.01),f,fp,ang))
            _,f,fp,ang=max(trials,key=lambda z:z[0]);self.lifts[n]=(f/ang,fp/ang)
        cwindow=max(15,round(sp["window_nodes"]*scale))
        self.windows=[]
        left=self.T
        for length,num in ((self.C1,cwindow),(self.Tp,cwindow*3),(self.C2,cwindow),(self.Te,cwindow)):
            self.windows.append(np.linspace(left,left+length,num+1));left+=length
        self.iterations=sp["volterra_iterations"]+(4 if scale>1 else 0)

    def data(self,z,theta,hold=None):
        sg=self.sp;n=self.n;b=base.nword(sg);words=z[:b]
        pars=words[:-2].reshape(-1,sg["modes"])@self.ang
        V=self.rb@pars;Vp=self.rbt@pars
        for j,(f,ft) in enumerate(self.seed):
            V[:,j+1]+=words[-2+j]*f;Vp[:,j+1]+=words[-2+j]*ft
        if hold is None:
            corr=np.trapz(self.k*V,self.t,axis=0)/self.den
        else:
            corr=np.trapz(self.k*V,self.t,axis=0)/self.den
            h=hold["reference_moments"];corr[:min(len(h),len(corr))]=h[:len(corr)]
        V-=self.returnb[:,None]*corr;Vp-=self.returnp[:,None]*corr
        lifts=[]
        for j in (1,2):
            err=((theta+z[-5]) if j==1 else 0.)-np.trapz(self.reference_eta*V[:,n%2==j%2].sum(axis=1),self.t)
            if hold is not None:err=hold["lifts"][j-1]
            v,vp=self.lifts[j];V[:,j-1]+=err*v;Vp[:,j-1]+=err*vp;lifts.append(float(err))
        q=self.rs@z[b:-5];qt=self.rst@z[b:-5];tg=np.tanh(q)
        gamma=self.gamma+.33*tg;gp=self.gp+.33*(1-tg*tg)*qt
        return gamma,gp,V,Vp,dict(reference_moments=corr.copy(),lifts=lifts)

    def evolve(self,z,theta,hold=None):
        n=self.n;it=self.iterations;gamma,gp,V,Vp,settings=self.data(z,theta,hold)
        u=solve_segment(self.t,gamma,gp,V,Vp,1.,np.zeros(len(n)),n,it)
        seg=[u];cost=[]
        s,r=align_window(self.windows[0],.33,u["rho"][-1],u["b"][-1],0*n,n,it,
                         None if hold is None else hold["windows"][0])
        seg.append(s);cost.append(r)
        g,gp,pack=pulse_templates(self.windows[1],s["rho"][-1] if hold is None else hold["template_rho"])
        vp=np.zeros((len(g),len(n)));vd=vp.copy()
        for c,(j,f,fp,_,_,_) in zip(z[-4:],pack):
            vp[:,j-1]+=c*f;vd[:,j-1]+=c*fp
        ret=solve_segment(self.windows[1],g,gp,vp,vd,s["rho"][-1],s["b"][-1],n,it);seg.append(ret)
        v,r2=align_window(self.windows[2],.33,ret["rho"][-1],ret["b"][-1],0*n,n,it,
                          None if hold is None else hold["windows"][1])
        seg.append(v);cost.append(r2)
        t=self.windows[3];span=t[-1]-t[0];g,gp,_=ramp((t-t[0])/span)
        empty=np.zeros((len(t),len(n)))
        last=solve_segment(t,.33*(1-g),-.33*gp/span,empty,empty,v["rho"][-1],v["b"][-1],n,it)
        seg.append(last)
        keys=("t","rho","eta","etap","m","a0","a","b","y","V","Vp")
        out={k:np.concatenate([s0[k] if j==0 else s0[k][1:] for j,s0 in enumerate(seg)],axis=0) for k in keys}
        t=out["t"];eta=out["eta"];a=out["a"];a0=out["a0"];out["x"]=cum(eta,t)
        xx=out["x"];rr=A*np.exp(xx)
        plus=a0+a[:,n%2==0].sum(axis=1);minus=a[:,n%2==1].sum(axis=1)
        pe=right(plus,t);po=right(minus,t)
        even=-pe[0];odd=-po[0]
        target=B-A*np.exp(-1j*theta)
        # A genuine residual flat interval is used if there is space. Both
        # radial rays then move on the outer plane with unit cosine.
        spare=L-xx[-1]
        padding=(B-rr[-1]) if spare>0 else 0.
        chord=np.trapz(rr*np.cos(pe)*np.exp(1j*po),t)+padding-target
        out["facts"]=dict(rho_end=float(out["rho"][-1]),rho_min=float(out["rho"].min()),eta_min=float(eta.min()),
              angular_rim=float(np.max(abs(out["b"][-1]))),even_angle=float(even),odd_angle=float(odd),
              tilt=float(even+odd),two_spokes=[float(chord.real),float(chord.imag)],flat_log_budget=float(spare),
              consistency=cost,picard=float(max(s0["iteration_error"] for s0 in seg)),
              core_exit_B=float(np.linalg.norm(u["b"][-1])),core_exit_rho=float(u["rho"][-1]),
              pulse_fee=[float(v0[4]) for v0 in pack],pulse_angles=[float(v0[3]) for v0 in pack])
        settings.update(windows=[r["A"],r2["A"]],template_rho=float(s["rho"][-1]))
        out["settings"]=settings
        out["segments"]=seg;out["pulses"]=pack
        return out


def right(v,t):
    return -cum(v[::-1],-t[::-1])[::-1]
