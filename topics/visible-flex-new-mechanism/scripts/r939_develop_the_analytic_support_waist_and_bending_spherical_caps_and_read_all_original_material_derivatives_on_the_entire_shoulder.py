"""Develop a finite-spectrum positive waist and its true closed spatial frame at three material times."""
import hashlib
import json
import sys
import time
from fractions import Fraction
from math import comb,pi
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
import r938_develop_both_complete_native_resolutions_of_the_larger_relief_waist_and_save_all_registered_shoulder_jets as inlet
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as graphs
import r939_recover_all_six_cartesian_derivatives_of_the_widened_shoulders_by_two_exact_periodic_integrals_in_original_material_arclength as primitive

PER=2*np.pi
orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class Waist:
    def __init__(self,R,d,beta):
        self.R=R;self.d=d;self.beta=beta
        self.n=n=64;self.m=float(Fraction(comb(2*n,n),4**n));k=2*np.arange(n+1)
        coefficients=np.array([0.]+[float(Fraction(2*(-1)**j*comb(2*n,n-j),comb(2*n,n))) for j in range(1,n+1)])
        self.rad=coefficients*(1-d/R)*np.cos(k*beta);self.rad[0]=1.
        self.h=R*self.rad/(1.-k*k);self.du=np.zeros_like(self.rad);self.du[1:]=self.rad[1:]/k[1:]
        self.hd=-k*self.h

    def radius(self,theta):
        p=theta-self.beta;m=theta+self.beta;f=(1-self.d/self.R)/(2*self.m)
        a,b=np.sin(p),np.sin(m);power=2*self.n
        r=self.d/self.R+f*(a**power+b**power)
        rt=f*power*(a**(power-1)*np.cos(p)+b**(power-1)*np.cos(m))
        return r,rt

    def evaluate(self,theta):
        t=np.asarray(theta)%PER;z=np.exp(2j*t)
        h=np.polynomial.polynomial.polyval(z,self.h).real
        hd=np.polynomial.polynomial.polyval(z,self.hd).imag
        u=t+np.polynomial.polynomial.polyval(z,self.du).imag
        a,b=np.cos(t),np.sin(t)
        return u,np.stack((h*a-hd*b,h*b+hd*a,0*t),axis=-1)


class CubicPrimitive(primitive.ArclengthPrimitive):
    """Use a periodic cubic original-label source, integrating every polynomial segment exactly."""
    def __init__(self,u,source,mean):
        self.u0=u[0];self.end=u[0]+PER;self.means=mean;self.sources=source
        grid=np.r_[u,self.end];data=source.transpose(1,0,2);data=np.concatenate((data,data[:1]))
        poly=CubicSpline(grid,data,bc_type='periodic')
        self.closure=poly.integrate(self.u0,self.end)/PER
        poly.c[-1]-=self.closure
        for j in (0,1):
            poly=poly.antiderivative();poly.c[-1]-=poly.integrate(self.u0,self.end)/PER
            if j:poly.c[-1]+=mean
        self.poly=poly
        self.closure_error=[float(np.max(abs(poly(self.end,k)-poly(self.u0,k)))) for k in (0,1,2)]


class Shoulder(primitive.ReconstructedShoulder):
    def traces(self,s):
        D=np.stack([self.radial(s,j) for j in (0,1,2)])
        M=np.stack([self.center(s,j) for j in (0,1,2)])
        return CubicPrimitive(self.u,D,M)


def six(trace,u):
    X=trace.at(u)
    return np.stack([X[i,j] for i,j in orders])


def true_waist_jet(wa,u):
    lo=np.zeros_like(u);hi=np.full_like(u,PER)
    for _ in range(57):
        mid=(lo+hi)/2;v=wa.evaluate(mid)[0];lo=np.where(v<u,mid,lo);hi=np.where(v<u,hi,mid)
    th=(lo+hi)/2
    _,X=wa.evaluate(th);r,_=wa.radius(th);c=np.cos(th);s=np.sin(th)
    T=np.zeros_like(X);T[:,2]=1.;e=np.stack((-s,c,0*c),axis=1)
    return np.stack((X,T,wa.R*e,0*X,0*X,-wa.R*np.stack((c,s,0*c),axis=1)/r[:,None]))


