"""Evaluate missing seventh load, then develop and close finite-phase world disks."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from r940_change_the_whole_positive_darboux_disk_with_higher_boundary_modes_and_shoot_its_actual_material_reflection_trace import Corrected
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk,Shoot,transport,action


def formal(cap,q,knot,sub):
    a=cap.a;R=2*a*(1-a*a)/cap.B;h=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
    cs=[np.zeros(len(cap.b.ids))];loads=[];heights=[];errs=[];resps=[]
    for j in range(1,8):
        c,k,m,er=cap.particular(j,cs);ls=np.arange(2*j,2,-4,dtype=np.int64)
        ls=ls[ls<=12];A=np.zeros((j+1,2*j+1));B=np.zeros_like(A)
        for s in range(1,j+1):
            for l in range(-s,s+1,2):
                A[s,j+l]=np.mean(k[s]*np.cos(2*l*cap.theta))
                B[s,j+l]=-np.mean(m[s]*np.sin(2*l*cap.theta))
        raw=np.array([[cap.hom[n][1],cap.hom[n][2]] for n in ls]).ravel()
        x=transport(np.r_[R,h,A.ravel(),B.ravel(),raw],knot,q,sub,j,ls)
        y=-2*x[2+A.size:2+2*A.size].reshape(B.shape)[j]
        H={};resp={}
        for i,n in enumerate(ls):
            d=x[2+2*A.size+2*i+1];resp[int(n)]=float(d)
            v=-y[j+n//2]/d;c+=v*cap.hom[n][0];H[int(n)]=float(v)
        cs.append(c);heights.append(H);resps.append(resp);errs.append(float(er))
        loads.append(float(y[j+1]) if j%2 else 0.)
    return dict(loads=loads,heights=heights,responses=resps,MA=errs,slope=float(x[1]))


class Metric:
    def __init__(self,a,R,knot,q):
        self.a=a;self.R=R;self.B=2*a*(1-a*a)/R
        self.starts=[0.];self.segments=[]
        last=np.array([R,(1-3*a*a)/(2*a*np.sqrt(1-2*a*a)),0.])
        for i in range(len(q)-1):
            lo,hi=knot[i:i+2];x0,x1=q[i:i+2]
            def deriv(x,y):
                v=x0+(x1-x0)*(x-lo)/(hi-lo)
                return [y[1],v*y[0],np.hypot(1.,y[1])]
            sol=solve_ivp(deriv,(lo,hi),last,method='DOP853',rtol=4e-14,atol=2e-14,dense_output=True)
            xx=np.linspace(lo,hi,257);f,h,v=sol.sol(xx)
            self.segments.append((CubicHermiteSpline(v,xx,1/np.hypot(1,h)),sol.sol,lo,hi,x0,x1))
            self.starts.append(float(v[-1]));last=sol.y[:,-1]
        self.starts=np.array(self.starts);self.V=self.starts[-1]

    def at(self,v):
        i=np.clip(np.searchsorted(self.starts,v,side='right')-1,0,len(self.segments)-1)
        inv,sol,lo,hi,q0,q1=self.segments[i];x=inv(v);f,h,_=sol(x)
        pot=q0+(q1-q0)*(x-lo)/(hi-lo)
        return f,h/np.hypot(1,h),-pot/(1+h*h)**2


class Whole(Corrected):
    def metric(self,v,c):
        f,jv,K=self.profile.at(v);w=np.ones(self.N)
        return w*f/self.R,w*jv/self.R,w*K


def close_world(dev,t,bwidth):
    S=dev.initial(t);th=dev.theta;step=dev.V/dev.steps
    data=[S.copy()];data_v=np.arange(dev.steps+1)*step
    for i in range(dev.steps):
        j=2*i
        u=dev.rhs(S,dev.met[j]);v1=dev.rhs(S+step*u/2,dev.met[j+1])
        w=dev.rhs(S+step*v1/2,dev.met[j+1]);z=dev.rhs(S+step*w,dev.met[j+2])
        S=S+step*(u+2*v1+2*w+z)/6;data.append(S.copy())
    field=np.array(data);P=field[:,:,2:5];vel=field[:,:,8:11]
    n=(dev.met[-1][2]+S[:,1]**2)/S[:,0];D2=-n[:,None]*S[:,11:14]
    nu=vel[-1].mean(axis=0);nu/=np.linalg.norm(nu)
    center=P[-1].mean(axis=0)
    d0=-((P[-1]-center)@nu)[:,None]*nu
    d1=nu-vel[-1];d2=-(D2@nu)[:,None]*nu
    # Hermite polynomials in the signed world arclength v-V. They give the
    # prescribed value/first/second derivative at V and zero two-jets below.
    from numpy.polynomial import Polynomial
    T=Polynomial([0,1]);U=1-T
    H=[1-10*T**3+15*T**4-6*T**5,-bwidth*T*(1+3*T)*U**3,.5*bwidth**2*T*T*U**3]
    # Each annular cell is actually approximated by a single Hermite position,
    # with second derivative -nN at both ends; endpoint changes are then applied
    # through the common C2 collar above. This releases the numerical frame.
    acc=np.empty_like(P)
    for i in range(len(P)):
        a,m=field[i,:,0],field[i,:,1];n=(dev.met[2*i][2]+m*m)/a
        acc[i]=-n[:,None]*field[i,:,11:14]
    from scipy.interpolate import BPoly
    curve=BPoly.from_derivatives(data_v,[[P[i],vel[i],acc[i]] for i in range(len(P))])
    test=np.unique(np.r_[data_v,(data_v[:-1]+data_v[1:])/2])
    Y,Yv,Yvv=curve(test),curve(test,1),curve(test,2)
    valid=test>=dev.V-bwidth;ss=(dev.V-test[valid])/bwidth
    for b,delta in zip(H,[d0,d1,d2]):
        Y[valid]+=b(ss)[:,None,None]*delta
        Yv[valid]+=-b.deriv()(ss)[:,None,None]*delta/bwidth
        Yvv[valid]+=b.deriv(2)(ss)[:,None,None]*delta/bwidth**2
    fr=np.fft.fftfreq(dev.N,d=1/dev.N)*1j
    def angular(a,order):
        return np.fft.ifft((fr**order)[None,:,None]*np.fft.fft(a,axis=1),axis=1).real
    Yt=angular(Y,1);Ytt=angular(Y,2);Ytv=angular(Yv,1)
    f=np.array([dev.profile.at(v)[0] for v in test])
    norm=np.cross(Yt,Yv);norm/=np.linalg.norm(norm,axis=2)[:,:,None]
    def dot(a,b):return np.einsum('...i,...i->...',a,b)
    Gram=np.empty((*Y.shape[:2],2,2));II=np.empty_like(Gram)
    Gram[:,:,0,0]=dot(Yt,Yt)/f[:,None]**2;Gram[:,:,0,1]=Gram[:,:,1,0]=dot(Yt,Yv)/f[:,None];Gram[:,:,1,1]=dot(Yv,Yv)
    II[:,:,0,0]=-dot(Ytt,norm)/f[:,None]**2;II[:,:,0,1]=II[:,:,1,0]=-dot(Ytv,norm)/f[:,None];II[:,:,1,1]=-dot(Yvv,norm)
    chol=np.linalg.cholesky(Gram);ci=np.linalg.inv(chol);K=np.linalg.eigvalsh(ci@II@np.swapaxes(ci,-1,-2))
    half=Y[-1].mean(axis=0);half=nu*(half@nu)
    marks=np.unique(np.linspace(0,len(test)-1,7).astype(int))
    angles=np.arange(0,dev.N,max(1,dev.N//12))
    world=Y[marks][:,angles].reshape(-1,3)
    base=[]
    for j in marks:
        v=test[j];i=np.clip(np.searchsorted(dev.profile.starts,v,side='right')-1,0,len(dev.profile.segments)-1)
        x=float(dev.profile.segments[i][0](v))
        base.extend(np.array([f[j]*np.cos(th[angles]),f[j]*np.sin(th[angles]),np.full(len(angles),-x)]).T)
    from scipy.spatial.distance import pdist
    chord=.5*abs(pdist(world)-pdist(np.array(base))).max()
    return dict(sampled_marked_half_chord_change=float(chord),closed_annulus_gram=float(abs(np.linalg.eigvalsh(Gram)-1).max()),
                closed_annulus_curvature=float(abs(K).max()),upper_radius=float(np.linalg.norm(Y-half,axis=2).max()),
                corrections=[float(abs(z).max()) for z in [d0,d1,d2]],
                true_rim_error=float(abs(S[:,1]).max())), np.stack([Y,Yt,Yv,Ytt,Ytv,Yvv],axis=2)[::6]


def main():
    p=argparse.ArgumentParser();p.add_argument('cfg');p.add_argument('out',type=Path);args=p.parse_args()
    cfg=json.loads(Path(args.cfg).read_text());args.out.mkdir(parents=True,exist_ok=True)
    a,R=cfg['a'],cfg['R'];q,knot=np.array(cfg['q']),np.array(cfg['d']);out=[]
    # Establish the new order-seven load on exactly the previous five-equation meridian.
    for radial,sub in cfg['series_grids']:
        cap=PolarDisk(a,R,radial,7,N=40)
        z=formal(cap,q,knot,sub);out.append(dict(type='series',radial=radial,sub=sub,**z))
        print('COMPLETE_SEVENTH_REFLECTION',json.dumps(out[-1]),flush=True)
        (args.out/'summary.json').write_text(json.dumps(out,indent=2))
    heights=z['heights']
    profile=Metric(a,R,knot,q)
    for N,sub,ns,nt,rad in cfg['world_grids']:
        # Include every true meridian knot as a stage boundary via the independent
        # series transfer. The finite real-phase mesh here is uniform in arclength.
        run=Whole(profile,N,sub,(ns,nt),rad,16);phases=cfg['phases']
        for it,t in enumerate(phases):
            h=np.array([sum(float(c.get(n,0))*t**(j+1) for j,c in enumerate(heights)) for n in (4,6,8,10,12)])
            try:
                r=run.response(t,h)
                for itn in range(8):
                    if max(abs(r[1:6]))<2e-10:break
                    delta=3e-7*.65**np.arange(5)
                    jac=np.column_stack([(run.response(t,h+np.eye(5)[i]*delta[i])[1:6]-r[1:6])/delta[i] for i in range(5)])
                    v=np.linalg.lstsq(jac,-r[1:6],rcond=1e-10)[0]
                    for fac in [1,.5,.25,.125,.0625]:
                        v1=h+fac*v
                        try:res=run.response(t,v1)
                        except ArithmeticError:continue
                        if np.linalg.norm(res[1:6])<np.linalg.norm(r[1:6]):
                            h=v1;r=res;break
                    else:break
                run.solve(t,h);core=run.develop_polar_rays(t,cfg['rays'])
                ans,fields=close_world(run,t,cfg['repair_width'])
                row=dict(type='actual_finite_world',N=N,steps=sub,radial=rad,t=t,eps=h.tolist(),modes=r.tolist(),**run.stats,**ans)
                np.savez_compressed(args.out/f'actual-closed-rim-{N}-{it}.npz',polar=core,annular_six=fields,t=t,rim_heights=h)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:row=dict(type='failed_finite_phase',N=N,t=t,error=str(err))
            out.append(row);print('COMPLETE_FINITE_POSITIVE_DISK_AND_REFLECTION_REPAIR',json.dumps(row),flush=True)
            (args.out/'summary.json').write_text(json.dumps(out,indent=2))

if __name__=='__main__':main()
