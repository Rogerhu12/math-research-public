"""Closed bent spheres with fixed round polar neighborhoods, area, pole distance and total positive curvature."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.spatial import cKDTree

N = 8
EPS = .001
EDGE = .035
PATCH = .045
Q = np.pi/2 + EPS/2
TH0, TH1 = 1., 4.4
FREQ = [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(4,0,0),(1,1,0),(2,1,1),(3,1,0),(1,2,0),(2,2,1),(3,2,0)]
GFREQ = [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(1,1,0),(2,1,1),(1,2,0)]
NC = 3*3*len(FREQ)
NG = 3*len(GFREQ)

def step(x):
    x=np.clip(x,0.,1.)
    return x**3*(10+x*(-15+6*x))

def density(x,e):
    return step(x/e)*step((1-x)/e)/(1-e)

def cdf(x,e):
    x=np.clip(x,0.,1.)
    y=np.minimum(x,1-x)/e
    prim=e*(2.5*y**4-3*y**5+y**6)
    val=np.where(y<1,prim,np.minimum(x,1-x)-e/2)/(1-e)
    return np.where(x<=.5,val,1-val)

def cap_data(q,a):
    angle=np.where(q<EPS,q*q/(2*EPS),q-EPS/2)
    w=step((q-(Q-2*PATCH))/PATCH)
    return angle,a+(1-a)*w,np.minimum(q/EPS,1.)

def integrate(fun,pieces,y):
    """Piecewise smooth antiderivative, with actual breakpoints retained on the inverse grid."""
    pieces=np.unique(pieces)
    sol=[]
    for lo,hi in zip(pieces,pieces[1:]):
        rr=solve_ivp(fun,(lo,hi),y,method="DOP853",rtol=2e-12,atol=3e-14,dense_output=True)
        if not rr.success:
            raise RuntimeError(rr.message)
        sol.append(rr.sol)
        y=rr.y[:,-1]
    def value(x):
        x=np.atleast_1d(x)
        idx=np.clip(np.searchsorted(pieces,x,side="right")-1,0,len(sol)-1)
        yy=np.empty((len(x),len(y)))
        for j in np.unique(idx):
            use=idx==j
            yy[use]=sol[j](x[use]).T
        return yy
    return y,value

def cap(a):
    def ode(q,y):
        ang,h,_=cap_data(q,a)
        return [h,h*np.sin(ang),h*np.cos(ang),y[1]*h]
    v,ev=integrate(ode,[0,EPS,Q-2*PATCH,Q-PATCH,Q],[0.]*4)
    c,A,d,Ineg=v
    return c,A,d,A*c-Ineg,ev

def wave_angle(x,delta):
    y=np.clip(x,0,1)*4*N
    j=np.minimum(np.floor(y).astype(int),4*N-1)
    v=y-j
    b=np.take([0,1,0,-1],j%4)
    sign=np.take([1,-1,-1,1],j%4)
    return delta*(b+sign*cdf(v,EDGE)),delta*sign*4*N*density(v,EDGE)

class Profile:
    def __init__(self,t):
        self.t=t
        self.th=th=TH0+(TH1-TH0)*t
        self.delta=np.arcsin((TH1-th+.1)/(4*np.pi*N))
        self.width=W=.035+4.25*N*self.delta/1.32
        def ode(x,y):
            ang,_=wave_angle(x,self.delta)
            return [W*np.cos(ang),-W*np.sin(ang),W*y[1]]
        breaks=np.unique(np.concatenate([(j+np.array([0,EDGE,1-EDGE,1]))/(4*N) for j in range(4*N)]))
        self.wend,self.wave=integrate(ode,breaks,[0.]*3)
        assert abs(self.wend[1])<1.e-10
        def enclosed(a):
            c,A,d,I,_=cap(a)
            return A*(S-2*c+A*th)+2*I+2*self.wend[2]
        if t==0 and 'TARGET' not in globals():
            self.target=enclosed(1.)
            a=1.
        else:
            a=brentq(lambda a:enclosed(a)-TARGET,.55,1.15,xtol=3e-14)
        self.a=a
        self.c,self.A,self.d,self.I,self.cap=cap(a)
        self.L=L=S-2*(self.c+W)
        assert L>0
        self.area=enclosed(a)
        self.curvpos=4*np.pi+2*th+8*np.pi*N*np.sin(self.delta)
        def spine(x,y):
            b=th*(cdf(x,EPS)-.5)
            return [L*np.cos(b),L*np.sin(b)]
        self.cend,self.spine=integrate(spine,[0,EPS,1-EPS,1],[0.]*2)
        self.rho_check=self.L*(1-EPS)/th
    def rows(self,s):
        # Six jets use axial arclength s from the left fixed-material pole.
        arr=[]
        for v in np.asarray(s):
            W=self.width; A=self.A
            sg=-1 if v<S/2 else 1
            m=min(v,S-v)
            if m>=self.c+W:
                x=np.clip((v-self.c-W)/self.L,0,1)
                b=self.th*(cdf(x,EPS)-.5)
                bp=self.th*density(x,EPS)/self.L
                if EPS<x<1-EPS:
                    bpp=0.
                else:
                    y=min(x,1-x)/EPS
                    bpp=self.th*(1 if x<.5 else -1)*30*y*y*(1-y)**2/(EPS*(1-EPS)*self.L**2)
                v0=self.spine(x)[0]-self.cend/2
                C=v0+A*np.array([np.sin(b),1-np.cos(b)])
                arr.append((C,b,bp,bpp,A,0.,0.,1,0.,0.))
                continue
            b=sg*self.th/2
            C=sg*self.cend/2+A*np.array([np.sin(b),1-np.cos(b)])
            T=np.array([np.cos(b),np.sin(b)])
            if m>=self.c:
                xx=np.clip((self.c+W-m)/W,0,1)
                Z,dr,_=self.wave(xx)[0]
                angle,om=wave_angle(xx,self.delta)
                omega=om/W;r=A+dr
            else:
                ell=np.clip(self.c-m,0,self.c)
                if ell<2.e-14:
                    q=0.
                elif self.c-ell<2.e-14:
                    q=Q
                else:
                    q=brentq(lambda z:self.cap(z)[0,0]-ell,0,Q,xtol=3.e-14)
                val=self.cap(q)[0]
                angle,h,om=cap_data(q,self.a)
                omega=om/h
                Z=self.wend[0]+val[2]
                r=A-val[1]
            C=C+sg*Z*T
            # s runs toward the right while the exterior variable increases toward either pole.
            arr.append((C,b,0.,0.,r,-sg*np.sin(angle),-omega*np.cos(angle),np.cos(angle),
                        -sg*omega*np.sin(angle),1.))
        return arr

def base(p,s,q):
    su,idx=np.unique(s,return_inverse=True)
    r=p.rows(su)
    C=np.array([it[0] for it in r])[idx]
    b,bp,bpp,A,As,Ass,cx,cxx,flag=np.array([it[1:] for it in r])[idx].T
    T=np.array([np.cos(b),0*b,np.sin(b)]).T
    B=np.array([-np.sin(b),0*b,np.cos(b)]).T
    ey=np.array([0.,1.,0.])
    cq,sq=np.cos(q),np.sin(q)
    U=cq[:,None]*B+sq[:,None]*ey
    V=-sq[:,None]*B+cq[:,None]*ey
    d=np.column_stack([C[:,0],0*b,C[:,1]])
    f=cx+(1-cq)*A*bp
    fs=cxx+(1-cq)*A*bpp
    J=lambda w:w[:,None]
    return [d+J(A)*U,J(f)*T+J(As)*U,J(A)*V,
            J(fs)*T+J(f*bp)*B+J(Ass)*U,J(A*sq*bp)*T+J(As)*V,-J(A)*U]

def trig(theta,sw):
    return np.where(sw,np.sin(theta),np.cos(theta)),np.where(sw,np.cos(theta),-np.sin(theta))

class Frame:
    def __init__(self,p,s,q,ends):
        s,q=np.broadcast_arrays(s,q);self.s=s=s.ravel();q=q.ravel()
        self.t=p.t
        self.original=base(p,s,q)
        ref=[base(j,s,q) for j in ends]
        self.ss=sum(np.sum(a[1]**2,axis=1) for a in ref)/2
        self.qq=sum(np.sum(a[2]**2,axis=1) for a in ref)/2
        # All physical changes vanish on identical open spherical pole neighborhoods.
        lo=.12; length=S-2*lo
        y=np.clip((s-lo)*np.pi/length,0,np.pi)
        k0=np.pi/length
        si,co=np.sin(y),np.cos(y)
        gate=si**4
        gs=4*k0*si**3*co
        gss=4*k0**2*(3*si**2*co**2-si**4)
        gss[(s<=lo)|(s>=S-lo)]=0.
        coeff=np.array(FREQ);k=coeff[:,0]*np.pi/S;n=coeff[:,1]
        h,hp=trig(s[:,None]*k+q[:,None]*n,coeff[:,2])
        h1=gs[:,None]*h+gate[:,None]*hp*k
        h2=gss[:,None]*h+2*gs[:,None]*hp*k-gate[:,None]*h*k*k
        tmp=np.array([1.,2*p.t-1,4*p.t*(1-p.t)])
        self.B=[(v[:,None,:]*tmp[None,:,None]).reshape(len(s),-1) for v in [
            gate[:,None]*h,h1,gate[:,None]*hp*n,h2,
            (gs[:,None]*hp-gate[:,None]*h*k)*n,-gate[:,None]*h*n*n]]
        g=np.array(GFREQ)
        self.gb=gate[:,None]*trig(s[:,None]*np.pi/S*g[:,0]+q[:,None]*g[:,1],g[:,2])[0]
    def jets(self,c):
        return [x+b@c[:NC].reshape(-1,3) for x,b in zip(self.original,self.B)]
    def values(self,c):
        x,a,b,aa,ab,bb=self.jets(c)
        D=lambda p,q:np.einsum('ij,ij->i',p,q)
        area=np.cross(a,b)
        n=area/np.maximum(np.linalg.norm(area,axis=1)[:,None],1.e-14)
        ds,dq=self.ss,self.qq
        root=np.sqrt(ds*dq)
        I=np.array([D(a,a)/ds,D(a,b)/root,D(b,b)/dq]).T
        II=np.array([D(n,aa)/ds,D(n,ab)/root,D(n,bb)/dq]).T
        g=self.gb@c[NC:].reshape(-1,3)+[1.,0.,1.]
        return x,n,I,II,g

def eigen(A,G):
    a,b,c=A.T;f,g,h=G.T
    det=np.maximum(f*h-g*g,1e-16)
    mu=(a*h+c*f-2*b*g)/(2*det)
    rad=np.sqrt(np.maximum(0.,mu**2-(a*c-b*b)/det))
    return mu-rad,mu+rad

def make_frame(p,dims,ends,fine):
    ns,nq,shift=dims
    s=(np.arange(ns)+shift)*S/ns
    # Interior rate peaks of each finite bend, seam and true fixed polar patch.
    sides=[.0001,.021,.047,p.c,p.c+p.width,p.c+p.width+EPS*p.L]
    phases=[.017,.125,.247] if fine else [.125]
    for j in range(4*N):
        sides.extend(p.c+p.width*(j+v)/(4*N) for v in phases)
    grid=np.unique(np.clip(np.r_[s,sides,S-np.array(sides)],1e-7,S-1e-7))
    q=(np.arange(nq)+.71*shift)*2*np.pi/nq
    return Frame(p,grid[:,None],q[None,:],ends)

def physical(frames,c,radius,prof):
    out=[]
    for f in frames:
        x,n,I,II,g=f.values(c)
        lo,hi=eigen(I,g);kl,kh=eigen(II,I)
        tree=cKDTree(x)
        h=[]
        for sign in [-1,1]:
            vals,ii=tree.query(x+sign*radius*n,k=2)
            d=np.where(ii[:,0]==np.arange(len(x)),vals[:,1],vals[:,0])
            h.append(float(radius-d.min()))
        far=np.linspace(0,len(x)-1,150,dtype=int)
        dia=max(np.linalg.norm(x-x[i],axis=1).max() for i in far)
        out.append(dict(t=f.t,n=len(x),g=float(np.maximum(hi-1,1-lo).max()),lo=float(lo.min()),
            curvature=float(np.maximum(abs(kl),abs(kh)).max()),ball=h,diameter_lower=float(dia),
            weighted_rms=float(np.sqrt(np.mean((I-g)**2)))))
    return dict(g=max(r['g'] for r in out),lo=min(r['lo'] for r in out),
        k=max(r['curvature'] for r in out),ball=max(max(r['ball']) for r in out),frames=out)

def details(p):
    poles=base(p,np.array([0.,S]),np.zeros(2))[0]
    return dict(t=p.t,a=p.a,tube_radius=p.A,center_inner_length=p.L,stem_width=p.width,
        pole_length=S,pole_chord=float(np.linalg.norm(poles[0]-poles[1])),total_area_normalized=p.area,
        positive_gauss_mass=p.curvpos,cap_pole_K=1.,cap_meridian=p.c,moving_angle=p.delta,
        inner_bend_radius_lower=p.rho_check)

def residual(frames,coeff,jets,curvweight):
    rows=[]
    for f,ix,orig in jets:
        x,n,I,II,G=f.values(coeff)
        err=(I-G)[ix].copy();err[:,1]*=np.sqrt(2)
        rows.extend((err.ravel(),curvweight*(II[ix]-orig).ravel()))
    return np.concatenate(rows)

def main():
    global S,TARGET
    S=4+2*cap(1.)[0]
    p0=Profile(0.)
    TARGET=p0.target
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    profiles={v:Profile(v) for v in cfg['times']}
    ends=[profiles[0.],profiles[1.]]
    profiles_data=[details(p) for p in profiles.values()]
    print('POLE_AREA_CURVATURE',json.dumps(profiles_data),flush=True)
    c=np.zeros(NC+NG)
    frames=[make_frame(profiles[t],cfg['work'],ends,False) for t in cfg['train']]
    radius=cfg['radius']
    initial=physical(frames,c,radius,profiles)
    print('FAMILY INITIAL', {k:v for k,v in initial.items() if k!='frames'},flush=True)
    refs=[f.values(c)[3] for f in frames]
    allsteps=[]
    for lid,filter_ in cfg['stages']:
        top=[]
        for f,ref in zip(frames,refs):
            _,_,I,II,g=f.values(c);lo,hi=eigen(I,g)
            score=np.maximum(hi-1,1-lo)
            ix=np.unique(np.concatenate([np.r_[grp[np.argsort(score[grp])[-4:]],grp[::max(1,len(grp)//4)]]
                for grp in np.array_split(np.arange(len(score)),14)]))
            top.append((f,ix,ref[ix]))
        r0=residual(frames,c,top,filter_)
        J=np.empty((len(r0),len(c)))
        for j in range(len(c)):
            cp=c.copy();cp[j]+=1e-5
            J[:,j]=(residual(frames,cp,top,filter_)-r0)/1e-5
        ridge=np.r_[np.tile(np.repeat(1+np.sum(np.array(FREQ)[:,:2]**2,axis=1),3),3)*1.3,np.full(NG,5.)]
        di=np.linalg.solve(J.T@J+np.diag(ridge**2),-J.T@r0)
        di*=min(1.,lid/max(np.abs(di).max(),1e-9))
        old=physical(frames,c,radius,profiles)
        score=lambda p:p['g']+4*max(0,radius*p['k']-.97)+24*max(0,p['ball']-1e-5)
        trials=[];eligible=[]
        for scale in (1.,.62,.36,.18,.08,.03):
            chk=physical(frames,c+scale*di,radius,profiles)
            trials.append(dict(amp=scale,**{k:v for k,v in chk.items() if k!='frames'}))
            if score(chk)<score(old)-1e-6 and chk['lo']>.12:
                eligible.append((score(chk),scale))
        amp=min(eligible)[1] if eligible else 0.
        allsteps.append(dict(accepted=amp,trials=trials))
        print('DIRECTION',len(allsteps),amp,json.dumps(trials),flush=True)
        if not eligible:
            break
        c+=amp*di
    held=[]
    for ds in cfg['held']:
        many=[make_frame(profiles[t],ds,ends,True) for t in cfg['times']]
        rpt=physical(many,c,radius,profiles);held.append(rpt)
        print('HELD',ds,{k:v for k,v in rpt.items() if k!='frames'},flush=True)
    np.savez_compressed(out/'open_spine_whole_family.npz',coeff=c,frequencies=np.array(FREQ),metric=np.array(GFREQ),
        times=cfg['times'],reference_S=S,reference_area_normalized=TARGET,
        pole_rows=base(ends[0],np.array([0.,S]),np.zeros(2))[0],pole_rows_end=base(ends[1],np.array([0.,S]),np.zeros(2))[0])
    summ=dict(profiles=profiles_data,sphere_arclength=S,normalized_area=TARGET,initial=initial,steps=allsteps,held=held,
        radius=radius,controls=len(c),known_global_invariants='seed only; the selected finite Cartesian changes need independent intrinsic evaluation')
    (out/'summary.json').write_text(json.dumps(summ,indent=2)+'\n')
    print('SCIENCE COMPLETE',flush=True)

if __name__=='__main__':
    main()
