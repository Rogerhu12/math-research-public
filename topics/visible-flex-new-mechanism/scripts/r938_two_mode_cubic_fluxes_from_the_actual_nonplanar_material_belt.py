#!/usr/bin/env python3
"""Two genuine first waist modes on a closed thick physical reference.

The upper cap is paired with its opposite by a horizontal half-turn. Mixed
centreline curvature and torsion enter through the exact finite rectifying
belt integral at the labelled rim. Both resonant cubic projections, every
other third harmonic and both seam means are measured independently.
"""
import argparse
from pathlib import Path
import hashlib
import json
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import r938_fourth_complete_polar_shape_and_new_fifth_waist_obstruction as legacy

TAU=2*np.pi


def smooth(x):return x**3*(10-15*x+6*x*x)
def integral(x):return x**4*(2.5-3*x+x*x)


def profile(omega,flat,eps=.001):
    t=np.arctan(1/omega)/(2*omega)
    if t<=2*eps:raise ValueError('shoulder too wide')
    # An optional genuine positive-potential plateau with w=constant at
    # the middle of the negative layer. The phase rate on each side goes
    # smoothly to zero there so q stays continuous for positive flat.
    blocks=[];phase=0.
    def add(width,kind):
        nonlocal phase
        if width<=0:return
        left=phase
        if kind=='up':step=lambda x:(smooth(x),integral(x))
        elif kind=='down':step=lambda x:(1-smooth(x),x-integral(x))
        elif kind=='on':step=lambda x:(1.,x)
        else:step=lambda x:(0.,0.)
        def op(x):
            r,d=step(x);w=omega*np.tan(2*omega*(left+width*d))
            return width,(1-r)*w*w-r*omega*omega
        blocks.append(op);phase+=width*step(1.)[1]
    add(.001,'off')
    add(eps,'up');add(t/2-eps,'on');add(eps,'down');add(flat,'off')
    add(eps,'up');add(t/2-eps,'on');add(eps,'down')
    if abs(phase-t)>1e-14:raise ValueError('actual phase moment differs')
    return blocks


class Metric:
    def __init__(self,blocks,tol=4e-12):
        self.blocks=[];J=np.arange(1.,13.)
        y=np.tile(np.eye(2)[None],(len(J),1,1));data=np.r_[y.ravel(),0.]
        for op in blocks:
            def rhs(x,z,op=op):
                h,q=op(x);A=z[:-1].reshape(-1,2,2);v=np.empty_like(A)
                v[:,0]=J[:,None]*A[:,1];v[:,1]=J[:,None]*q*A[:,0]
                return h*np.r_[v.ravel(),1/A[0,0,0]**2]
            iv=solve_ivp(rhs,(0,1),data,method='DOP853',rtol=tol,atol=tol*.003,
                         max_step=.09,dense_output=True)
            if not iv.success:raise ValueError(iv.message)
            self.blocks.append((op,iv.sol));data=iv.y[:,-1]
        A=data[:-1].reshape(-1,2,2);Y,V=A[0,:,0];self.D0=Y*Y-V*V;self.chi=np.sqrt(self.D0)
        if not Y>abs(V):raise ValueError('lost true unit-sphere tail')
        self.H=np.vstack((np.zeros(2),J[:,None]*(A[:,0]+A[:,1])))
        self.d=np.arccos(V/Y);self.width=-self.chi*self.H[4,1]/(4*self.H[4,0])
        if self.width<=0:raise ValueError('nonpositive physical torsional width')
        rad=np.hypot(1,self.width);kap=1.;minY=1.
        for op,sol in self.blocks:
            for t in np.linspace(0,1,129):
                zz=sol(t);F,G=zz[:4].reshape(2,2)[:,0];h,q=op(t);z=self.width+self.chi*zz[-1]
                den=self.D0+G*G;rad=max(rad,np.hypot(1/F,z));minY=min(minY,F)
                kap=max(kap,self.chi*F/np.sqrt(den),self.chi*abs(q)*F**3/den**1.5)
        pole=self.width+self.chi*data[-1]+(1-V/Y)/self.chi
        self.D=2*max(rad,abs(pole));self.kap=max(kap,self.chi)
        self.G=self.H[:,1]+np.arange(13)*self.width/self.chi*self.H[:,0]
        self.report=dict(positive_halfwidth=self.width,chi=self.chi,disk_angle=self.d,
                 size_sample=self.D,curvature_sample=self.kap,sampled_kappa_D_over_10=self.D*self.kap/10,
                 min_Y=minY,first_pair_residual=[self.H[2,0],self.G[4]],
                 curvature_columns=self.H[:,0].tolist(),torsional_columns=self.G.tolist())


