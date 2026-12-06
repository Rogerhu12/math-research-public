"""Continue the actual hard Cauchy data through the original nonradial return.

Read all reference six-jets from the stored complete 0-phase cap. The piecewise
radial interpolation is measured independently at withheld exact stations.
No previous belt development or membrane solve is repeated.
"""
import json,sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.integrate import cumulative_simpson
import belt
import rounding as g
import tilted

class Return:
    def __init__(self,archive,n,cutoff):
        z=np.load(archive)
        native=z['s'];idx=np.arange(n)*len(native)//n
        v=z['y'];keep=np.r_[True,np.diff(v)>1.e-7]&(v>=.30-1e-10)
        v=v[keep];v[0]=.30;v[-1]=1.34
        J=z['jets'][keep][:,idx][:,:,[0,2,1,5,4,3],:]
        self.s=native[idx];self.n=n
        self.wfreq=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n)
        self.filt=np.exp(-(np.arange(n//2+1)/cutoff)**10)
        self.knots=[.30,.34,.94,.98,1.22,1.34];self.splines=[];self.hold=[]
        for a,b in zip(self.knots,self.knots[1:]):
            inp=(v>=a-1.e-10)&(v<=b+1.e-10);vs=v[inp].copy();vs[0]=a;vs[-1]=b
            js=J[inp]
            self.splines.append(make_interp_spline(vs,js,k=min(5,2*((len(vs)-2)//2)+1),axis=0))
            train=np.unique(np.r_[np.arange(0,len(vs),2),len(vs)-1]);test=np.setdiff1d(np.arange(len(vs)),train)
            if len(test):
                low=make_interp_spline(vs[train],js[train],k=min(5,2*((len(train)-2)//2)+1),axis=0)
                self.hold.append(np.max(np.linalg.norm(low(vs[test])-js[test],axis=-1),axis=(0,1)).tolist())
        self.basis=z['jets'][0,idx]
        if len(native)%n:raise ValueError('native clock not divisible by selected angular count')
    ds=g.Reference.ds
    db=g.Reference.db
    @lru_cache(maxsize=600)
    def at(self,t):
        j=np.searchsorted(self.knots[1:-1],t,side='right')
        X,P,Q,PP,PQ,QQ=self.splines[j](t).transpose(1,0,2)
        C=np.cross(P,Q);area=np.linalg.norm(C,axis=1);N=C/area[:,None]
        p=np.cross(Q,N)/area[:,None];q=np.cross(N,P)/area[:,None]
        D=[g.per(b,N) for b in (PP,PQ,QQ)]
        conn=np.stack([[g.per(v,b) for v in (p,q)] for b in (PP,PQ,QQ)])
        return X,P,Q,N,p,q,D,conn,PP,PQ,QQ,area

def shift(a,eta):
    n=len(a);omega=2j*np.pi*np.arange(n//2+1)/belt.PERIOD
    shape=(len(omega),)+(1,)*(a.ndim-1)
    return np.fft.irfft(np.fft.rfft(a,axis=0)*np.exp(eta*omega).reshape(shape),n=n,axis=0)
def start(A,hard,eta):
    z=np.load(hard);idx=np.arange(A.n)*len(z['s'])//A.n
    native=z['jets'][-1][:,[0,2,1,5,4,3],:]
    Y=shift(native,eta)[idx]
    half=shift(native[::2],eta)[np.arange(A.n)*(len(native)//2)//A.n]
    A.shift_error=float(np.max(np.linalg.norm(half-Y,axis=-1)))
    X,P,Q,N,p,q,D,conn,PP,PQ,QQ,area=A.at(.30)
    realN=shift(z['N'][-1],eta)[idx];realP=Y[:,1];realQ=Y[:,2]
    def frame(T,R,N):
        E=T/np.linalg.norm(T,axis=1)[:,None]
        return np.stack([E,np.cross(N,E),N],axis=-1)
    rs=frame(realP,realQ,realN)@np.swapaxes(frame(P,Q,N),-1,-2)
    L=g.per(Y[:,3],realN);M=g.per(Y[:,4],realN)
    return np.column_stack((L-D[0],M-D[1],rs.reshape(-1,9),np.zeros_like(X))),Y

def diag(A,t,state,cut):
    start=.30
    X0,P,Q,N,p,q,D,conn,PP,PQ,QQ,area=A.at(t)
    Xb,Pb,Qb,Nb,pb,qb,D0,c0,ppb,pqb,qqb,ar0=A.at(start)
    R,V,VV,dl,dm,dn=g.rhs(A,t,state,True)
    U=state[:,11:];X=cut[:,0]+U
    inc=U-(X0-Xb)
    Ps=cut[:,1]+P-Pb+A.ds(inc)
    Pss=cut[:,3]+PP-ppb+A.ds(inc,2)
    Pst=cut[:,4]+PQ-pqb+A.ds(V-cut[:,2]-(Q-Qb))
    C=np.cross(Ps,V);aj=np.linalg.norm(C,axis=1);NH=C/aj[:,None]
    p11=g.per(Ps,Ps);q11=g.per(V,V);pq=g.per(Ps,V)
    pbase=np.linalg.norm(P,axis=1)
    e=Ps/pbase[:,None];f=(V-g.per(Q,P/pbase[:,None])[:,None]*e)/(area/pbase)[:,None]
    aa=g.per(e,e)-1;bb=g.per(f,f)-1;ab=g.per(e,f)
    spec=abs((aa+bb)/2)+np.hypot((aa-bb)/2,ab)
    l=g.per(Pss,NH);m=g.per(Pst,NH);c=g.per(VV,NH)
    H=(l*q11+c*p11-2*m*pq)/(2*aj*aj);K=(l*c-m*m)/(aj*aj)
    kabs=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    report=dict(v=t,gram=float(max(spec)),max_k=float(max(kabs)),min_area_ratio=float(min(aj/area)),
        edge_derivative=float(np.max(np.linalg.norm(Ps-g.mat(R,P),axis=1))),frame_error=float(np.max(abs(R@np.swapaxes(R,-1,-2)-np.eye(3)))),
        actual_K=[float(min(K)),float(max(K))],reference_K=[float(min((D[0]*D[2]-D[1]**2)/area**2)),float(max((D[0]*D[2]-D[1]**2)/area**2))])
    return report,np.stack([X,Ps,V,Pss,Pst,VV],axis=1),NH

def planar(s,phase,eta):
    from side import Side
    f=Side(phase);x=(s+eta)%belt.PERIOD;t=np.interp(x,f.seed,f.grid)
    for _ in range(4):
        rho=1+22*((1-phase)*np.cos(t)**64+phase*np.sin(t)**64)
        t-=(f.clock(t)-x)/rho
    co=np.cos(t);si=np.sin(t);H=np.stack((co,0*co,si),axis=1);E=np.stack((-si,0*co,co),axis=1)
    X=belt.MEAN_RADIUS*si
    Z=-((1-phase)*f.halfz+phase*f.halfx)+belt.MEAN_RADIUS*(1-co)
    for m,c in zip(belt.ORDER,f.cf):
        X+=c/2*(np.sin((m-1)*t)/(m-1)+np.sin((m+1)*t)/(m+1))
        Z+=c/2*((1-np.cos((1-m)*t))/(1-m)+(1-np.cos((1+m)*t))/(1+m))
    Y=np.stack([X,0*co,Z],axis=1)
    rho=1+22*((1-phase)*co**64+phase*si**64)
    rp=22*64*(-(1-phase)*co**63*si+phase*si**63*co)
    rpp=22*64*((1-phase)*(63*co**62*si**2-co**64)+phase*(63*si**62*co**2-si**64))
    return [Y,H,E/rho[:,None],-H/rho[:,None]**2-E*(rp/rho**3)[:,None],
            3*H*(rp/rho**4)[:,None]+E*(-1/rho**3-rpp/rho**4+3*rp**2/rho**5)[:,None]]
def natural(A,X,phase,mode,eta):
    n=A.n;m=n*4
    s=np.arange(m)*belt.PERIOD/m
    base=planar(s,phase,eta)
    delta=X-base[0][::4];h=np.arange(n//2+1)
    co=np.fft.rfft(delta,axis=0)*np.exp(-(h/mode)**10)[:,None]
    raw=[base[p]+np.fft.irfft(co*(2j*np.pi*h/belt.PERIOD)[:,None]**p,n=m,axis=0)*m/n for p in range(5)]
    pos,a,b,c,dd=raw;speed=np.linalg.norm(a,axis=1);cross=np.cross(a,b);ar=np.linalg.norm(cross,axis=1)
    scale=1/np.mean(speed);T=a/speed[:,None];B=-cross/ar[:,None];N=np.cross(T,B)
    q=-speed**3*g.per(cross,c)/ar**3
    qs=(-speed**3*g.per(cross,dd)/ar**3+q*(3*g.per(a,b)/speed**2-
         3*g.per(cross,np.cross(a,c))/ar**2))/(scale*speed)
    k=ar/speed**3/scale
    sigma=cumulative_simpson(np.r_[speed,speed[0]],dx=belt.PERIOD/m,initial=0)
    sigma*=belt.PERIOD/sigma[-1]
    mean=np.mean(pos,axis=0);pos=mean+scale*(pos-mean)
    def period(u,s0,f):return np.interp(u%belt.PERIOD,s0,np.r_[f,f[0]])
    aligned=np.stack([period(A.s,sigma,pos[:,j]) for j in range(3)],axis=1)
    cut=tilted.Cap(0,m).width().z[0];sm=np.r_[s,belt.PERIOD]
    W=np.max(cut);rul=B+q[:,None]*T
    v=np.linspace(0,W,41)[:,None];station=(sigma[None,:-1]+v*q)%belt.PERIOD
    good=v<=period(station,sm,cut)+1e-12
    jac=1+v*qs;Jmin=float(np.min(jac[good]))
    report=dict(scale=float(scale),max_realignment=float(np.max(np.linalg.norm(aligned-X,axis=1))),
        curvature_range=[float(min(k)),float(max(k))],max_torsion_ratio=float(max(abs(q))),
        torsion_ratio_derivative=[float(min(qs)),float(max(qs))],actual_width_sampled_J_lower=Jmin,
        whole_width_conservative_J_lower=float(min(1+W*np.minimum(0,qs))))
    allside=pos[None]+v[:,:,None]*rul[None]
    if min(1+W*np.minimum(0,qs))>0:
        corners=[]
        for j in (0,m//2):
            v0=cut[j];clock=sigma+v0*np.r_[q,q[0]];goal=clock[0]+(s[j]-clock[0])%belt.PERIOD
            corners.append([np.interp(goal,clock,np.r_[xyz,xyz[0]]) for xyz in (pos+v0*rul).T])
        report['outer_weak_chord']=float(np.linalg.norm(np.subtract(*corners)))
        report['outer_chord_minus_true_old_path_upper']=report['outer_weak_chord']-3.827
        report['sampled_side_peak']=float(np.max(((1+q*q)*k/jac)[good]))
    return report,np.c_[pos,T,N,B,speed,k,q,qs],sigma,allside,good
def run(phase,n,modes,steps,index):
    n=int(n);modes=int(modes);steps=int(steps);phase=float(phase)
    A=Return('retained/d180-phase0-whole-upper.npz',n,modes)
    eta=.32*phase/.95
    state,cut=start(A,f'retained/d180-phase{index}-negative-belt.npz',eta)
    out=Path('out');out.mkdir(exist_ok=True)
    rows=[];hist={};stop='full return';natural_stats={}
    goals=np.unique(np.r_[np.linspace(.30,1.34,steps+1),.34,.94,.98,1.22]);steps=len(goals)-1
    for j,t in enumerate(goals):
        t=float(t)
        try:
            if j%max(1,steps//24)==0 or j==steps:
                z,F,N=diag(A,t,state,cut);rows.append(z)
                hist['six_'+str(j)]=F;hist['inward_'+str(j)]=N;hist['state_'+str(j)]=state.copy()
                if not np.isfinite(z['max_k']):raise ArithmeticError('singular actual frame')
            if j==steps:
                for cutoff in [modes,max(8,2*modes//3)]:
                    z,edge,clock,space,mask=natural(A,F[:,0],phase,cutoff,eta)
                    hist['side_'+str(cutoff)]=space;hist['mask_'+str(cutoff)]=mask
                    hist['natural_'+str(cutoff)]=edge;hist['clock_'+str(cutoff)]=clock;natural_stats[cutoff]=z
                break
            h=goals[j+1]-t;b=t+h/2;d=float(goals[j+1])
            k1=g.rhs(A,t,state);k2=g.rhs(A,b,state+h*k1/2)
            k3=g.rhs(A,b,state+h*k2/2);k4=g.rhs(A,d,state+h*k3)
            state=state+h/6*(k1+2*k2+2*k3+k4)
            if not np.all(np.isfinite(state)):raise ArithmeticError('nonfinite state')
        except ArithmeticError as err:
            stop=str(err);break
    report=dict(phase=phase,n=n,modes=modes,steps=steps,last=j,stop=stop,
        material_shift=eta,angular_shift_refinement=A.shift_error,held_reference_jet_interpolation=A.hold,diagnostics=rows,natural=natural_stats)
    np.savez_compressed(out/'one-frozen-return-with-actual-edge-and-shape.npz',s=A.s,**hist)
    (out/'return-and-natural-side-status.json').write_text(json.dumps(report,indent=2))
    print('RETURN_READBACK',json.dumps(dict(phase=phase,n=n,last=j,stop=stop,held=A.hold,
        initial=rows[0],mid=rows[len(rows)//2],end=rows[-1],natural=natural_stats)),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
