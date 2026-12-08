"""Release both smooth interior material functions in the physical area chart while paying the true world area and curvature."""
from pathlib import Path
import json,sys
import numpy as np
from original_mass_vectors import WholePhysicalMass,Target
from independent_material_fields import MaterialDisk
from frozen_physical_mass_step import full_area_response,solve_full
from whole_ray_connector import Ring
from joined_material import member
from geodesic_step import sphere_controls
from focal_exchange import bank,focal_rows


class FullMap:
    def __init__(self,T,x):
        self.T=T;self.H=T.physical;self.W=self.H.R.W;self.x=x
        self.J=T.j(x)[:,None];self.gam=T.gam(x)[:,None]
        a=T.e(x);u=self.H.omega
        self.C=MaterialDisk(T.e(T.join),spans=12,harmonic=8,start=T.e(.16))
        self.cbase=self.W.delta.copy()
        self.aa=a;self.weights=np.gradient(x)[:,None]*self.J
        self.flat=x>T.join+1e-4
        rad,dr,A,du=T.basis.bases(a,u)
        active=(a>T.basis.start)&(a<T.basis.join)
        rr=T.basis.radial(np.clip(a,T.basis.start,T.basis.join),2)*active[:,None]
        f=np.r_[0,np.arange(1,T.basis.harmonic+1),np.arange(1,T.basis.harmonic+1)]
        b0=T.B(a);b1=T.B(a,1);b2=T.B(a,2)
        self.m0=a[:,None]+b0[:,None]*T.base_shift+rad@T.coeff@du.T
        self.w0=b0[:,None]*T.Huu+rad@T.coeff@(-A*f**2).T
        self.k0=1+b1[:,None]*T.base_shift+dr@T.coeff@du.T
        self.d0=b2[:,None]*T.H+rr@T.coeff@A.T

    def vectors(self,M,world):
        H=self.H;W=self.W;cut=M<H.cap_end_mass;mc=np.minimum(M,H.cap_end_mass)
        rho=np.column_stack([f(mc[:,i]) for i,f in enumerate(H.cap_t)])
        den=np.column_stack([f(mc[:,i]) for i,f in enumerate(H.cap_density)])
        mu=np.column_stack([f(mc[:,i]) for i,f in enumerate(H.cap_mu)])
        rho=np.clip(rho,0,1)
        dr=W.bf(rho,1)[:,:,3:-3]*cut[:,:,None]/den[:,:,None]
        rad=W.bf(rho)[:,:,3:-3]*cut[:,:,None]
        u=H.omega;y=np.c_[np.ones(len(u)),np.cos(np.outer(u,W.mode)),np.sin(np.outer(u,W.mode))]
        yu=np.c_[np.zeros(len(u)),-np.sin(np.outer(u,W.mode))*W.mode,np.cos(np.outer(u,W.mode))*W.mode]
        M=np.minimum(M,H.tot);sm=np.sqrt(M)
        B=np.stack([f(M[:,i]) for i,f in enumerate(H.bvec)],axis=1)/sm[:,:,None]
        C=np.stack([f(M[:,i]) for i,f in enumerate(H.cvec)],axis=1)*sm[:,:,None]
        coef=(world-self.cbase).reshape(rad.shape[-1],-1)
        drc=(dr@coef).reshape(*M.shape,len(y[0]),3)
        ro=(rad@coef).reshape(*M.shape,len(y[0]),3)
        dz=np.einsum('rujd,uj->rud',drc,y)
        B+=dz;C+=np.einsum('rujd,uj->rud',ro,yu)-dz*mu[:,:,None]
        return B,C,(dr,rad,y,yu,mu)

    def value(self,world,chart,diff=False):
        self.C.coeff=chart
        (q,qa,qu),(_,wa,wu)=self.C.values(self.aa,self.H.omega)
        M=self.m0+q;k=self.k0+wu;ma=self.k0+qa;w=self.w0+qu;d=self.d0+wa
        if np.min(k)<=.025 or np.min(ma)<=.025 or np.min(M)<=0 or np.max(M-self.H.tot)>1e-7:
            raise ArithmeticError('full material registration lost its positive Jacobian')
        J=self.J;g=self.gam;B,C,nat=self.vectors(M,world);ex=lambda v:v[...,None]
        V=(C+B*ex(w))/ex(k);E=(B*ex(ma)-V*ex(d))*ex(J*g);U=V/ex(J)
        G=np.stack([(E*E).sum(2),np.sqrt(2)*(E*U).sum(2),(U*U).sum(2)],axis=2)
        if not diff:return G,k,ma
        dr,rad,y,yu,mu=nat
        bk=(dr[:,:,:,None]*y[None,:,None,:]).reshape(*k.shape,-1)
        cu=(rad[:,:,:,None]*yu[None,:,None,:]).reshape(*k.shape,-1)-bk*ex(mu)
        vv=(cu+bk*ex(w))/ex(k)
        ee=(bk*ex(ma)-vv*ex(d))*ex(J*g);vv/=ex(J)
        ag=np.stack([2*ee[:,:,:,None]*E[:,:,None,:],np.sqrt(2)*(ee[:,:,:,None]*U[:,:,None,:]+vv[:,:,:,None]*E[:,:,None,:]),
                     2*vv[:,:,:,None]*U[:,:,None,:]],axis=2).reshape(*G.shape,-1)
        depth=np.minimum(M,self.H.tot-M);step=np.minimum(1e-5,np.maximum(1e-12,depth/3))
        # Only material-supported points use these mass derivatives. At the
        # two hard ends the material columns and their first derivatives vanish.
        upper=np.minimum(self.H.tot,M+step);lower=np.maximum(M-step,1e-14)
        bp,cp,_=self.vectors(upper,world);bm,cm,_=self.vectors(lower,world)
        db=(bp-bm)/ex(upper-lower);dc=(cp-cm)/ex(upper-lower)
        ru,rp,az,ap=self.C.bases(self.aa,self.H.omega)
        def prod(a,b):return np.einsum('ij,kl->ikjl',a,b).reshape(*k.shape,-1)
        v0=prod(ru,az);va=prod(rp,az);vu=prod(ru,ap)
        def gram(dE,dU):
            return np.stack([2*np.einsum('ruid,rud->rui',dE,E),
                np.sqrt(2)*(np.einsum('ruid,rud->rui',dE,U)+np.einsum('ruid,rud->rui',dU,E)),
                2*np.einsum('ruid,rud->rui',dU,U)],axis=2)
        mul=lambda f,v:f[:,:,:,None]*v[:,:,None,:]
        dV=(mul(v0,dc+db*ex(w))+mul(vu,B))/k[:,:,None,None]
        dE=(mul(v0,db*ex(ma))+mul(va,B)-dV*d[:,:,None,None])*(J*g)[:,:,None,None]
        qg=gram(dE,dV/J[:,:,None,None])
        dV=-mul(vu,V)/k[:,:,None,None]
        dE=(-dV*d[:,:,None,None]-mul(va,V))*(J*g)[:,:,None,None]
        wg=gram(dE,dV/J[:,:,None,None])
        return G,np.concatenate([ag,qg,wg],axis=3)

    def report(self,world,chart):
        G,k,ma=self.value(world,chart)
        p=G[:,:,0];s=G[:,:,2];q=G[:,:,1]/np.sqrt(2.)
        hi=(p+s+np.hypot(p-s,2*q))/2;lo=(p*s-q*q)/hi
        z=np.maximum(abs(np.log(np.maximum(lo,1e-30))),abs(np.log(hi)))
        weight=k*self.weights
        return dict(log=float(z.max()),rms=float((np.sum(weight*z*z)/weight.sum())**.5),gram=[float(lo.min()),float(hi.max())],
                    flat_residual=float(z[self.flat].max()),min_mass_derivative=float(ma.min()),min_angular_derivative=float(k.min()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as f:data={k:f[k] for k in f}
    R=Ring(data,root,4096);R.initialize_chart(root);W=R.W
    current=data['new_ray_world_coefficients'].copy()
    W.delta=data['native_mass_reference_world_delta'].copy()
    H=WholePhysicalMass(R,128,7);T=Target(H);T.coeff[:]=data['native_mass_generating_function']
    hf=WholePhysicalMass(R,320,12);tf=Target(hf);tf.coeff[:]=T.coeff
    xs=np.unique(np.r_[np.linspace(.04,T.L,62),np.linspace(2.4,T.join,28),T.join])
    xx=np.unique(np.r_[np.linspace(.009,T.L,355),np.linspace(T.join-.45,T.join+.03,42)])
    train=FullMap(T,xs);held=FullMap(tf,xx)
    chart=data.get('mass_reference_independent_coordinates',train.C.coeff).copy()
    W.delta=current.copy()
    flow=np.array(cfg['actual_support_diagonal'])
    ct,geo=bank(W,data,4096,flow);base=held.report(current,chart)
    const=sum(hf.parts[1:]);target=2*np.pi*(tf.ae-tf.mass_defect);soft=2*np.pi*tf.soft_mass
    mat_sc=train.C.geometric_scales(R.R)
    # The first coordinates shift physical mass, the second actual longitude.
    mat_sc[0]*=R.R
    scq=mat_sc.ravel();hist=[];trials=[]
    for it in range(cfg['iterations']):
        old=W.delta.copy();q0=chart.copy();G,D=train.value(old,q0,diff=True)
        gA,dA=full_area_response(W,256,5);gA+=const;A,e=focal_rows(W,ct)
        _,_,sc=sphere_controls(W,data);scall=np.r_[sc,scq]
        A=np.c_[A,np.zeros((len(A),len(scq)))]
        print('FREE_NATIVE_MASS_AND_BOTH_ANGLES_PARENT',it+1,json.dumps(dict(metric=base,area=gA,target=target,geometry=geo)),flush=True)
        if it==0:
            rng=np.random.default_rng(2277);v=rng.normal(size=len(scall))*scall;v/=np.linalg.norm(v)
            fd=(train.value(old+1e-6*v[:len(sc)].reshape(old.shape),q0+1e-6*v[len(sc):].reshape(q0.shape))[0]-
                train.value(old-1e-6*v[:len(sc)].reshape(old.shape),q0-1e-6*v[len(sc):].reshape(q0.shape))[0])/(2e-6)
            err=fd-D@v
            print('SIGNED_CROSS_CHECK_OF_FULL_TRUE_WORLD_MASS_AND_MATERIAL_DIFFERENTIAL',json.dumps(dict(rms=float(np.mean(err**2)**.5),peak=float(abs(err).max()),reference=float(abs(fd).max()))),flush=True)
        cand=[];seen=[]
        for weight in (.9,4.,16.):
            sol=solve_full(scall,G,D,A,e,np.r_[dA/soft,np.zeros(len(scq))],(gA-target)/soft,weight)
            if sol is None:continue
            dv=sol[0].ravel();dw=dv[:len(sc)].reshape(old.shape);dq=dv[len(sc):].reshape(q0.shape)
            for fac in (.8,.4,.2,.1,.05):
                W.delta=old+fac*dw;q=q0+fac*dq
                try:rep=train.report(W.delta,q)
                except ArithmeticError:continue
                if rep['log']>=base['log']+.009 or rep['rms']>=base['rms']+.003:continue
                area=full_area_response(W,96,3)[0]+const
                if abs(area-target)>=max(.02,abs(gA-target)):continue
                _,gg=bank(W,data,256,flow)
                row=dict(factor=fac,weight=weight,metric=rep,area=area,geometry=gg,cone=sol[1]);seen.append(row)
                if gg['curvature']>=geo['curvature']+.006 or gg['twice_radius']>=9.614 or gg['area_min']<=.34 or gg['support'][0]<=.007:continue
                score=rep['log']/base['log']+.3*abs(area-target)/max(.12,abs(gA-target))+.7*max(0.,.955*gg['curvature']-1)/max(.009,.955*geo['curvature']-1)
                cand.append((score,W.delta.copy(),q.copy(),row))
        del D
        trials.append(seen);accepted=False
        for _,new,q,row in sorted(cand,key=lambda v:v[0])[:8]:
            W.delta=new
            coeff1,gg=bank(W,data,4096,flow)
            if gg['curvature']>=max(1/.955-2e-4,geo['curvature']-1e-7) or gg['twice_radius']>=9.614 or gg['support'][0]<=.007 or gg['area_min']<=.34:continue
            try:rep=held.report(new,q)
            except ArithmeticError:continue
            y=full_area_response(W,384,8)[0]+const
            if rep['log']>=base['log'] or rep['rms']>=base['rms'] or abs(y-target)>=max(.015,abs(gA-target)):continue
            item=dict(full_metric=rep,world=gg,physical_half_area=y,target_half_area=target,
                      soft_area_discrepancy=(y-target)/soft,world_step=float(np.linalg.norm(new-old)),
                      material_step=float(np.linalg.norm(q-q0)),selected=row)
            hist.append(item);print('ACCEPTED_FULL_NATIVE_SPHERE_AND_INDEPENDENT_MASS_COORDINATES',json.dumps(item),flush=True)
            base=rep;chart=q;ct=coeff1;geo=gg;data['new_ray_world_coefficients']=new.copy();data['mass_reference_independent_coordinates']=q.copy()
            np.savez_compressed(out/cfg['parent_member'],**data);accepted=True;break
        if not accepted:W.delta=old;chart=q0;print('FULL_NATIVE_MASS_SPACE_LAST_FINITE_TRIALS',json.dumps(seen),flush=True);break
    (out/'complete-world-and-material-coordinates-at-the-actual-area-target.json').write_text(json.dumps(dict(history=hist,trials=trials)))


if __name__=='__main__':main()
