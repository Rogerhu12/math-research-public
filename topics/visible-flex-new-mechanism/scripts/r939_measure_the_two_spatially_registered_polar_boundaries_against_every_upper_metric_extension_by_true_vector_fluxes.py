"""Spatial Dirichlet extension and divergence-free flux tests using only the two true hard boundaries and g."""
import hashlib
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from flint import arb,ctx

import r938_vary_the_complete_signed_polar_world_and_both_registered_material_coordinates_at_the_lower_bending_peak as joint
import r938_continue_the_full_larger_negative_shoulder_to_half_arclength_and_replace_the_retired_flat_polar_reference as enlarged
import r938_pull_the_two_spatial_material_derivatives_and_whole_chord_intervals_back_to_one_frozen_nonconstant_polar_lapse as fixed
import r938_reconstruct_a_radial_conformal_metric_from_the_full_polar_capacity_area_profile_and_both_principal_stretches as stored
import r938_enclose_the_gauss_budget_and_both_true_latitude_means_on_either_schur_fitted_polar_metric as rigorous

TAU=2*np.pi


def load(src,record):
    f=src/record['name']
    with f.open('rb') as stream:
        if f.stat().st_size!=record['bytes'] or hashlib.file_digest(stream,'sha256').hexdigest()!=record['sha256']:
            raise ValueError('Changed hard boundary or radial metric')
    return np.load(f,allow_pickle=False)


def restore(src,op):
    with load(src,op['parent_world']) as z:
        data={k:z[k] for k in ('parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights')}
        base=enlarged.Radius(joint.shell.Model(data),float(z['extension']),float(z['hyperbolic_q']),float(z['return_at']))
    with load(src,op['clock']) as z:raw=fixed.Clock(base,z)
    with load(src,op['continued_conformal_clock']) as z:clock=stored.ConformalClock(raw,z['knots'],z['coefficients'])
    with np.load(src/op['restart'],allow_pickle=False) as z:
        u=z['u'];left=z['native_six_physical_jets'][0]
        test_u=z['registered_u'];test_left=z['registered_six_physical_jets'][0]
    b,q,h=data['parameters'][:3];height=op['height']
    def ends(angle):
        xn=np.column_stack([np.interp(angle,u,left[:,j],period=TAU) for j in range(3)])
        xr=joint.geom.cap_six(b/h,h,height,h*q,angle)[0]
        return np.stack([xn,xr])
    error=float(np.max(np.linalg.norm(ends(test_u)[0]-test_left,axis=1)))
    return clock,ends,dict(left_native_count=len(u),independent_left_count=len(test_u),
                           interpolation_at_independent_material_labels=error,b=float(b),q=float(q),h=float(h),H=height)


def norm_gradient(a,b,delta):
    aa=(a*a).sum(-1);bb=(b*b).sum(-1);ab=(a*b).sum(-1)
    cross=np.cross(a,b)
    root=np.sqrt((cross*cross).sum(-1)+delta**2*(aa+bb)+delta**4)
    val=np.sqrt(aa+bb+2*delta**2+2*root)
    if delta==0:return val
    da=(a+((bb+delta**2)[...,None]*a-ab[...,None]*b)/root[...,None])/val[...,None]
    db=(b+((aa+delta**2)[...,None]*b-ab[...,None]*a)/root[...,None])/val[...,None]
    return val,da,db