def state_mean(u,F):
    d=F.transpose(1,0,2)
    p=CubicSpline(np.r_[u,u[0]+PER],np.concatenate((d,d[:1])),bc_type='periodic')
    return p.integrate(u[0],u[0]+PER)/PER


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    spec=cfg['operator'];clock=inlet.Clock(spec);nint=spec['regular_s'];ncap=spec['read_native_knots']
    start=time.perf_counter_ns();book=dict(phases=[],status='started')
    def file(name,**data):p=out/name;np.savez_compressed(p,**data);return inlet.file_info(p)
    def save():
        p=out/'temp-summary.json';book['inner_ns']=time.perf_counter_ns()-start
        p.write_text(json.dumps(inlet.plain(book),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,v):print('ANALYTIC_WIDENED_SHOULDER',k,json.dumps(inlet.plain(v),allow_nan=False),flush=True)
    b,h0,q,H=spec['cap'];S=b/h0;alpha=h0*q
    uh=PER*(np.arange(ncap)+.379)/ncap
    rr=np.unique(np.r_[np.linspace(0,clock.end,spec['read_radius_count']),np.linspace(.003,.035,17)])
    for beta in spec['beta']:
        wa=Waist(spec['R'],spec['d'],beta);tau=beta/spec['beta'][-1];h=h0+tau*(spec['terminal_h']-h0)
        true_inlet=true_waist_jet(wa,uh)
        row=dict(beta=beta,cap=[S*h,h,alpha/h,H],levels=[],start_support=wa.evaluate(np.array([0.,pi/2]))[1][[0,1],[0,1]].tolist())
        book['phases'].append(row);previous=None
        for k,lev in enumerate(spec['levels']):
            N=lev['angles'];flow=inlet.native.Evolution(clock,wa,N);u=flow.u
            rs=np.unique(np.r_[np.linspace(0,clock.floor,5+k*2),
                                np.linspace(clock.floor,clock.plateau,lev['rise_intervals']+1),
                                np.linspace(clock.plateau,clock.end,nint[k]+1)])
            SS=[];MM=[];T=[];raw_max=np.zeros(6);model_max=0.
            for i,s in enumerate(rs):
                if i:flow.advance(last,float(s),lev['max_step'],lev['cfl'])
                real,lmn,ms=flow.quantities(float(s));ell,m,n=lmn
                p,v,pp,q=clock.data(float(s));X,vel,e,ni=flow.body
                ar= dict(s=s,metric=np.array([p,v,pp,q]),frame=flow.body,state=flow.state,shape_lmn=lmn)
                src,_=primitive.data(flow.theta,u,flow.rho,flow.rhot,ar,clock)
                mean=state_mean(u,np.stack((X,vel,n[:,None]*ni)))
                SS.append(src);MM.append(mean);raw_max=np.maximum(raw_max,ms['given_frame_vs_position_six'])
                model_max=max(model_max,float(np.max(abs(np.linalg.eigvalsh(
                    np.stack((ell,m,m,n),axis=1).reshape(-1,2,2))))))
                T.append(file(f'analytic-waist-native-{beta:.3f}-{N}-{i:03}.npz',
                    s=s,metric=ar['metric'],frame=flow.body,state=flow.state,shape_lmn=lmn,
                    raw_native_six=real))
                last=float(s)
            Ssrc=np.array(SS);means=np.array(MM);shoulder=Shoulder(u,rs,Ssrc,means);samples=[]
            gmax=0.;kmax=0.;seam=np.zeros(3);closure=0.;cx=[];cn=[];radius=0.
            for s in rr:
                fld=shoulder.traces(float(s));W=six(fld,uh);ns,read=inlet.rim_measures(W,clock.data(float(s))[0])
                gmax=max(gmax,read['gram']);kmax=max(kmax,read['curvature'])
                radius=max(radius,read['maximum_radius']);seam=np.maximum(seam,fld.closure_error)
                closure=max(closure,float(np.linalg.norm(fld.closure[0])))
                samples.append(W);cx.append(W[0,::2]);cn.append(ns[::2])
            samples=np.array(samples);edge=shoulder.traces(clock.end);edge_u=PER*np.arange(spec['edge_angles'])/spec['edge_angles']
            lower=six(edge,edge_u);cap=graphs.cap_six(S,h,H,alpha,edge_u)
            obj=file(f'complete-analytic-waist-{beta:.3f}-{N}.npz',s=rs,u=u,theta=flow.theta,rho=flow.rho,rhot=flow.rhot,
                source=Ssrc,means=means,hardX=np.concatenate(cx),hardN=np.concatenate(cn),edge_u=edge_u,
                lower=lower,upper=cap,primitive='periodic-material-cubic',beta=beta,cap=row['cap'])
            rrout=file(f'analytic-waist-held-{beta:.3f}-{N}.npz',s=rr,u=uh,six=samples)
            r=dict(angles=N,steps=flow.steps,stations=len(rs),curvature=kmax,gram=gmax,radius=radius,
                   closure=closure,periodic_join_residuals=seam.tolist(),native_six_vs_model=raw_max.tolist(),
                   native_model_k=model_max,exact_inlet_six=np.linalg.norm(samples[0]-true_inlet,axis=-1).max(axis=1).tolist(),definition=obj,held=rrout,states=T)
            if previous is not None:
                z=np.linalg.norm(previous-samples,axis=3);peak=np.unravel_index(z[:,-1].argmax(),z[:,-1].shape)
                r.update(cross_all_six=z.max(axis=(0,2)).tolist(),cross_rim=z[-1].max(axis=1).tolist(),
                         worst_original_Xuu_site=[float(rr[peak[0]]),float(uh[peak[1]])])
            previous=samples;row['levels'].append(r);save()
            emit('level',dict(beta=beta,**{k:v for k,v in r.items() if k!='states'}))
    book['status']='complete';save();emit('complete',dict(inner_ns=book['inner_ns'],
        all=[dict(beta=row['beta'],support=row['start_support'],levels=[{k:v for k,v in z.items() if k!='states'} for z in row['levels']])
             for row in book['phases']]))


if __name__=='__main__':main()
