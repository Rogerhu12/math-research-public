#!/usr/bin/env python3
"""Fourth physical shape closure and the fifth scalar on the accepted, fixed R938 material.

The true spherical particulars are differentiated and integrated as finite
polynomials in z and conjugate(z). The zero-mode match, all fourth shape
traces and two independent fifth diagnostics are measured. Optional local
continuation changes the second valley angle and restores first/cubic zeros
for each proposed new metric. No previous coarse material scan is repeated.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root, brentq
import r938_unequal_cap_flux_columns_and_analytic_belt_width as pair
jet=pair.jet; flat=pair.flat


def add(a,b):
    z=a.copy()
    for k,v in b.items(): z[k]=z.get(k,0.)+v
    return {k:v for k,v in z.items() if v}


def scale(a,b): return {k:v*b for k,v in a.items() if v*b}


def mul(a,b):
    z={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            key=(i+k,j+l); z[key]=z.get(key,0.)+v*w
    return {k:v for k,v in z.items() if v}


def power(x,n):
    z={(0,0):1.}
    for _ in range(n): z=mul(z,x)
    return z


def conj(p): return {(b,a):v for (a,b),v in p.items()}
def dz(p): return {(a-1,b):a*v for (a,b),v in p.items() if a}
def intbar(p): return {(a,b+1):v/(b+1) for (a,b),v in p.items()}


class Sphere:
    def __init__(self,u,d):
        self.u=u; self.d=d; self.rad=np.tan(d/2); self.q=[{}]; self.h=[{(0,0):1.}]
    def step(self,j):
        B=[{} for _ in range(j+1)]
        for a in range(1,j):
            for b in range(1,j+1-a):
                if b<len(self.q) and a<len(self.q): B[a+b]=add(B[a+b],mul(self.q[a],conj(self.q[b])))
        M=[{(0,0):1.}]+[{} for _ in range(j)]; one={(0,0):1.,(1,1):1.}; hs={}; forcing={}; binomial=1.
        for m in range(1,j//2+1):
            out=[{} for _ in range(j+1)]
            for i in range(j+1):
                for k in range(j+1-i):
                    if M[i] and B[k]: out[i+k]=add(out[i+k],mul(M[i],B[k]))
            M=out; binomial*=((.5-m+1)/m); fac=binomial/16**m
            hs=add(hs,scale(mul(power(one,4*m),M[j]),fac))
            term1=mul(mul({(0,1):4*m},power(one,4*m-3)),M[j]); term2=mul(power(one,4*m-2),dz(M[j]))
            forcing=add(forcing,scale(add(term1,term2),4*fac))
        self.h.append(hs); self.q.append(intbar(forcing))
    def state(self,r,j):
        z=np.tan(r/2)*np.exp(1j*self.u)
        def ev(p):
            out=np.zeros(len(z),complex)
            for (k,l),v in p.items(): out+=v*z**k*np.conj(z)**l
            return out
        H=ev(self.h[j]).real; v=ev(self.q[j])*np.exp(2j*self.u)*(1+abs(z)**2)**2/4
        return H-v.real,v.imag,H+v.real
    def trace(self,j,k):
        l,m,n=self.state(self.d,j); p=np.sin(self.d)
        return p*p*co(l,self.u,k),k*p*p*si(m,self.u,k)
    def match(self,j,k,A):
        ap,fp=self.trace(j,k); h=(ap-A)/self.rad**k
        self.q[j]=add(self.q[j],{(k-2,0):h})
        return h


def co(v,u,k): return float((2 if k else 1)*np.mean(v*np.cos(k*u)))
def si(v,u,k): return float(2*np.mean(v*np.sin(k*u)))


class Caps:
    def __init__(self,n):
        self.u=2*np.pi*np.arange(n)/n
        self.cm=np.cos(np.outer(np.arange(11),self.u))
        self.sm=np.sin(np.outer(np.arange(11),self.u))
    def lower(self,b,n,data):
        p=data[0]; sy=np.sin(b); pd=-np.cos(b); z=data[1:16]
        _,e32,_,l,m,nn,l0,n0,l4,m4,n4,*_=jet.shape(p,pd,sy,n,z[:10])
        e36=(-m*m4-l*n4/2-nn*l4/2)*p/sy; a,f,c,j=data[16:]
        l32=a/(p*sy); m32=f/(2*p*p); n32=e32-n*a/sy**2
        l36=c/(p*sy); m36=j/(6*p*p); n36=e36-n*c/sy**2
        return [(l*self.cm[2],m*self.sm[2],nn*self.cm[2]),
                (l0+l4*self.cm[4],m4*self.sm[4],n0+n4*self.cm[4]),
                (l32*self.cm[2]+l36*self.cm[6],m32*self.sm[2]+m36*self.sm[6],n32*self.cm[2]+n36*self.cm[6])]
    @staticmethod
    def forcing(forms,j,lref):
        E=np.zeros_like(forms[0][0])
        for i in range(1,j):
            l,m,n=forms[i-1]; L,M,N=forms[j-i-1]; E+=m*M-l*N
        return E/lref
    def solve(self,pr,row,v,tol,c4=None,c6=None):
        material=pair.new.exact(row,v,max(1.2e-13,tol*.3))
        if c4 is None: c4=material['c4']
        if c6 is None: c6=-pair.third('two',pr,row,v,max(2.5e-13,tol*.3),c4,0.)['R36_true']/material['R6']
        cubic,path,zend,d=pair.third('two',pr,row,v,max(2.5e-13,tol*.3),c4,0.,0.,0.,c6,0.,keep=True)
        sphere=Sphere(self.u,d)
        for j,tr in ((1,{2:zend[1]}),(2,{4:zend[3]}),(3,{2:zend[16],6:zend[18]})):
            sphere.step(j)
            for k,A in tr.items(): sphere.match(j,k,A)
        sphere.step(4)
        y=np.zeros(11); y[[5,7,9]]=1.; quartic=[]
        # [A40,A44p,F44p,A48p,F48p,A44h,F44h,A48h,F48h,A10h,F10h].
        def form4(b,n,data,Q,A4=0.,A8=0.):
            p=data[0]; sy=np.sin(b); lref=sy/p; lower=self.lower(b,n,data)
            E=self.forcing(lower,4,lref); a0,a,f,aa,ff,ah,fh,bh,gh,*_=Q
            ls=(a0+(a+A4*ah)*self.cm[4]+(aa+A8*bh)*self.cm[8])/(sy*p)
            ms=((f+A4*fh)*self.sm[4]/4+(ff+A8*gh)*self.sm[8]/8)/p**2
            return lower+[(ls,ms,E-n*ls/lref)],E
        for start,w,angle,lower_sol in path:
            def equation(x,Q):
                b,n=angle(x); b=b[0]; n=n[0]; data=lower_sol(x); p=data[0]; sy=np.sin(b); pd=-np.cos(b)
                prev=self.lower(b,n,data); E=self.forcing(prev,4,sy/p); e0,e4,e8=[co(E,self.u,k) for k in (0,4,8)]
                A0,A,F,C,J,H,K,T,W,M,Q10=Q; U=sy/p**2; V=p*n/sy**2
                return w*np.array([sy*pd*e0,U*F+sy*pd*e4,16*(V*A-p*e4),U*J+sy*pd*e8,64*(V*C-p*e8),
                                   U*K,16*V*H,U*W,64*V*T,U*Q10,100*V*M])
            iv=solve_ivp(equation,(0.,1.),y,method='DOP853',rtol=tol,atol=tol*.001,max_step=1/8,dense_output=True)
            if not iv.success: raise ValueError(iv.message)
            quartic.append(iv.sol); y=iv.y[:,-1]
        a0,a,f,b,g,ah,fh,bh,gh,ten,ften=y
        ap,fp=sphere.trace(4,4); bp,gp=sphere.trace(4,8)
        h4=(fp+4*ap-f-4*a)/(fh+4*ah); h8=(gp+8*bp-g-8*b)/(gh+8*bh)
        for k,ak in ((4,a+h4*ah),(8,b+h8*bh)): sphere.match(4,k,ak)
        p=np.sin(d); l4,m4,n4=sphere.state(d,4); mean=float(a0-p*p*np.mean(l4))
        Qlast=quartic[-1](1.); endform=form4(d,1.,zend,Qlast,h4,h8)[0][-1]
        seam=[float(np.max(abs(q-dq))) for q,dq in zip(endform,(l4,m4,n4))]
        sphere.step(5); pa,pf=sphere.trace(5,2)
        fifth=np.zeros(3); scale5=0.
        for (start,w,angle,lower_sol),qsol in zip(path,quartic):
            def fifth_eq(x,y):
                b,n=angle(x); b=b[0]; n=n[0]; data=lower_sol(x); p=data[0]; sy=np.sin(b); pd=-np.cos(b)
                forms=form4(b,n,data,qsol(x),h4,h8)[0]
                e=co(self.forcing(forms,5,sy/p),self.u,2); A,F,I=y
                weight=4*p*data[1]+sy*pd*data[2]
                return w*np.array([sy*F/p**2+sy*pd*e,4*p*n*A/sy**2-4*p*e,weight*e])
            iv=solve_ivp(fifth_eq,(0.,1.),fifth,method='DOP853',rtol=tol,atol=tol*.001,max_step=1/8)
            if not iv.success: raise ValueError(iv.message)
            scale5=max(scale5,float(np.max(abs(iv.y)))); fifth=iv.y[:,-1]
        def disk(N):
            q,w=np.polynomial.legendre.leggauss(N); acc=0.
            for r,weight in zip(d*(q+1)/2,w*d/2):
                forms=[sphere.state(r,j) for j in range(1,5)]
                e=co(self.forcing(forms,5,1.),self.u,2); p=np.sin(r); A=zend[1]*(np.tan(r/2)/np.tan(d/2))**2
                acc+=weight*(4+2*np.cos(r))*p*A*e
            return float(acc)
        d1=disk(20); diskI=disk(40); I5=float(fifth[2]+diskI)
        R5=float(fifth[1]+2*fifth[0]-pf-2*pa); W=zend[1]*R5+I5
        return dict(c4=float(c4),c6=float(c6),R2=material['R2'],cubic_I=material['cubic'],true_cubic=cubic,
            R4=float(fh+4*ah),R8=float(gh+8*bh),R10=float(ften+10*ten),
            fourth_waist=[float(h4),float(h8)],fourth_spherical_Hopf=[float(sphere.q[4].get((2,0),0.)),float(sphere.q[4].get((6,0),0.))],
            mean_error=mean,fourth_full_shape_seam=seam,normalized_fourth_shape_seam=max(seam)/max(1.,*(np.max(abs(v)) for v in endform)),
            fifth_annular=float(fifth[2]),fifth_disk=diskI,independent_disk_20_40=abs(diskI-d1),
            fifth_Wronskian=I5,fifth_Robin=R5,independent_Robin_Wronskian_consistency=float(W),consistency_after_actual_first_Robin=float(W-(zend[2]+2*zend[1])*fifth[0]),
            fifth_accumulated_scale=scale5,lower_state_centre_material=material)


def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--finite-summary',required=True)
    ap.add_argument('--output',default='r938_fourth_shape_and_fifth_obstruction.json')
    ap.add_argument('--probe',type=float,default=.0025)
    args=ap.parse_args(); now=time.perf_counter_ns(); raw=Path(args.finite_summary).read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    if sha!='396a558473573b3a6d1503b5504311c0e6f9554d433392457caea367a1abc14b': raise ValueError('actual full cap receipt checksum')
    previous=json.loads(raw); a=next(x for x in previous['entry_trials'] if x.get('accepted'))
    if a['labels']!=['two','two'] or a['rows'][0]!=a['rows'][1]: raise ValueError('symmetric two-turn root expected')
    row=np.array(a['rows'][0]); v=a['beta'][0]; c4,f4,c6,f6,f3=a['centre_coefficients']
    if f4 or f6 or f3: raise ValueError('not the measured planar leading jets')
    flat.old.he.geometry('short-wide'); pr=flat.old.he.IntegratedProfile(720)
    output=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),frozen_input_sha=sha,
         fixed_parameters=row.tolist(),fixed_beta=v,actual_c4_c6=[c4,c6],fixed=[],new_local_probes=[])
    flat.save(args.output,output)
    for n,tol in ((32,2e-8),(48,3e-10),(64,3e-12)):
        y=Caps(n).solve(pr,row,v,tol,c4,c6)
        output['fixed'].append(dict(angle=n,tol=tol,**y)); output['elapsed_ns']=time.perf_counter_ns()-now; flat.save(args.output,output)
        print(json.dumps(dict(n=n,I5=y['fifth_Wronskian'],R5=y['fifth_Robin'],R8=y['R8'],seam=y['fourth_full_shape_seam'],
                              W=y['independent_Robin_Wronskian_consistency'])),flush=True)
    if args.probe<=0:return
    def shifted(valley,tol=1e-10):
        q=row.copy(); q[2]=valley
        def f(y):
            q[1]=y[0]
            if q[1]<=max(q[2],y[1])+.002 or not .02<y[1]<.45: raise ValueError('proposed local branch outside physical turns')
            w=pair.new.exact(q,float(y[1]),tol)
            return np.array([w['R2'],w['cubic']/1e5])
        rr=root(f,[row[1],v],tol=3e-10)
        r=f(rr.x); q[1]=rr.x[0]; b=float(rr.x[1])
        if np.linalg.norm(r)>.00001: raise ValueError('could not restore the true first/cubic conditions locally')
        val=Caps(44).solve(pr,q,b,max(tol,3e-10)); geo=pair.new.geometry(q[None],np.array([b]),2048)
        return dict(parameters=q.tolist(),beta=b,normalized_root_residual=r.tolist(),quartic_and_fifth=val,
                    geometry={k:float(z[0]) for k,z in geo.items()})
    for x in (row[2]-args.probe,row[2]+args.probe):
        try: state=shifted(x)
        except ValueError as exc: state=dict(valley=float(x),failure=str(exc))
        output['new_local_probes'].append(state); output['elapsed_ns']=time.perf_counter_ns()-now; flat.save(args.output,output)
    near=output['new_local_probes']
    if all('quartic_and_fifth' in v for v in near):
        a,b=[v['quartic_and_fifth'] for v in near]; slope=(b['fifth_Wronskian']-a['fifth_Wronskian'])/(2*args.probe)
        base=output['fixed'][-1]['fifth_Wronskian']; pred=-base/slope if slope else None
        output['local_valley_derivative']=slope; output['linearized_valley_displacement']=pred
        safe=(a['R4']*b['R4']>0 and a['R8']*b['R8']>0)
        if safe and a['fifth_Wronskian']*b['fifth_Wronskian']<0:
            x=brentq(lambda x:shifted(x)['quartic_and_fifth']['fifth_Wronskian'],
                     row[2]-args.probe,row[2]+args.probe,xtol=2e-10)
            chosen=shifted(x)
            chosen['same_fixed_fine']=Caps(64).solve(pr,np.array(chosen['parameters']),chosen['beta'],3e-12)
            output['local_triple_candidate']=chosen
    output['elapsed_ns']=time.perf_counter_ns()-now; flat.save(args.output,output)


if __name__=='__main__':
    main()
