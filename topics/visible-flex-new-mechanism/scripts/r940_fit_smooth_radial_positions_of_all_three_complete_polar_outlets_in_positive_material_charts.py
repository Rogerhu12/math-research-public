"""Fit actual radial shape functions on the whole complementary disk. The hard patch is clamped."""
import json
import os
from pathlib import Path

import numpy as np
from matplotlib.tri import Triangulation
from scipy.optimize import minimize
from scipy.spatial import cKDTree

import r940_factor_the_physical_disk_area_registration_into_two_positive_conditional_integrals as radial
import r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism as material
from r940_couple_three_complete_spindle_return_disks_on_two_true_interior_sites_per_triangle import transition
from r940_register_the_entire_free_disk_including_the_true_polar_outlets_by_positive_clamped_coordinates import (
    boundary,coefficients,chart,mesh,Moving,Inclined,report)
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import jet,original_points

def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)


def jets(o,points,T,U,xy):
    triangle=Triangulation(U[:,0],U[:,1],triangles=T)
    index=triangle.get_trifinder()(xy[:,0],xy[:,1])
    if np.any(index<0):raise ValueError('outside polygon')
    t=T[index]
    source=np.stack((U[t[:,1]]-U[t[:,0]],U[t[:,2]]-U[t[:,0]]),axis=2)
    dest=np.stack((points[t[:,1]]-points[t[:,0]],points[t[:,2]]-points[t[:,0]]),axis=2)
    derivative=dest@np.linalg.inv(source)
    at=points[t[:,0]]+np.einsum('nij,nj->ni',derivative,xy-U[t[:,0]])
    def angles(x):
        return radial.coords(norm(x),np.arctan2(x[:,1],x[:,0]))[:2]
    s,v=angles(at)
    X,Us,Vt,_=jet(o,s,v)
    P=original_points(s,v)
    east=np.column_stack((-np.sin(s),np.cos(s),np.zeros_like(s)))
    north=np.column_stack((-np.cos(s)*np.sin(v),-np.sin(s)*np.sin(v),np.cos(v)))
    columns=[];spherical=[]
    for k in range(2):
        h=5.e-7
        sp,vp=angles(at+h*derivative[:,:,k])
        sm,vm=angles(at-h*derivative[:,:,k])
        ds=((sp-sm+np.pi)%(2*np.pi)-np.pi)*np.cos(v)/(2*h)
        dv=(vp-vm)/(2*h)
        columns.append(ds[:,None]*Us+dv[:,None]*Vt)
        spherical.append(ds[:,None]*east+dv[:,None]*north)
    return X,np.stack(columns,axis=1),P,np.stack(spherical,axis=1)


def soft(s):
    t=np.clip(s,0.,1.)
    return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2

def mask(P):
    z=P[:,2]
    absz=np.hypot(z,.003)
    m,g=soft((-.157-P[:,0]+.29*(absz-.003))/.18)
    n,h=soft((z*z-np.sin(1.025)**2)/.13)
    grad=np.column_stack((-(1-n)*g/.18,0*z,(1-n)*g*.29*z/absz/.18+(1-m)*h*2*z/.13))
    return m+n-m*n,grad

def bases(P,dp):
    centers=[];widths=[]
    for count,width in [(36,.82),(112,.46),(90,.23)]:
        j=np.arange(count);z=(2*j+1)/count-1
        angle=j*2.399963229728653
        c=np.column_stack((np.sqrt(1-z*z)*np.cos(angle),np.sqrt(1-z*z)*np.sin(angle),z))
        keep=(c[:,0]<.2)|(abs(z)>.66)
        if width<.3:keep&=(abs(z)>.82)|(c[:,0]<-.75)
        centers.append(c[keep]);widths.extend([width] * np.count_nonzero(keep))
    c=np.vstack(centers);w=np.array(widths)
    delta=P[:,None,:]-c[None,:,:]
    q=np.maximum(0.,1-dot(delta,delta)/w[None,:]**2)
    val=q**4
    deriv=-8*q[:,:,None]**3*delta/w[None,:,None]**2
    M,dM=mask(P)
    grad=M[:,None,None]*deriv+val[:,:,None]*dM[:,None,:]
    V=M[:,None]*val
    D=np.einsum('nic,nkc->nik',dp,grad)
    return V,np.ascontiguousarray(D[:,0]),np.ascontiguousarray(D[:,1])


