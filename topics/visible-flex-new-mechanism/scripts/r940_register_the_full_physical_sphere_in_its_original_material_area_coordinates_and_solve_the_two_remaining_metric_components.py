"""Evaluate and optimize a complete relative area registration directly in the physical material disk, without ray integration."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator,BSpline
from scipy.integrate import cumulative_simpson
from scipy.linalg import solve
from joined_material import member
from whole_ray_connector import Ring
from registered_seat import smooth
from independent_material_fields import MaterialDisk
from relative_area_registration import primitive


def angular_d(a,axis=-1):
    a=np.moveaxis(a,axis,-1);n=a.shape[-1]
    b=np.fft.irfft(1j*np.arange(n//2+1)*np.fft.rfft(a,axis=-1),n=n,axis=-1)
    return np.moveaxis(b,-1,axis)


class WholePhysicalMass:
    def __init__(self,R,n,subdiv):
        self.R=R;self.omega=np.arange(n)*2*np.pi/n
        W=R.W;u=self.omega
        def set_cap(v):
            er,eu,*_=W.jets(v,u)
            return er,v*eu
        def set_ann(v):
            _,eu,er,*_=R.chart(R.w-v,u)
            return er,eu
        def set_flat(v):
            X,T,*_=R.gfun(R.R*u)
            return np.broadcast_to([0.,-1.,0.],T.shape),R.R*T
        # Coordinates increase from pole to equator. Only the metric of the
        # common (mass, longitude) chart is interpolated across interfaces.
        total=np.zeros(n);curves=[[],[],[]];parts=[];seams=[]
        breaks=np.unique(np.r_[0,W.breaks,1])
        capgrid=np.unique(np.concatenate([np.linspace(a,b,subdiv+1) for a,b in zip(breaks,breaks[1:])]))
        ann=np.unique(np.r_[np.linspace(0,R.w,12*subdiv+1),np.geomspace(1e-7,.08,5*subdiv),.02])
        raw=[(capgrid,set_cap),(ann,set_ann),(np.linspace(0,R.h,17),set_flat)]
        for region,(grid,evaluate) in enumerate(raw):
            radial=[];angular=[];dens=[]
            for v in grid:
                if region==0 and v==0:
                    radial.append(np.zeros((n,3)));angular.append(np.zeros((n,3)));dens.append(np.zeros(n));continue
                er,eu=evaluate(v)
                radial.append(er);angular.append(eu);dens.append(np.linalg.norm(np.cross(er,eu),axis=1))
            er=np.array(radial);eu=np.array(angular);m=np.array(dens)
            mass=total[None,:]+cumulative_simpson(m,x=grid,axis=0,initial=0)
            md=angular_d(mass)
            denom=m.copy()
            if region==0:denom[0]=1
            fm=er/denom[:,:,None]
            a=np.sum(fm*fm,axis=-1)
            b=np.sum(fm*eu,axis=-1)-a*md
            am=a*mass
            if region==0:
                # At the regular analytic pole evaluate the limiting two coefficients
                # from its planar tangent matrix, independently of the first tiny radius.
                e0,f0,*_=W.jets(1e-8,u)
                root=np.linalg.norm(np.cross(e0,f0),axis=1)
                am[0]=.5*np.sum(e0*e0,axis=1)/root
                b[0]=np.sum(e0*f0,axis=1)/root
            if region:
                seams.append([float(abs(am[0]-curves[1][-1][-1]).max()),float(abs(b[0]-curves[2][-1][-1]).max())])
            skip=slice(1,None) if region else slice(None)
            for bank,value in zip(curves,[mass,am,b]):bank.append(value[skip])
            parts.append(float(2*np.pi*np.mean(mass[-1]-total)));total=mass[-1]
        M,am,b=map(np.concatenate,curves)
        self.tot=total;self.parts=parts;self.seams=seams
        self.af=[];self.bf=[]
        for i in range(n):
            if np.min(np.diff(M[:,i]))<=0:raise ArithmeticError('native material mass did not increase')
            self.af.append(PchipInterpolator(M[:,i],am[:,i],extrapolate=False))
            self.bf.append(PchipInterpolator(M[:,i],b[:,i],extrapolate=False))

    def coefficients(self,M):
        m=np.minimum(np.maximum(M,0),self.tot)
        am=np.column_stack([f(m[:,i]) for i,f in enumerate(self.af)])
        a=am/m
        b=np.column_stack([f(m[:,i]) for i,f in enumerate(self.bf)])
        da=(np.column_stack([f(m[:,i],1) for i,f in enumerate(self.af)])-a)/m
        db=np.column_stack([f(m[:,i],1) for i,f in enumerate(self.bf)])
        return a,b,da,db


class Target:
    def __init__(self,physical):
        self.physical=physical;R=physical.R;W=R.W;self.join=W.target_length+R.w;L=self.join+R.h
        self.L=L
        r=np.unique(np.r_[np.linspace(0,L,8193),self.join,W.target_length,self.join-.30,.18,.42])
        j=np.array([W.target_j(x) if x<=W.target_length else R.R*R.j(self.join-x)[0] if x<self.join else R.R for x in r])
        A=cumulative_simpson(j,x=r,initial=0)
        s0,_=smooth(r,.18,.42);s1,_=smooth(r,self.join-.30,self.join)
        chi=s0*(1-s1)
        self.mass_defect=float(physical.tot.mean()-A[-1]);self.soft_mass=A[-1]-R.R*R.h
        gamma=1+self.mass_defect*chi/cumulative_simpson(j*chi,x=r,initial=0)[-1]
        if gamma.min()<=0:raise ArithmeticError('incompatible relative area profile')
        da=gamma*j;aa=cumulative_simpson(da,x=r,initial=0)
        C=cumulative_simpson(chi*da,x=r,initial=0);C/=C[-1]
        self.e=CubicSpline(r,aa);self.j=PchipInterpolator(r,j);self.gam=PchipInterpolator(r,gamma)
        self.B=CubicSpline(aa,C,bc_type=((1,0.),(1,0.)))
        self.ae=aa[-1];self.base_shift=physical.tot-self.ae
        self.H=primitive(self.base_shift)
        self.Huu=angular_d(self.base_shift)
        self.basis=MaterialDisk(self.e(self.join),spans=13,harmonic=8,start=self.e(.16))
        self.coeff=np.zeros((self.basis.rows,self.basis.cols))

    def fields(self,x):
        a=self.e(x);J=self.j(x)[:,None];gam=self.gam(x)[:,None];b0=self.B(a)
        b1=self.B(a,1);b2=self.B(a,2)
        u=self.physical.omega
        rad,dr,A,du=self.basis.bases(a,u)
        active=(a>self.basis.start)&(a<self.basis.join)
        rr=self.basis.radial(np.clip(a,self.basis.start,self.basis.join),2)*active[:,None]
        freq=np.r_[0,np.arange(1,self.basis.harmonic+1),np.arange(1,self.basis.harmonic+1)]
        ddu=-A*freq**2
        # S(a,u)=a*u+B(a)H(u)+sum c_ij R_i(a)Y_j(u).
        # M=S_u, W=S_uu, k=S_au, V=S_aa; coordinates are evaluated at (a,u).
        mass=a[:,None]+b0[:,None]*self.base_shift+rad@self.coeff@du.T
        d2u=b0[:,None]*self.Huu+rad@self.coeff@ddu.T
        k=1+b1[:,None]*self.base_shift+dr@self.coeff@du.T
        d2a=b2[:,None]*self.H+rr@self.coeff@A.T
        if k.min()<.025 or mass.min()<=0 or np.max(mass-self.physical.tot)>1e-7:
            raise ValueError('global generated chart folds or leaves its physical disk')
        ac,bc,dac,dbc=self.physical.coefficients(mass)
        val=ac*d2u+bc
        # The oriented area determinant of the physical mass-coordinate metric is one.
        C=(1+val*val)/ac
        h=C/(k*k);s=val-d2a*h
        g11=J*J*gam*gam*(1+s*s)/h
        g12=gam*s;g22=h/(J*J)
        G=np.stack([g11,np.sqrt(2)*g12,g22],axis=2)
        z=[J,gam,ac,bc,dac,dbc,val,h,s,d2u,k,d2a,C,rad,dr,rr,A,du,ddu]
        return G,z

    def jac(self,z):
        J,gam,ac,bc,dac,dbc,val,h,s,d2u,k,d2a,C,rad,dr,rr,A,du,ddu=z
        def tensor(a,b):return np.einsum('ij,kl->ikjl',a,b).reshape(len(a),len(b),-1)
        dm=tensor(rad,du);dw=tensor(rad,ddu);dk=tensor(dr,du);dv=tensor(rr,A)
        e=lambda v:v[...,None]
        dval=e(dac*d2u+dbc)*dm+e(ac)*dw
        dC=(2*e(val)*dval-e(C*dac)*dm)/e(ac)
        dh=dC/e(k*k)-2*e(h/k)*dk
        ds=dval-e(h)*dv-e(d2a)*dh
        d11=e(J*J*gam*gam/h)*(2*e(s)*ds-e((1+s*s)/h)*dh)
        return np.stack([d11,np.sqrt(2)*e(gam)*ds,dh/e(J*J)],axis=2)

    def price(self,x):
        G,z=self.fields(x);J,gam,ac,bc,dac,dbc,val,h,s,d2u,k,*_=z
        det=(G[:,:,0]*G[:,:,2]-.5*G[:,:,1]**2)
        tr=G[:,:,0]+G[:,:,2];hi=(tr+np.sqrt(np.maximum(0,tr*tr-4*det)))/2;lo=det/hi
        ell=np.maximum(abs(np.log(hi)),abs(np.log(lo)))
        weight=J*k*np.gradient(x)[:,None]
        return dict(log=float(ell.max()),rms=float(np.sqrt(np.sum(weight*ell**2)/weight.sum())),gram=[float(lo.min()),float(hi.max())],
                    peak=[float(v) for v in (x[np.unravel_index(ell.argmax(),ell.shape)[0]],self.physical.omega[np.unravel_index(ell.argmax(),ell.shape)[1]])],
                    orientation=float(k.min()),determinant_identity_error=float(abs(det-gam**2).max()),
                    flat_waist_error=float(ell[x>self.join+1e-4].max()))


def optimize(T,iterations):
    x=np.unique(np.r_[np.linspace(.035,T.L,78),np.linspace(2.8,T.join,36),T.join])
    fine=np.unique(np.r_[np.linspace(.004,T.L,824),np.linspace(T.join-.48,T.join+.02,89)])
    old=T.price(fine);initial=old.copy();history=[]
    for it in range(iterations):
        g,z=T.fields(x);jac=T.jac(z);c0=T.coeff.copy()
        if it==0:
            rng=np.random.default_rng(779);v=rng.normal(size=c0.shape);v/=np.linalg.norm(v)
            T.coeff=c0+1e-6*v;up=T.fields(x)[0]
            T.coeff=c0-1e-6*v;dn=T.fields(x)[0];T.coeff=c0
            error=(up-dn)/2e-6-jac@v.ravel()
            print('WHOLE_NATIVE_AREA_GENERATOR_SIGNED_FD',json.dumps(dict(rms=float(np.mean(error**2)**.5),maximum=float(abs(error).max()))),flush=True)
        error=g.copy();error[:,:,0]-=1;error[:,:,2]-=1
        nrm=np.linalg.norm(error,axis=2)
        worst=np.argsort(nrm.ravel())[-420:]
        ids=np.unique(np.r_[np.arange(0,nrm.size,3),worst])
        w=np.sqrt(np.maximum(.12,nrm.ravel()[ids]/max(.01,nrm.max())))/np.sqrt(len(ids))
        M=(jac.reshape(-1,3,c0.size)[ids]*w[:,None,None]).reshape(-1,c0.size)
        resid=(error.reshape(-1,3)[ids]*w[:,None]).ravel()
        scale=1/np.maximum(.003,np.linalg.norm(M,axis=0));M*=scale
        delta=(scale*solve(M.T@M+1e-3*np.eye(c0.size),-M.T@resid,assume_a='pos')).reshape(c0.shape)
        accepted=False
        for step in (1.,.5,.25,.125,.0625,.03125):
            T.coeff=c0+step*delta
            try:q=T.price(fine)
            except ValueError:continue
            if q['log']<old['log'] and q['rms']<old['rms']:
                old=q;history.append(dict(step=step,metric=q));accepted=True;break
        print('ACTUAL_WHOLE_AREA_GENERATING_FUNCTION_STEP',it+1,json.dumps(dict(accepted=accepted,metric=old)),flush=True)
        if not accepted:T.coeff=c0;break
    return initial,old,history


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as f:data={k:f[k] for k in f}
    R=Ring(data,root,4096);R.initialize_chart(root)
    stages=[]
    for n,subdiv in ((192,7),(320,12)):
        H=WholePhysicalMass(R,n,subdiv);T=Target(H)
        if stages:T.coeff[:]=stages[-1][1]
        base,final,hist=optimize(T,cfg['iterations'] if not stages else 2)
        info=dict(angles=n,native_quadrature_substeps=subdiv,physical_area_parts=H.parts,physical_area=2*np.pi*H.tot.mean(),
                  target_area=2*np.pi*(T.ae-T.mass_defect),relative_soft_area_obstruction=T.mass_defect/T.soft_mass,
                  raw_mass_coordinate_seam_errors=H.seams,initial=base,final=final,steps=hist)
        print('ORIGINAL_MATERIAL_FULL_CLOSED_SPHERE_AND_RELATIVE_AREA_PRICE',json.dumps(info),flush=True)
        stages.append((info,T.coeff.copy()))
        np.savez_compressed(out/('full-native-material-generating-function-'+str(n)+'.npz'),coeff=T.coeff,angles=H.omega,
                            meridional_mass=H.tot,reference_radius=R.R,fixed_waist_height=R.h)
    (out/'physical-mass-registration-history.json').write_text(json.dumps([g[0] for g in stages]))


if __name__=='__main__':main()
