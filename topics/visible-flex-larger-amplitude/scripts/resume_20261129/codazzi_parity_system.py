"""Constrained whole odd-sector solves and the finite even-sector determinant, world and spoke charges."""
import numpy as np
from scipy.linalg import solve,lstsq
import codazzi_global_potential as core


def pol(S,T):
    a,b,y,ap,bp,yp=S;c,d,z,cp,dp,zp=T
    return a*d+b*c-2*y*z,ap*d+a*dp+bp*c+b*cp-2*yp*z-2*y*zp


def linear(S,D):
    return pol(S[:,:,None],D)


def curv(S,r):
    a,b,y=S[:3]
    tr=a+b;df=a-b;radius=np.sqrt(df**2+4*y*y)
    return .5*(abs(tr)+radius)/r,(tr,df,y,radius)


def curv_change(v,D,r):
    tr,df,y,rad=v;da,db,dy=D[:3]
    return .5*(np.sign(tr)[:,None]*(da+db)+(df[:,None]*(da-db)+4*y[:,None]*dy)/np.maximum(rad[:,None],1e-15))/r[:,None]


class Solver:
    def __init__(self,basis):
        self.b=basis;self.s=basis.s;self.sp=basis.sp
        self.r=np.repeat(self.s.r[basis.ids],len(basis.phi))
        self.H=np.repeat((self.s.w*self.s.wx)[basis.ids],len(basis.phi))
        self.norm=np.sqrt(len(self.r))
        self.scales=np.r_[np.full(basis.base-2,.038),.0024,.0024,
                                  np.full(basis.sp["cells"]-1,.22)]
        self.even_idx=np.r_[basis.fe,np.arange(basis.base,basis.size)]
        self.odd_idx=basis.fo

    def pieces(self,z,theta):
        b=self.b;s=self.s;v=b.state(z,theta);P,O=v["P"],v["O"]
        odd,oddp=pol(P,O);dp,dpp=pol(P,P);dq,dqp=pol(O,O)
        even=.5*(dp+dq)-self.H;evenp=.5*(dpp+dqp)
        pos=core.B-core.A*np.exp(-1j*theta)
        arc=s.r*s.e*np.cos(v["pe"])*np.exp(1j*v["po"])
        defect=np.trapz(arc,s.x)-pos
        allowance=np.trapz(s.r*s.e*abs(np.cos(v["pe"])),s.x)-abs(pos)
        k1,k1data=curv(P+O,self.r);k2,k2data=curv(P-O,self.r)
        return v,(odd,oddp,even,evenp),defect,float(allowance),(k1,k2,k1data,k2data)

    def system(self,z,theta,ref,slot=None):
        sp=self.sp;s=self.s;b=self.b
        v,f,defect,allow,ks=self.pieces(z,theta);P,O=v["P"],v["O"]
        n=self.norm;k1,k2,ck1,ck2=ks
        weights=[1/(sp["gauss_scale"]*n),1/(sp["gauss_derivative_scale"]*n)]*2
        rr=[w*y for w,y in zip(weights,f)]
        sw=.03*sp["curvature_weight"]/n
        rr.extend((sw*np.maximum(k1-1/.03,0.),sw*np.maximum(k2-1/.03,0.)))
        st=sp["spoke_weight"]/(core.B-core.A)
        rr.extend((st*np.array([defect.real,defect.imag,min(allow,0.)]),sp["predictor"]*(z-ref)/self.scales))
        residual=np.concatenate(rr)
        if slot is None:return residual
        if slot=="odd":
            D,X,idx=b.dQ,b.Xo,self.odd_idx;opp=O;od=P;sign=-1
        else:
            D,X=b.even_direction(z);idx=self.even_idx;opp=P;od=O;sign=1
        J=[*linear(od,D),*linear(opp,D)]
        J=[w*y for w,y in zip(weights,J)]
        J.append(sw*(k1>1/.03)[:,None]*curv_change(ck1,D,self.r))
        J.append(sw*(k2>1/.03)[:,None]*curv_change(ck2,sign*D,self.r))
        rot=np.exp(1j*v["po"]);base=s.r*s.e
        if slot=="odd":dc=1j*base*np.cos(v["pe"])*rot;dl=0.*base
        else:dc=-base*np.sin(v["pe"])*rot;dl=-base*np.sign(np.cos(v["pe"]))*np.sin(v["pe"])
        pos=np.trapz(dc[:,None]*X,s.x,axis=0)
        da=np.trapz(dl[:,None]*X,s.x,axis=0)
        J.append(st*np.stack((pos.real,pos.imag,(allow<0)*da)))
        reg=np.zeros((len(z),len(idx)));reg[idx,np.arange(len(idx))]=sp["predictor"]/self.scales[idx]
        J.append(reg)
        return residual,np.vstack(J),idx

    def constrained_odd(self,z,theta):
        b=self.b
        v=b.state(z,theta);q=b.dQ
        D,Dp=linear(v["P"],q)
        A=np.vstack((D/(self.sp["gauss_scale"]*self.norm),Dp/(self.sp["gauss_derivative_scale"]*self.norm)))
        f,fp=pol(v["P"],v["O"])
        rhs=-np.r_[f/(self.sp["gauss_scale"]*self.norm),fp/(self.sp["gauss_derivative_scale"]*self.norm)]
        scales=np.maximum(np.linalg.norm(A,axis=0),1e-12)
        dz,_,rank,sv=lstsq(A/scales,rhs,cond=self.sp["sv_cutoff"],lapack_driver="gelsd",check_finite=False)
        trial=z.copy();trial[b.fo]+=dz/scales
        v=b.state(trial,theta);r0,rp=pol(v["P"],v["O"])
        measured=np.sqrt(np.mean((r0/self.sp["gauss_scale"])**2+(rp/self.sp["gauss_derivative_scale"])**2))
        return trial,dict(physical_target=theta,minimum_sampled_scaled_residual=float(measured),
             odd_gram_max=float(np.max(abs(r0))),odd_angular_derivative_max=float(np.max(abs(rp))),
             constrained_free_columns=len(dz),retained_rank=int(rank),
             smallest_scaled_singular=float(sv[-1]) if len(sv) else None,
             largest_scaled_singular=float(sv[0]) if len(sv) else None,
             solved_affine_angle=float(v["analytic_odd_functional"]),
             coefficient_norm=float(np.linalg.norm(v["co"])))

    def fit(self,z,theta,seed):
        sp=self.sp;b=self.b;z=z.copy();ref=z.copy();itlog=[];kernels=[]
        damp=sp["damping"]
        for it in range(sp["iterations"]):
            if it in (0,sp["iterations"]//2):
                ker,report=self.constrained_odd(z,theta);kernels.append(report)
                er=self.system(z,theta,ref);base=float(er@er);best=z
                for t in (1.,.5,.2,.07,.02):
                    trial=z+t*(ker-z);v=self.system(trial,theta,ref);cost=float(v@v)
                    if np.isfinite(cost) and cost<base:base=cost;best=trial
                z=best
            for block in ("odd","even"):
                err,J,idx=self.system(z,theta,ref,block);cost=float(err@err)
                scale=np.maximum(np.linalg.norm(J,axis=0),1e-6);A=J/scale
                G=A.T@A;G.flat[::len(idx)+1]+=damp
                try:dz=solve(G,-A.T@err,assume_a="pos",check_finite=False)/scale
                except (ValueError,np.linalg.LinAlgError):
                    damp*=5;itlog.append([it,block,cost,0.,damp]);continue
                full=np.zeros_like(z);full[idx]=dz
                amt=min(1.,sp["step_radius"]/max(np.linalg.norm(dz/self.scales[idx]),1e-18))
                accepted=0.
                for j in range(sp["line_search"]):
                    new=z+amt*full;vr=self.system(new,theta,ref);cr=float(vr@vr)
                    if np.isfinite(cr) and cr<cost:
                        z=new;accepted=amt;damp=max(damp*.72,1e-10);break
                    amt*=.5
                if not accepted:damp=min(1e3,damp*2.2)
                itlog.append([it,block,cost,accepted,damp])
        v,ff,dc,d,ks=self.pieces(z,theta);er=self.system(z,theta,ref)
        field=b.frozen(z,theta,self.s.N)
        x=np.unique(np.r_[self.s.x,.5*(self.s.x[:-1]+self.s.x[1:])])
        phi=2*np.pi*np.arange(4*self.s.N+4)/(4*self.s.N+4)
        check=field.eval(x,phi,self.s.N,True)
        half=len(phi)//2;gg=check["G"];gp=check["Gp"]
        plus=.5*(gg[:,:half]+gg[:,half:]);minus=.5*(gg[:,:half]-gg[:,half:])
        return z,dict(cost=float(er@er),iterations=itlog,accepted=sum(t[3]>0 for t in itlog),
            pure_constrained_odd_solves=kernels,even_lift_angle=v["even_theta"],odd_lift_angle=v["odd_theta"],
            real_tilt=v["even_theta"]+v["odd_theta"],goal=theta,
            opposite_spoke_center_real=float(dc.real),opposite_spoke_center_imag=float(dc.imag),
            even_arc_budget_surplus=d,minimum_positive_mean_over_reference=float(np.min(np.exp(.74*np.tanh(b.rm@z[b.base:])))),
            maximum_G=float(np.max(abs(gg))),maximum_Gphi=float(np.max(abs(gp))),
            maximum_even_G=float(np.max(abs(plus))),maximum_odd_G=float(np.max(abs(minus))),
            maximum_clamped_Codazzi=max(float(np.max(abs(check[k]))) for k in ("codazzi_b","codazzi_y")),
            minimum_spoke_rows=field.spoke_statistics)
