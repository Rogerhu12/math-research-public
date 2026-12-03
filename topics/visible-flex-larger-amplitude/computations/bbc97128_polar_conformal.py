"""Solve the pole-normalized isothermal chart of an entire mirrored rolled-cap sphere."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import sparse
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline, PchipInterpolator
from scipy.sparse.linalg import spsolve

from bbc97128_original_angle_waist import LocalRaw
from bbc97128_weak_cylindrical import CurvedRaw


def geometry(raw,t,u):
    if hasattr(raw,'intrinsic'):return raw.intrinsic(t,u)
    S=raw.at(t,u,1,0); V=raw.at(t,u,0,1)
    E=(S*S).sum(0); F=(S*V).sum(0); G=(V*V).sum(0)
    area=np.sqrt(E*G-F*F)
    return G/area,-F/area,E/area,area


def coefficients(raw,t,u):
    out=[[] for _ in range(4)]
    for i in range(0,len(t),32):
        for target,val in zip(out,geometry(raw,t[i:i+32],u)):target.append(val)
    return [np.concatenate(y) for y in out]


def calibration():
    # Conformal flat-cap reference with known nonnative latitude and longitude.
    raw=SimpleNamespace(j=13,k=12,l=1.,rho=.7,endcap=SimpleNamespace(width=.25))
    def intrinsic(t,u):
        t=t[:,None];u=u[None,:]
        e=np.sin(np.pi*t)**4;de=4*np.pi*np.sin(np.pi*t)**3*np.cos(np.pi*t)
        w=t+.045*e*np.cos(4*u);v=u+.028*e*np.sin(2*u)
        wt=1.+.045*de*np.cos(4*u);wu=-.18*e*np.sin(4*u)
        vt=.028*de*np.sin(2*u);vu=1.+.056*e*np.cos(2*u)
        # Near the seam the calibration reference prolongs the exact flat polar disk.
        # An even center and a flat tail joined with the standard quintic smoothstep.
        z=np.clip((w-.2)/.55,0,1);cut=z**3*(10.-15*z+6*z**2)
        om=(raw.rho*np.exp(cut*(1.-w)))**2
        area=om*(wt*vu-wu*vt)
        E=om*(wt**2+vt**2);F=om*(wt*wu+vt*vu);G=om*(wu**2+vu**2)
        return G/area,-F/area,E/area,area
    raw.intrinsic=intrinsic;return raw


class Polar:
    def __init__(self,raw,M,factor):
        self.raw=raw;self.modes=2*np.arange(M+1)
        breaks=np.linspace(0,1,factor*raw.j+1)
        if hasattr(raw,'lift'):breaks=np.r_[breaks,raw.lift.width/raw.l]
        if hasattr(raw,'conformal_breaks'):breaks=np.r_[breaks,raw.conformal_breaks]
        breaks=np.r_[breaks,1.-raw.endcap.width/raw.l,1.-raw.endcap.width/(4*raw.l)]
        # Lifts with decimal widths can nearly coincide with rational knots.
        unique=np.unique(np.clip(breaks,0.,1.));self.breaks=unique[np.r_[True,np.diff(unique)>1e-12]]
        degree=4
        knots=np.r_[np.zeros(degree+1),np.repeat(self.breaks[1:-1],2),np.ones(degree+1)]
        self.nr=len(knots)-degree-1;self.B=BSpline(knots,np.eye(self.nr),degree);self.coeff=None

    def solve(self):
        k=self.modes;nm=len(k);nu=max(160,4*nm,7*self.raw.k)
        u=(np.arange(nu)+.5)*np.pi/(2*nu)
        co=np.cos(k[:,None]*u);si=-k[:,None]*np.sin(k[:,None]*u)
        gn,gw=np.polynomial.legendre.leggauss(8);widths=np.diff(self.breaks)
        t=(self.breaks[:-1,None]+.5*widths[:,None]*(1.+gn)).ravel()
        wt=(.5*widths[:,None]*gw/nu).ravel()
        a,b,c,_=coefficients(self.raw,t,u);B=self.B(t);D=self.B(t,1);blocks={}
        for el in range(len(widths)):
            sl=slice(8*el,8*el+8);ix=np.flatnonzero(np.any(B[sl]!=0,axis=0))
            aa=np.einsum('qu,iu,ju->qij',a[sl]*wt[sl,None],co,co,optimize=True)
            bb=np.einsum('qu,iu,ju->qij',b[sl]*wt[sl,None],co,si,optimize=True)
            cc=np.einsum('qu,iu,ju->qij',c[sl]*wt[sl,None],si,si,optimize=True)
            for i in ix:
                for h in ix:
                    if i>h:continue
                    val=(np.einsum('q,qij->ij',D[sl,i]*D[sl,h],aa)+
                         np.einsum('q,qij->ij',D[sl,i]*B[sl,h],bb)+
                         np.einsum('q,qji->ij',B[sl,i]*D[sl,h],bb)+
                         np.einsum('q,qij->ij',B[sl,i]*B[sl,h],cc))
                    if (i,h) not in blocks:blocks[i,h]=val
                    else:blocks[i,h]+=val
        end=self.nr-1;blocks[end,end]+=np.diag(k/2)
        rows=[];cols=[];data=[];iy,ix=np.indices((nm,nm))
        for (i,h),v in blocks.items():
            rows.append((i*nm+iy).ravel());cols.append((h*nm+ix).ravel());data.append(v.ravel())
            if i!=h:
                rows.append((h*nm+iy).ravel());cols.append((i*nm+ix).ravel());data.append(v.T.ravel())
        size=self.nr*nm
        A=sparse.coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(size,size)).tocsc()[nm:,nm:]
        if getattr(self,"retain_operator",False):
            self.operator=A;self.rule=(t,u,wt,B,D,co,si)
        rhs=np.zeros(size-nm);rhs[-nm]=1
        x=spsolve(A,rhs);self.coeff=np.r_[np.zeros(nm),x].reshape(self.nr,nm)
        return float(abs(A@x-rhs).max())

    def field(self,t,u):
        k=self.modes;co=np.cos(k[:,None]*u);si=np.sin(k[:,None]*u)
        y=self.B(t)@self.coeff;dy=self.B(t,1)@self.coeff
        xi=y@co;xt=dy@co;xu=-(y*k)@si
        a,b,c,area=coefficients(self.raw,t,u);jt=a*xt+b*xu;ju=b*xt+c*xu
        return xi,xt,jt,ju,area/(xt*jt+xu*ju)

    def audit(self):
        raw=self.raw;k=self.modes;nu=max(169,5*len(k)+1)
        u=np.linspace(0,np.pi/2,nu)
        native=np.unique(np.r_[np.linspace(0,1,16*raw.j+1),self.breaks])
        t=native[np.r_[True,np.diff(native)>1e-12]]
        xi,xt,jt,ju,omega=self.field(t,u)
        if min(xt.min(),jt.min(),omega.min())<=0:raise ValueError('body coframe lost its polar orientation')
        coeff=self.coeff[-1];capL=np.linspace(0,5.,401);kL=np.exp(-capL[:,None]*k)
        co=np.cos(k[:,None]*u);si=np.sin(k[:,None]*u)
        # L=log(rho/r) and flat polar metric = r^2 (dL^2+du^2).
        capxi=capL[:,None]+(kL*coeff)@co
        cL=1.-(kL*(k*coeff))@co;cu=-(kL*(k*coeff))@si
        capom=(raw.rho*np.exp(-capL[:,None]))**2/(cL*cL+cu*cu)
        rim_flux=float(abs(jt[-1]-cL[0]).max())
        rim_theta=-(coeff[1:,None]*si[1:]).sum(0)
        zz=np.vstack((xi,capxi[1:]));om=np.vstack((omega,capom[1:]))
        if np.min(cL)<=0 or np.min(np.diff(zz,axis=0))<=0:raise ValueError('polar coordinate folds')
        levels=np.unique(np.r_[np.linspace(0,capxi[0].max()+.04,1801),np.linspace(capxi[0].max()+.05,zz[-1].min(),1301)])
        vals=np.column_stack([PchipInterpolator(zz[:,j],np.log(om[:,j]))(levels) for j in range(nu)])
        e=np.tanh((vals.max(1)-vals.min(1))/2);ip=int(np.argmax(e))
        inner=levels[levels<=xi[-1].min()]
        pos=np.column_stack([np.interp(inner,xi[:,j],t) for j in range(nu)])
        theta=cumulative_simpson(jt,x=u,axis=1,initial=0.)
        rect=[]
        wh=np.array([.019,.046,.071,.103,.195,.284,.413,.557,.784,.934])
        for lo,hi in zip(wh[:-1],wh[1:]):
            cuts=np.unique(np.r_[lo,self.breaks[(self.breaks>lo)&(self.breaks<hi)],hi])
            gn,gw=np.polynomial.legendre.leggauss(8);dz=np.diff(cuts)
            ts=(cuts[:-1,None]+.5*dz[:,None]*(1+gn)).ravel();weights=(.5*dz[:,None]*gw).ravel()
            _,_,_,jr,_=self.field(ts,u);_,_,jrims,_,_=self.field(np.array([lo,hi]),u)
            th=cumulative_simpson(jrims,x=u,axis=1,initial=0.)
            rect.append(float(abs(th[1]-th[0]+weights@jr).max()))
        # Check the actual angular coordinate obtained by integration and quadrant normalization.
        # A true harmonic conjugate has zero inverse-metric cross term and equal diagonal terms.
        tt=(np.arange(123)+.372)/123;eps=2.e-6
        def integrated_angle(s):
            rr=self.field(s,u)[2];v=cumulative_simpson(rr,x=u,axis=1,initial=0.)
            return v*(np.pi/2/v[:,-1,None]),rr*(np.pi/2/v[:,-1,None])
        angle,au=integrated_angle(tt)
        at=(integrated_angle(tt+eps)[0]-integrated_angle(tt-eps)[0])/(2*eps)
        _,it,jt2,ju2,om2=self.field(tt,u);a,b,c,area=coefficients(raw,tt,u)
        cross=om2/area*(jt2*at+ju2*au);diag=om2/area*(a*at**2+2*b*at*au+c*au**2)-1.
        inverse_norm=abs(diag)/2+np.hypot(diag/2,cross)
        ac=abs(coeff[1:])*np.exp(-5*k[1:]);m0=ac.sum();m1=ac@k[1:]
        tail=(np.exp(2*m0)/(1-m1)**2,np.exp(-2*m0)/((1+m1)**2+m1**2)) if m1<1 else (np.inf,0.)
        if not hasattr(raw,'intrinsic') and len(k)>=27:
            # Ambient axial Mobius deformation preserves these harmonic coordinates.
            # The two reflected halves can acquire different reference radial factors.
            xx=raw.at(t,u);rr=raw.rho*np.exp(-capL)
            pp=raw.endcap.polar(raw.p,rr,u)[0]
            full=np.concatenate((xx,pp[:,1:]),axis=1)
            map_level=lambda val:np.column_stack([PchipInterpolator(zz[:,j],val[:,j])(levels) for j in range(nu)])
            axial=map_level(full[0]);rad2=map_level(np.sum(full*full,axis=0))
            gap=raw.at([0.],np.array([0.,np.pi/2]))[:,0]
            lengths=np.linalg.norm(gap[1:],axis=0)
            sweep=[]
            for beta in np.unique(np.r_[np.linspace(0,np.pi/2,49),.006,.012,.024]):
                c,sn=np.cos(beta),np.sin(beta);min_den=1.e99;peaks=[]
                for orientation in (1.,-1.):
                    den=c*c-2*orientation*c*sn*axial+sn*sn*rad2;min_den=min(min_den,den.min())
                    if den.min()<=1.e-9:
                        peaks.append(1.);continue
                    logval=vals-2*np.log(den)
                    peaks.append(float(np.tanh(.5*np.ptp(logval,axis=1)).max()))
                # Same four coplanar radial material labels give the half difference
                # of opposite pair lengths independently of every global rigid motion.
                w=lengths/(c*c+sn*sn*lengths**2)
                sweep.append(dict(beta=float(beta),peak=max(peaks),half_peaks=peaks,
                                  min_sample_normalized_den=float(min_den),pair_material_lower=float(abs(w[0]-w[1]))))
            self.mobius=dict(best=min(sweep,key=lambda row:row['peak']),identity=sweep[0],center_inversion=sweep[-1],levels=sweep)
        return dict(peak=float(e[ip]),peak_xi=float(levels[ip]),peak_angles=[float(u[np.argmin(vals[ip])]),float(u[np.argmax(vals[ip])])],
            body_min_xi_t=float(xt.min()),cap_min_xi_L=float(cL.min()),max_native_latitude_spread=float(np.ptp(pos,axis=1).max()),
            quarter_flux_error=float(abs(theta[:,-1]-np.pi/2).max()),rim_flux_error=rim_flux,
            rim_xi_nonconstant=float(np.ptp(capxi[0])),rim_theta_minus_native=float(abs(rim_theta).max()),
            rim_conjugate_join=float(abs(theta[-1]-u-rim_theta).max()),conjugate_inverse_metric_peak=float(inverse_norm.max()),
            rectangle_path_errors=rect,waist_omega_range=[float(omega[0].min()),float(omega[0].max())],
            body_cap_omega_jump=float(np.max(abs(omega[-1]/capom[0]-1))),
            cap_phase_shift_error=float(abs(capxi[0]-capxi[0,::-1]).max()),flat_tail_relative_range=tail)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');p.add_argument('--source-sha',required=True)
    p.add_argument('--levels',default='8:1,16:2,26:3');args=p.parse_args()
    path=Path(args.source);source=path.read_bytes()
    if hashlib.sha256(source).hexdigest()!=args.source_sha:raise ValueError('wrong full map checksum')
    obj=json.loads(source);raw=(LocalRaw if 'original_angle_waist' in obj else CurvedRaw)(path)
    test=Polar(calibration(),12,4);linear=test.solve();cal=test.audit()
    print(json.dumps(dict(stage='known_closed_calibration',weak_residual=linear,**cal)),flush=True)
    if max(cal['peak'],cal['conjugate_inverse_metric_peak'],cal['rim_flux_error'])>5.e-5:
        raise RuntimeError('the known pulled-back rotational metric failed independent calibration')
    for level in args.levels.split(','):
        M,h=map(int,level.split(':'));problem=Polar(raw,M,h);linear=problem.solve()
        print(json.dumps(dict(stage='closed_conformal',source=args.source_sha,modes=M,radial_factor=h,
            radial_basis=problem.nr,weak_residual=linear,**problem.audit())),flush=True)
        if hasattr(problem,'mobius'):print(json.dumps(dict(stage='whole_axial_mobius',**problem.mobius)),flush=True)


if __name__=='__main__':main()