def rim(waist,metr,nu,degree,rho_scale=1.):
    u=TAU*np.arange(nu)/nu
    # Keys (order,k,sector). theta receives c sin(ku)/k, g receives
    # c cos(ku)/(k^2-1), so c is the true centre curvature or mixed amplitude.
    nt=32;radius=.023*rho_scale/min(1e6,max(1.,max([abs(v)**(1/o) for (o,k,b),v in waist.items()])))
    ts=radius*np.exp(1j*TAU*np.arange(nt)/nt)
    M=np.arange(0,4*degree+1,2);vals=[]
    for s in ts:
        thp=np.ones(nu,dtype=complex);thpp=np.zeros(nu,complex)
        g=np.zeros(nu,complex);gp=g.copy();gpp=g.copy()
        for (j,k,sector),coef in waist.items():
            a=coef*s**j
            if sector=='curvature':
                thp+=a*np.cos(k*u);thpp-=k*a*np.sin(k*u)
            else:
                a/=k*k-1;g+=a*np.cos(k*u);gp-=k*a*np.sin(k*u);gpp-=k*k*a*np.cos(k*u)
        c=np.sqrt(1-g*g);cp=-g*gp/c;cpp=-(gp*gp+g*gpp)/c-g*g*gp*gp/(c**3)
        T=np.stack((0*g,c,g),axis=-1)
        U=np.stack((-c*thp,cp,gp),axis=-1);V=np.stack((-2*cp*thp-c*thpp,cpp-c*thp**2,gpp),axis=-1)
        kk=np.sqrt(np.sum(U*U,axis=1));tau=np.sum(np.cross(T,U)*V,axis=1)/kk**2
        phase=u+metr.width*tau/kk;E=np.exp(-1j*np.outer(M,phase));fac=np.where(M>0,2,1)
        A=fac*(E@kk)/nu;A[0]-=1.;B=-1j*metr.chi*fac*(E@tau)/nu
        vals.append(np.vstack((A,B)))
    return [(np.fft.fft(vals,axis=0)[j]/nt/radius**j)[:,:2*j+1] for j in range(1,degree+1)]


class Sphere(legacy.Sphere):
    def step(self,j):
        if j==1:
            self.h.append({});self.q.append({});return
        b={}
        for i in range(1,j):
            z={(v,u):np.conj(c) for (u,v),c in self.q[j-i].items()}
            b=legacy.add(b,legacy.mul(self.q[i],z))
        one={(0,0):1.,(1,1):1.}
        self.h.append(legacy.scale(legacy.mul(legacy.power(one,4),b),1/32))
        a=legacy.mul(legacy.mul({(0,1):4.},one),b)
        v=legacy.mul(legacy.power(one,2),legacy.dz(b))
        self.q.append(legacy.intbar(legacy.scale(legacy.add(a,v),1/8)))
    def ports(self,j,K):
        l,m,n=self.state(self.d,j);p=np.sin(self.d);f=np.where(K,2,1)
        E=np.exp(-1j*np.outer(K,self.u));return p*p*f*(E@l)/len(self.u),1j*p*p*f*(E@m)/len(self.u)
    def match_all(self,j,K,V):
        a,b=self.ports(j,K)
        for k,target,part in zip(K[1:],V[1:],a[1:]):
            self.q[j]=legacy.add(self.q[j],{(int(k)-2,0):(part-target)/self.rad**int(k)})


