"""Evaluate the one frozen fourteen-step sphere in a continuous material atlas with curved Q2 elements.

The finite systems and independent Gaussian samples are floating diagnostics.  No PL world
replacement or identification of two different base surfaces enters either calculation.
"""
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.special import expit

from all_soft_release import H, C
from complete_frozen_world import CompoundedCarrier
from joined_material import member
from strong_polar_source import flatten_material
from whole_round_green import stable_sech


class ReciprocalDerivatives:
    """The nominal analytic 1/kappa derivatives instead of differentiating a sampled 32768-spline."""
    def __init__(self,waist):
        if np.any(waist.theta_family.coef != 0):
            raise ValueError('this curvature formula is for the nominal unreleased waist')
        self.period=waist.period
        self.half=waist.theta_family.half
        x=Polynomial([0.,1.])
        self.strong=-.08*(1-x*x)**5*(1-13*x*x)

    def __call__(self,s,nu):
        s0=np.mod(s,self.period)
        quarter=self.period/4
        part=np.floor(s0/quarter).astype(int)%4
        v=s0-quarter*part
        v=np.where(part%2,quarter-v,v)
        inside=v<=self.half
        p=np.minimum(v/self.half,1.)
        x=np.clip((v-self.half)/.12,1e-9,1.-1e-9)
        f=expit(1/(1-x)-1/x)
        B=(1/(1-x)**2+1/x**2)/.12
        dB=(2/(1-x)**3-2/x**3)/.12**2
        k=1-(1-1/300)*f+np.where(inside,self.strong(p),0.)
        dk=-(1-1/300)*f*(1-f)*B+np.where(inside,self.strong.deriv()(p)/self.half,0.)
        ddk=-(1-1/300)*f*(1-f)*((1-2*f)*B**2+dB)+np.where(inside,self.strong.deriv(2)(p)/self.half**2,0.)
        if nu==1:
            return -np.where(part%2,-dk,dk)/k**2
        if nu==2:
            return 2*dk**2/k**3-ddk/k**2
        raise ValueError('unexpected reciprocal-curvature derivative')


