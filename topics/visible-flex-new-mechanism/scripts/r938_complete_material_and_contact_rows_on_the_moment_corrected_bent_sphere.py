"""Evaluate a single moment-corrected analytic-in-angle Cartesian displacement at raw and original material nodes."""
import numpy as np
from r938_two_rigid_parities_for_the_labelled_material_amplitude import registered,support_radius
from r938_the_co_moving_triangular_extension_of_both_actual_hard_disks import ambient
from r938_two_fixed_collar_radial_clocks_on_the_actual_scale_four_bending_sphere import Clock,fixed_points,registered_six,gram_data
from r938_fixed_material_inverse_observations_on_the_new_two_bend_disk import raw_at
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import EXT,layout
from r938_an_earlier_physical_hinge_on_the_actual_initial_marked_disk import poles
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import time_basis,rotation_differential
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import ball_table,triangle_distance
from r938_all_material_disk_contacts_for_the_earlier_hinge_and_transferred_mild_fold import hard_disks,whole_disk,disk_jet

def geom(Y,F):
    G,g,ev,comp=gram_data(Y,F)
    T,V,A,B,C=np.moveaxis(Y[:,1:],1,0);n=np.cross(T,V);area=np.linalg.norm(n,axis=1)
    if np.any(area==0) or not np.isfinite(area).all():raise ValueError('zero attained area')
    n/=area[:,None];white=np.linalg.inv(np.linalg.cholesky(G))
    prod=lambda a:np.sum(a*n,axis=1)
    S=np.stack((prod(A),prod(B),prod(B),prod(C)),axis=1).reshape(-1,2,2)
    curv=np.linalg.eigvalsh(white@S@white.transpose(0,2,1))
    return G,n,ev,comp,curv

class Grid:
    def __init__(self,mesh,q,c,t,fixed=False,embedded_fraction=0.):
        self.mesh=mesh;self.t=t;self.q=q;self.clock=Clock()
        g,p=np.broadcast_arrays(mesh.s[:,None],mesh.p[None,:])
        self.raw=self.clock.inverse(g,p,c) if fixed else g.copy()
        self.angle=p;self.P=self.clock.value(self.raw,p,c).reshape(-1,6)
        if fixed and np.max(abs(self.P[:,0]-g.ravel()))>3.e-11:raise ValueError('parent clock inverse residual')
        self.fixed=fixed_points(self.P[:,0],p.ravel())
        if fixed and np.any(c):
            self.Y=np.stack([raw_at(self.raw[:,j],mesh.p[j:j+1],t,q)[:,0] for j in range(mesh.na)],axis=1).reshape(-1,6,3)
        else:self.Y=raw_at(mesh.s,mesh.p,t,q).reshape(-1,6,3)
        self.ambient_inverse_error=0.
        if embedded_fraction:
            full,self.ambient_inverse_error=ambient(fixed_points(self.raw.ravel(),p.ravel()),t)
            a=np.repeat(mesh.s<=EXT,mesh.na) | np.repeat(mesh.s>=layout()[3],mesh.na)
            # Exact analytic identities at both hard caps are evaluated by their original hard chart.
            self.hard_replay_error=float(np.max(abs(full[a]-self.Y[a])))
            full[a]=self.Y[a];self.Y=(1-embedded_fraction)*self.Y+embedded_fraction*full
        else:self.hard_replay_error=0.
        self.regular=fixed and np.any(c)
        self.X0=np.vstack((self.fixed[:,0],poles(0.)[0]))
        self.X,self.N=poles(t);v=np.tensordot(time_basis(t),q[:,-2:],axes=1);Q,_=rotation_differential(v[0])
        self.X[0]=Q@self.X[0]+v[1];self.N[0]=Q@self.N[0]
    def label(self,i):
        if i>=len(self.P):return self.mesh.label(i)
        return [float(self.P[i,0]),float(self.angle.ravel()[i])]
    def values(self,disp,indices=None):
        if indices is None:
            if disp is None:v=self.Y
            else:
                D=disp.paired(self.raw,self.angle) if self.regular else disp.six(self.mesh.s,self.mesh.p)
                v=self.Y+D.reshape(-1,6,3)
            return registered_six(v,self.P)
        ix=np.asarray(indices);v=self.Y[ix].copy()
        if disp is not None:v+=disp.paired(self.raw.ravel()[ix],self.angle.ravel()[ix])
        return registered_six(v,self.P[ix])
    def evaluate(self,disp,tau,exact_alignment=False):
        Y=self.values(disp);G,n,ev,co,k=geom(Y,self.fixed)
        X=np.vstack((Y[:,0],self.X));N=np.vstack((n,self.N));b,D,dp,z=ball_table(X,N,tau,30)
        mat=registered(self.X0,X,self.label,exact_alignment)
        macro,fi=triangle_distance(X[self.mesh.witness],self.mesh.initial_tri)
        packet=(Y,n,G,None,ev,None,k,b,X,N)
        caps=hard_disks(self.mesh,self.t,packet,tau,1)
        hard=max(h['penetration'] for h in caps.values());cross=[];idx=self.mesh.moving
        for sg in (-1,1):
            for name,o,delta,rad in [('lower source',0,sg*tau,tau),('shoulder source',sg,0,tau),('opposite centers',sg,-sg*tau,2*tau)]:
                ds,lo,u,v=whole_disk(X[idx]+o*tau*N[idx],self.t,delta,1);j=int(np.argmin(ds))
                cross.append(dict(name=name,source=o,offset=delta,radius=rad,penetration=float(rad-ds[j]),
                    comparison=float(rad-min(lo)),material=self.label(idx[j]),index=int(idx[j]),disk=[float(u[j]),float(v[j])]))
        ball=float(b[0][0]);bend=float(abs(k).max()*tau);kk,jj=np.unravel_index(np.argmax(abs(k)),k.shape)
        low=int(np.argmin(ev[:,0]));ii,jk=np.unravel_index(np.argmax(abs(ev-1)),ev.shape)
        worst=[];comp=[]
        for a,c in ((0,0),(0,1),(1,1)):
            j=int(np.argmax(abs(co[:,a,c])));worst.append(self.label(j));comp.append(float(co[j,a,c]))
        eta=float(np.max(abs(ev-1)));disk=max(h['penetration'] for h in cross)
        merit=float(1.7*np.log1p(eta)+np.sqrt(np.mean((ev-1)**2))+np.log(max(1.,bend))+1.45*np.log(max(1.,ball))
          +2*max(0.,.6-np.sqrt(max(0.,ev[low,0])))+11*max(0.,disk)/tau+28*max(0.,hard)/tau+8*len(z))
        amplitude_cost=max(0.,.3-mat['lower']/2.682) if self.t>=.65 else 0.
        merit+=5*amplitude_cost
        row=dict(t=self.t,metric=eta,metric_at=self.label(ii),metric_spectrum=ev[ii].tolist(),components=comp,
            component_labels=worst,curvature=bend,curvature_at=[self.label(kk),k[kk].tolist(),ev[kk].tolist()],
            ball=ball,ball_at=[self.label(b[0][1]),self.label(b[0][2]),b[0][3]],
            minimum_metric=[self.label(low),ev[low].tolist()],D=D,D0=self.mesh.initial_D,relative_radius=.1*self.mesh.initial_D,
            delta_mat_sample=mat,delta_mat_lower_over_D0_upper=mat['lower']/2.682,
            delta_E_diameter_lower=max(0.,D-2.682)/2,actual_radius=tau,diameter_pair=[self.label(i) for i in dp],historical_unaligned_tip_distance_over_initial_sample_diameter=macro/self.mesh.initial_D,historical_tip_face=int(fi),
            distinct_coincidences=[[self.label(i),self.label(j)] for i,j in z],hard_disks=caps,shoulder_to_disk=cross,
            ambient_inverse_error=self.ambient_inverse_error,hard_six_jet_replay=self.hard_replay_error,
            merit=merit,passed=bool(eta<=1.e-6 and max(map(abs,comp))<=1.e-6 and bend<=1 and ball<=1 and
                not z and max(disk,hard)<=0))
        return row,(ev,k,b,cross,mat)

