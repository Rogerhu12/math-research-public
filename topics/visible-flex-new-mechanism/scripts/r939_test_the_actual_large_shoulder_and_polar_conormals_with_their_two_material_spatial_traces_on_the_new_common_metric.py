"""Combine the two actual spatial and conormal boundary traces in finite-tolerance tests of a new polar reference."""
import hashlib
import json
import sys
import time
from pathlib import Path
from fractions import Fraction

import numpy as np
from flint import arb,ctx
from scipy.interpolate import BSpline
from scipy.optimize import minimize

import r939_measure_the_two_spatially_registered_polar_boundaries_against_every_upper_metric_extension_by_true_vector_fluxes as primal

TAU=2*np.pi


class Reference:
    def __init__(self,old,archive):
        self.old=old
        knots=archive['spline_knots']
        degree=int(archive['spline_degree'])
        self.coeff=np.r_[np.zeros(4),archive['interior_coefficients'],np.zeros(4)]
        self.spline=BSpline(knots,self.coeff,degree,extrapolate=False)
        if degree!=5:raise ValueError('Expected the enclosed degree-five conformal factor')

    def first(self,x):
        p,l,dp,dl=self.old.first(x)
        v=np.exp(np.nan_to_num(self.spline(x)))
        ds=np.nan_to_num(self.spline(x,nu=1))
        return p*v,l*v,dp+ds,dl+ds

    def ranges(self,n):
        bounds=primal.metric_enclosure(self.old,n)
        k=self.spline.k;t=self.spline.t
        for i in range(n):
            active=np.asarray([Fraction(float(t[j]))<Fraction(i+1,n) and Fraction(float(t[j+k+1]))>Fraction(i,n) for j in range(len(self.coeff))])
            vals=np.r_[0.,self.coeff[active]]
            lo=float(primal.rigorous.a(float(vals.min())).exp().lower())
            hi=float(primal.rigorous.a(float(vals.max())).exp().upper())
            bounds[i,:2]=np.nextafter(bounds[i,:2]*np.nextafter(lo,-np.inf),-np.inf)
            bounds[i,2:]=np.nextafter(bounds[i,2:]*np.nextafter(hi,np.inf),np.inf)
        return bounds


def array_jet(y,n,du,t,v):
    a,b,c,d=y[:-1],np.roll(y[:-1],-1,axis=1),y[1:],np.roll(y[1:],-1,axis=1)
    value=(1-t)*((1-v)*a+v*b)+t*((1-v)*c+v*d)
    dx=n*((1-v)*(c-a)+v*(d-b))
    duv=((1-t)*(b-a)+t*(d-c))/du
    return value,dx,duv


def jet_adjoint(g,gx,gu,n,du,t,v):
    out=np.zeros((n+1,g.shape[1],3))
    left=(1-v)*g+np.roll(v*g,1,axis=1)
    radial=n*((1-v)*gx+np.roll(v*gx,1,axis=1))
    angular=(np.roll(gu,1,axis=1)-gu)/du
    out[:-1]=(1-t)*(left+angular)-radial
    out[1:]+=t*(left+angular)+radial
    return out


class Joint(primal.Flux):
    def __init__(self,clock,ends,conormal,n,m,hard_n,B,eps):
        super().__init__(clock,ends,n,m,hard_n)
        self.cn=conormal
        self.B=B;self.eps=eps
        self.w0=2*B*(1+eps);self.w1=np.sqrt(1+eps)
        self.w2=self.w1*np.expm1(.5*(np.log1p(eps)-np.log1p(-eps)))
        self.test_boundary=np.zeros_like(self.boundary)
        self.d1=3+(n+1)*m*3
        dense=hard_n//m
        theta=np.arange(hard_n)/dense
        cell=np.arange(hard_n)//dense
        weights=theta-cell
        for k,sign in ((0,-1),(-1,1)):
            # Exact boundary product of one dense linear conormal polygon and the nested coarse linear test.
            mass=(np.roll(conormal[k],1,axis=0)+4*conormal[k]+np.roll(conormal[k],-1,axis=0))/(6*hard_n)
            np.add.at(self.test_boundary[k],cell,sign*(1-weights[:,None])*mass)
            np.add.at(self.test_boundary[k],(cell+1)%m,sign*weights[:,None]*mass)

    def joint(self,x,delta,order):
        y=x[:self.d1];test=x[self.d1:].reshape(self.n+1,self.m,3)
        psi,fu,fq,fqr=self.columns(y);dc=np.zeros(3);dp=np.zeros_like(psi);dt=np.zeros_like(test)
        totals=np.zeros(3)
        for t,v,weight,P,lam in self.grid(order):
            V,Vq,Vu=array_jet(test,self.n,self.du,t,v)
            F0=(1-t)*fu[:-1]+t*fu[1:]
            F1=(1-v)*fq+v*fqr
            a=P*Vq-lam*F0;b=lam*Vu-P*F1
            weight/=self.n*self.m
            vmag=np.sqrt((V*V).sum(-1)+delta**2)
            if not delta:
                totals+=weight*np.array([(P[...,0]*lam[...,0]*vmag).sum(),
                    primal.norm_gradient(a,b,0).sum(),primal.norm_gradient(P*Vq,lam*Vu,0).sum()])
                continue
            u,da,db=primal.norm_gradient(a,b,delta)
            z,za,zb=primal.norm_gradient(P*Vq,lam*Vu,delta)
            totals+=weight*np.array([(P[...,0]*lam[...,0]*vmag).sum(),u.sum(),z.sum()])
            g0=weight*self.w0*P*lam*V/vmag[...,None]
            gq=weight*P*(self.w1*da+self.w2*za)
            gu=weight*lam*(self.w1*db+self.w2*zb)
            dt+=jet_adjoint(g0,gq,gu,self.n,self.du,t,v)
            d0=-weight*self.w1*lam*da;d1=-weight*self.w1*P*db
            dc+=d0.sum(axis=(0,1))
            gu=(np.roll(d0,1,axis=1)-d0)/self.du
            gq=self.n*((1-v)*d1+v*np.roll(d1,1,axis=1))
            dp[:-1]+=(1-t)*gu+gq
            dp[1:]+=t*gu-gq
        nums=np.array([(self.test_boundary*test).sum(),-(self.dc@y[:3]+(self.boundary*psi).sum())])
        cost=np.array([self.w0,self.w1,self.w2])@totals
        if not delta:return nums,totals,cost
        grad=np.r_[dc,dp.ravel(),dt.ravel()]*cost+np.r_[self.dc,self.boundary.ravel(),-self.test_boundary.ravel()]
        return .5*cost**2-nums.sum(),grad


