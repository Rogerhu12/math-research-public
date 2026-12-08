"""Price the true curved metrics throughout a finite, uniformly thick family of closed lifted carriers."""
import json
import sys
from pathlib import Path

import numpy as np

from complete_green_kernel import PhysicalHemisphere, emit
from truly_lifted_disk import LiftedCoreDisk
from rounded_disk_source import smooth


class LiftedHemisphere(PhysicalHemisphere):
    def metric(self,i,bc):
        ids=np.asarray(i);q=self.Xref[ids];ob=self.obj
        pt=np.einsum('j,fjk->fk',bc,q) if np.ndim(bc)==1 else np.einsum('fj,fjk->fk',bc,q)
        kind=self.kind[ids];g=np.empty((len(ids),2,2))
        def gram(which,ts,vs):
            for k,vec in enumerate((ts,vs)):
                g[which,k,k]=np.einsum('ij,ij->i',vec,vec)
            g[which,0,1]=g[which,1,0]=np.einsum('ij,ij->i',ts,vs)
        R=ob.outer_radius;fpp=-2*ob.height/ob.horizontal_bound**2
        for part in (0,1,2):
            ix=np.flatnonzero(kind==part)
            if len(ix)==0:continue
            s,v=pt[ix].T
            if part==2:
                fp=fpp*s;factor=(1+fp**2)*(1-R*fpp/(1+fp**2)**1.5)**2
                g[ix,0,0]=factor;g[ix,1,1]=1.;g[ix,0,1]=g[ix,1,0]=0.;continue
            Z,N=ob.curve_data(s);k=-np.real(Z[:,3]*np.conj(N[:,0]));T=Z[:,1];N=N[:,0];Z=Z[:,0]
            if part==1:
                B=Z-ob.depth*N;Bs=(1-ob.depth*k)*T;step=self.P/self.na
                j=np.floor(s/step).astype(int);eta=s/step-j;j%=self.na
                C=self.fac*((1-eta)*self.top[j]+eta*self.top[(j+1)%self.na]);Cs=self.fac*(self.top[(j+1)%self.na]-self.top[j])/step
                x=(v*B+(1-v)*C).real;fp=fpp*x;factor=(1+fp*fp)*(1-R*fpp/(1+fp*fp)**1.5)**2
                U=v*Bs+(1-v)*Cs;V=B-C
                for a,term in enumerate((U,V)):
                    g[ix,a,a]=factor*term.real**2+term.imag**2
                g[ix,0,1]=g[ix,1,0]=factor*U.real*V.real+U.imag*V.imag;continue
            wall=v<=ob.H
            if np.any(wall):
                y=v[wall];a0=ob.strip_start;d0=ob.strip_width
                u=np.clip((y-a0)/d0,0.,1.);w=2*u-1;q0=1-w*w
                b=ob.amplitude*q0**3;by=-12*ob.amplitude*w*q0**2/d0
                delta=ob.H-a0-d0;chi,cp,_=smooth((y-a0-d0)/delta)
                x=(Z[wall]-R*N[wall]).real;f=ob.height+.5*fpp*x*x
                ys=chi*fpp*x*(1-R*k[wall])*T[wall].real;yv=1+cp*f/delta
                hor=(1+b*k[wall])*T[wall];vert=by*N[wall]
                gram(ix[wall],np.stack((hor.real,ys,hor.imag),axis=-1),np.stack((vert.real,yv,vert.imag),axis=-1))
            roll=~wall
            if not np.any(roll):continue
            ur=v[roll]-ob.H;uq,inv=np.unique(ur,return_inverse=True)
            pos,th,k0,_,dt,_=ob.inner_from_outer(uq);depth=R+pos[0,inv]
            sn=np.sin(th[inv]);co=np.cos(th[inv]);dt=dt[inv];thv=k0[inv]*dt
            n=N[roll];t=T[roll];xz=Z[roll]-depth*n;fp=fpp*xz.real
            bs=(1-depth*k[roll])*t;bv=-sn*dt*n
            base_s=np.stack((bs.real,fp*bs.real,bs.imag),axis=-1)
            base_v=np.stack((bv.real,co*dt+fp*bv.real,bv.imag),axis=-1)
            raw=np.stack((co*n.real-fp*sn,sn,co*n.imag),axis=-1)
            us=k[roll]*t
            raw_s=np.stack((co*us.real-fpp*bs.real*sn,np.zeros(len(bs)),co*us.imag),axis=-1)
            raw_v=np.stack((-sn*thv*n.real-fpp*bv.real*sn-fp*co*thv,co*thv,-sn*thv*n.imag),axis=-1)
            norm=np.linalg.norm(raw,axis=1);nn=raw/norm[:,None]
            def off(base,der):
                return base+R*(der-nn*np.einsum('ij,ij->i',der,nn)[:,None])/norm[:,None]
            gram(ix[roll],off(base_s,raw_s),off(base_v,raw_v))
        J=self.jac[ids];gg=J@g@J.swapaxes(1,2)
        det=gg[:,0,0]*gg[:,1,1]-gg[:,0,1]**2
        self.Jmin=min(self.Jmin,float(det.min()))
        if np.any(det<=0):raise ArithmeticError('nonpositive actual curved-cell metric')
        return gg,det


