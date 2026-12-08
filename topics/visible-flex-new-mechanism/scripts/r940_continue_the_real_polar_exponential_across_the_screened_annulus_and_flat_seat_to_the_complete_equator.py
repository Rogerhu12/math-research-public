"""Evaluate the physical geodesic exponential across the literal cap seam, screened annulus and entire cylindrical waist."""
import json
import sys
from pathlib import Path

import numpy as np

from joined_material import member
from actual_closed_waist import restored_gamma
from closed_C2_disk import val
from screened_C2_disk import Screened


class Ring(Screened):
    def initialize_chart(self,root):
        self.initialize()
        self.gfun=restored_gamma(root,self.R*2*np.pi,dict(waist_parameters=[0.,0.]))
        self.gamma_fft=np.fft.rfft(self.G[0],axis=0)/self.n
        self._spec_cache={}
        self.slope=.75;self.mode_cut=6

    def chart(self,v,u):
        table=self._spec_cache.get(v)
        if table is None:
            W=self.radial_filter(v,self.slope,self.mode_cut)
            base=np.array([[val(c,v/self.w,self.w,k) for c in self.end_basis] for k in range(3)])
            mode=np.einsum('dmk,mkj->dkj',W+base[:,:,None],self.delta_hat)
            mode+=base[:,0,None,None]*self.gamma_fft[None,:,:]
            mode[0,0,1]+=self.h+v;mode[1,0,1]+=1
            # Real continuous interpolation has unit endpoint and double interior positive frequencies.
            mode[:,1:-1]*=2
            data=np.concatenate([mode[d]*(1j*self.m[:,None])**j for j,d in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
            fac=np.array([1-base[0,0],1-base[0,0],-base[1,0],1-base[0,0],-base[1,0],-base[2,0]])
            table=(data,fac)
            if len(self._spec_cache)>8:self._spec_cache.clear()
            self._spec_cache[v]=table
        ff,fac=table
        z=np.exp(1j*np.outer(u,self.m));out=(z@ff).real.reshape(len(u),6,3).transpose(1,0,2)
        P,T,A=self.gfun(self.R*np.mod(u,2*np.pi));T*=self.R;A*=self.R**2
        for b,p,c in zip(out,(P,T,P,A,T,P),fac):b+=c*p
        # Increasing t=w-v goes from the cap rim toward the physical cylinder.
        out[2]*=-1;out[4]*=-1
        return out

    def rhs(self,t,s):
        u,p,ell,j,jp=s.T
        if t<self.w:
            X,U,V,UU,UV,VV=self.chart(self.w-t,u)
            H=(U*U).sum(1);B=(U*V).sum(1);C=(V*V).sum(1);det=H*C-B*B
            T2=(H-p*p)/np.maximum(det,1e-12)
            dt=np.sqrt(np.maximum(T2,.001))
            du=(p-B*dt)/H
            n=np.cross(U,V);n/=np.linalg.norm(n,axis=1)[:,None]
            K=((n*UU).sum(1)*(n*VV).sum(1)-(n*UV).sum(1)**2)/det
            force=(U*UU).sum(1)*du*du+((V*UU).sum(1)+(U*UV).sum(1))*du*dt+(V*UV).sum(1)*dt*dt
        else:
            H=np.full(len(p),self.R**2);T2=1-p*p/H
            dt=np.sqrt(np.maximum(T2,.001));du=p/H;force=np.zeros(len(p));K=force.copy()
        return np.stack([du/dt,force/dt,1/dt,jp/dt,-K*j/dt],axis=1),T2


def trace(W,cap,steps,decimate):
    ss=cap['geodesic_state'][-1,::decimate];origin=cap['angle'][::decimate];u,angle,L,j,jp=ss.T
    R,H,*_=W.W.jets(1.,u);T=np.cos(angle-u)[:,None]*R+np.sin(angle-u)[:,None]*H;T/=np.linalg.norm(T,axis=1)[:,None]
    p=(T*H).sum(1)
    s=np.stack([u,p,L,j,jp],axis=1)
    grid=np.unique(np.r_[np.linspace(0,W.w,steps+1),np.linspace(0,.02,21),.45]);alive=np.ones(len(p),bool)
    rows=[s.copy()];ts=[0.];min_t=1.;least_j=float(j.min())
    goal0=W.W.target_length;goal=goal0+W.w+W.h
    def report(x):
        uu,pp,ll,jj,jp=x.T;ph=uu-origin;n=len(uu)
        def ds(a):return np.fft.irfft(1j*np.arange(n//2+1)*np.fft.rfft(a),n=n)
        du=1+ds(ph);ph=ph-ph.mean()
        return dict(length=[float(ll.min()),float(ll.max())],phase_peak=float(abs(ph).max()),angle_speed=[float(du.min()),float(du.max())],
                    cylindrical_obliquity=float(abs(pp/W.R).max()),jacobi=[float(jj.min()),float(jj.max())],
                    first_variation_error=float(abs(ds(ll)-pp*du).max()),
                    jacobi_flux_error=float(abs(jj-np.sqrt(np.maximum(W.R**2-pp**2,0))*du).max()))
    for i,(t,b) in enumerate(zip(grid,grid[1:])):
        d=b-t;mid=(t+b)/2
        a,c1=W.rhs(t,s);bb,c2=W.rhs(mid,s+d*a/2);c,c3=W.rhs(mid,s+d*bb/2);e,c4=W.rhs(b,s+d*c)
        cm=np.minimum.reduce([c1,c2,c3,c4]);alive&=cm>.001
        if not alive.all():raise ArithmeticError(('outward travel lost at physical annulus',i,int((~alive).sum()),float(cm.min())))
        s+=d*(a+2*bb+2*c+e)/6
        least_j=min(least_j,float(s[:,3].min()));min_t=min(min_t,float(np.sqrt(cm.min())))
        if i%2==0 or i==len(grid)-2:rows.append(s.copy());ts.append(b)
    entering=report(s)
    p=s[:,1].copy();co=np.sqrt(1-(p/W.R)**2)
    for t in np.linspace(0,W.h,25)[1:]:
        dd=t/(24*t/W.h) if t else 0.
        ld=dd/co;s[:,0]+=ld*p/W.R**2;s[:,2]+=ld;s[:,3]+=s[:,4]*ld
        ts.append(W.w+t);rows.append(s.copy())
    final=report(s);least_j=min(least_j,float(s[:,3].min()))
    return dict(angles=len(origin),steps=steps,through=int(alive.sum()),target_to_flat_entry=goal0+W.w,target_to_equator=goal,
                minimum_annular_parameter_speed=min_t,least_jacobi=least_j,at_flat_entry=entering,at_equator=final,
                equatorial_radial_log_peak=float(np.max(abs(2*np.log(np.maximum(s[:,3],1e-18)/W.R))))),dict(t=np.array(ts),states=np.array(rows),origin=origin)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    folder=root/str(cfg['parent_archive'])
    with np.load(member(folder,cfg['parent_member'])) as z:data={k:z[k] for k in z}
    with np.load(member(folder,'new-physical-disk-complete-geodesic-jacobi-fields.npz')) as z:cap={k:z[k] for k in z}
    W=Ring(data,root,4096);W.initialize_chart(root)
    uu=W.u[::67];audit=[]
    for v in (0.,.107,.27,.4298,.45):
        F,_=W.corrected(v,W.slope,W.mode_cut)
        X,U,V,UU,UV,VV=W.chart(v,uu)
        j,jp,_=W.j(v);a=W.R*j
        actual=np.stack([X,U/a,-V,(UU-a*W.R*jp*V)/a**2,(-UV-jp/j*U)/a,VV])
        audit.append(float(abs(F[:,::67]-actual).max()))
    if max(audit)>2e-6:raise ArithmeticError(('continuous annulus source does not reproduce its world six jets',audit))
    print('OFFGRID_ANNULUS_FORMULA_AGAINST_TRUE_THREE_COMPONENT_SOURCE',json.dumps(audit),flush=True)
    logs=[]
    for n,dec in ((128,2),(256,1)):
        rep,fields=trace(W,cap,n,dec)
        print('COMPLETE_REGISTERED_PHYSICAL_EXPONENTIAL_FROM_POLE_TO_EQUATOR',json.dumps(rep),flush=True);logs.append(rep)
        np.savez_compressed(out/f'complete-polar-to-equatorial-rays-in-the-actual-annulus-{192//dec}.npz',**fields)
    (out/'whole-physical-sphere-polar-exponential-and-equator-registry.json').write_text(json.dumps(logs))


if __name__=='__main__':
    main()