def propagate(metric,waist,n,nu,tol,rho=1.):
    ks=[np.arange(0,4*j+1,2) for j in range(1,n+1)]
    starts=np.cumsum([0]+[len(k) for k in ks]);nk=starts[-1]
    u=TAU*np.arange(nu)/nu;mat=[np.exp(1j*np.outer(k,u)) for k in ks]
    pos=rim(waist,metric,nu,n,rho)
    z=np.r_[np.concatenate([v[0] for v in pos]),np.concatenate([v[1] for v in pos])]
    for op,sol in metric.blocks:
        def rhs(x,z):
            h,q=op(x);Y,V=sol(x)[:4].reshape(2,2)[:,0]
            S=(metric.D0+V*V)/metric.D0;C=Y*V/(metric.D0+V*V)
            ae=[];be=[];ww=[];ad=[];bd=[]
            for j,(k,E) in enumerate(zip(ks,mat),1):
                lo,hi=starts[j-1:j+1];a=z[lo:hi];b=z[nk+lo:nk+hi]
                ae.append((a@E).real);be.append((-1j*b@E).real)
                f=np.zeros(nu)
                for i in range(1,j):
                    f+=be[i-1]*be[j-i-1]+q*ae[i-1]*ae[j-i-1]-ae[i-1]*ww[j-i-1]
                f*=S;ww.append(f);ff=(E.conj()@f)/nu*np.where(k,2,1)
                ad.append(k*b-C*ff);bd.append(k*(q*a-ff))
            return h*np.r_[np.concatenate(ad),np.concatenate(bd)]
        iv=solve_ivp(rhs,(0,1),z,method='DOP853',rtol=tol,atol=tol*.003,max_step=.12)
        if not iv.success:raise ValueError(iv.message)
        z=iv.y[:,-1]
    sphere=Sphere(u,metric.d);res=[];means=[]
    for j,k in enumerate(ks,1):
        lo,hi=starts[j-1:j+1];a=z[lo:hi];b=z[nk+lo:nk+hi];sphere.step(j)
        ap,bp=sphere.ports(j,k);res.append(k*(a+b-ap-bp))
        sphere.match_all(j,k,a);am,bm=sphere.ports(j,k)
        means.append([float((a[0]-am[0]).real),float((b[0]-bm[0]).imag)])
    return res,means


