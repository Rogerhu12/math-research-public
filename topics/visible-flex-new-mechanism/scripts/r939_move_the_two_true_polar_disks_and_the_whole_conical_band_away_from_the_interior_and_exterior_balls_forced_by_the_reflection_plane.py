"""Optimize registered cap trajectories and conical placements against the solid waist and cross-time chords."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation
import r939_move_two_reflected_spherical_spindle_caps_through_a_full_pole_chord_gap_against_the_protected_waist_and_cross_time_shortcuts as old
import r939_relocate_the_full_bending_cone_against_both_components_of_the_actual_closed_normal_tube_and_both_curved_leg_lengths as relocation


class Plane:
    def __init__(self,waist,normals,r):
        waist,normals=np.asarray(waist)[:,:2],np.asarray(normals)[:,:2]
        normals=normals/np.linalg.norm(normals,axis=1)[:,None]
        # The wide waist is positively curved with planar radius of curvature at least .31.
        # Its inward r-parallel bounds the eroded convex waist for r<.31.
        if not 0<r<.31:raise ValueError('A regular inner rolling parallel is required')
        if np.min(np.sum(waist*normals,axis=1))<.40:raise ValueError('The supplied waist normals do not point outwards')
        inner=waist-r*normals;self.inner=inner[ConvexHull(inner).vertices]
        self.outer=normals;self.outer_limit=np.sum(waist*normals,axis=1)+r
        self.r=r

    def losses(self,X,N,details=False):
        r=self.r;ex=X+r*N;ic=X-r*N
        c=self.inner;a=c-np.roll(c,1,axis=0);p=ex[:,None,:2]-np.roll(c,1,axis=0)
        s=np.clip(np.einsum('ijk,jk->ij',p,a)/np.sum(a*a,axis=1),0.,1.)
        dist=np.linalg.norm(p-s[...,None]*a,axis=2).min(axis=1)
        inside=(a[:,0]*p[...,1]-a[:,1]*p[...,0]).min(axis=1)>=0
        dist[inside]=0.
        outside_dist=np.maximum(0.,(self.outer_limit-ic[:,:2]@self.outer.T).min(axis=1))
        # Upper sphere cannot meet z=0 away from its one equator.
        vals=(2*r-np.hypot(dist,ex[:,2]),2*r-np.hypot(outside_dist,ic[:,2]),-X[:,2])
        if details:return [float(z.max()) for z in vals]
        return np.concatenate([relocation.tails(z,3) for z in vals])


class Polar:
    def __init__(self,ports,times,waist,normals,rim,plane,r,delta,ball):
        self.fields,self.times=ports,np.asarray(times)
        self.W,self.NW,self.rim=waist,normals,rim
        self.plane,self.r,self.delta,self.ball=plane,r,delta,ball
        self.k=np.sqrt(1.000001/.999999)

    def material(self,x,j):
        orig,normal,center=self.fields[j]
        w=old.time_weight(self.times[j]);spin=(1-w)*x[3:6]
        yaw=np.array([0.,0.,4*w*(1-w)*x[9]])
        low=np.r_[x[1:3],x[0]];high=np.r_[center[:2],x[0]+self.delta]
        pole=(1-w)*low+w*high+4*w*(1-w)*x[6:9]
        pose=Rotation.from_rotvec(yaw).as_matrix()@Rotation.from_rotvec(spin).as_matrix()
        return (orig-center)@pose.T+pole,normal@pose.T,pole,pose

    def penalties(self,x,details=False):
        r=self.r;clouds=[self.material(x,j) for j in range(len(self.times))]
        features=[];values=[];states=[]
        def add(v,w,n=5):
            features.extend(w*relocation.tails(v,n))
            return float(np.max(v))
        for j,(X,N,P,R) in enumerate(clouds):
            ss={}
            for key,Y,Z in [('waist',self.W,self.NW),('opposite_cap',old.reflection(X),old.reflection(N))]:
                for sg in (-1,1):
                    v=2*r-cdist(X+sg*r*N,Y-sg*r*Z)
                    ss[key+str(sg)]=add(v,3.4)
            ss['plane']=self.plane.losses(X,N,True);features.extend(4.1*self.plane.losses(X,N))
            if j==0:ss['compact']=add(np.linalg.norm(X,axis=1)-self.ball,3.5)
            if j==len(clouds)-1:ss['extended_pole']=float(P[2])
            states.append(ss);values.append((cdist(X,self.W),cdist(X,old.reflection(X))))
        for j in range(len(clouds)):
            for l in range(j):
                row=[]
                for h in (0,1):
                    v,w=values[j][h],values[l][h]
                    shorter=lambda z:2*r*np.sin(np.minimum(np.pi/2,z/(2*r*self.k)))
                    row.append(add(np.maximum(shorter(v)-w,shorter(w)-v),2.4,4))
                states[j]['cross_'+str(l)]=row
        if details:return dict(times=self.times.tolist(),physical=states,peak=float(max(features,default=0.)))
        return np.asarray(features)

    def choose(self,seed,bounds,steps):
        seed=np.asarray(seed)
        def fun(x):return np.r_[self.penalties(x),.0008*(x-seed)]
        sol=least_squares(fun,seed,bounds=bounds,max_nfev=steps,ftol=2e-6,xtol=2e-6,gtol=2e-6)
        return sol.x,dict(n=int(sol.nfev),cost=float(sol.cost),peak=float(max(self.penalties(sol.x))))


class ThreeCones:
    def __init__(self,models,planes,parameters):
        self.models=models;self.planes=planes;self.r=models[0].r
        self.parameters=parameters

    def values(self,x,details=False):
        x=x.reshape(len(self.models),6);items=[];records=[];samples=[]
        for i,(v,model) in enumerate(zip(x,self.models)):
            fields,N,_,_=model.position(v);points=fields[::3].reshape(-1,3)
            normals=np.tile(N,(len(fields[::3]),1))
            local=model.formula(v,[1,1]);items.extend(local)
            items.extend(3.6*self.planes[i].losses(points,normals))
            # All three states use the same polar mesh, waist mesh and true conical arclength labels.
            samples.append([cdist(points,Y) for Y in (model.hard0[0],model.hard1[0],old.reflection(model.hard1[0]),old.reflection(points))])
            if details:records.append(dict(geometry=model.formula(v,[1,1],True),plane=self.planes[i].losses(points,normals,True)))
        cross=[]
        r=self.r;k=np.sqrt(1.000001/.999999);short=lambda z:2*r*np.sin(np.minimum(np.pi/2,z/(2*r*k)))
        for j in range(len(samples)):
            for l in range(j):
                pairs=[]
                for v,w in zip(samples[j],samples[l]):
                    d=np.maximum(short(v)-w,short(w)-v)
                    items.extend(2.6*relocation.tails(d,4));pairs.append(float(d.max()))
                cross.append(pairs)
        if details:return dict(stages=records,cross_time=cross,peak=float(max(items)))
        return np.asarray(items)

    def optimize(self,x,steps):
        seed=np.asarray(x).ravel()
        lo=np.tile([-1.30,-1.30,-.70,-3.3,-3.3,-3.3],len(self.models))
        hi=np.tile([1.30,1.30,1.70,3.3,3.3,3.3],len(self.models))
        def fun(q):return np.r_[self.values(q),.002*(q-seed)]
        sol=least_squares(fun,seed,bounds=(lo,hi),max_nfev=steps,ftol=2e-5,xtol=2e-5,gtol=2e-5)
        return sol.x.reshape(-1,6),dict(n=int(sol.nfev),cost=float(sol.cost))
