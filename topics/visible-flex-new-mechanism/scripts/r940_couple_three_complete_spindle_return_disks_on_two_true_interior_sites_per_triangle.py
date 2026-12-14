"""Fit three actual complete return disks while checking independent triangle interiors and normal balls."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull, cKDTree
from scipy.sparse import csr_matrix
from scipy.optimize import minimize
from r940_evaluate_the_complete_new_initial_cap_with_two_oblique_physical_planes import Inclined
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import Moving, jet
from r940_vary_the_complete_initial_cap_and_both_physical_return_disks_in_one_common_tensor_fit import dot,norm,unit,angles,frames
import r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism as material

def transition(s,a):
    # The known whole component lies inside this physical angular clock.
    width=.12;start=1.735
    t=(s+np.pi)%(2*np.pi)-np.pi;x=np.abs(t)
    slope=(np.pi-(start+width/2)/a)/(np.pi-start-width/2)
    q=np.clip((x-start)/width,0.,1.)
    smooth=q**4*(2.5-3*q+q*q)
    return np.sign(t)*(x/a+(slope-1/a)*(width*smooth+np.maximum(x-start-width,0)))

def sphere_mesh(level):
    phi=(1+np.sqrt(5.))/2
    points=np.unique(np.vstack([np.roll([0,a,b],k) for a in [-1.,1.]
        for b in [-phi,phi] for k in range(3)]),axis=0)
    points=unit(points)
    for k in range(level+1):
        faces=ConvexHull(points).simplices.copy()
        i,j,l=faces.T
        wrong=dot(np.cross(points[j]-points[i],points[l]-points[i]),points[i])<0.
        faces[wrong]=faces[wrong][:,[0,2,1]]
        if k<level:
            e=np.sort(np.vstack([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]]),axis=1)
            i,j=np.unique(e,axis=0).T
            points=np.vstack([points,unit(points[i]+points[j])])
    return points,faces

def hard(P):
    s,v=angles(P)
    return (np.abs(v)<=1.025)&(np.cos(v)*np.cos(s)>=-.157+.29*np.abs(np.sin(v)))

def stencil(faces,weights,n):
    return csr_matrix((weights.ravel(),(np.repeat(np.arange(len(faces)),3),faces.ravel())),shape=(len(faces),n))

class Sites:
    def __init__(self,P,faces,weights,objects):
        q=np.broadcast_to(weights,(len(faces),3))
        B=np.einsum('ij,ijk->ik',q,P[faces]);size=norm(B)
        u=unit(B);east,north=frames(u);s,v=angles(u)
        fixed=~hard(P)
        def material_column(edges):
            edges=(edges-dot(edges,u)[:,None]*u)/size[:,None]
            return np.column_stack((dot(edges,east),dot(edges,north)))
        c=material_column(P[faces[:,1]]-P[faces[:,0]])
        d=material_column(P[faces[:,2]]-P[faces[:,0]])
        JJ=[jet(obj,s,v) for obj in objects]
        raw=[(X,Us*c[:,0,None]+Vs*c[:,1,None],Us*d[:,0,None]+Vs*d[:,1,None]) for X,Us,Vs,_ in JJ]
        X,U,V=raw[0];gu=norm(U);f=dot(U,V)/gu**2;jac=norm(np.cross(U,V));g=gu/jac
        W=stencil(faces,q,len(P))
        D=stencil(faces,np.column_stack((-1/gu,1/gu,0*gu)),len(P))
        E=stencil(faces,np.column_stack(((f-1)*g,-f*g,g)),len(P))
        self.W=W[:,fixed];self.D=D[:,fixed];self.E=E[:,fixed]
        self.w=jac/jac.sum();self.refs=[]
        for X,U,V in raw:
            V=(V-f[:,None]*U)*g[:,None];U=U/gu[:,None]
            cross=np.cross(U,V)
            self.refs.append((X,U,V,unit(cross),norm(cross)))
        self.hard=hard(u)
        self.fitmask=np.any(fixed[faces],axis=1)
        self.pairs=[]
        for base in self.refs:
            x=base[0];_,js=cKDTree(x).query(x,k=35)
            J=js[:,[1,2,3,5,8,13,21,34]].ravel()
            I=np.repeat(np.arange(len(x)),8)
            # Include nonlocal opposing sheets and distant material sites.
            rng=np.random.default_rng(7356)
            I=np.r_[I,np.repeat(np.arange(len(x)),12)]
            J=np.r_[J,rng.integers(0,len(x),(len(x),12)).ravel()]
            leng=norm(x[J]-x[I])
            use=(leng>.012)&(leng<1.3)
            self.pairs.append((I[use],J[use],leng[use]**2))
    def priced(self,C,penalty,details=False):
        mats=[];data=[];m=len(self.refs)
        for c,(X,U,V,N0,A0) in zip(C,self.refs):
            x=X+self.W@c;u=U+self.D@c;v=V+self.E@c
            cross=np.cross(u,v);area=np.maximum(norm(cross),1.e-10)
            data.append((x,u,v,cross/area[:,None],area,cross,N0,A0))
            mats.append(np.column_stack([dot(u,u),np.sqrt(2)*dot(u,v),dot(v,v)]))
        mats=np.array(mats);delta=mats-mats.mean(axis=0)
        # Relative to the physical *baseline* initial tensor during minimization.
        sq=np.sum(delta**2,axis=2);huber=np.sqrt(1+sq/.65**2)
        cost=np.sum(self.w[None,:]*2*sq/(1+huber))
        dm=2*self.w[None,:,None]*delta/huber[:,:,None]
        dm-=dm.mean(axis=0)
        grad=[];reports=[]
        for k,(x,u,v,n,area,cross,n0,a0) in enumerate(data):
            gx=np.zeros_like(x)
            gu=2*dm[k,:,0,None]*u+np.sqrt(2)*dm[k,:,1,None]*v
            gv=2*dm[k,:,2,None]*v+np.sqrt(2)*dm[k,:,1,None]*u
            I,J,base=self.pairs[k]
            z=x[J]-x[I];dd=np.maximum(dot(z,z),1.e-12);nz=dot(n[I],z)
            deficit=(2*.202*np.abs(nz)-dd)/base
            # Hinge penalty, including both signs of the real tangent-ball test.
            bad=np.maximum(0,deficit);wp=penalty/len(I)
            cost+=wp*np.sum(bad*bad)
            e=2*wp*bad/base
            gz=e[:,None]*(.404*np.sign(nz)[:,None]*n[I]-2*z)
            np.add.at(gx,I,-gz);np.add.at(gx,J,gz)
            gn=np.zeros_like(n)
            np.add.at(gn,I,(.404*e*np.sign(nz))[:,None]*z)
            gc=(gn-dot(gn,n)[:,None]*n)/area[:,None]
            oriented=dot(cross,n0)/a0
            badjac=np.minimum(oriented-.45,0.)
            cost+=20*np.mean(badjac*badjac)
            gc+=(40*badjac/(len(x)*a0))[:,None]*n0
            gu+=np.cross(v,gc);gv+=np.cross(gc,u)
            if k==0:
                rad=norm(x);over=np.maximum(0,rad-1.001)
                cost+=70*np.mean(over*over)
                gx+=(140*over/(len(x)*rad))[:,None]*x
            grad.append(self.W.T@gx+self.D.T@gu+self.E.T@gv)
            if details:
                e,f,g=mats[0].T;f=f/np.sqrt(2);det=np.maximum(e*g-f*f,1.e-16)
                b,h,j=mats[k].T;h=h/np.sqrt(2)
                a1=b/e-1;a2=(h-f*b/e)/np.sqrt(det)
                a3=(j-2*h*f/e+b*(f/e)**2)*e/det-1
                spec=(np.abs(a1+a3)+np.hypot(a1-a3,2*a2))/2
                report=dict(rms=float(np.sqrt(np.dot(self.w,a1*a1+2*a2*a2+a3*a3))),
                    relative_q=np.quantile(spec,[.5,.9,.99,.999,1]).tolist(),
                    ball_q=np.quantile(2*np.abs(nz)/dd,[.9,.99,.999,1]).tolist(),
                    oriented_min=float(oriented.min()),radius=float(norm(x).max()),
                    analytic_interior=float(np.max(spec[~self.fitmask])) if np.any(~self.fitmask) else None)
                reports.append(report)
        cost+=.003*np.sum(C*C)/C.shape[1]
        grad=np.asarray(grad)+.006*C/C.shape[1]
        if details:return dict(objective=float(cost),poses=reports)
        return cost,grad

def main():
    level=int(os.environ.get('LEVEL','3'));P,faces=sphere_mesh(level)
    material.twist=transition
    objs=[Inclined(1600),Moving(2),Moving(4)]
    train=Sites(P,faces,np.ones(3)/3,objs)
    test=Sites(P,faces,np.array([.16,.30,.54]),objs)
    ref=Sites(P,faces,np.array([.62,.24,.14]),objs)
    C=np.zeros((3,np.count_nonzero(~hard(P)),3));record=[]
    for it,penalty in enumerate([0.,25.,80.,250.]):
        def target(y):
            c=y.reshape(C.shape)
            e0,d0=train.priced(c,penalty);e1,d1=test.priced(c,penalty)
            return .7*e0+.3*e1,(.7*d0+.3*d1).ravel()
        if it:
            opt=minimize(target,C.ravel(),jac=True,method='L-BFGS-B',
                bounds=[(-.4,.4)]*C.size,options=dict(maxiter=140,maxls=22,ftol=1e-11,gtol=2e-7,maxcor=11))
            C=opt.x.reshape(C.shape)
        row=dict(level=level,faces=len(faces),free=C.shape[1],stage=it,penalty=penalty,
                 train=train.priced(C,penalty,True),held_out=ref.priced(C,penalty,True))
        record.append(row);print('TRUE_CURVED_SECANT_PATCHES',json.dumps(row),flush=True)
    np.savez_compressed('whole-disk-physical-triples.npz',material=P,faces=faces,coefficient=C)
    Path('three-real-disk-tensor-fits.json').write_text(json.dumps(record,indent=2))

if __name__=='__main__':main()