class Atlas:
    def __init__(self,model):
        self.model=model
        self.P=model.base.waist.period
        self.scale=self.P/(2*np.pi)
        self.rim_cache={}
        self.rstar=.18
        self.radius=.07
        self.tolerance={}

    def rim(self,x):
        key=x.tobytes()
        if key not in self.rim_cache:
            raw=self.model.base.side_patch(self.scale*x,np.ones_like(x))
            x0,z0=flatten_material(raw[:,0][:,[0,2]])
            top=self.model.base.polar_patch(x0,z0)
            if np.max(abs(top[:,0]-raw[:,0]))>5e-8:
                raise ArithmeticError(('two different cap/side rim positions',np.max(abs(top[:,0]-raw[:,0]))))
            DX=top[:,1:3][:,:,[0,2]].transpose(0,2,1)
            tangent=self.scale*raw[:,1][:,[0,2]]
            velocity=np.linalg.solve(DX,tangent[:,:,None])[:,:,0]
            if np.max(abs(np.einsum('ni,nij->nj',velocity,top[:,1:3])-self.scale*raw[:,1]))>1e-7:
                raise ArithmeticError('cap/side seam tangent')
            U=x0+1j*z0
            v=velocity[:,0]+1j*velocity[:,1]
            rho=abs(U)
            phi=x+np.angle(U*np.exp(-1j*x))
            dr=(np.conj(U)*v).real/rho
            dp=(v/U).imag
            if np.min(rho)<=self.rstar or np.min(dp)<=0 or max(abs(phi-x))>=1.571:
                raise ArithmeticError(('nonstar seam chart',float(rho.min()),float(dp.min())))
            self.rim_cache[key]=(rho,phi,dr,dp)
        return self.rim_cache[key]

    def tensors(self,kind,x,t):
        if kind=='waist':
            W=self.model.base.waist_patch(self.scale*x,t)
            Xs=self.scale*W[:,1];Xt=W[:,2]
        elif kind=='pole':
            r=self.radius*np.exp(-t);n=np.exp(1j*x)
            W=self.model.base.polar_patch(r*n.real,r*n.imag)
            Xs=(-r*n.imag)[:,None]*W[:,1]+(r*n.real)[:,None]*W[:,2]
            Xt=(-r*n.real)[:,None]*W[:,1]-(r*n.imag)[:,None]*W[:,2]
        elif kind=='strip':
            W=self.model.move(self.model.base.strip_patch(self.scale*x,np.full_like(x,t)))
            Xs=self.scale*W[:,1];Xt=W[:,2]
        elif kind=='side':
            W=self.model.move(self.model.base.side_patch(self.scale*x,np.full_like(x,t)))
            Xs=self.scale*W[:,1];Xt=W[:,2]
        else:
            r0,phi0,dr0,dp0=self.rim(x)
            if kind=='outer_top':
                r=(1-t)*r0+t*self.rstar;rx=(1-t)*dr0;rt=self.rstar-r0
                phi=phi0;px=dp0;pt=np.zeros_like(x)
            elif kind=='inner_top':
                r=(1-t)*self.rstar+t*self.radius;rx=0.;rt=self.radius-self.rstar
                chi=t**3*(10-15*t+6*t*t);dc=30*t*t*(1-t)**2
                phi=phi0+chi*(x-phi0);px=(1-chi)*dp0+chi;pt=dc*(x-phi0)
            else:
                raise ValueError(kind)
            n=np.exp(1j*phi)
            us=n*(rx+1j*r*px);ut=n*(rt+1j*r*pt)
            W=self.model.move(self.model.base.polar_patch(r*n.real,r*n.imag))
            Xs=us.real[:,None]*W[:,1]+us.imag[:,None]*W[:,2]
            Xt=ut.real[:,None]*W[:,1]+ut.imag[:,None]*W[:,2]
        aa=np.einsum('ni,ni->n',Xs,Xs)
        ab=np.einsum('ni,ni->n',Xs,Xt)
        bb=np.einsum('ni,ni->n',Xt,Xt)
        ar=np.linalg.norm(np.cross(Xs,Xt),axis=1)
        if np.min(ar)<=0 or not np.isfinite(ar).all():
            raise ArithmeticError(('rank loss',kind,t))
        B=np.zeros((len(x),2,2))
        B[:,0,0]=bb/ar;B[:,1,1]=aa/ar;B[:,0,1]=B[:,1,0]=-ab/ar
        normal=-np.cross(W[:,1],W[:,2])
        area0=np.linalg.norm(normal,axis=1);normal/=area0[:,None]
        g=W[:,1:3]@W[:,1:3].transpose(0,2,1)
        l,m,k=np.einsum('nki,ni->nk',W[:,3:6],normal).T
        mean=(l*g[:,1,1]+k*g[:,0,0]-2*m*g[:,0,1])/(2*area0**2)
        gauss=(l*k-m*m)/area0**2
        K=abs(mean)+np.sqrt(np.maximum(0.,mean**2-gauss))
        d=9.267050948742597;rw=d/10
        sup=((W[:,0]-rw*normal)*normal)@np.array([1.,.116,4.])
        if getattr(self,'observer',None) is not None:
            self.observer(kind,x,t,W[:,0],Xs,Xt)
        margins=[float(np.min(1/rw-K)),float(np.min(sup-.005)),float(np.min(d-2*np.linalg.norm(W[:,0],axis=1)))]
        return B,ar,margins


def basis(u):
    return np.stack([2*u*u-3*u+1,4*u*(1-u),2*u*u-u],axis=-1),np.stack([4*u-3,4-8*u,4*u-1],axis=-1)


