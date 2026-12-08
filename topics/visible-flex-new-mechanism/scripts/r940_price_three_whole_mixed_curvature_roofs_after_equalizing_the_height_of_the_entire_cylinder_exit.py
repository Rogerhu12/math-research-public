"""Price the true curved metrics throughout a finite, uniformly thick family of closed lifted carriers."""
import json
import sys
import shutil
from pathlib import Path

import numpy as np

from complete_green_kernel import PhysicalHemisphere, emit
from equal_height_carrier import EqualHeightCarrier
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
        R=ob.outer_radius
        def offset(base,der,unit,norm):
            return base+R*(der-unit*np.einsum("ij,ij->i",der,unit)[:,None])/norm[:,None]
        def roof_directions(x,z,ds,dv):
            _,fx,fz,fxx,fxz,fzz=ob.gradient_hessian(x,z);n=len(x)
            raw=np.stack((-fx,np.ones(n),-fz),axis=-1);norm=np.linalg.norm(raw,axis=1);unit=raw/norm[:,None]
            def price(t):
                tx,tz=t.real,t.imag
                base=np.stack((tx,fx*tx+fz*tz,tz),axis=-1)
                der=np.stack((-fxx*tx-fxz*tz,np.zeros(n),-fxz*tx-fzz*tz),axis=-1)
                return offset(base,der,unit,norm)
            return price(ds),price(dv)
        for part in (0,1,2):
            ix=np.flatnonzero(kind==part)
            if len(ix)==0:continue
            s,v=pt[ix].T
            if part==2:
                gram(ix,*roof_directions(s,v,np.ones(len(s),complex),np.full(len(s),1j)));continue
            Z,N=ob.curve_data(s);k=-np.real(Z[:,3]*np.conj(N[:,0]));T=Z[:,1];N=N[:,0];Z=Z[:,0]
            if part==1:
                B=Z-ob.depth*N;Bs=(1-ob.depth*k)*T;step=self.P/self.na
                j=np.floor(s/step).astype(int);eta=s/step-j;j%=self.na
                C=self.fac*((1-eta)*self.top[j]+eta*self.top[(j+1)%self.na]);Cs=self.fac*(self.top[(j+1)%self.na]-self.top[j])/step
                hor=v*B+(1-v)*C;U=v*Bs+(1-v)*Cs;V=B-C
                gram(ix,*roof_directions(hor.real,hor.imag,U,V));continue
            wall=v<=ob.H
            if np.any(wall):
                t=T[wall];nq=len(t)
                gram(ix[wall],np.stack((t.real,np.zeros(nq),t.imag),axis=-1),np.stack((np.zeros(nq),np.ones(nq),np.zeros(nq)),axis=-1))
            roll=~wall
            if not np.any(roll):continue
            ur=v[roll]-ob.H;uq,inv=np.unique(ur,return_inverse=True)
            pos,th,k0,_,dt,_=ob.inner_from_outer(uq);depth=R+pos[0,inv]
            sn=np.sin(th[inv]);co=np.cos(th[inv]);dt=dt[inv];thv=k0[inv]*dt
            n=N[roll];t=T[roll];xz=Z[roll]-depth*n;_,fx,fz,fxx,fxz,fzz=ob.gradient_hessian(xz.real,xz.imag)
            bs=(1-depth*k[roll])*t;bv=-sn*dt*n
            base_s=np.stack((bs.real,fx*bs.real+fz*bs.imag,bs.imag),axis=-1)
            base_v=np.stack((bv.real,co*dt+fx*bv.real+fz*bv.imag,bv.imag),axis=-1)
            raw=np.stack((co*n.real-fx*sn,sn,co*n.imag-fz*sn),axis=-1)
            us=k[roll]*t
            raw_s=np.stack((co*us.real-(fxx*bs.real+fxz*bs.imag)*sn,np.zeros(len(bs)),co*us.imag-(fxz*bs.real+fzz*bs.imag)*sn),axis=-1)
            raw_v=np.stack((-sn*thv*n.real-(fxx*bv.real+fxz*bv.imag)*sn-fx*co*thv,co*thv,-sn*thv*n.imag-(fxz*bv.real+fzz*bv.imag)*sn-fz*co*thv),axis=-1)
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
    C=W[:,0]-.90*nn;proj=np.zeros_like(C);proj[:,1]=np.clip(C[:,1],-ob.H,ob.H)
    testv=np.r_[.02,.05,.17,.29,ob.fillet_start+ob.outer_ramp*.6,ob.fillet_start+.4*ob.fillet_length,ob.plane_start-.013,ob.plane_start+.04,ob.plane_start+.45,ob.plane_start+2.11]
    test=np.exp(-ob.sigma*testv+1j*np.linspace(.2,1.6,len(testv)));ref=ob.evaluate(test);errs=[]
    for i,d in enumerate((1,1j)):
        e=1e-7;hi=ob.evaluate(test+e*d);lo=ob.evaluate(test-e*d)
        for a,b in ((0,1+i),(1,3+i),(2,4+i)):
            errs.append(float(np.max(abs((hi[:,a]-lo[:,a])/(2*e)-ref[:,b])/(1+abs(ref[:,b])))))
    ss=ob.period*np.arange(256)/256;z0,n0=ob.curve_data(ss)
    foot=z0[:,0]-ob.outer_radius*n0[:,0]
    seam,_,_,_,_,_=ob.gradient_hessian(foot.real,foot.imag)
    w0=ob.wall_roll(ss,np.full(len(ss),ob.H))
    w1=ob.wall_roll(ss,np.full(len(ss),ob.H+2e-8))
    reg=float(np.max(abs(w0[:,0,1]-ob.H)))
    if np.max(abs(seam))>4e-10 or reg>1e-14:raise ArithmeticError(('gauge rim mismatch',np.max(abs(seam)),reg))
    data=dict(height=ob.height,common_cylinder_height=ob.H,gauge_rim_zero=float(np.max(abs(seam))),world_seam_first_step=float(np.max(abs(w1[:,0]-w0[:,0]))),pole=float(W[0,0,1]),max_kappa=float(abs(kappa).max()),min_K=float(np.prod(kappa,axis=1).min()),
         max_K=float(np.prod(kappa,axis=1).max()),pole_K=float(np.prod(kappa[0])),min_rank=float(eig.min()),Dcentered=float(2*np.linalg.norm(W[:,0],axis=1).max()),
         Dinside=float(2*(.90+np.linalg.norm(C,axis=1).max())),min_capsule=float(np.einsum('ij,ij->i',C-proj,nn).min()),
         max_radial_log=float(abs(logs-rad[:,None,None]).max()),raw_cartesian_FD=max(errs),sample_points=int(len(W)))
    emit('WHOLE_EQUAL_HEIGHT_SIGNED_CARTESIAN_FIELD',**data)
    if not(data['max_kappa']<1/.90+2e-6 and data['min_rank']>0 and (ob.transverse_curvature<=0 or data['min_K']<0) and data['Dinside']<8.864490 and max(errs)<.003):
        raise ArithmeticError(('physical field or six-jet failed',data,errs))
    np.savez_compressed(out/f'actual-complete-equal-height-signed-cap-{key}.npz',p=p,north_six=W,north_normal=nn,south_six=W*np.array([1,-1,1]),period=ob.period,waist_s=ob.period*np.arange(na)/na,amplitude=ob.height,physical_report=json.dumps(data))
    return data


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    allrep=[]
    for j,a in enumerate(cfg['lift_values']):
        ob=EqualHeightCarrier(root,P,cfg,a)
        member=f'actual-complete-equal-height-signed-cap-{j}.npz'
        saved=list(root.rglob(member))
        if saved:
            if len(saved)!=1:raise FileNotFoundError(saved)
            shutil.copyfile(saved[0],out/member)
            with np.load(saved[0]) as z:
                if float(z['amplitude'])!=float(a):raise ArithmeticError('wrong recovered signed cap')
                world=json.loads(str(z['physical_report']))
                X=z['north_six'][:,0];N=z['north_normal'];C=X-.900*N
                world['Dinside_radius_090']=float(2*(.900+np.linalg.norm(C,axis=1).max()))
                if world['Dinside_radius_090']>=8.864490 or world['max_kappa']>=1/.900:raise ArithmeticError(world)
                emit('RECOVERED_COMPLETE_SIGNED_PHYSICAL_FIELD',key=j,path=str(saved[0]),radius_090=world['Dinside_radius_090'])
        else:
            world=physical_checks(ob,out,j)
        for i,(na,nv,space) in enumerate(cfg['green_levels']):
            mesh=LiftedHemisphere(ob,na,nv,space,ob.contour_rows(nv));rep=mesh.solve();xmax=8
            nt=int(cfg['level_resolution']);t=(np.arange(nt)+.5)*xmax/nt
            np.savez_compressed(out/f'physical-Green-state-before-coarea-{j}-{i}.npz',u=mesh.u,report=json.dumps(rep))
            support=(t>mesh.u.min())&(t<mesh.u.max())
            val=np.zeros((nt,6));val[support]=np.array([mesh.trace(x) for x in t[support]])
            fl,le,ar,mn,mx,free=val.T
            rep['empty_P1_levels']=int(np.count_nonzero(~support))
            rep['cutoff_t']=float(xmax)
            rep['traced_pole']=float(mesh.u[mesh.pole])
            def prices(v):
                f,l,z=v.T[:3];du=xmax/len(v)
                return [float(du*np.sum(f*z-l*l)),float(2*np.pi*rep['area']-du*np.sum(l*l))]
            rep.update(amplitude=float(a),positive_and_raw=prices(val),max_flux_error=float(abs(fl[(t>.1)&(t<3)]-2*np.pi).max()),
                 complete_free_level_negative=(float(np.min(2*np.pi-le[(free>0)&(t<3)]*mx[(free>0)&(t<3)])) if np.any((free>0)&(t<3)) else None),physical=world)
            emit("FULL_GREEN_RESPONSE_TO_EQUAL_HEIGHT_COMPLETE_ROOF",**rep)
            np.savez_compressed(out/f'actual-equal-height-signed-Green-levels-{j}-{i}.npz',u=mesh.u,F=mesh.f,kind=mesh.kind,material_nodes=mesh.Xref,area=mesh.face_area,levels=t,coarea=val,amplitude=a,report=json.dumps(rep))
            allrep.append(rep)
            (out/'all-completed-equal-height-level-prices.json').write_text(json.dumps(allrep,indent=2)+'\n')


if __name__=='__main__':main()