def realarray(a):
    return np.array([primal.rigorous.a(float(x)) for x in np.asarray(a).ravel()],dtype=object).reshape(a.shape)


def read_directed(model,vec,ranges):
    n,m=model.n,model.m;a=primal.rigorous.a;du=2*arb.pi()/m
    flux=realarray(vec[3:model.d1].reshape(n+1,m,3));test=realarray(vec[model.d1:].reshape(n+1,m,3))
    f0=realarray(vec[:3])+(np.roll(flux,-1,axis=1)-flux)/du
    f1=-n*(flux[1:]-flux[:-1])
    tq=n*(test[1:]-test[:-1]);tu=(np.roll(test,-1,axis=1)-test)/du
    hard=realarray(model.hard);cn=realarray(model.cn);nh=cn.shape[1];sub=nh//m
    face=((hard+np.roll(hard,-1,axis=1))/2).reshape(2,m,sub,3).sum(axis=2)/sub
    mass=(np.roll(cn,1,axis=1)+4*cn+np.roll(cn,-1,axis=1))/(6*nh)
    Cflux=((face[0]*f0[0]).sum()-(face[1]*f0[-1]).sum())/m
    Ctest=arb(0);endcharge=arb(0);endflux=arb(0)
    moment=np.full((3,3),arb(0),dtype=object)
    norm=lambda z:sum(h*h for h in z).sqrt()
    def nuclear(y,z):
        cross=[y[j-2]*z[j-1]-y[j-1]*z[j-2] for j in range(3)]
        return (sum(v*v for v in y)+sum(v*v for v in z)+2*norm(cross)).sqrt()
    for k,sg in ((0,-1),(-1,1)):
        for j in range(nh):
            frac=arb(j%sub)/sub;col=(j//sub)%m
            y=(1-frac)*test[k,col]+frac*test[k,(col+1)%m]
            Ctest+=sg*sum(y*mass[k,j])
            if k==-1:moment+=np.outer(y,mass[k,j])
        endcharge+=sum(norm(z) for z in test[k])/m;endflux+=sum(norm(z) for z in f0[k])/m
    cost=[arb(0),arb(0),arb(0)];by_radius=[]
    for i in range(n):
        initial=list(cost)
        l0,p0,l1,p1=map(a,ranges[i])
        for j in range(m):
            for r in (i,i+1):
                for k in (j,(j+1)%m):
                    cost[0]+=l1*p1*norm(test[r,k])
                    cost[2]+=nuclear(p1*tq[i,k],l1*tu[r,j])
                    candidates=[nuclear(P*tq[i,k]-lam*f0[r,j],lam*tu[r,j]-P*f1[i,k])
                                for P in (p0,p1) for lam in (l0,l1)]
                    cost[1]+=max(v.upper() for v in candidates)
        by_radius.append([str(((v-old)/(4*n*m)).upper()) for v,old in zip(cost,initial)])
    cost=[v/(4*n*m) for v in cost]
    ep=arb(1)/1000000;one=(1+ep).sqrt();k=((1+ep)/(1-ep)).sqrt()
    budget=2*(arb(25)/9)*(1+ep)*cost[0]+one*(cost[1]+(k-1)*cost[2])
    C=Ctest+Cflux
    ratio=abs(C)/budget
    pole=realarray(np.array([0.,0.,model.height]))
    for j in range(m):moment-=np.outer(f0[-1,j],face[1,j]-pole)/m
    scale=realarray(vec[:3]);height_range=None
    if scale[2]>0 or scale[2]<0:
        limits=[a(model.height)+(C+b)/scale[2] for b in (-budget.upper(),budget.upper())]
        height_range=[str(min(v.lower() for v in limits)),str(max(v.upper() for v in limits))]

    return dict(joint_ratio_lower=float(np.nextafter(float(ratio.lower()),-np.inf)),
                physical_conormal_pairing=str(Ctest),spatial_position_pairing=str(Cflux),
                admissible_height_outer_interval=height_range,
                upper_cap_rotation_matrix=[[str(v) for v in row] for row in moment],
                cap_translation_coefficient=[str(-v) for v in scale],
                rigid_cap_rule='C_new=C+M:(R-Id)-c dot shift. R rotates about the current marked upper pole in the same material phase.',
                integral_upper_terms=[str(v.upper()) for v in cost],radial_upper_terms=by_radius,budget_upper=str(budget.upper()),
                conormal_error_coefficient_numerator=str(endcharge.upper()),position_error_coefficient_numerator=str(endflux.upper()),
                scope='Directed on the finite 4096-vertex measured hard position and conormal polygons. Strict comparison to a true Cauchy donor requires its own two uniform error transfers.')


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];ctx.prec=120
    old,ends,info=primal.restore(src,op)
    with primal.load(src,op['new_reference']) as z:
        metric=Reference(old,z);expected=str(z['previous_reference'])
        if expected!=op['continued_conformal_clock']['sha256']:raise ValueError('Unexpected old polar metric identity')
    count=op['hard_polygon_count'];u=TAU*np.arange(count)/count
    with np.load(src/op['restart'],allow_pickle=False) as z:
        L=np.column_stack([np.interp(u,z['u'],z['native_six_physical_jets'][1,:,j],period=TAU) for j in range(3)])
        leftcheck=np.column_stack([np.interp(z['registered_u'],z['u'],z['native_six_physical_jets'][1,:,j],period=TAU) for j in range(3)])
        err=float(np.max(np.linalg.norm(leftcheck-z['registered_six_physical_jets'][1],axis=1)))
    b,q,h,H=(info[j] for j in ('b','q','h','H'))
    R=primal.joint.geom.cap_six(b/h,h,H,h*q,u)[1];p=metric.first(np.array([0.,1.]))[0]
    cn=np.stack((p[0]*L,p[1]*R));doc=dict(boundary=info,independent_tangent_difference=err,layouts=[])
    start=time.perf_counter_ns()
    for idx,((n,m,budget),parent) in enumerate(zip(op['flux_layouts'],op['original_fluxes'])):
        model=Joint(metric,ends,cn,n,m,count,op['inverse_bending_limit'],1e-6)
        model.height=H
        with primal.load(src,parent) as z:
            v=np.r_[z['center'],z['stream'].ravel()]
            if not np.array_equal(z['dense_hard_polygon'],model.hard):raise ValueError('The two spatial rims changed')
        x=np.r_[-v,np.zeros((n+1)*m*3)];direction=np.sin(.217*np.arange(len(x)))
        step=2e-7;_,grad=model.joint(x,.04,2)
        fd=(model.joint(x+step*direction,.04,2)[0]-model.joint(x-step*direction,.04,2)[0])/(2*step)
        if abs(fd-grad@direction)>1e-6*max(1,abs(fd)):raise ArithmeticError('Joint stream or conormal derivative failed')
        history=[]
        for delta in (.018,.003,.0006):
            sol=minimize(lambda y:model.joint(y,delta,2),x,method='L-BFGS-B',jac=True,
                         options=dict(maxiter=budget,maxcor=14,maxls=38,ftol=2e-13,gtol=2e-8))
            x=sol.x;nums,parts,den=model.joint(x,0,3)
            history.append(dict(smoothing=delta,iterations=int(sol.nit),status=str(sol.message),
                              two_pairings=nums.tolist(),three_unscaled_integrals=parts.tolist(),true_held_ratio=float(nums.sum()/den)))
        ranges=metric.ranges(n);report=read_directed(model,x,ranges)
        name='joint-hard-spatial-and-conormal-flux-'+str(idx)+'.npz'
        np.savez_compressed(out/name,center=x[:3],stream=x[3:model.d1].reshape(n+1,m,3),test=x[model.d1:].reshape(n+1,m,3),
                            measured_hard_conormals=cn,measured_hard_position=model.hard,metric_boxes=ranges)
        data=(out/name).read_bytes();report.update(history=history,cells=[n,m],gradient_difference=abs(float(fd-grad@direction)),
                           object=dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
        doc['layouts'].append(report);doc['wall_ns']=time.perf_counter_ns()-start
        (out/'joint-hard-flux-summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
        print('REGISTERED_SPATIAL_CONORMAL_FLUX layout',json.dumps(report),flush=True)
    print('REGISTERED_SPATIAL_CONORMAL_FLUX complete',json.dumps(doc),flush=True)


if __name__=='__main__':main()