def angular_mesh(P,n):
    # Fixed material grid. Include the true analytic patches in the original narrow change of curvature.
    quarter=P/4
    half=quarter-3.22
    knots=np.unique(np.r_[np.arange(n)/n,1.,np.concatenate([(j*quarter+np.linspace(half,half+.12,8) if j%2==0 else
                         (j+1)*quarter-np.linspace(half,half+.12,8))/P for j in range(4)])])
    return 2*np.pi*knots[(knots>=0)&(knots<=1)]


def radial_mesh(refine):
    sizes=(6,8,28,12,12,13) if not refine else (10,14,48,20,20,20)
    k0,k1,k2,k3,k4,k5=sizes
    side=np.unique(np.r_[np.linspace(0,1,k2+1),.003,.007,.012,.022,.030,.04,.06,.93,.96,.973,.985,.992,.997])
    return [('waist',np.linspace(0,H,k0+1)),('strip',np.linspace(0,.03,k1+1)),('side',side),
            ('outer_top',np.linspace(0,1,k3+1)),('inner_top',np.linspace(0,1,k4+1)),
            ('pole',8*np.linspace(0,1,k5+1)**1.45)]


def make_rows(atlas,angles,radial,order):
    q,w=leggauss(order);q=(1+q)/2;w=w/2
    nx=len(angles)-1;dx=np.diff(angles)
    x=(angles[:-1,None]+dx[:,None]*q).ravel()
    vx,gx=basis(q)
    loc=np.arange(nx)
    local=np.stack([2*loc,(2*loc+1)%(2*nx),(2*loc+2)%(2*nx)],axis=1)
    rows=[];counter=0;summary={};column_b=np.zeros_like(x);column_bound=np.zeros_like(x)
    for kind,ts in radial:
        worst=np.full(3,np.inf);deterror=0.
        for t0,t1 in zip(ts,ts[1:]):
            dt=t1-t0
            ids=np.concatenate([(2*counter+j)*(2*nx)+local for j in range(3)],axis=1)
            counter+=1
            for j,qt in enumerate(q):
                tensor,area,mar=atlas.tensors(kind,x,t0+dt*qt)
                worst=np.minimum(worst,mar)
                deterror=max(deterror,float(np.max(abs(np.linalg.det(tensor)-1))))
                # The area and one-dimensional path estimate use Gauss ordinates only.
                wt=dt*w[j]
                column_bound+=wt*area*(column_b+.5*wt*tensor[:,0,0])
                column_b+=wt*tensor[:,0,0]
                V=np.einsum('j,qk->qjk',vx[j],vx).reshape(order,9)
                X=(np.einsum('j,qk->qjk',vx[j],gx).reshape(order,9)[None,:,:]/dx[:,None,None])
                T=np.broadcast_to(np.einsum('j,qk->qjk',gx[j],vx).reshape(order,9)[None,:,:]/dt,(nx,order,9))
                grad=np.stack([X,T],axis=-1)
                weight=wt*dx[:,None]*w
                rows.append((ids,V,grad,weight,tensor.reshape(nx,order,2,2),area.reshape(nx,order)))
        summary[kind]=dict(physical_margin_at_actual_quadrature=worst.tolist(),detA_error=deterror)
    size=(2*counter+1)*2*nx
    end=np.arange(size-2*nx,size)
    # A conforming bounded correction is constant on the tail. The true logarithmic pole is appended.
    for ids,*_ in rows:ids[ids>=end[0]]=end[0]
    tail_radius=atlas.radius*np.exp(-8.)
    e=tail_radius**2*(1+3*C*tail_radius**2)**2
    column_bound+=e*(column_b/2+.25)
    summary['sampled_path_Poincare']=float(np.sqrt(np.max(column_bound)))
    return rows,end[0]+1,np.arange(2*nx),end[0],summary


