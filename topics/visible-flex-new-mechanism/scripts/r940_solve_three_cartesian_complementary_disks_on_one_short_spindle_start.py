"""Joint vector-valued solve on three registered physical disks with fixed hard positions."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.special import ellipeinc

import r940_factor_the_physical_disk_area_registration_into_two_positive_conditional_integrals as radial
import r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism as material
from r940_couple_three_complete_spindle_return_disks_on_two_true_interior_sites_per_triangle import transition
from r940_register_the_entire_free_disk_including_the_true_polar_outlets_by_positive_clamped_coordinates import boundary,coefficients,chart,mesh,report
from r940_fit_smooth_radial_positions_of_all_three_complete_polar_outlets_in_positive_material_charts import Samples,dot,norm
from r940_sample_the_complete_corridor_trimmed_initial_body_and_two_short_spindle_receivers import build,area,directions

RADIUS=.201
HEIGHT=.20


def hard_mesh(a):
    # Deterministic hard boundary and interior feet for both ordered signs.
    z=np.linspace(-1.025,1.025,62)
    c=np.linspace(-1.,1.,83)
    v=np.repeat(z,len(c))
    s=(np.arccos((-.157+.29*np.abs(np.sin(z)))/np.cos(z))[:,None]*c).ravel()
    az=s/a
    b=a*np.cos(v); tilt=a*np.sin(v); h=np.sqrt(1-tilt**2)
    x=np.column_stack((b*np.cos(az),b*np.sin(az),ellipeinc(v,a*a)))
    normal=np.column_stack((h*np.cos(az),h*np.sin(az),tilt))
    return x,normal


class Joint(Samples):
    def __init__(self,objects,P,T,charts,n,phase):
        super().__init__(objects,P,T,charts,n,phase)
        self.hard=[]
        self.reference=[]
        for a,(X,_,Q,V,D,E) in zip([1.,.83,.66],self.data):
            reference=np.cross(Q[:,0],Q[:,1])
            det=norm(reference)
            self.reference.append((reference/det[:,None],det))
            Y,N=hard_mesh(a)
            _,j=cKDTree(Y).query(X,k=12)
            _,i=cKDTree(X).query(Y,k=4)
            I=np.r_[np.repeat(np.arange(len(X)),5),i.ravel()]
            J=np.r_[j[:,[0,1,3,6,11]].ravel(),np.repeat(np.arange(len(Y)),4)]
            d0=norm(Y[J]-X[I])**2
            keep=(d0>1.e-5)&(d0<1.3)
            self.hard.append((I[keep],J[keep],d0[keep],Y,N))

    def score(self,C,penalty,full=False):
        grams=[];states=[];grad=[];obs=[]
        cost=0.
        for cf,(X,_,Q,V,D,E) in zip(C,self.data):
            t=np.tanh(V@cf)
            k=HEIGHT*(1-t*t);d=D@cf;e=E@cf
            Y=X+HEIGHT*t;U=Q[:,0]+k*d;W=Q[:,1]+k*e
            grams.append(np.column_stack((dot(U,U),np.sqrt(2)*dot(U,W),dot(W,W))))
            states.append((t,k,d,e,Y,U,W))
        mean=sum(grams)/len(grams)
        for j,((X,_,Q,V,D,E),G,(t,k,d,e,Y,U,W)) in enumerate(zip(self.data,grams,states)):
            N0,det0=self.reference[j]
            dif=G-mean
            cost+=np.sum(self.weights[:,None]*dif**2)
            g=2*self.weights[:,None]*dif
            gu=2*g[:,0,None]*U+np.sqrt(2)*g[:,1,None]*W
            gw=2*g[:,2,None]*W+np.sqrt(2)*g[:,1,None]*U
            gy=np.zeros_like(Y)
            cross=np.cross(U,W);det=norm(cross);N=cross/np.maximum(det[:,None],1.e-14)
            orientation=dot(cross,N0)/det0
            turn=np.maximum(.25-orientation,0.)
            cost+=8*np.mean(turn**2)
            gc=(-16*turn/(len(Y)*det0))[:,None]*N0
            I,J,den=self.edges[j]
            I2,J2,den2,H,NH=self.hard[j]
            dy=np.vstack((Y[J]-Y[I],H[J2]-Y[I2],Y[I2]-H[J2]))
            ni=np.vstack((N[I],N[I2],NH[J2]))
            d0=np.r_[den,den2,den2]
            length2=dot(dy,dy);nz=dot(dy,ni)
            bad=np.maximum((2*RADIUS*np.abs(nz)-length2)/d0,0.)
            cost+=penalty*np.mean(bad**2)
            mult=2*penalty*bad/(len(bad)*d0)
            gz=mult[:,None]*(2*RADIUS*np.sign(nz)[:,None]*ni-2*dy)
            gn=(2*RADIUS*mult*np.sign(nz))[:,None]*dy
            n1=len(I);n2=len(I2)
            np.add.at(gy,J,gz[:n1]);np.add.at(gy,I,-gz[:n1])
            np.add.at(gy,I2,-gz[n1:n1+n2]+gz[n1+n2:])
            gnorm=np.zeros_like(Y)
            np.add.at(gnorm,I,gn[:n1]);np.add.at(gnorm,I2,gn[n1:n1+n2])
            gc+=(gnorm-dot(gnorm,N)[:,None]*N)/np.maximum(det[:,None],1.e-14)
            gu+=np.cross(W,gc);gw+=np.cross(gc,U)
            if j==0:
                radius=norm(Y);bad_radius=np.maximum(radius-1.0008,0.)
                cost+=6000*np.mean(bad_radius**2)
                gy+=(12000*bad_radius/(len(Y)*radius))[:,None]*Y
            grad.append(V.T@(k*(gy-2*t*(gu*d+gw*e)))+D.T@(k*gu)+E.T@(k*gw))
            if full:
                quotient=2*np.abs(nz)/np.maximum(length2,1.e-20)
                obs.append(dict(ball=np.quantile(quotient,[.9,.99,.999,1]).tolist(),
                                hard_ball_max=float(quotient[n1:].max()),radius=float(norm(Y).max()),
                                min_orientation=float(orientation.min()),moves=float(norm(HEIGHT*t).max())))
        cost+=.00015*np.sum(C*C)
        if not full:return cost,np.array(grad)+.0003*C
        ratios=[]
        for i,j in [(0,1),(0,2),(1,2)]:
            a=grams[i].copy();b=grams[j].copy();a[:,1]/=np.sqrt(2);b[:,1]/=np.sqrt(2)
            ratios.append(report(a,b)[1])
        ratio=np.maximum.reduce(ratios)
        return dict(cost=float(cost),spectrum=np.quantile((ratio-1)/(ratio+1),[.5,.90,.99,1]).tolist(),poses=obs)


def main():
    rings=int(os.environ.get('RINGS','48'))
    size=int(os.environ.get('CENTERS','36000'))
    objects=build(size)
    areas=[area(o,directions(11500,.633)) for o in objects]
    radial.radius=boundary;material.twist=transition
    r,a,P,T=mesh(rings,4*rings)
    s,v,_=radial.coords(r,a)
    I,J,base=coefficients(P,T)
    starts=[o.surface(o.axis(s,v))[0] for o in objects]
    charts=[chart(P,r,T,I,J,coefficients(x,T)[2],.985)[0] for x in starts]
    train=Joint(objects,P,T,charts,3000,.389)
    hold=Joint(objects,P,T,charts,3990,1.789)
    C=np.zeros((3,train.count,3));rows=[]
    for step,penalty in enumerate([0.,3.,100.,3000.]):
        status=None
        if step:
            def objective(x):
                cost,g=train.score(x.reshape(C.shape),penalty)
                return cost,g.ravel()
            opt=minimize(objective,C.ravel(),jac=True,method='L-BFGS-B',
                         bounds=[(-.7,.7)]*C.size,options=dict(maxiter=200,maxls=25,ftol=3.e-13))
            C=opt.x.reshape(C.shape)
            status=dict(iterations=opt.nit,message=str(opt.message))
        row=dict(centers=size,rings=rings,area=areas,c=objects[0].c,step=step,penalty=penalty,status=status,
                 train=train.score(C,penalty,True),hold=[hold.score(scale*C,penalty,True) for scale in [1.,.35,.10]])
        rows.append(row)
        print('THREE_SHORT_CARTESIAN_DISKS',json.dumps(row),flush=True)
        Path('three-short-cartesian.json').write_text(json.dumps(rows,indent=2))
        np.savez_compressed('three-short-cartesian.npz',coefficients=C)

if __name__=='__main__':
    main()