class Samples:
    def __init__(self,objs,P,T,charts,n,shift):
        idx=np.arange(n);theta=(idx+shift)*2.399963229728653
        r=.997*np.sqrt((idx+.157*shift+.09)/n)
        xy=np.column_stack((r*np.cos(theta),r*np.sin(theta)))
        raw=[jets(o,P,T,U,xy) for o,U in zip(objs,charts)]
        metric=sum(Q@Q.transpose(0,2,1) for _,Q,_,_ in raw)/len(raw)
        L=np.linalg.cholesky(metric)
        self.area=L[:,0,0]*L[:,1,1];self.weights=self.area/self.area.sum()
        inv=np.linalg.inv(L)
        self.data=[];self.edges=[]
        for k,(o,(X,Q,sp,dp)) in enumerate(zip(objs,raw)):
            Q=inv@Q;V,D,E=bases(sp,inv@dp)
            self.data.append((X,X-o.center,Q,V,D,E))
            _,near=cKDTree(X).query(X,k=18)
            rng=np.random.default_rng(5499+k)
            i=np.repeat(idx,10);j=rng.integers(0,n,len(i))
            I=np.r_[np.repeat(idx,5),i];J=np.r_[near[:,[1,3,6,12,17]].ravel(),j]
            d0=norm(X[J]-X[I])**2
            keep=(d0>.00035)&(d0<1.20)
            self.edges.append((I[keep],J[keep],d0[keep]))
        self.count=V.shape[1]

    def evaluate(self,C,penalty,details=False):
        mats=[];state=[];reports=[];cost=0.;grads=[]
        for coeff,(X,ray,Q,V,D,E) in zip(C,self.data):
            raw=V@coeff
            t=np.tanh(raw);k=.27*(1-t*t);h=.27*t
            d=D@coeff;e=E@coeff
            Y=X+h[:,None]*ray
            U=(1+h)[:,None]*Q[:,0]+(k*d)[:,None]*ray
            W=(1+h)[:,None]*Q[:,1]+(k*e)[:,None]*ray
            mats.append(np.column_stack((dot(U,U),np.sqrt(2)*dot(U,W),dot(W,W))))
            state.append((Y,U,W,t,k,d,e,h))
        average=sum(mats)/len(mats)
        for j,((X,ray,Q,V,D,E),(Y,U,W,t,k,d,e,h),G) in enumerate(zip(self.data,state,mats)):
            diff=G-average;ww=self.weights
            cost+=np.sum(ww[:,None]*diff**2)
            s=2*ww[:,None]*diff
            gu=2*s[:,0,None]*U+np.sqrt(2)*s[:,1,None]*W
            gw=2*s[:,2,None]*W+np.sqrt(2)*s[:,1,None]*U
            gy=np.zeros_like(Y)
            cr=np.cross(U,W);area=norm(cr);normal=cr/area[:,None]
            I,J,d0=self.edges[j]
            dy=Y[J]-Y[I];length2=dot(dy,dy);nz=dot(normal[I],dy)
            bad=np.maximum(0.,(.404*abs(nz)-length2)/d0)
            cost+=penalty*np.mean(bad**2)
            w=2*penalty*bad/(d0*len(I))
            gz=w[:,None]*(.404*np.sign(nz)[:,None]*normal[I]-2*dy)
            np.add.at(gy,I,-gz);np.add.at(gy,J,gz)
            gn=np.zeros_like(Y)
            np.add.at(gn,I,(.404*w*np.sign(nz))[:,None]*dy)
            gc=(gn-dot(gn,normal)[:,None]*normal)/area[:,None]
            gu+=np.cross(W,gc);gw+=np.cross(gc,U)
            if j==0:
                rad=norm(Y);bad_rad=np.maximum(rad-1.001,0.)
                cost+=200*np.mean(bad_rad**2)
                gy+=(400*bad_rad/(len(Y)*rad))[:,None]*Y
            hgrad=dot(gy,ray)+dot(gu,Q[:,0])+dot(gw,Q[:,1])
            dgrad=dot(gu,ray);egrad=dot(gw,ray)
            grads.append(V.T@(k*(hgrad-2*t*(dgrad*d+egrad*e)))
                         +D.T@(k*dgrad)+E.T@(k*egrad))
            if details:
                reports.append(dict(ball_q=np.quantile(2*abs(nz)/length2,[.9,.99,.999,1]).tolist(),
                                    max_radius=float(norm(Y).max()),radial_amplitude=float(abs(h).max()),
                                    positive_jacobian=float(area.min())))
        cost+=.0001*np.sum(C*C);grads=np.asarray(grads)+.0002*C
        if not details:return cost,grads
        dist=[]
        for ii,jj in [(0,1),(0,2),(1,2)]:
            fi=mats[ii].copy();fj=mats[jj].copy()
            fi[:,1]/=np.sqrt(2);fj[:,1]/=np.sqrt(2)
            _,rr,_=report(fi,fj);dist.append(rr)
        joint=np.maximum.reduce(dist)
        return dict(cost=float(cost),poses=reports,
                    necessary_free_spectrum=np.quantile((joint-1)/(joint+1),[.5,.9,.99,1]).tolist())


def main():
    radial.radius=boundary;material.twist=transition
    rings=int(os.environ.get('RINGS','48'));r,a,P,T=mesh(rings,4*rings)
    s,v,_=radial.coords(r,a)
    objs=[Inclined(1450),Moving(2),Moving(4)]
    X=[o.surface(o.axis(s,v))[0] for o in objs]
    I,J,base=coefficients(P,T)
    charts=[chart(P,r,T,I,J,coefficients(x,T)[2],.985)[0] for x in X]
    train=Samples(objs,P,T,charts,2900,.29)
    hold=Samples(objs,P,T,charts,3750,1.73)
    C=np.zeros((3,train.count));rows=[]
    for phase,penalty in enumerate([0.,3.,30.,160.]):
        if phase:
            def target(v):
                cost,grad=train.evaluate(v.reshape(C.shape),penalty)
                return cost,grad.ravel()
            opt=minimize(target,C.ravel(),jac=True,method='L-BFGS-B',
                         bounds=[(-.6,.6)]*C.size,options=dict(maxiter=220,maxls=25,ftol=1e-12,gtol=1e-7))
            C=opt.x.reshape(C.shape)
        row=dict(phase=phase,penalty=penalty,rings=rings,coefficients=train.count,
                 train=train.evaluate(C,penalty,True),
                 hold=[hold.evaluate(t*C,penalty,True) for t in [1.,.4,.12]])
        print('TRUE_OUTLET_RADIAL_SOLVE',json.dumps(row),flush=True);rows.append(row)
    Path('outlet-smooth-shapes.json').write_text(json.dumps(rows,indent=2))
    np.savez_compressed('outlet-smooth-shapes.npz',C=C)


if __name__=='__main__':
    main()
