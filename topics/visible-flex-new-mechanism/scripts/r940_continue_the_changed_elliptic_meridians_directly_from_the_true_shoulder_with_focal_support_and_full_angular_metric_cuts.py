"""Continue an accepted nonconvex physical annulus and attach it directly to the common shoulder."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Ellipse,J,jvars,step,Developed
from r940_deform_two_complete_meridians_and_the_whole_nonplanar_annulus_between_an_elliptic_waist_and_a_round_pole import nearworld

class ShoulderEnd:
    def __init__(self,E,G):
        self.G=G;self.E=E;self.l=.08
        n=len(G.u);d=G.get(np.full(n,self.l),G.u)[:,[0,1,3]]
        self.modes=np.fft.rfft(d,axis=0)/n
        self.k=np.arange(len(self.modes));self.mu=np.full(len(self.k),2.);self.mu[[0,-1]]=1.
    def field(self,u,vs):
        # Angular differentiation uses one and the same endpoint Fourier polynomial.
        uz=np.outer(u,self.k)
        raw=[]
        for n in (0,1,2):
            v=((np.exp(1j*uz)*(1j*self.k)**n*self.mu)@self.modes.reshape(len(self.k),-1)).real.reshape(len(u),3,3)
            if n==0:v[:,0,1]-=.08
            v[:,1]*=vs;v[:,2]*=vs**2
            raw.append(v)
        return raw
    def hard(self):
        e=self.E
        u=np.linspace(0,np.pi/2,101);l=np.linspace(0.,self.l,25)
        U,L=np.meshgrid(u,l);U=U.ravel();L=L.ravel()
        X,T,N,rho=e.waist(U);w=self.G.get(L,U)
        w[:,0]+=X;w[:,0,1]+=.40+L;w[:,1,1]+=1.;w[:,2]+=e.R*T
        w[:,5]+=e.R*e.R*N/rho[:,None]
        return w

def radial_bas(s,count):
    knots=np.r_[[0.]*4,np.arange(1,count+4)/(count+4),[1.]*4]
    b=BSpline(knots,np.eye(len(knots)-4),3)
    return [b(s,nu=j)[:,3:-3] for j in range(3)]

class Bank:
    def __init__(self,E,S,P,s,u,cnt,nmode):
        nr,nu=len(s),len(u);self.s=s;self.u=u;self.n=nr*nu
        A,B=np.meshgrid(s,u,indexing='ij');a,b=A.ravel(),B.ravel()
        w=nearworld(E,a,b,P)
        R,U=jvars(s,np.zeros(nr));zero=np.zeros(nu)
        chi=1-step(R,0.,.39)
        end=S.field(u,P[21]*10.)
        for j,h in enumerate((chi,R*chi,.5*R**2*chi)):
            f,fr,frr=h.q[0],h.q[1],h.q[3]
            for m,(rad,ang) in enumerate(((f,0),(fr,0),(f,1),(frr,0),(fr,1),(f,2))):
                w[:,m]+=(rad[:,None,None]*end[ang][None,:,j,:]).reshape(-1,3)
        self.w=w.reshape(nr,nu,6,3)
        br=radial_bas(s,cnt);self.cols=[]
        for j in range(br[0].shape[1]):
            for axis in range(3):
                for m in range(nmode):
                    k=2*m if axis==1 else 2*m+1
                    if axis==2:
                        trig=[np.sin(k*u),k*np.cos(k*u),-k*k*np.sin(k*u)]
                    else:trig=[np.cos(k*u),-k*np.sin(k*u),-k*k*np.cos(k*u)]
                    col=np.stack([br[dr][:,j,None]*trig[du][None,:] for dr,du in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=-1)
                    self.cols.append((axis,col))
        self.wgt=np.empty(nu);self.wgt[0]=(u[1]-u[0])/2;self.wgt[-1]=(u[-1]-u[-2])/2
        self.wgt[1:-1]=(u[2:]-u[:-2])/2;self.wgt/=u[-1]-u[0]
    def eval(self,v):
        w=self.w.copy()
        for f,(axis,col) in zip(v,self.cols):
            if f:w[:,:,:,axis]+=f*col
        return w

def surfaces(w,D,A):
    X,R,U,RR,RU,UU=np.moveaxis(w,-2,0)
    N=np.cross(R,U);ar=np.linalg.norm(N,axis=-1);N/=np.maximum(ar,1e-18)[...,None]
    g00=(R*R).sum(-1);g11=(U*U).sum(-1);g01=(R*U).sum(-1)
    e,f,g=[(N*z).sum(-1) for z in (RR,RU,UU)]
    tr=(e*g11+g*g00-2*f*g01)/np.maximum(ar**2,1.e-15)
    det=(e*g-f*f)/np.maximum(ar**2,1.e-15)
    d=.5*np.sqrt(np.maximum(0,tr*tr-4*det));r=D/10
    plus=r*(.5*tr+d);minus=-r*(.5*tr-d)
    support=N*(X-r*N)
    return plus,minus,2*np.linalg.norm(X,axis=-1)/D,support@A,ar,g00,g01,g11,support

def scores(w,B,D,A,hard):
    po,ne,rad,sup,area,g0,g1,g2,sc=surfaces(w,D,A)
    ga=g0@B.wgt;gc=g2@B.wgt
    a=g0/ga[:,None];c=g2/gc[:,None];b=g1/np.sqrt(ga*gc)[:,None]
    tr=.5*(a+c)-1;dd=np.sqrt((.5*(a-c))**2+b*b)
    ph,nh,dh,sh,ah,_,_,_,_=surfaces(hard,D,A)
    m=0.5*np.sum(np.diff(B.s)[:,None]*(np.sqrt(g0[1:,[0,-1]])+np.sqrt(g0[:-1,[0,-1]])),axis=0)
    # Both fixed hard meridian pieces and the round polar radii must be added outside this quadrature.
    return [np.r_[po.ravel(),ph]- .985,np.r_[ne.ravel(),nh]-.985,
         np.r_[rad.ravel(),dh]-.999, .025-np.r_[sup.ravel(),sh],
         (tr+dd).ravel(),(-tr+dd).ravel(),np.array([m[0]-m[1],m[1]-m[0]])],armin(area)

def armin(a):return float(a.min())

def bestA(w,hard,D):
    b=surfaces(np.concatenate((w.reshape(-1,6,3),hard)),D,np.ones(3))[-1]
    fit=linprog([0,0,0,-1],A_ub=np.c_[-b,np.ones(len(b))],b_ub=np.zeros(len(b)),
         A_eq=[[1,1,1,0]],b_eq=[3],bounds=[(.04,2.92)]*3+[(None,None)],method='highs')
    if not fit.success:raise ValueError(fit.message)
    return fit.x[:3]

def summary(arr):
    return [float(x.max()) for x in arr]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());d=np.load(sys.argv[2]);old=np.load(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True)
    E=Ellipse(d['shape']);S=ShoulderEnd(E,Developed(d['meridian_arclength'],d['angle'],d['position_radial_jet']))
    P=old['coefficients'];hard=S.hard();cnt=cfg['radial_count'];nmode=cfg['angle_modes']
    # Trapezoidal angular weights integrate one fixed ordinary comparison matrix per latitude.
    b=Bank(E,S,P,np.linspace(0.,1.,57),np.linspace(0,np.pi/2,39),cnt,nmode)
    fine=Bank(E,S,P,np.unique(np.r_[np.linspace(0,1,102),(.341+np.arange(98))/98]),
              np.unique(np.r_[0,np.pi/2,(.227+np.arange(59))*np.pi/118]),cnt,nmode)
    x=np.zeros(len(b.cols));w=b.eval(x);D=float(cfg['initial_D'])
    A=bestA(w,hard,D);records=[]
    def save(i,factor,reason):
        global_measures=[]
        for name,bank in [('fitting',b),('independent',fine)]:
            wf=bank.eval(x);v,ar=scores(wf,bank,D,A,hard);z=summary(v)
            global_measures.append(dict(bank=name,focal=max(z[0],z[1])+.985,point_D=(z[2]+.999)*D,
                    support=.025-z[3],gram=max(z[4],z[5]),axial_length_difference=z[6],area_min=ar))
        rec=dict(new_steps=i,accepted_factor=factor,reason=reason,d=D,A=A.tolist(),data=global_measures)
        records.append(rec);print('TRUE_SHOULDER_NONCONVEX_COMPLETE_WORLD',json.dumps(rec),flush=True)
        np.savez_compressed(out/'latest-complete-nonconvex-physical-elliptic-sphere.npz',base_coefficients=P,
              physical_coefficients=x,D=D,A=A,shape=d['shape'],width=d['width'],
              radial_count=cnt,modes=nmode,parameter=fine.s,angle=fine.u,position_six=fine.eval(x))
        (out/'summary.json').write_text(json.dumps(records,indent=2))
    save(0,0.,'restored and connected the new physical boundary')
    hist=0
    for j in range(cfg['iterations']):
        w=b.eval(x);obs,ar=scores(w,b,D,A,hard);peaks=summary(obs)
        # Each shape direction is repriced on all original rows after a linear proposal.
        Id=[]
        for k,item in enumerate(obs):
            n=min(len(item),cfg['rows'] if k!=6 else 2)
            ind=np.argpartition(item,-n)[-n:]
            Id.append(ind)
        val=np.concatenate([z[idx] for z,idx in zip(obs,Id)])
        def compressed(W,d,a):
            o,_=scores(W,b,d,a,hard)
            return np.concatenate([z[idx] for z,idx in zip(o,Id)])
        jac=[];delta=1.e-6
        for ix,(axis,col) in enumerate(b.cols):
            ww=w.copy();ww[:,:,:,axis]+=delta*col
            jac.append((compressed(ww,D,A)-val)/delta)
        for d0,da in [(delta,np.zeros(3)),(0.,np.array([delta,0,-delta])),(0.,np.array([0,delta,-delta]))]:
            jac.append((compressed(w,D+d0,A+da)-val)/delta)
        J=np.stack(jac,axis=1)
        rows=[];rhs=[];start=0
        cost=[12.,2.,1.]
        for k,idx in enumerate(Id):
            n=len(idx);block=np.zeros((n,3));block[:,0 if k<=3 else 1 if k<=5 else 2]=-1.
            rows.append(np.c_[J[start:start+n],block]);rhs.append(-val[start:start+n]);start+=n
        edge=np.zeros(J.shape[1]+3);edge[len(x)+1:len(x)+3]=1
        rows.append(edge[None,:]);rhs.append(np.array([A[2]-.04]))
        bound=[(-.055,.055)]*len(x)+[(max(-.035,9.38-D),min(.035,10.04-D)),
                     (max(-.22,.04-A[0]),.22),(max(-.22,.04-A[1]),.22)]+[(0,None)]*3
        objective=np.r_[np.zeros(J.shape[1]),cost]
        fit=linprog(objective,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bound,method='highs')
        if not fit.success:
            print('ACTUAL_SOLVER_OUTCOME',fit.message,flush=True);break
        dx=fit.x[:len(x)];dd,da,db=fit.x[len(x):len(x)+3]
        def price(pp):return 12*max(0,*pp[:4])+2*max(pp[4:6])+pp[6]
        base=price(peaks);accepted=False
        for fac in .85,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625:
            trial=x+fac*dx;W=b.eval(trial);Di=D+fac*dd;Ai=A+fac*np.array([da,db,-da-db])
            nv,na=scores(W,b,Di,Ai,hard)
            if na<=.08 or price(summary(nv))>=base-1.e-7:continue
            x=trial;D=Di;A=bestA(W,hard,D);hist+=1;accepted=True;save(hist,fac,'physical line search');break
        if not accepted:
            print('NO_ACCEPTED_PHYSICAL_TRIAL',j,peaks,flush=True);break
if __name__=='__main__':main()
