"""Change true world geometry toward local rigid copies of a single thick
embedded comparison. The seventeen terminal material marks are fixed by an
actual spatial mask. Both signed focal and ordered-point bounds are priced.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
from actual_coupled_area_physics import patches_at
from all_time_embedded_reference import Reference, DIRECTIONS
from embedded_torus_realizable_metric import Fit as Old
from registered_joint_three_metric_rows_and_harmonic_character import FixedGauge,measured_intrinsic
from complete_registered_tensor import cardinal
from registered_period_return import bern,mix,lift_inverse
from canonical_joint_normal import material,report
from geometry import Basis
from coupled_broad_physical_world_and_density import broad_patch
from moving_quadratic_world_recovery import bowl,frame
from wide_physical_endpoints import time_pair

RAD=.2632816509409
CAP=2.632816509409
PA=((0,0),(0,1),(1,1))

def identity(q):
    w=np.zeros((len(q),6,2));w[:,0]=q;w[:,1,0]=w[:,2,1]=1
    return w

def compose(outer,inner):
    w=outer.copy();T=inner[:,1:3];H=outer[:,[3,4,4,5]].reshape(len(w),2,2,-1)
    w[:,1:3]=np.einsum('pij,pjk->pik',T,outer[:,1:3])
    for k,(i,j) in enumerate(PA):
        w[:,k+3]=np.einsum('pa,pb,pabd->pd',T[:,i],T[:,j],H)+np.einsum('pa,pad->pd',inner[:,k+3],outer[:,1:3])
    return w

def quintic(q,coeff):
    n,m=coeff.shape[:2];v=(q%1)*[n,m];ix=np.floor(v).astype(int);a=v-ix
    P=coeff[ix[:,0]%n,ix[:,1]%m];out=[]
    for dx,dy in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        scale=[1,5,20][dx]*n**dx*[1,5,20][dy]*m**dy
        Q=np.diff(np.diff(P,n=dx,axis=1),n=dy,axis=2)
        out.append(scale*np.einsum('pi,pj,pijc->pc',bern(a[:,0],5-dx),bern(a[:,1],5-dy),Q))
    return np.stack(out,axis=1)

def cubic(q,C):
    tabs=[];idx=[]
    for i,n in enumerate(C.shape[:2]):
        ind,b,db=cardinal(q[:,i],n);u=(q[:,i]%1)*n%1
        d2=n*n*np.stack((1-u,3*u-2,1-3*u,u),axis=1)
        tabs.append((b,db,d2));idx.append(ind)
    P=C[idx[0][:,:,None],idx[1][:,None,:]]
    return np.stack([np.einsum('pi,pj,pijc->pc',tabs[0][i],tabs[1][j],P)
                     for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)

def product(a,b):
    y=a*b[:,0,None]+a[:,0,None]*b;y[:,0]=a[:,0]*b[:,0]
    for k,(i,j) in enumerate(PA):
        y[:,3+k]+=a[:,1+i]*b[:,1+j]+a[:,1+j]*b[:,1+i]
    return y

def mask(z,anchors,r=.058):
    z3=np.pad(z,((0,0),(0,0),(0,1)));w=np.zeros((len(z),6));w[:,0]=1
    for anchor in anchors:
        a=np.r_[anchor,0.];y=z3.copy();y[:,0]-=a;y[:,0,:2]=(y[:,0,:2]+.5)%1-.5
        ids=np.flatnonzero((y[:,0]**2).sum(axis=1)<r*r)
        if len(ids):
            soft=-broad_patch(y[ids],np.zeros(3),r);soft[:,0]+=1
            w[ids]=product(w[ids],soft)
    return w

def triad(w):
    t=w[:,1]/np.linalg.norm(w[:,1],axis=1)[:,None]
    n=np.cross(w[:,1],w[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
    return np.stack((t,np.cross(n,t),n),axis=1)

class Carrier:
    def __init__(self,p):
        old=Old(p);self.parent=old;self.w=old.w;self.labels=self.w.at['anchors']
        sol=np.load(p/'registered_time_maps_of_one_area_constrained_embedded_torus_reference.npz')
        self.common=sol['common'];self.shape=tuple(sol['source_grid']);self.fields=sol['material_knots']
        self.ct=sol['times'];self.off=sol['reference_translation'];self.marking=sol['physical_marking']
        nt=len(np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')['times'])
        self.base=np.memmap(p/'canonical-period-world-knots.bin',dtype='<f8',mode='r',shape=(nt,81,89,3))[0]
        self.matrix=np.linalg.cholesky(np.eye(3)+np.einsum('i,ijk->jk',sol['affine'],DIRECTIONS))
        # This binary scale defines the actual physical displacement columns.
        # The mathematical area-normalized comparison has an integral scale.
        self.scale=float(np.sqrt(sol['reference_area_scale_quadrature']))
        self.rbound=2.681
        feet=np.load(p/'actual_independent_harmonic_character_periods_and_focal_normal_feet_after_the_registered_joint_world_step.npz')['feet']
        self.extra=np.unique(np.vstack((feet[:,1:3],feet[:,3:5],feet[:,5:7]))%1,axis=0)
        self.knots=np.linspace(0,1,12)

    def old(self,t,q):
        a=self.parent
        return patches_at(self.w.raw(t,q)*self.w.scale(t),mix(t,a.tk,a.c),a.spec)

    def refjet(self,t,q):
        a=self.parent;w=self.w
        u=identity(q)+quintic(q,mix(t,w.f.tp,w.f.R));u[:,0]-=mix(t,w.f.tp,w.f.offset)
        y=identity(u[:,0])+cubic(u[:,0],mix(t,a.cs.tem,a.mat).reshape(*a.cs.shape,2))
        z=compose(y,u);v=identity(z[:,0])+cubic(z[:,0],(self.common+mix(t,self.ct,self.fields)).reshape(*self.shape,2))
        psi=compose(v,z)@self.marking.T;psi[:,0]+=self.off
        qjet=Basis(psi[:,0]%1,81,89).jets(self.base)
        return compose(qjet,psi)@self.matrix*self.scale,z

    def select(self):
        q=material((47,53),.619);data=[]
        for t in np.unique(np.r_[self.knots,(np.arange(17)+.431)/17]):
            w=self.old(t,q);y,z=self.refjet(t,q);m=mask(z,self.labels)[:,0]
            T=w[:,1:3];Y=y[:,1:3];Q=np.linalg.inv(np.linalg.cholesky(Y@Y.transpose(0,2,1)));v=Q@T
            ev=np.linalg.eigvalsh(v@v.transpose(0,2,1))
            focal,di=frame(w)[3:5];e=np.max(abs(ev-1),axis=1)
            ids=np.argsort(e*m)[-18:]
            for j in ids:data.append((e[j]*m[j],q[j],0))
            k=np.max(abs(focal),axis=1)*RAD
            for j in np.argsort(k)[-8:]:data.append((k[j],q[j],1))
        centers=[];kinds=[];sizes=[]
        for kind,n,h,sep in ((0,23,.65,.065),(1,16,.22,.057)):
            take=[]
            for value,q0,k0 in sorted((x for x in data if x[2]==kind),key=lambda a:-a[0]):
                if any(np.linalg.norm((q0-center+.5)%1-.5)<sep for center in take):continue
                take.append(q0);centers.append(q0);kinds.append(kind);sizes.append(h)
                if len(take)==n:break
        self.centers=np.array(centers);self.kind=np.array(kinds);self.width=np.array(sizes)
        self.groups=[3 if k==0 else 1 for k in kinds]
        # Store a real time-continuous frame path. Selecting a principal
        # direction independently at every time could switch at equal absolute
        # curvatures. All choices here are made only at named knots.
        rot=[];normals=[];directions=[]
        for t in self.knots:
            w=self.old(t,self.centers);yr,_=self.refjet(t,self.centers)
            Q=Rotation.from_matrix(triad(yr).transpose(0,2,1)@triad(w)).as_quat()
            nv,_,_,kg,U=frame(w);js=np.argmax(abs(kg),axis=1)
            vv=np.einsum('pi,pid->pd',U[np.arange(len(js)),:,js],w[:,1:3])
            vv/=np.linalg.norm(vv,axis=1)[:,None]
            if rot:
                Q[np.sum(Q*rot[-1],axis=1)<0]*=-1
                vv[np.sum(vv*directions[-1],axis=1)<0]*=-1
            rot.append(Q);normals.append(nv);directions.append(vv)
        self.rotation=np.array(rot);self.direction=np.array(directions);self.normals=np.array(normals)
        self.cost=np.repeat(np.where(self.kind==0,self.rbound+self.width,self.width**2*.51),self.groups)

class Station(FixedGauge):
    def __init__(self,f,t,sh,shift,extra):
        self.t=float(t);self.shape=sh;q=material(sh,shift);self.n=len(q)
        tp=f.w.f.tp
        marks=lift_inverse(f.labels+mix(t,tp,f.w.f.offset),mix(t,tp,f.w.f.R))[0] if t in (0.,1.) else np.empty((0,2))
        self.q=np.vstack((q,extra,marks));self.mark_ids=np.arange(len(self.q)-len(marks),len(self.q))
        self.W=f.old(t,self.q);y,z=f.refjet(t,self.q);T=y[:,1:3];self.Q=np.linalg.inv(np.linalg.cholesky(T@T.transpose(0,2,1)))
        gmask=mask(z,f.labels);kd=cKDTree(self.W[:,0]);self.dr=[]
        w=f.old(t,f.centers);yr,_=f.refjet(t,f.centers)
        O=Rotation.from_quat(mix(t,f.knots,f.rotation)).as_matrix()
        n0=mix(t,f.knots,f.normals);dirs=mix(t,f.knots,f.direction)
        for i,(kind,h) in enumerate(zip(f.kind,f.width)):
            ix=np.array(kd.query_ball_point(w[i,0],float(h)),int)
            if kind==0:
                d=(y[ix]@O[i]-self.W[ix]);d[:,0]-=yr[i,0]@O[i]-w[i,0]
                spl=product(gmask[ix],broad_patch(self.W[ix],w[i,0],h))
                for a in range(3):self.dr.append((ix,product(d[:,:,a],spl),np.eye(3)[a]))
            else:
                v=dirs[i]/np.linalg.norm(dirs[i])
                self.dr.append((ix,product(bowl(self.W[ix],w[i,0],v,h),gmask[ix]),n0[i]))
        self.qzero=float(np.max(abs(gmask[self.mark_ids,0]))) if len(marks) else 0.
        if self.qzero>3e-9:raise ArithmeticError(('terminal material anchor mask',self.qzero))

class Work:
    def __init__(self,f,times,sp,shift,extra):
        self.f=f;self.s=[Station(f,t,sp,shift,extra) for t in times]
    def price(self,c,gradient=False,geometry=False,cap=None,full=False):
        n=c.shape[1];info=[];feet=[];rows=[];rhs=[];mom=[]
        for site in self.s:
            j,h=time_pair(site.t,self.f.knots);x=(1-h)*c[j]+h*c[j+1]
            r=site.eval(x,gradient);info.append([site.t,*r[0]])
            feet.append([site.t,*r[2]])
            if full and (len(info)%5==1 or site.t==1):
                W=site.value(x)
                mom.append([site.t,*measured_intrinsic(W[:site.n,1:3],site.shape,[],False)])
            if gradient:
                d,v,k=r[3:];m=np.zeros((len(v),c.size+1));m[:,j*n:(j+1)*n]=(1-h)*d;m[:,(j+1)*n:(j+2)*n]=h*d
                if geometry:m[k!='metric',-1]=-1;rhs.extend(np.where(k=='metric',cap,0.)-v)
                else:m[k=='metric',-1]=-1;rhs.extend(np.where(k=='metric',0.,.99993)-v)
                rows.append(m)
        return np.array(info),np.array(feet),rows,np.array(rhs),np.array(mom)

def peak(a):return np.array(a)[:,2:].max(axis=0)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);f=Carrier(p);f.select()
    # Independent world-derivative check through both cubic charts, the full
    # quintic embedding and the translated local frame construction.
    q=material((5,7),.377);u=np.array([.3,-.2]);e=2**-15
    w,_=f.refjet(.64,q);wp,_=f.refjet(.64,q+e*u);wm,_=f.refjet(.64,q-e*u)
    d1=w[:,1]*u[0]+w[:,2]*u[1];d2=w[:,3]*u[0]**2+2*w[:,4]*np.prod(u)+w[:,5]*u[1]**2
    er1=float(abs((wp[:,0]-wm[:,0])/(2*e)-d1).max());er2=float(abs((wp[:,1]*u[0]+wp[:,2]*u[1]-wm[:,1]*u[0]-wm[:,2]*u[1])/(2*e)-d2).max())
    if er1>2e-5 or er2>5e-4:raise ArithmeticError(('complete comparison two-jet',er1,er2))
    C=np.zeros((len(f.knots),sum(f.groups)))
    ts=np.unique(np.r_[np.linspace(0,1,19),(np.arange(12)+.378)/12,f.knots])
    work=Work(f,ts,(37,43),.715,f.extra);wp=work.price(C)
    extra=np.unique(np.round(np.vstack((f.extra,wp[1][:,1:3],wp[1][:,3:5],wp[1][:,5:7]))%1,10),axis=0)
    hold=Work(f,np.unique(np.r_[0,1,(np.arange(31)+.624)/31]),(49,57),.493,extra)
    hist=[];trust=1.
    for step in range(10):
        a=peak(work.price(C)[0]);b=peak(hold.price(C)[0]);before=np.maximum(a,b);geo=before[1:].max()>=1.
        ceiling=before[0]+.0009;rr=[k.price(C,True,geo,ceiling) for k in (work,hold)]
        J=csr_matrix(np.vstack(rr[0][2]+rr[1][2]));y=np.r_[rr[0][3],rr[1][3]]
        M=J[:,:-1];L=hstack((M,-M,J[:,-1:]),format='csr')
        lim=trust*np.tile(np.repeat(np.where(f.kind==0,.045,.15),f.groups),len(C));lim[:C.shape[1]]=0
        penalty=np.tile(np.repeat(np.where(f.kind==0,.0004,.00007),f.groups),len(C))
        sol=linprog(np.r_[penalty,penalty,1.],A_ub=L,b_ub=y,bounds=[(0,u) for u in np.r_[lim,lim]]+[(.8,1.2) if geo else (0.,3.)],method='highs')
        if not sol.success:hist.append(dict(step=step,status=sol.message));break
        d=sol.x[:C.size]-sol.x[C.size:-1];trial=[];ok=False
        for h in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            cc=np.rint((C+h*d.reshape(C.shape))*2**38)/2**38
            # The 17 exact terminal zeros already retain the material signs.
            # Keep room for the unmarked witness in case its two feet are
            # elsewhere on the terminal image.
            if np.abs(cc[-1])@f.cost>.040:continue
            q=np.maximum(peak(work.price(cc)[0]),peak(hold.price(cc)[0]));trial.append([h,*q])
            if geo:ok=q[1:].max()<before[1:].max()-2e-7 and q[0]<=ceiling
            else:ok=q[0]<before[0]-2e-7 and q[1:].max()<1.
            if ok:C=cc;break
        hist.append(dict(step=step,accepted=bool(ok),geometry=bool(geo),before=before.tolist(),trials=trial))
        if not ok:trust*=.49
        if trust<.021:break
    ow=work.price(C);oh=hold.price(C);vv=np.vstack((ow[1],oh[1]))
    ex=np.unique(np.round(np.vstack((extra,vv[:,1:3],vv[:,3:5],vv[:,5:7]))%1,10),axis=0)
    del work,hold
    final=Work(f,np.unique(np.r_[0,1,(np.arange(49)+.119)/49]),(61,67),.843,ex)
    start=final.price(C*0);end=final.price(C,full=True)
    res=dict(selected_centers=len(f.centers),variables=C.size,first_jet_fd=er1,second_jet_fd=er2,
       reference_affine_binary_scale=f.scale,independent_before=peak(start[0]).tolist(),independent_after=peak(end[0]).tolist(),
       history=hist,terminal_displacement_upper_budget=float(abs(C[-1])@f.cost),maximum_numerical_anchor_mask=max(s.qzero for s in final.s),
       exact_endpoint_material_signs_over_D=[.30275191367,.46552787780],minimum_unchanged_initial_diameter_cap=CAP,
       conditions='old full physical surface tube remains open; finite focal and ball prices counted on unchanged target and actual new world.')
    np.savez_compressed(o/'true_rigid_reference_neighborhoods_on_the_registered_world_torus.npz',time=f.knots,control=C,centers=f.centers,
        kind=f.kind,width=f.width,rotation_quaternions=f.rotation,quadratic_directions=f.direction,normal_knots=f.normals,order=np.array(f.groups),independent=end[0],parent=start[0],feet=end[1],periods=end[4])
    report(o,'registered_torus_local_rigid_reference_world_and_complete_metric.json',res)
    print('local rigid reference fields in the true moving world with fixed marked feet',res,flush=True)
if __name__=='__main__':main()