class ActiveRows:
    def __init__(self,grid,attained,tau):
        self.grid=grid;self.tau=tau;ev,k,b,cross,self.mat=attained
        m=grid.mesh.moving;self.balls=b[:14];self.cross=cross;self.t=grid.t
        base=np.unique(np.r_[m[::max(1,len(m)//100)],m[np.argsort(abs(ev[m]-1).max(axis=1))[-45:]],
                    m[np.argsort(ev[m,0])[:35]],m[np.argsort(abs(k[m]).max(axis=1))[-35:]]])
        n=len(grid.P);ms=[x for _,i,j,_ in self.balls for x in (i,j) if x<n]
        otherids=[i for e in self.mat['components'] for i in e['support'] if i<n]
        self.ix=np.unique(np.r_[base,ms,otherids,[e['index'] for e in cross]]).astype(int);self.map={j:i for i,j in enumerate(self.ix)}
    def residual(self,disp):
        Y=self.grid.values(disp,self.ix);G,n,ev,co,k=geom(Y,self.grid.fixed[self.ix])
        N=len(Y);result=[co[:,0,0],1.4*co[:,0,1],co[:,1,1],1.8*np.minimum(np.sqrt(np.maximum(ev[:,0],0.))-.82,0.),
            .6*(k*self.tau-np.clip(k*self.tau,-.9,.9)).ravel()]
        nx=len(self.grid.P)
        def get(j):
            if j<nx:
                i=self.map[j];return Y[i,0],n[i]
            return self.grid.X[j-nx],self.grid.N[j-nx]
        z=[]
        for ratio,i,j,sg in self.balls:
            X,normal=get(i);Z,_=get(j);d=Z-X;norm2=d@d
            h=(2*self.tau*sg*(normal@d)-norm2)/max(1.e-10,norm2)
            z.append(.8*np.sqrt(N/14.)*max(0.,h))
        result.append(z);z=[]
        for e in self.cross:
            X,normal=get(e['index']);P,M=disk_jet(*e['disk'],self.t)
            d=np.linalg.norm(X+e['source']*self.tau*normal-P-e['offset']*M)
            z.append(4*np.sqrt(N/6)*max(0.,e['radius']-d)/self.tau)
        result.append(z)
        if self.t>=.65:
            for item in self.mat['components']:
                ids=item['support'];w=np.array(item['weights'])
                now=np.array([get(i)[0] for i in ids])
                r=support_radius(self.grid.X0[ids],now,w,item['parity'])
                result.append([4*np.sqrt(N)*max(0.,.3-r/2.682)])
        return np.concatenate(result)/np.sqrt(N)