def measure(metric,x,y,nu=58,tol=2e-10,rho=1.):
    w={(1,2,'curvature'):x,(1,4,'mixed'):y}
    R,_=propagate(metric,w,2,nu,tol,rho)
    for k in (4,8):w[2,k,'curvature']=-R[-1][k//2].real/metric.H[k,0]
    for k in (2,6):w[2,k,'mixed']=-R[-1][k//2].imag/(metric.chi*metric.G[k])
    R,mean=propagate(metric,w,3,nu,tol,rho)
    report=dict(lower_nonzero_max=float(max(np.max(abs(r)) for r in R[:2])),means=mean,
            all_cubic_Robin={str(2*j):[float(r.real),float(r.imag)] for j,r in enumerate(R[2])},
            required_second_centreline={str(k):v for k,v in w.items() if k[0]==2})
    return np.array([R[2][1].real,R[2][2].imag]),report


def cubic(metric,nu,tol):
    X,rx=measure(metric,1,0,nu,tol);Y,ry=measure(metric,0,1,nu,tol)
    Z,rz=measure(metric,1,1,nu,tol)
    P,Q,R,S=X[0],Z[0]-X[0],Z[1]-Y[1],Y[1]
    den=max(1e-25,np.hypot(P,Q)*np.hypot(R,S))
    ratio=-P/Q if Q else None
    return dict(coefficients=[P,Q,R,S],det=P*S-Q*R,normalized_det=(P*S-Q*R)/den,
        necessary_y_squared_over_x_squared=ratio,pure_cross_leakage=[X[1],Y[0]],entrances=[rx,ry,rz])

def complete(metric,x,y,nu,tol,rho):
    target,entry=measure(metric,x,y,nu,tol,rho)
    w={(1,2,'curvature'):x,(1,4,'mixed'):y}
    v,_=propagate(metric,w,2,nu,tol,rho)
    for k in (4,8):w[2,k,'curvature']=-v[-1][k//2].real/metric.H[k,0]
    for k in (2,6):w[2,k,'mixed']=-v[-1][k//2].imag/(metric.chi*metric.G[k])
    skipped=[]
    for k in range(2,13,2):
        ar,br=entry['all_cubic_Robin'][str(k)]
        if k!=2:
            h=metric.H[k,0]
            if abs(h)<1e-7:skipped.append([k,'curvature',h,ar])
            else:w[3,k,'curvature']=-ar/h
        if k!=4:
            h=metric.chi*metric.G[k]
            if abs(h)<1e-7:skipped.append([k,'mixed',h,br])
            else:w[3,k,'mixed']=-br/h
    v,mean=propagate(metric,w,3,nu,tol,rho)
    return dict(actual_cubic_R_after_real_centreline={str(k):[v[-1][k//2].real,v[-1][k//2].imag] for k in range(2,13,2)},
                all_seam_means=mean,other_resonances=skipped,
                true_controls=[[j,k,t,c] for (j,k,t),c in w.items() if j>1],
                lower=entry['lower_nonzero_max'],starting_two_fluxes=target.tolist())


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',default='r938_mixed_cubic_true_waist.json')
    ap.add_argument('--state-dir',default='r938_mixed_cubic_true_waist_states')
    args=ap.parse_args();start=time.perf_counter_ns();dest=Path(args.state_dir);dest.mkdir(parents=True,exist_ok=True)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),old_material_searches=0,
             first_mode_solves=0,rows=[],brackets=[],fixed_refinements=[])
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-start;legacy.flat.save(args.output,out)
    save();rows=[]
    for flat in (0.,.06,.18):
        for omega in (.74,.86,.95,1.,1.09,1.22,1.37):
            try:
                met=Metric(profile(omega,flat));m=cubic(met,52,1e-9)
                data=dict(omega=omega,flat=flat,geometry=met.report,**m)
                rows.append(data);out['rows'].append(data)
            except (ValueError,OverflowError,FloatingPointError) as ex:
                out['rows'].append(dict(omega=omega,flat=flat,error=str(ex)))
            save()
    if rows:
        file=dest/'true_mixed_waist_coefficients.npz'
        np.savez_compressed(file,parameters=[[r['omega'],r['flat']] for r in rows],
            geometry=[[r['geometry'][k] for k in ('chi','positive_halfwidth','disk_angle','size_sample','curvature_sample')] for r in rows],
            cubic=[r['coefficients'] for r in rows],det=[r['normalized_det'] for r in rows])
        out['state']=dict(name=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest());save()
    def near_pole(a,b):
        return any(a['geometry'][sector][j]*b['geometry'][sector][j]<=0
            for sector,js in [('curvature_columns',(4,8)),('torsional_columns',(2,6))] for j in js)
    for flat in (0.,.06,.18):
        r=sorted([q for q in rows if q['flat']==flat],key=lambda q:q['omega'])
        for a,b in zip(r[:-1],r[1:]):
            if a['normalized_det']*b['normalized_det']>=0 or near_pole(a,b):continue
            na=dict(flat=flat,bracket=[a['omega'],b['omega']]);out['brackets'].append(na)
            try:
                def F(w):return cubic(Metric(profile(w,flat)),56,5e-10)['normalized_det']
                omega=brentq(F,a['omega'],b['omega'],xtol=2e-9)
                met=Metric(profile(omega,flat));ans=cubic(met,68,8e-12)
                item=dict(omega=omega,flat=flat,geometry=met.report,**ans);na['candidate']=item
                if ans['necessary_y_squared_over_x_squared'] is not None and ans['necessary_y_squared_over_x_squared']>0:
                    rr=np.sqrt(ans['necessary_y_squared_over_x_squared'])
                    na['actual_all_third']=complete(met,1.,rr,76,6e-12,.72)
            except (ValueError,OverflowError,FloatingPointError) as ex:na['error']=str(ex)
            save()
    def rank(v):
        r=v['necessary_y_squared_over_x_squared']
        return (r is None or r<=0,v['geometry']['sampled_kappa_D_over_10']>=1,abs(v['normalized_det']))
    checks=sorted(rows,key=rank)[:2]
    for r in checks:
        met=Metric(profile(r['omega'],r['flat']));cs=cubic(met,72,8e-12);P,Q,R,S=cs['coefficients']
        vec,rep=measure(met,.6,-.8,76,6e-12,.71);pred=np.array([.6*(.36*P+.64*Q),-.8*(.36*R+.64*S)])
        chosen=cs['necessary_y_squared_over_x_squared']
        out['fixed_refinements'].append(dict(parameters=[r['omega'],r['flat']],fine=cs,
           actual_independent_mixed_direction=vec.tolist(),cubic_prediction=pred.tolist(),difference=(vec-pred).tolist(),
           all_true_third=complete(met,1.,np.sqrt(chosen) if chosen is not None and 0<chosen<100 else .8,72,8e-12,.82)))
        save()
    out['status']='completed two-mode cubic projections on physically closed references';save()
    print(json.dumps(dict(rows=len(rows),brackets=len(out['brackets']),elapsed_ns=out['elapsed_ns'])),flush=True)


if __name__=='__main__':main()
