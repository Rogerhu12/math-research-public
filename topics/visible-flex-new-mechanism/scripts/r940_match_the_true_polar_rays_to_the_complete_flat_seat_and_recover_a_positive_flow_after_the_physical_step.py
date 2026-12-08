"""Register true polar rays to the exact product seat and re-evaluate a full-sphere positive-flow certificate."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import CubicHermiteSpline

from joined_material import member
from whole_ray_connector import Ring
from green_mixed_parent import add,setgrid,adjust_jets,raddesign
from axial_lengths import extra


def sphere_rows(R,z):
    pieces=[]
    def put(F,sign):
        n=sign*np.cross(F[1],F[2]);n/=np.linalg.norm(n,axis=1)[:,None]
        C=F[0]-.955*n
        pieces.append(np.column_stack([n*C,n[:,0]*C[:,2]+n[:,2]*C[:,0],n[:,0],n[:,2]]))
    for y in (0.,R.h):
        C,T,A=R.G
        put([C+y*R.T,T,R.T],-R.ori)
    vv=np.unique(np.r_[np.linspace(0,R.w,401),np.linspace(.43,.45,81),.45-np.geomspace(.000001,.04,61)])
    for v in vv:
        F,_=R.corrected(v,R.slope,R.mode_cut);put(F,-R.ori)
    cap_start=sum(len(x) for x in pieces)
    t=z['radial_nodes'];m=int(z['mmax']);parts=int(z['parts']);D=R.W
    b,kg,rho,f,_=raddesign(t,D.shape,D.h)
    for k in range(0,len(t),8):
        q=slice(k,k+8);B,F,_,_=setgrid(z['parent_fourier'],D.shape,t[q],R.n,R.n,m,parts,z['scale'])
        F+=add(B,z['added_bspline'],R.n)+extra(rho[q],t[q],D.shape,R.n,z['axis_control_coefficients'])
        for j,r in enumerate(rho[q]):
            xx,dr,du,*_=D.displacement_jets(r,R.u);lam=R.L*f[k+j]/r
            F[j,0]+=xx;F[j,1]+=du/lam;F[j,2]+=dr/lam
            put(F[j],R.ori)
    return np.concatenate(pieces),cap_start


def certify_Finite_SPD(rows,cap_start):
    n=len(rows);ids=np.unique(np.r_[np.linspace(0,n-1,1536).astype(int),[np.argmin(rows[:,:3]@np.array([.06731396848,.17568920714,2.75699682438]))]])
    spd=[]
    for sign in (1,-1):
        for axis in (0,2):
            a=np.zeros(7);a[axis]=-1;a[3]=sign;spd.append(a)
    history=[]
    for i in range(50):
        h=np.r_[np.c_[-rows[ids],np.ones(len(ids))],np.array(spd)]
        bound=np.r_[np.zeros(len(ids)),np.full(4,-.003)]
        sol=linprog(np.r_[np.zeros(6),-1.],A_ub=h,b_ub=bound,A_eq=[[1,1,1,0,0,0,0]],b_eq=[3.],
                    bounds=[(.003,3.)]*3+[(-1.5,1.5),(-2.,2.),(-2.,2.),(None,None)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        s=rows@sol.x[:6];floor=float(s.min());hmax=float(sol.x[-1]);history.append([len(ids),floor,hmax])
        if hmax-floor<1e-7:break
        extra=[a+(s[a:b]).argmin() for a,b in zip(np.linspace(0,n,97,dtype=int)[:-1],np.linspace(0,n,97,dtype=int)[1:]) if s[a:b].min()<hmax-1e-8]
        ids=np.unique(np.r_[ids,extra,int(s.argmin())])
    A=np.diag(sol.x[:3]);A[0,2]=A[2,0]=sol.x[3]
    b=np.r_[sol.x[4],0.,sol.x[5]];center=-np.linalg.solve(A,b)
    return dict(A=A.tolist(),b=b.tolist(),center=center.tolist(),eigenvalues=np.linalg.eigvalsh(A).tolist(),
                complete_floor=floor,connector_floor=float(s[:cap_start].min()),cap_floor=float(s[cap_start:].min()),
                rows=n,history=history)


def angular(v):
    return np.fft.irfft(1j*np.arange(len(v)//2+1)*np.fft.rfft(v),n=len(v))


def smooth(x,x0,x1):
    z=np.clip((x-x0)/(x1-x0),0,1);return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2/(x1-x0)


class Register:
    def __init__(self,R,cap,ann,nrad):
        self.run=R
        W=R.W;self.R=R.R;self.L0=W.target_length+R.w+R.h;self.join=self.L0-R.h
        w=ann['origin'];self.n=len(w)
        C=W.C[:,1].sum(axis=0)+W.sp(0)[:-3]@W.cs[1]
        A=C.real;B=-C.imag
        v=np.outer(np.cos(w),A)+np.outer(np.sin(w),B);ex=A/np.linalg.norm(A);ey=B-ex*np.dot(ex,B);ey/=np.linalg.norm(ey)
        self.theta=np.unwrap(np.arctan2(v@ey,v@ex));self.thetap=np.linalg.norm(np.cross(A,B))/(v*v).sum(1)
        final=ann['states'][-1];self.beta=final[:,0];self.beta_p=1+angular(self.beta-w)
        self.si=final[:,1]/R.R;self.sip=angular(self.si);self.co=np.sqrt(1-self.si**2);self.L=final[:,2];self.Lp=angular(self.L)
        self.shift=float(np.mean(self.beta-self.theta))
        self.x=np.unique(np.r_[np.linspace(.002,self.L0,nrad),np.linspace(self.join-.48,self.join+.02,180),self.join,self.L0])
        self.J=np.array([W.target_j(x) if x<=W.target_length else R.R*R.j(self.join-x)[0] if x<self.join else R.R for x in self.x])
        self.functions=[]
        for i in range(self.n):
            D=cap['geodesic_state'][:,i];G=ann['states'][1:,i]
            l=np.r_[0,D[:,2],G[:,2]];j=np.r_[0,D[:,3],G[:,3]];jp=np.r_[1,D[:,4],G[:,4]]
            self.functions.append(CubicHermiteSpline(l,j,jp,extrapolate=False))
        self.pole=dict(true_initial_metric=[[float(A@A),float(A@B)],[float(A@B),float(B@B)]],
                       angular_velocity=[float(self.thetap.min()),float(self.thetap.max())],
                       maximum_angular_relabel=float(abs(self.theta-w).max()),
                       physical_boundary_power_error=float(abs(self.Lp-R.R*self.si*self.beta_p).max()))

    def measure(self,l0,u0):
        x=self.x[:,None];y=self.L0-x;J=self.J[:,None]
        cl,clp=smooth(x,l0,self.join);cu,cup=smooth(x,u0,self.join)
        t=self.si;c=self.co;R=self.R
        d=self.L-y/c-x;e=self.beta-self.theta-self.shift-y*t/(R*c)
        ell=x+cl*d
        # At the literal rim force the algebraically identical endpoint to avoid extrapolation roundoff.
        ell[-1]=self.L
        el=1+clp*d+cl*(1/c-1)
        ew=cl*(self.Lp-y*t*self.sip/c**3)
        bx=cup*e+cu*t/(R*c)
        bw=self.thetap+cu*(self.beta_p-self.thetap-y*self.sip/(R*c**3))
        if min(el.min(),bw.min())<=.02:return None
        j=np.array([p(ell[:,i]) for i,p in enumerate(self.functions)]).T*self.thetap
        if not np.isfinite(j).all() or j.min()<=0:return None
        U=el-ew*bx/bw;V=ew/bw;T=-j*bx/bw;S=j/bw
        g0=U*U+T*T;g1=(U*V+T*S)/J;g2=(V*V+S*S)/J**2
        def spec(g0,g1,g2,c0,c1,c2):
            det=c0*c2-c1*c1
            tr=(g0*c2+g2*c0-2*g1*c1)/det
            p=(el*j/(bw*J))**2/det
            hi=(tr+np.sqrt(np.maximum(0,tr*tr-4*p)))/2;lo=p/hi
            a=np.maximum(abs(np.log(hi)),abs(np.log(lo)))
            i,k=np.unravel_index(np.argmax(a),a.shape)
            wt=J*np.gradient(self.x)[:,None]*bw;inner=np.max(a[self.x>=self.join])
            return dict(log=float(a[i,k]),rms=float(np.sqrt(np.sum(a*a*wt)/wt.sum())),peak_station=[float(self.x[i]),int(k)],
                        gram=[float(lo.min()),float(hi.max())],numerical_flat_collar_log=float(inner))
        fixed=spec(g0,g1,g2,1.,0.,1.)
        denom=bw.sum(1)[:,None]
        c0,c1,c2=[(g*bw).sum(1)[:,None]/denom for g in (g0,g1,g2)]
        free=spec(g0,g1,g2,c0,c1,c2)
        # Independent first fundamental form criterion using only exact physical ray observables and recorded sampled j.
        return dict(length_start=l0,angle_start=u0,length_jacobian=float(el.min()),angular_jacobian=float(bw.min()),
                    fixed=fixed,angular_mean_candidate=free),np.c_[self.x,c0[:,0],c1[:,0],c2[:,0]]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    def read(name):
        with np.load(member(root/str(cfg['parent_archive']),name)) as f:return {k:f[k] for k in f}
    data=read(cfg['parent_member']);cap=read('new-physical-disk-complete-geodesic-jacobi-fields.npz')
    ann=read('complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz')
    R=Ring(data,root,4096);R.initialize_chart(root)
    Q=Register(R,cap,ann,420)
    rows=[];best=None
    for a in np.linspace(.35,.85,9)*Q.join:
        for b in np.linspace(.25,.88,12)*Q.join:
            v=Q.measure(float(a),float(b))
            if v is None:continue
            report,field=v;rows.append(report)
            if best is None or report['fixed']['log']<best[0]['fixed']['log']:best=report,field
    if best is None:raise ArithmeticError('no registered hemisphere retained a positive sampled Jacobian')
    print('REGISTERED_WHOLE_HEMISPHERE_BOTH_POLE_AND_EXACT_CYLINDRICAL_SEAT',json.dumps(dict(pole=Q.pole,admissible=len(rows),best=best[0],
          best_mean=min(rows,key=lambda r:r['angular_mean_candidate']['log']))),flush=True)
    Q2=Register(R,cap,ann,1031);v=Q2.measure(best[0]['length_start'],best[0]['angle_start'])
    print('REGISTERED_REFINED_MERIDIAN_AND_FIXED_SAME_WORLD',json.dumps(v[0]),flush=True)
    np.savez_compressed(out/'registered-polar-metric-and-seated-longitude.npz',row_means=v[1],starts=[v[0]['length_start'],v[0]['angle_start']],
                        initial_orthonormal_angle=Q.theta,initial_angle_speed=Q.thetap,angle=ann['origin'])
    h,capstart=sphere_rows(R,data);spd=certify_Finite_SPD(h,capstart)
    print('REOPTIMIZED_POSITIVE_FLOW_FOR_THE_SAME_CHANGED_WHOLE_SPHERE',json.dumps(spd),flush=True)
    (out/'registered-complete-sphere-and-new-positive-flow.json').write_text(json.dumps(dict(registrations=rows,refined=v[0],flow=spd,pole=Q.pole)))


if __name__=='__main__':main()
