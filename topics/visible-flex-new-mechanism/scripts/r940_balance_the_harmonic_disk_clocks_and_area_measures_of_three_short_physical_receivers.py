"""Jointly vary geometry and a common boundary clock of three whole physical disks."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from matplotlib.tri import Triangulation

import r940_factor_the_physical_disk_area_registration_into_two_positive_conditional_integrals as radial
import r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism as material
from r940_couple_three_complete_spindle_return_disks_on_two_true_interior_sites_per_triangle import transition
from r940_register_the_entire_free_disk_including_the_true_polar_outlets_by_positive_clamped_coordinates import mesh,boundary,report
from r940_sample_the_complete_corridor_trimmed_initial_body_and_two_short_spindle_receivers import build
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import original_points
from r940_fit_smooth_radial_positions_of_all_three_complete_polar_outlets_in_positive_material_charts import bases

PI=np.pi
DER=np.array([[-1.,-1.],[1.,0.],[0.,1.]])


def local(X,T):
    F=(X[T[:,1:]]-X[T[:,0,None]]).transpose(0,2,1)
    G=F.transpose(0,2,1)@F
    A=.5*np.sqrt(np.linalg.det(G))
    return F,np.linalg.inv(G),A


def stiffness(inv,A,T,n):
    weight=A[:,None,None]*(DER@inv@DER.T)
    I=np.broadcast_to(T[:,:,None],weight.shape).ravel()
    J=np.broadcast_to(T[:,None,:],weight.shape).ravel()
    return coo_matrix((weight.ravel(),(I,J)),shape=(n,n)).tocsr()


def scatter(T,values,n):
    out=np.zeros((n,values.shape[-1]))
    for j in range(3): np.add.at(out,T[:,j],values[:,j,:])
    return out


def clock(c,m):
    angles=(np.arange(m)+.5)*2*PI/m
    B=np.cos(2*angles[:,None]*np.arange(1,len(c)+1))
    t=np.tanh(B@c)
    h=np.exp(1.8*t);h/=h.sum()
    dh=1.8*(1-t*t)[:,None]*B
    dh=h[:,None]*(dh-h@dh)
    theta=2*PI*np.r_[0.,np.cumsum(h)[:-1]]
    dt=2*PI*np.vstack((np.zeros(len(c)),np.cumsum(dh,axis=0)[:-1]))
    uv=np.column_stack((np.cos(theta),np.sin(theta)))
    tangent=np.column_stack((-uv[:,1],uv[:,0]))
    intervals=2*PI*h
    polygon=np.sin(intervals).sum()/2
    grad_area=(np.roll(np.cos(intervals),1)-np.cos(intervals))/2
    return uv,tangent,dt,polygon,grad_area,intervals


def moments(uv):
    centers=[]
    for x in np.linspace(-.9,.9,7):
        for y in np.linspace(-.9,.9,7):
            if x*x+y*y<.96: centers.append([x,y])
    delta=uv[:,None,:]-np.array(centers)[None,:,:]
    sigma=.27
    val=np.exp(-np.sum(delta*delta,axis=2)/(2*sigma**2))
    grad=-val[:,:,None]*delta/sigma**2
    return np.column_stack((np.ones(len(val)),val)),np.concatenate((np.zeros((len(val),1,2)),grad),axis=1)


class Domain:
    def __init__(self,objects,rings):
        r,a,self.P,self.T=mesh(rings,4*rings)
        self.border=np.flatnonzero(r==1)
        self.free=np.flatnonzero(r<1)
        s,v,_=radial.coords(r,a)
        sphere=original_points(s,v)
        V=bases(sphere,np.zeros((len(r),2,3)))[0]
        self.V=V
        self.shapes=[]
        for j,o in enumerate(objects):
            X=o.surface(o.axis(s,v))[0]
            F,inv,A=local(X,self.T)
            L=stiffness(inv,A,self.T,len(r))
            mass=np.bincount(self.T.ravel(),weights=np.repeat(A/3,3),minlength=len(r))
            amplitude=np.full(len(r),.18)
            if j==0:
                amplitude=np.minimum(amplitude,np.maximum(0.,1.0005/np.linalg.norm(X,axis=1)-1))
            self.shapes.append((X,L,mass,amplitude))
        self.ncoef=V.shape[1]
        self.m=len(self.border)

    def evaluate(self,vector,moment_penalty,bend_cost,details=False):
        c=vector[:12]
        C=vector[12:].reshape(3,-1)
        rim,tangent,dt,polygon,grad_polygon,increments=clock(c,self.m)
        states=[];measure=[];cost=0.
        for coeff,(X0,L0,mass,amplitude) in zip(C,self.shapes):
            value=np.tanh(self.V@coeff)
            X=X0*(1+amplitude*value)[:,None]
            F,inv,A=local(X,self.T)
            L=stiffness(inv,A,self.T,len(X))
            fi=self.free;bd=self.border
            solve=splu(L[fi][:,fi].tocsc())
            uv=np.empty((len(X),2));uv[bd]=rim
            uv[fi]=solve.solve(-L[fi][:,bd]@rim)
            du=uv[self.T[:,1:]]-uv[self.T[:,0,None]]
            w=inv@du
            tr=np.sum(du*w,axis=(1,2))
            energy=.5*A@tr
            val,dval=moments(uv[self.T].mean(axis=1))
            moment=A@val
            measure.append(moment)
            states.append((X0,L0,mass,amplitude,value,X,F,inv,A,L,solve,uv,du,w,tr,val,dval,energy))
        mean=np.mean(measure,axis=0)
        clock_grad=np.zeros_like(c)
        shape_grad=[];stats=[];material=[]
        for j,state in enumerate(states):
            X0,L0,mass,amp,value,X,F,inv,A,L,solve,uv,du,w,tr,val,dval,energy=state
            cost+=(energy-polygon)/PI
            move=X-X0;lap=L0@move
            bending=np.sum(lap**2/mass[:,None])
            cost+=bend_cost*bending
            gx=2*bend_cost*(L0.T@(lap/mass[:,None]))
            gf=.5*A[:,None,None]*(F@(tr[:,None,None]*inv-2*w@w.transpose(0,2,1)))/PI
            flux=(L@uv)[self.border]/PI
            d=measure[j]-mean
            # Include the constant moment once and the smooth disk windows at comparable scales.
            coefficients=np.full(len(d),.35);coefficients[0]=.15
            cost+=moment_penalty*np.dot(coefficients,d*d)
            dm=2*moment_penalty*d*coefficients
            weighted=val@dm
            fixed_gradient=np.einsum('k,nkc->nc',dm,dval)
            h=scatter(self.T,np.broadcast_to((A[:,None]*fixed_gradient/3)[:,None,:],(len(A),3,2)),len(X))
            adj=np.zeros_like(uv)
            adj[self.free]=solve.solve(h[self.free])
            flux+=h[self.border]-(L@adj)[self.border]
            dw=adj[self.T[:,1:]]-adj[self.T[:,0,None]]
            wadj=inv@dw
            trcross=np.sum(dw*w,axis=(1,2))
            adj_tensor=trcross[:,None,None]*inv-w@wadj.transpose(0,2,1)-wadj@w.transpose(0,2,1)
            gf+=A[:,None,None]*(F@(weighted[:,None,None]*inv-adj_tensor))
            dg=gf.transpose(0,2,1)
            triplet=np.concatenate((-dg.sum(axis=1,keepdims=True),dg),axis=1)
            gx+=scatter(self.T,triplet,len(X))
            shape_grad.append(self.V.T@((amp*(1-value*value))*np.sum(gx*X0,axis=1)))
            clock_grad+=dt.T@(np.sum(flux*tangent,axis=1)-grad_polygon/PI)
            if details:
                signed=du[:,0,0]*du[:,1,1]-du[:,0,1]*du[:,1,0]
                stats.append(dict(energy=float(energy),energy_minus_polygon=float(energy-polygon),
                                  moment_rms=float(np.sqrt(np.mean(d*d))),free_area=float(A.sum()),
                                  inverted=int(np.count_nonzero(signed<=0)),
                                  max_radius=float(np.linalg.norm(X,axis=1).max()),bending=float(bending)))
                material.append((X,uv,du,signed))
        frequencies=np.arange(1,len(c)+1)/len(c)
        cost+=.00003*np.sum((c*frequencies)**2)+.00005*np.sum(C*C)
        clock_grad+=.00006*c*frequencies**2
        gradient=np.r_[clock_grad,(np.array(shape_grad)+.0001*C).ravel()]
        if not details:return cost,gradient
        prices=None
        if all(np.min(z[-1])>0 for z in material):
            num=5800;idx=np.arange(num)
            rad=.99*np.sqrt((idx+.31)/num)
            ang=(idx+.893)*2.399963229728653
            tests=np.column_stack((rad*np.cos(ang),rad*np.sin(ang)))
            grams=[];dens=[]
            for X,uv,du,signed in material:
                tri=Triangulation(uv[:,0],uv[:,1],triangles=self.T)
                ind=tri.get_trifinder()(tests[:,0],tests[:,1])
                safe=ind>=0
                faces=self.T[ind]
                dX=(X[faces[:,1:]]-X[faces[:,0,None]]).transpose(0,2,1)
                deriv=dX@np.linalg.inv(du[ind].transpose(0,2,1))
                g=deriv.transpose(0,2,1)@deriv
                gram=np.column_stack((g[:,0,0],g[:,0,1],g[:,1,1]));gram[~safe]=np.nan
                grams.append(gram);dens.append(np.sqrt(np.linalg.det(g)))
            ratios=np.maximum.reduce([report(grams[i],grams[j])[1] for i,j in [(0,1),(0,2),(1,2)]])
            prices=np.nanquantile((ratios-1)/(ratios+1),[.5,.9,.99,1]).tolist()
        return dict(cost=float(cost),polygon=float(polygon),max_arc=float(increments.max()),poses=stats,
                    canonical_spectral_prices=prices)


def main():
    radial.radius=boundary;material.twist=transition
    rings=int(os.environ.get('RINGS','26'))
    objects=build(int(os.environ.get('CENTERS','24000')))
    train=Domain(objects,rings);hold=Domain(objects,rings+13)
    x=np.zeros(12+3*train.ncoef)
    rng=np.random.default_rng(7319)
    check=.019*rng.normal(size=len(x))
    direction=rng.normal(size=len(x));direction/=np.linalg.norm(direction)
    value,g=train.evaluate(check,2.,.003)
    step=1.e-6
    fd=(train.evaluate(check+step*direction,2.,.003)[0]-train.evaluate(check-step*direction,2.,.003)[0])/(2*step)
    print('HARMONIC_SHAPE_GRADIENT',fd,float(g@direction),flush=True)
    assert abs(fd-g@direction)<2.e-5*(1+abs(fd))
    rows=[]
    for stage,(mp,bp,freeze) in enumerate([(0.,0.,True),(0.,0.,True),(2.,.003,False),(10.,.004,False)]):
        if stage:
            bounds=[(-1.2,1.2)]*12+([(0.,0.)] if freeze else [(-.75,.75)])*(len(x)-12)
            opt=minimize(lambda a: train.evaluate(a,mp,bp),x,jac=True,method='L-BFGS-B',bounds=bounds,
                         options=dict(maxiter=45 if freeze else 65,maxls=18,ftol=2.e-10))
            x=opt.x
        row=dict(stage=stage,rings=rings,training=train.evaluate(x,mp,bp,True),
                 independent=hold.evaluate(x,mp,bp,True))
        rows.append(row)
        print('SHORT_HARMONIC_CAPACITY',json.dumps(row),flush=True)
        Path('short-harmonic-capacity.json').write_text(json.dumps(rows,indent=2))
        np.savez_compressed('short-harmonic-capacity.npz',x=x)

if __name__=='__main__':
    main()
