"""Join the real moving rectifying rim to a whole exact common hemisphere by a finite-width nonflat annulus.

Outer two jets come from the complete nonlinear material strip. Scaled backward
differences are multiplied by the vanishing Hermite factors before evaluation,
so no angular Fourier reconstruction or thin cutoff is used.
"""
import json
import sys
import time
from pathlib import Path
from math import comb
import numpy as np
from numpy.polynomial import Polynomial as P
import r940_fit_a_complete_nonflat_polar_disk_to_the_actual_closed_rectifying_rim_with_exact_two_jet_sewing_and_joint_full_triangle_metric_updates as fit

X=P([0,1]);Z=1-X
H00=Z**3*(1+3*X+6*X**2)
H10=Z**3*(1+3*X)
H01=X**3*(10-15*X+6*X**2)
H11=X**3*(-4+7*X-3*X**2)
H21=X**3*Z**2/2
EX=np.array([1.,0,0])
OR=np.array([0.,0,fit.native.disk.HEIGHT])
class Hemisphere:
    def __init__(self,rim,L,R,C,decay):
        self.rim,self.L,self.R,self.C=rim,L,R,C
        self.r0=np.pi*R/(2*L+np.pi*R)
        self.beta=np.pi/(2*self.r0);self.speed=L/(1-self.r0)
        eta=.07;self.eta=eta
        n=L*H10/(2*eta);m=L**2*Z**(3+decay)/(2*eta**2)
        self.w=[H00+3*n+m,-4*n-2*m,n+m]
    def core(self,r,t):
        a=self.beta*r;rad=self.R*np.sin(a);z=self.R*np.cos(a)
        U=np.stack([0*t,np.sin(t),np.cos(t)],axis=1);D=np.stack([0*t,np.cos(t),-np.sin(t)],axis=1)
        return np.stack([OR+fit.sc(self.C+z,EX)+fit.sc(rad,U),
                self.beta*(-fit.sc(rad,EX)+fit.sc(z,U)),fit.sc(rad,D),
                -self.beta**2*(fit.sc(z,EX)+fit.sc(rad,U)),self.beta*fit.sc(z,D),-fit.sc(rad,U)])
    def jet(self,r,t):
        r,t=np.broadcast_arrays(r,t);r=r.ravel();t=t.ravel();inside=r<=self.r0
        full=np.empty((6,len(r),3));full[:,inside]=self.core(r[inside],t[inside])
        r=r[~inside];t=t[~inside];x=(1-r)/(1-self.r0);eta=self.eta
        y=np.zeros((6,len(t),3))
        for j,p in enumerate(self.w):
            q=-j*eta;F=self.rim.jet(fit.W+q*x,t)
            a=p(x);ap=p.deriv()(x);app=p.deriv(2)(x)
            y[0]+=fit.sc(a,F[0]);y[1]+=fit.sc(ap,F[0])+fit.sc(q*a,F[1]);y[2]+=fit.sc(a,F[2])
            y[3]+=fit.sc(app,F[0])+fit.sc(2*q*ap,F[1])+fit.sc(q*q*a,F[3])
            y[4]+=fit.sc(ap,F[2])+fit.sc(q*a,F[4]);y[5]+=fit.sc(a,F[5])
        u=np.stack([0*t,np.sin(t),np.cos(t)],axis=1);du=np.stack([0*t,np.cos(t),-np.sin(t)],axis=1)
        ring=self.R*H01-self.L**2/self.R*H21
        for i,dr in ((0,0),(1,1),(3,2)):
            y[i]+=fit.sc(H01.deriv(dr)(x),OR+self.C*EX)+fit.sc(self.L*H11.deriv(dr)(x),EX)+fit.sc(ring.deriv(dr)(x),u)
        y[2]+=fit.sc(ring(x),du);y[4]+=fit.sc(ring.deriv()(x),du);y[5]-=fit.sc(ring(x),u)
        f=-1/(1-self.r0);y*=np.array([1,f,1,f**2,f,1])[:,None,None]
        full[:,~inside]=y
        return full

class InteriorModes:
    def __init__(self,r0,degree=12,rad=3):
        self.r0=r0
        self.list=[(m,j,sine) for m in range(degree+1) for j in range(rad) for sine in range(1+int(m>0))]
        self.rads=[128*comb(rad-1,j)*X**(3+j)*Z**(3+rad-1-j) for j in range(rad)]
    def jet(self,r,t):
        x=(1-r)/(1-self.r0);active=(r>self.r0);f=-1/(1-self.r0)
        out=[]
        for dr,dt in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            rr=[p.deriv(dr)(np.clip(x,0,1))*f**dr*active for p in self.rads];cols=[]
            for m,j,sn in self.list:
                a=np.exp(1j*m*t)*(1j*m)**dt
                cols.append(rr[j]*(a.imag if sn else a.real))
            out.append(np.stack(cols,axis=1))
        return np.stack(out)

def sample(r0,n,m,phase):
    radial=np.unique(np.r_[.01,r0*np.linspace(.05,.98,4),r0,np.linspace(r0+.002,.998,n),1.])
    r,t=np.meshgrid(radial,2*np.pi*(np.arange(m)+phase)/m,indexing='ij')
    return r.ravel(),t.ravel()