def stiffness(rows,n):
    K=sparse.csr_matrix((n,n))
    for ids,V,B,w,A,area in rows:
        block=np.einsum('nqik,nqkl,nqjl,nq->nij',B,A,B,w,optimize=True)
        K+=sparse.coo_matrix((block.ravel(),(np.repeat(ids,9,axis=1).ravel(),np.tile(ids,(1,9)).ravel())),shape=(n,n)).tocsr()
    return K.tocsc()


def add_work(rhs,ids,B,weight,vec):
    val=np.einsum('nqik,nqk,nq->ni',B,vec,weight,optimize=True)
    np.add.at(rhs,ids.ravel(),val.ravel())


def solve(K,b,fixed):
    free=np.ones(K.shape[0],dtype=bool);free[np.asarray(fixed,dtype=int)]=False
    Lu=splu(K[free][:,free].tocsc())
    y=np.zeros(K.shape[0]);y[free]=Lu.solve(b[free])
    res=float(np.max(abs((K@y-b)[free])))
    if res>5e-7:raise ArithmeticError(('elliptic solve residual',res))
    return y


def parts(rows,green,angle,stream,test):
    delta2=0.;stream2=0.;testE=0.;testLoad=0.;all_speed=[];screens=[];areas=[]
    for ids,V,B,w,A,area in rows:
        def cov(field):
            return np.einsum('nqik,ni->nqk',B,field[ids]-field[ids][:,:1],optimize=True)
        v=green[ids]@V.T;g=cov(green);h=cov(angle);h[:,:,0]+=1
        Ag=np.einsum('nqij,nqj->nqi',A,g)
        Ah=np.einsum('nqij,nqj->nqi',A,h)
        rot=np.stack((-Ah[:,:,1],Ah[:,:,0]),axis=2)
        diff=g-rot
        delta2+=np.einsum('nqi,nqij,nqj,nq->',diff,A,diff,w,optimize=True)
        speed=np.sqrt(np.einsum('nqi,nqi->nq',g,Ag)/area)
        if speed.min()<=0:raise ArithmeticError('sampled zero Green speed')
        sech=stable_sech(v);fac=sech/speed
        D=cov(stream)-fac[:,:,None]*g
        stream2+=np.einsum('nqi,nqij,nqj,nq->',D,A,D,w,optimize=True)
        pp=cov(test)
        testE+=np.einsum('nqi,nqij,nqj,nq->',pp,A,pp,w,optimize=True)
        testLoad+=np.sum(w*fac*(g[:,:,0]*pp[:,:,1]-g[:,:,1]*pp[:,:,0]))
        all_speed.append(speed.ravel());screens.append(sech.ravel());areas.append((area*w).ravel())
    a0=.07*np.exp(-8.);tail2=2*np.pi*a0*a0*(1+3*C*a0*a0)**2*np.exp(-2*green[-1])
    delta=np.sqrt(delta2);ss=np.sqrt(stream2+tail2)
    speed=np.concatenate(all_speed);sc=np.concatenate(screens);area=np.concatenate(areas)
    vals=[]
    for b in np.geomspace(.08,30,100):
        bad=sc>b*speed;eb=np.sqrt(np.sum(area[bad]*sc[bad]**2)+tail2)
        vals.append((2*b*delta+2*eb,b,int(bad.sum()),eb))
    best=min(vals)
    return dict(physical_quadrature_gradient_gap=float(delta),physical_quadrature_stream_norm=float(ss),
                polar_tail_squared_bound=float(tail2),riesz_lower_given_sampled_green=float(testLoad**2/testE),
                sampled_best_b=float(best[1]),sampled_bad_quadrature_points=best[2],sampled_bad_speed_mass=float(best[3]),
                intercept_of_complete_sqrtJ_upper=float(ss+best[0]),
                coefficient_of_true_dirichlet_poincare=float(delta/2),
                tail_boundary_u=float(green[-1]),test_load=float(testLoad),test_energy=float(testE))


