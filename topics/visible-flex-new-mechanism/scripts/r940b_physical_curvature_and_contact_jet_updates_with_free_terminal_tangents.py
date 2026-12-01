"""Narrow and broad physical two-jet fields on the first B11 sphere, with optional exact position locks."""
import numpy as np
from r940c_space_time_hermite_corrections_on_the_marked_material_sphere import PeriodicHermite
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain
from r940b_three_physical_fibre_translations_of_true_material_constellations import plateau,clock
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import fixed_connection,symmetric_pull
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key,label
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def distinct(S):
    if len(S)<=1:return np.full(len(S),.35)
    dist=np.linalg.norm(S[:,None]-S[None,:],axis=2);np.fill_diagonal(dist,np.inf)
    return np.minimum(.45,.41*dist.min(axis=1))


class Update:
    def __init__(self,sites,times,width,clock_width,coeff,lock_points):
        self.sites=sites;self.times=times;self.width=width;self.clock_width=clock_width
        self.kernel=PeriodicHermite(sites,np.pi*clock(np.asarray(times)),width,clock_width,True)
        self.assign(coeff,lock_points)
    def assign(self,coeff,locks):
        self.coeff=coeff;self.locks=np.array(locks,dtype=float).reshape(-1,3);self.radii=distinct(self.locks)
        if len(self.locks) and self.radii.min()<1.e-7:raise ValueError('unresolved material centers for a finite true position lock')
        self.at_end=self.kernel.position(self.locks,np.pi,coeff) if len(self.locks) else np.zeros((0,3))
        self.cache={}
    def raw(self,S,t):
        out=self.kernel.value(S,np.pi*clock(t),self.coeff)
        if not len(self.locks) or t==0.:return out
        # Constant on an open neighborhood of each anchor. At the terminal time the
        # complete Cartesian correction is zero at each anchor; its tangent and Hessian stay free.
        for p,r,a in zip(self.locks,self.radii,self.at_end,strict=True):
            q=(-2./r**2)*(S@p);q[:,0]+=2./r**2
            keep=q[:,0]<1.
            if np.any(keep):
                h=chain(q[keep],lambda v:plateau(v)[0],lambda v:plateau(v)[1],lambda v:plateau(v)[2])
                out[keep]-=clock(t)*h[:,:,None]*a
        return out
    def value(self,g,t):
        k=(g,float(t))
        if k not in self.cache:self.cache[k]=self.raw(g.sphere,t)
        return self.cache[k]


def requests(grid,reference,samples,reports,D):
    records={};regions=[]
    for j,((t,y),row) in enumerate(zip(samples,reports,strict=True)):
        if t==0.:continue
        E,K,_,_,n=spectra(y,grid.h)
        eta=np.max(abs(E),axis=1);bend=.1*D*np.max(abs(K),axis=1)
        by={}
        for kind,scores in (('metric',eta),('curvature',bend)):
            order=np.argsort(-scores);chosen=[]
            for i in order:
                if all(grid.sphere[i,0]@grid.sphere[k,0]<.979 for k in chosen):
                    chosen.append(int(i));by.setdefault(int(i),np.zeros(3))
                    if len(chosen)==2:break
            for i in chosen[:1]:
                ip=grid.sphere[:,0]@grid.sphere[i,0]
                near=np.flatnonzero((ip<.998)&(ip>.985))
                if len(near):by.setdefault(int(near[np.argmax(scores[near])]),np.zeros(3))
        bad=sorted(row['all_eight_ordered_and_signed_contact_extrema'],key=lambda x:-x['defect'])
        for b in bad[:2]:
            if b['defect']<=0.:continue
            a=grid.index[key(b['source'])];k=grid.index[key(b['target'])]
            dif=y[k,0]-y[a,0];v=dif-.1*D*b['sign']*grid.orientation[a]*n[a];z=np.linalg.norm(v)
            if a==k or z<1.e-12:continue
            step=min(.015*D,.22*np.linalg.norm(dif),max(0.,.1*D-z)+.0002*D)*v/z
            by.setdefault(a,np.zeros(3))[:]-=.5*step;by.setdefault(k,np.zeros(3))[:]+=.5*step
        for i,v in by.items():records[t,i]=(y[i],v)
        regions.append(dict(time=t,source_labels=[label(grid,i) for i in by]))
    order=list(records);ids=np.array([i for t,i in order]);ts=np.array([t for t,i in order])
    Y=np.array([records[o][0] for o in order]);pos=np.array([records[o][1] for o in order])
    X=reference[ids];g=grid.h[ids]
    T=Y[:,1:3];root=np.linalg.cholesky(g);L=np.linalg.inv(root);A=L@T
    W=symmetric_pull(L);gamma=fixed_connection(X,g)
    H=W@(Y[:,3:]-gamma@T)
    U,_,V=np.linalg.svd(A,full_matrices=False);B=U@V
    refK=np.prod(spectra(X,g)[1],axis=1);cap=.97/(.1*D);feasible=abs(refK)<=cap**2
    cross=np.cross(T[:,0],T[:,1]);normal=cross/np.linalg.norm(cross,axis=1)[:,None]
    I=T@T.swapaxes(1,2);own=np.linalg.inv(np.linalg.cholesky(I));ik=(Y[:,3:]@normal[:,:,None])[:,:,0]
    scal=own@ik[:,[0,1,1,2]].reshape(-1,2,2)@own.swapaxes(1,2)
    ev,axes=np.linalg.eigh(scal);rot=B@(own@T).swapaxes(1,2)
    clipped=rot@((axes*np.clip(ev,-cap,cap)[:,None,:])@axes.swapaxes(1,2))@rot.swapaxes(1,2)
    HH=clipped.reshape(-1,4)[:,[0,1,3],None]*normal[:,None,:]
    if np.any(feasible):
        BB,hstar,_,_=frame_target(A[feasible],H[feasible],refK[feasible],cap,.035*D,1)
        B[feasible]=BB;HH[feasible]=hstar
    dt=root@B-T
    dh=np.linalg.solve(W,HH-H)+gamma@dt
    desired=np.concatenate((pos[:,None,:],dt,dh),axis=1)
    return grid.sphere[ids],ts,desired,regions


@measured('R940B0_actual_peak_neighborhoods_two_curvatures_and_ordered_partner_Hermite_corrections')
def offers(grid,ys,reports,D,locked):
    S,ts,y,sites=requests(grid,grid.Y,ys,reports,D)
    values=[];descriptions=[]
    for width,clock_width,budget_factor in ((.13,.65,.13),(.27,.97,.40),(.45,1.15,.72)):
        try:
            u=Update(S,ts,width,clock_width,np.zeros((len(S),6,3)),[])
            co,fit=u.kernel.fit(y,budget_factor*D)
            u.assign(co,[])
            descriptions.append(dict(width=width,time_width=clock_width,fit=fit,sources=sites))
            values.append((u,dict(width=width,time_width=clock_width,locked=False)))
            if len(locked):
                v=Update.__new__(Update);v.__dict__=vars(u).copy()
                v.assign(co,locked)
                values.append((v,dict(width=width,time_width=clock_width,locked=True)))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            descriptions.append(dict(width=width,time_width=clock_width,unresolved=str(e)))
    return values,descriptions