class Flux:
    def __init__(self,clock,ends,n,m,hard_n):
        if hard_n%m:raise ValueError('hard polygon cells must subdivide each flux interval')
        self.n=n;self.m=m;self.du=TAU/m
        hard=ends(TAU*np.arange(hard_n)/hard_n)
        self.hard=hard
        self.ends=hard[:,::hard_n//m,:]
        # Each average exactly corresponds to a full coarse cell on the piecewise linear dense hard polygon.
        self.face=((hard+np.roll(hard,-1,axis=1))*.5).reshape(2,m,hard_n//m,3).mean(axis=2)
        self.clock=clock
        self.boundary=np.zeros((n+1,m,3))
        for i,sign in ((0,-1),(-1,1)):
            self.boundary[i]=sign*(np.roll(self.face[i],1,axis=0)-self.face[i])/(m*self.du)
        self.dc=(self.face[1]-self.face[0]).mean(axis=0)
        self.cache={}

    def grid(self,order):
        if order not in self.cache:
            x,w=np.polynomial.legendre.leggauss(order);rows=[]
            for t,wt in zip(.5+.5*x,.5*w):
                P,lam,*_=self.clock.first((np.arange(self.n)+t)/self.n)
                for v,wv in zip(.5+.5*x,.5*w):rows.append((t,v,wt*wv,P[:,None,None],lam[:,None,None]))
            self.cache[order]=rows
        return self.cache[order]

    def columns(self,x):
        psi=x[3:].reshape(self.n+1,self.m,3)
        fu=x[:3]+(np.roll(psi,-1,axis=1)-psi)/self.du
        fq=-self.n*np.diff(psi,axis=0)
        return psi,fu,fq,np.roll(fq,-1,axis=1)

    def read(self,x,delta,order):
        psi,fu,fq,fqr=self.columns(x)
        cost=0.;dc=np.zeros(3);dp=np.zeros_like(psi)
        for t,v,weight,P,lam in self.grid(order):
            a=((1-t)*fu[:-1]+t*fu[1:])*lam
            b=((1-v)*fq+v*fqr)*P
            scale=weight/(self.n*self.m)
            if delta==0:
                cost+=scale*norm_gradient(a,b,0).sum()
                continue
            value,da,db=norm_gradient(a,b,delta)
            cost+=scale*value.sum()
            da*=lam*scale;db*=P*scale
            dc+=da.sum(axis=(0,1))
            gu=(np.roll(da,1,axis=1)-da)/self.du
            gq=self.n*((1-v)*db+v*np.roll(db,1,axis=1))
            dp[:-1]+=(1-t)*gu+gq
            dp[1:]+=t*gu-gq
        numerator=float(self.dc@x[:3]+(self.boundary*psi).sum())
        if delta==0:return numerator,cost
        gradient=np.r_[dc,(dp.ravel())]*cost-np.r_[self.dc,self.boundary.ravel()]
        return .5*cost**2-numerator,gradient

    def harmonic(self,x):
        # A strictly elliptic stress gives an independent actual spatial filling with both sampled position traces.
        n,m=self.n,self.m;ids=np.arange((n+1)*m).reshape(n+1,m)
        ix=np.stack([ids[:-1],np.roll(ids[:-1],-1,axis=1),ids[1:],np.roll(ids[1:],-1,axis=1)],axis=-1)
        tile=np.zeros((n,m,4,4));_,fu,fq,fqr=self.columns(x)
        for t,v,w,P,lam in self.grid(2):
            a=((1-t)*fu[:-1]+t*fu[1:])*lam
            b=((1-v)*fq+v*fqr)*P
            aa=(a*a).sum(-1);bb=(b*b).sum(-1);ab=(a*b).sum(-1)
            d=.032
            det=np.sqrt((np.cross(a,b)**2).sum(-1)+d**2*(aa+bb)+d**4)
            tr=np.sqrt(aa+bb+2*d*d+2*det)
            # sqrt(g^.5 F^T F g^.5+d²I), then g^(-.5) on each side.
            s00=(aa+d*d+det)/(tr*lam[...,0]**2)
            s11=(bb+d*d+det)/(tr*P[...,0]**2)
            s01=ab/(tr*P[...,0]*lam[...,0])
            r=np.array([-(1-v),-v,1-v,v])*n
            z=np.array([-(1-t),1-t,-t,t])/self.du
            tile+=w*(s00[...,None,None]*np.outer(r,r)+s11[...,None,None]*np.outer(z,z)
                     +s01[...,None,None]*(np.outer(r,z)+np.outer(z,r)))
        h=coo_matrix((tile.ravel(),(np.broadcast_to(ix[...,None],tile.shape).ravel(),
                     np.broadcast_to(ix[...,None,:],tile.shape).ravel())),shape=(ids.size,ids.size)).tocsc()
        world=np.zeros((n+1,m,3));world[[0,-1]]=self.ends
        inner=ids[1:-1].ravel();rhs=-(h@world.reshape(-1,3))[inner]
        world[1:-1]=splu(h[inner][:,inner]).solve(rhs).reshape(n-1,m,3)
        return world


def metric_enclosure(clock,n):
    # Translate both Bernstein clocks and the actual original piecewise radius into directed Arb intervals.
    orig=rigorous.Piece(clock.old);factor=rigorous.Piece(clock.carrier)
    knots=sorted(set(orig.knots)|set(factor.knots)|{Fraction(i,n) for i in range(n+1)})
    bounds=np.full((n,4),np.nan)
    for l,r in zip(knots,knots[1:]):
        if l<0 or r>1:continue
        j=int(n*(l+r)/2)
        for h in range(4):
            x=l+(r-l)*h/4;y=l+(r-l)*(h+1)/4
            p=orig.base(x,y)[0];a=orig.jet(0,x,y)[0];b=orig.jet(1,x,y)[0];c=factor.jet(0,x,y)[0]
            if not (p>0 and a>0 and b>0 and c>0):raise ArithmeticError('Positive metric range unresolved')
            P=p*(b*c).sqrt();lam=orig.L*(c/(a*b)).sqrt()
            lo=[float(lam.lower()),float(P.lower())];hi=[float(lam.upper()),float(P.upper())]
            lo=np.nextafter(lo,-np.inf);hi=np.nextafter(hi,np.inf);box=np.r_[lo,hi]
            if np.isnan(bounds[j,0]):bounds[j]=box
            else:
                bounds[j,:2]=np.minimum(bounds[j,:2],box[:2])
                bounds[j,2:]=np.maximum(bounds[j,2:],box[2:])
    if not np.isfinite(bounds).all():raise ArithmeticError('Incomplete metric range')
    return bounds


def checked(flux,x,bounds,world):
    # Directed integrals of the continuous curl of a dyadic nodal stream at the selected station.
    a=rigorous.a
    n,m=flux.n,flux.m;du=2*arb.pi()/m
    psi=np.asarray([[list(map(a,row)) for row in ring] for ring in x[3:].reshape(n+1,m,3)],dtype=object)
    c=np.array([a(v) for v in x[:3]],dtype=object)
    fu=c+(np.roll(psi,-1,axis=1)-psi)/du
    fq=-(psi[1:]-psi[:-1])*n
    nh=flux.hard.shape[1];hard=np.asarray([[[a(v) for v in row] for row in rim] for rim in flux.hard],dtype=object)
    mean=((hard+np.roll(hard,-1,axis=1))/2).reshape(2,m,nh//m,3).sum(axis=2)/(nh//m)
    numerator=((fu[-1]*mean[1]).sum()-(fu[0]*mean[0]).sum())/m
    scale=arb(0)
    for i in range(n):
        lam,P=map(a,bounds[i,2:])
        for j in range(m):
            for k in (i,i+1):
                y=fu[k,j]*lam
                for l in (j,(j+1)%m):
                    z=fq[i,l]*P
                    norm2=sum(v*v for v in y)+sum(v*v for v in z)
                    cross=[y[t-2]*z[t-1]-y[t-1]*z[t-2] for t in range(3)]
                    scale+=(norm2+2*sum(h*h for h in cross).sqrt()).sqrt()
    scale/=4*n*m
    cap=abs(numerator)/scale
    wire=sum(sum(sum(v*v for v in q).sqrt() for q in fu[k])/m for k in (0,-1))
    # A second, continuous bilinear filling of the coarser polygon is used only for an upper read on that boundary.
    dx=n*(world[1:]-world[:-1]);da=(np.roll(world,-1,axis=1)-world)/float(du)
    peak=0.
    for j in (0,1):
        for k in (0,1):
            cols=np.stack((np.roll(dx,-j,axis=1)/bounds[:,0,None,None],da[k:k+n]/bounds[:,1,None,None]),axis=-1)
            peak=max(peak,float(np.linalg.svd(cols,compute_uv=False)[...,0].max()))
    return dict(frozen_polygon_flux_lower=float(np.nextafter(float(cap.lower()),-np.inf)),
                directed_boundary_pairing=str(numerator),directed_norm_integral_upper=str(scale.upper()),
                boundary_transfer_coefficient_upper=float(np.nextafter(float((wire/scale).upper()),np.inf)),
                flux_integral_at_two_boundaries=str(wire),coarse_polygon_harmonic_upper_float=peak,
                scope='Directed lower bound uses the stored dyadic 4096-vertex full boundary polygons. Transfer uses wire times a verified uniform XYZ error in the oriented numerator before division by this same upper denominator.')


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator']
    ctx.prec=120;clock,ends,info=restore(src,op);doc=dict(boundary=info,layouts=[])
    start=time.perf_counter_ns()
    def save():
        f=out/'spatial-boundary-flux-summary.json';f.write_text(json.dumps(doc,allow_nan=False)+'\n')
    for index,(n,m,budget) in enumerate(op['flux_layouts']):
        model=Flux(clock,ends,n,m,op['hard_polygon_count'])
        direction=np.sin(.127*np.arange(3+(n+1)*m*3))
        x0=np.zeros_like(direction);x0[:3]=np.array([.035,-.04,.65])
        e=2.e-7;val,j=model.read(x0,.04,2)
        diff=(model.read(x0+e*direction,.04,2)[0]-model.read(x0-e*direction,.04,2)[0])/(2*e)
        if abs(diff-j@direction)>2e-7*max(1,abs(diff)):raise ArithmeticError('Flux shape gradient failed')
        work=x0;history=[]
        for delta in (.04,.009,.0018):
            sol=minimize(lambda v:model.read(v,delta,2),work,method='L-BFGS-B',jac=True,
                         options=dict(maxiter=budget,ftol=2e-13,gtol=5e-9,maxls=35,maxcor=14))
            work=sol.x;num,den=model.read(work,0,3)
            history.append(dict(smoothing=delta,iterations=int(sol.nit),status=str(sol.message),true_held_ratio=num/den))
        bounds=metric_enclosure(clock,n)
        world=model.harmonic(work)
        report=checked(model,work,bounds,world)
        name='spatially-registered-hard-rims-and-divergence-free-flux-'+str(index)+'.npz'
        np.savez_compressed(out/name,center=work[:3],stream=work[3:].reshape(n+1,m,3),metric_boxes=bounds,
                            dense_hard_polygon=model.hard,coarse_harmonic_position=world,true_working_hard_position=model.ends)
        data=(out/name).read_bytes()
        report.update(history=history,gradient_difference=abs(float(diff-j@direction)),cells=[n,m],
                      object=dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
        doc['layouts'].append(report);save();print('REGISTERED_SPATIAL_BOUNDARY_FLUX layout',json.dumps(report),flush=True)
    doc['wall_ns']=time.perf_counter_ns()-start;save();print('REGISTERED_SPATIAL_BOUNDARY_FLUX complete',json.dumps(doc),flush=True)


if __name__=='__main__':main()