def physical_checks(ob,out,key):
    na=256;phi=2*np.pi*np.arange(na)/na
    y=ob.contour_rows(32);v=np.r_[y[y>=ob.h]-ob.h,ob.plane_start+np.linspace(0,.013,13),ob.plane_start+np.linspace(.013,ob.angle_end,64)]
    rows=np.unique(np.r_[np.exp(-ob.sigma*v),np.arange(1,65)/64])
    p=np.r_[0j,(rows[:,None]*np.exp(1j*phi)).ravel()]
    W=np.concatenate([ob.evaluate(p[i:i+4096]) for i in range(0,len(p),4096)])
    T=W[:,1:3];cr=-np.cross(T[:,0],T[:,1]);nn=cr/np.linalg.norm(cr,axis=1)[:,None]
    G=T@T.swapaxes(1,2);B=np.zeros_like(G)
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):B[:,a,b]=B[:,b,a]=np.einsum('ij,ij->i',nn,W[:,3+k])
    L=np.linalg.inv(np.linalg.cholesky(G));kappa=np.linalg.eigvalsh(L@B@L.swapaxes(1,2))
    eig=np.linalg.eigvalsh(G);logs=np.log(eig[1:]).reshape(len(rows),na,2);rad=logs.mean(axis=(1,2))
    C=W[:,0]-.89*nn;proj=np.zeros_like(C);proj[:,1]=np.clip(C[:,1],-ob.H,ob.H)
    testv=np.r_[.02,.16,.255,.271,ob.fillet_start+ob.outer_ramp*.6,ob.fillet_start+.4*ob.fillet_length,ob.plane_start-.013,ob.plane_start+.04,ob.plane_start+.45,ob.plane_start+2.11]
    test=np.exp(-ob.sigma*testv+1j*np.linspace(.2,1.6,len(testv)));ref=ob.evaluate(test);errs=[]
    for i,d in enumerate((1,1j)):
        e=1e-7;hi=ob.evaluate(test+e*d);lo=ob.evaluate(test-e*d)
        for a,b in ((0,1+i),(1,3+i),(2,4+i)):
            errs.append(float(np.max(abs((hi[:,a]-lo[:,a])/(2*e)-ref[:,b])/(1+abs(ref[:,b])))))
    data=dict(height=ob.height,pole=float(W[0,0,1]),max_kappa=float(abs(kappa).max()),min_K=float(np.prod(kappa,axis=1).min()),
         min_rank=float(eig.min()),Dcentered=float(2*np.linalg.norm(W[:,0],axis=1).max()),
         Dinside=float(2*(.89+np.linalg.norm(C,axis=1).max())),min_capsule=float(np.einsum('ij,ij->i',C-proj,nn).min()),
         max_radial_log=float(abs(logs-rad[:,None,None]).max()),raw_cartesian_FD=max(errs),sample_points=int(len(W)))
    emit('WHOLE_NONLINEAR_LIFTED_CARTESIAN_FIELD',**data)
    if not(data['max_kappa']<1/.89+2e-6 and data['min_rank']>0 and data['min_capsule']>0 and data['min_K']<0 and data['Dinside']<8.873 and max(errs)<.003):
        raise ArithmeticError(('physical field or six-jet failed',data,errs))
    np.savez_compressed(out/f'actual-complete-lifted-core-field-{key}.npz',p=p,north_six=W,north_normal=nn,south_six=W*np.array([1,-1,1]),period=ob.period,waist_s=ob.period*np.arange(na)/na,amplitude=ob.height,physical_report=json.dumps(data))
    return data


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    allrep=[]
    for j,a in enumerate(cfg['lift_values']):
        ob=LiftedCoreDisk(root,P,cfg,a);world=physical_checks(ob,out,j)
        for i,(na,nv,space) in enumerate(cfg['green_levels']):
            mesh=LiftedHemisphere(ob,na,nv,space,ob.contour_rows(nv));rep=mesh.solve();xmax=8
            nt=int(cfg['level_resolution']);t=(np.arange(nt)+.5)*xmax/nt
            val=np.array([mesh.trace(x) for x in t]);fl,le,ar,mn,mx,free=val.T
            def prices(v):
                f,l,z=v.T[:3];du=xmax/len(v)
                return [float(du*np.sum(f*z-l*l)),float(2*np.pi*rep['area']-du*np.sum(l*l))]
            rep.update(amplitude=float(a),positive_and_raw=prices(val),max_flux_error=float(abs(fl[(t>.1)&(t<3)]-2*np.pi).max()),
                 complete_free_level_negative=float(np.min(2*np.pi-le[(free>0)&(t<3)]*mx[(free>0)&(t<3)])),physical=world)
            emit("FULL_GREEN_RESPONSE_TO_GENUINE_FINITE_PHYSICAL_LIFT",**rep)
            np.savez_compressed(out/f'actual-lifted-core-Green-levels-{j}-{i}.npz',u=mesh.u,F=mesh.f,kind=mesh.kind,material_nodes=mesh.Xref,area=mesh.face_area,levels=t,coarea=val,amplitude=a,report=json.dumps(rep))
            allrep.append(rep)
            (out/'all-completed-lifted-core-level-prices.json').write_text(json.dumps(allrep,indent=2)+'\n')


if __name__=='__main__':main()