def stats(work,held):
    return max(fit.row_score(work),fit.row_score(held))
def family(lam,anchors,coeff,design):
    j=np.clip(np.searchsorted(-anchors,-lam,side='right')-1,0,len(anchors)-2)
    v=(anchors[j]-lam)/(anchors[j]-anchors[j+1]);a=v**3*(10+v*(-15+6*v))
    cap=Hemisphere(fit.Rim(lam),*design);basis=InteriorModes(cap.r0)
    return cap,basis,(1-a)*coeff[j]+a*coeff[j+1]
def main(cfg,out):
    out.mkdir(exist_ok=True);tic=time.perf_counter();phases=np.array(cfg['phases']);rims=[fit.Rim(l) for l in phases]
    screening=[]
    for d in cfg['designs']:
        caps=[Hemisphere(r,*d) for r in rims];r0=caps[0].r0;fit.S=caps[0].speed
        r,t=sample(r0,19,49,.41);b=InteriorModes(r0);B=b.jet(r,t);co=np.zeros((len(phases),len(b.list),3))
        F=[z.jet(r,t) for z in caps];work=fit.profile(F,B,co,r,t,rims[0].scale)
        screening.append(dict(design=d,work=work))
    selected=min(screening,key=lambda a:fit.row_score(a['work']))
    d=selected['design'];caps=[Hemisphere(z,*d) for z in rims];r0=caps[0].r0;fit.S=caps[0].speed
    basis=InteriorModes(r0);co=np.zeros((len(phases),len(basis.list),3))
    r,t=sample(r0,20,65,.15);rr,tt=sample(r0,37,113,.37)
    base=[z.jet(r,t) for z in caps];heldbase=[z.jet(rr,tt) for z in caps];B=basis.jet(r,t);BB=basis.jet(rr,tt)
    work=fit.profile(base,B,co,r,t,rims[0].scale);held=fit.profile(heldbase,BB,co,rr,tt,rims[0].scale)
    print('DIRECT_HEMISPHERE_BASE',json.dumps(selected),json.dumps(held),flush=True)
    hist=[dict(work=work,held=held)];rimerr=[]
    thetas=np.linspace(0,2*np.pi,137,endpoint=False)
    for z in caps:
        a=z.jet(np.ones(len(thetas)),thetas)
        true=z.rim.jet(np.full(len(thetas),fit.W),thetas)*np.array([1,-fit.S,1,fit.S**2,-fit.S,1])[:,None,None]
        rimerr.append(float(abs(a-true).max()))
    assert max(rimerr)<2e-8
    for j in range(cfg['steps']):
        change=fit.optimization_direction(base,B,co,r,basis)
        for step in (1.,.6,.3,.12,.05,.02,.008):
            v=co+step*change
            A=fit.profile(base,B,v,r,t,rims[0].scale);H=fit.profile(heldbase,BB,v,rr,tt,rims[0].scale)
            if fit.row_score(A)<fit.row_score(work)-1e-6 and fit.row_score(H)<fit.row_score(held)-1e-6:
                co=v;work=A;held=H;hist.append(dict(step=step,work=A,held=H));break
        else:break
    WW,fields,E,_=fit.full_metrics(heldbase,BB,co);obs=[]
    for z in caps:
        O=fit.native.disk_obstacles(z.rim.lam)
        sr,st=np.meshgrid(np.linspace(0,fit.W,13),2*np.pi*np.arange(489)/489,indexing='ij')
        ff=z.rim.jet(sr,st);nn=np.cross(ff[1],ff[2]);nn/=np.linalg.norm(nn,axis=1)[:,None]
        O['annulus']=(ff[0],nn);obs.append(O)
    geoms,D=fit.cap_stats(WW,obs,rr)
    hot=[]
    for j,(w,f) in enumerate(zip(WW,fields)):
        k=np.unravel_index(np.argmax(abs(f[5])),f[5].shape);g=np.unravel_index(np.argmax(abs(E[j])),E[j].shape)
        hot.append(dict(k=[float(rr[k[0]]),float(tt[k[0]]),float(f[5][k])],g=[float(rr[g[0]]),float(tt[g[0]]),float(E[j][g])]))
        np.savez_compressed(out/f'complete-direct-hemisphere-disk-{j}.npz',r=rr,t=tt,W=w,G=f[1],K=f[5],N=f[2],II=f[4],relative_eig_minus_one=E[j])
    np.savez_compressed(out/'full-hemisphere-and-band-family.npz',anchors=phases,coeff=co,design=d,modes=basis.list)
    result=dict(hemisphere_radius=d[1],positive_core_area=2*np.pi*d[1]**2,positive_core_gauss_integral='2*pi',design=d,screening=screening,
                exact_seam_audits=rimerr,history=hist,work=work,held=held,hotspots=hot,actual_initial_diameter_lower=D,
                geometries=geoms,seconds=time.perf_counter()-tic)
    (out/'summary.json').write_text(json.dumps(result)+'\n')
    print('DIRECT_HEMISPHERE_RETURN',json.dumps({k:v for k,v in result.items() if k not in ('screening','geometries','history')}),json.dumps(geoms),flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