def fields(rows,n,waist,tail):
    K=stiffness(rows,n)
    b=np.zeros(n);b[tail]=2*np.pi
    green=solve(K,b,waist)
    rhs=np.zeros(n)
    for ids,V,B,w,A,area in rows:
        add_work(rhs,ids,B,w,-A[:,:,:,0])
    theta=solve(K,rhs,[tail])
    rc=np.zeros(n);rp=np.zeros(n)
    for ids,V,B,w,A,area in rows:
        v=green[ids]@V.T
        g=np.einsum('nqik,ni->nqk',B,green[ids]-green[ids][:,:1])
        Ag=np.einsum('nqij,nqj->nqi',A,g)
        speed=np.sqrt(np.einsum('nqi,nqi->nq',g,Ag)/area)
        if speed.min()<=0:raise ArithmeticError('stationary Q2 quadrature point')
        fac=stable_sech(v)/speed
        add_work(rc,ids,B,w,fac[:,:,None]*Ag)
        Jg=np.stack((-g[:,:,1],g[:,:,0]),axis=2)
        add_work(rp,ids,B,w,fac[:,:,None]*Jg)
    chi=solve(K,rc,waist)
    psi=solve(K,rp,[tail])
    return green,theta,chi,psi


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as data:
        base={k:data[k] for k in data.files}
    model=CompoundedCarrier(base,base)
    # Only the analytic derivatives of the same 1/kappa position factor change.
    model.base.waist.inverse_k=ReciprocalDerivatives(model.base.waist)
    atlas=Atlas(model)
    for j,nx in enumerate(cfg['angular_intervals']):
        angles=angular_mesh(atlas.P,nx);radial=radial_mesh(j>0)
        if min(np.diff(angles))<1e-8:raise ArithmeticError(('coincident angular nodes',min(np.diff(angles))))
        rows,n,waist,tail,summary=make_rows(atlas,angles,radial,3)
        if j==0 and 'coarse_checkpoint' in cfg:
            with np.load(member(root,cfg['coarse_checkpoint'])) as ch:
                if not np.array_equal(ch['angles'],angles) or any(not np.array_equal(ch[name],rr) for name,rr in radial):
                    raise ArithmeticError('incorrect retained physical material chart')
                U=tuple(ch[k] for k in ('green','theta','stream','test'))
            if any(len(v)!=n for v in U):raise ArithmeticError('wrong retained curved-material field length')
            print('RESTORED_FIRST_ALL_FOUR_CURVED_FIELDS',n,flush=True)
        else:
            U=fields(rows,n,waist,tail)
        blind=parts(rows,*U)
        report=dict(mode=j,nodes=int(n),angular_cells=len(angles)-1,material_order=2,radial_domains=[name for name,_ in radial],
                    geometry_and_path_sampling=summary,training_quadrature=blind)
        np.savez_compressed(out/f'curved-material-Q2-green-flux-stream-and-closed-test-{j}.npz',angles=angles,
                            green=U[0],theta=U[1],stream=U[2],test=U[3],**{name:rr for name,rr in radial})
        (out/f'curved-material-Q2-end-to-end-result-{j}.json').write_text(json.dumps(report,indent=2))
        print('TRUE_CURVED_DOMAINS_Q2',json.dumps(report),flush=True)
        del rows
        if j in cfg.get('verify',[]):
            hold,nn,_,tt,geom=make_rows(atlas,angles,radial,4)
            if nn!=n or tt!=tail:raise ArithmeticError('changing quadrature changed material trial space')
            report['independent_gauss4']=parts(hold,*U)
            report['independent_geometry_and_path']=geom
            del hold
            (out/f'curved-material-Q2-end-to-end-result-{j}.json').write_text(json.dumps(report,indent=2))
            print('INDEPENDENT_CURVED_Q2_QUADRATURE',j,json.dumps(report['independent_gauss4']),flush=True)


if __name__=='__main__':
    main()
