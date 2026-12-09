"""Move both physical endpoints, all intermediate sections and the shared SPD.

Each trial is rebuilt as one dyadic world spline, then rechecked against
its own initial control diameter and the two endpoint motion measures.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from geometry import Basis
from registered_harmonic_balanced import points,mix,WORK
from direct_positive_harmonic_torus import SH,DEN,direct_diameter,terminal
from joint_after_post_parallel import compiled
from compact_world_parallel_repair import reps
from constant_area_parallel_repair import report
from shoot_actual_periods_and_project_contact import E
from flint import arb,ctx
MAT=np.concatenate((E,np.eye(3)[None]/np.sqrt(3.)))
TARGET=(9,11);NC=int(np.prod(TARGET));NW=8

def gram(T):return T@T.swapaxes(-1,-2)
def spec(v):
    return np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)

class Stage:
    def __init__(self,W,V,q,z,base,Gc,r,fun):
        self.W=W;self.q=q;self.z=z;self.V=V;self.fun=fun
        self.r=r;self.ref=base
        self.X=x=W[:,0];self.T=T=W[:,1:3];cross=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cross,axis=1)
        self.N=N=cross/area[:,None];G=gram(T);A=W[:,3:]@N[...,None]
        B=A[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
        U=np.linalg.inv(np.linalg.cholesky(G));k,d=np.linalg.eigh(U@B@U.swapaxes(1,2))
        self.k=k;self.d=U.swapaxes(1,2)@d
        W0=np.linalg.inv(np.linalg.cholesky(base))
        self.Z=W0@T;S=gram(self.Z)
        b=Basis(z,*TARGET,0);self.b=b.b[0]
        g=b.jets(Gc)[:,0];g=g[:,[0,1,1,2]].reshape(-1,2,2)+np.eye(2)
        Q=np.linalg.inv(np.linalg.cholesky(g))
        self.e,u=np.linalg.eigh(Q@S@Q.swapaxes(1,2));self.v=Q.swapaxes(1,2)@u
        self.p=W0
        self.edge=np.empty_like(k);self.ids=np.empty(k.shape,np.int32)
        fun(len(x),np.ascontiguousarray(x),np.ascontiguousarray(N),self.edge,self.ids)
        self.price=np.array([self.e[:,0].min(),self.e[:,1].max(),r*abs(k).max(),r*abs(self.edge).max()])
    def build(self,j,nt,dt,epsilon):
        e,k,ed=self.e,self.k,self.edge;N=self.N;W=self.W;T=self.T
        dW=np.concatenate((self.V,np.einsum('nkd,ajd->ankj',W,MAT,optimize=True)))
        dx=dW[:,:,0];dT=dW[:,:,1:3]
        cross=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cross,axis=1)
        dc=np.cross(dT[:,:,0],T[:,1])+np.cross(T[:,0],dT[:,:,1])
        dn=(dc-np.einsum('ani,ni->an',dc,N)[:,:,None]*N)/area[None,:,None]
        dH=np.einsum('ankd,nd->ank',dW[:,:,3:],N)+np.einsum('nkd,and->ank',W[:,3:],dn)
        dH=dH[:,:,[0,1,1,2]].reshape(NW,-1,2,2)
        dG=dT@T.swapaxes(1,2);dG+=dG.swapaxes(-1,-2).copy()
        dA=self.p@dG@self.p.swapaxes(1,2)
        now=[];rows=[];types=[]
        for col,sg in ((0,-1.),(1,1.)):
            for typ,a in [(0,sg*(e[:,col]-1)),(1,sg*self.r*k[:,col]),(2,sg*self.r*ed[:,col])]:
                idx=reps(a,self.q,8)
                if typ==0:idx=np.unique(np.r_[idx,np.argsort(-a)[:32],np.arange(0,len(a),89)])
                for i in idx:
                    if typ==0:
                        vv=self.v[i,:,col];grad=sg*np.einsum('i,aij,j->a',vv,dA[:,i],vv)
                    elif typ==1:
                        vv=self.d[i,:,col];grad=sg*self.r*np.einsum('i,aij,j->a',vv,dH[:,i]-k[i,col]*dG[:,i],vv)
                    else:
                        h=self.ids[i,col];v=self.X[h]-self.X[i];dd=dx[:,h]-dx[:,i]
                        grad=2*sg*self.r*(dd@N[i]+dn[:,i]@v-ed[i,col]*(dd@v))/(v@v)
                    row=np.zeros(nt*NW+3*NC+2)
                    row[j*NW:(j+1)*NW]=grad
                    if typ==0:
                        colm=self.b.getrow(i)
                        B=np.outer(colm.data,[-sg*e[i,col]*vv[0]**2,-2*sg*e[i,col]*vv[0]*vv[1],-sg*e[i,col]*vv[1]**2])
                        for n,ix in enumerate(colm.indices):row[nt*NW+3*ix:nt*NW+3*ix+3]=B[n]
                        row[-2]=-1
                    else:row[-1]=-1
                    rows.append(csr_matrix(row[None,:]));now.append(-a[i]);types.append(typ)
        return rows,now
def control_decay(X,Y,w,sg):
    w=w/w.sum();x=X-w@X;y=Y-w@Y
    U,_,Vt=np.linalg.svd((x*w[:,None]).T@y)
    U[:,-1]*=sg*np.linalg.slogdet(U@Vt)[0]
    O=U@Vt;res=x@O-y;val=np.sqrt(w@np.sum(res*res,axis=1))
    return val,w[:,None]*(res@O.T)/val,-w[:,None]*res/val
def material_target(z,ref):
    l=Basis(z%1,*WORK,0).jets(ref['target_log'])[:,0,0]
    return np.exp(l)[:,None,None]*np.linalg.inv(ref['H0'])

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'direct_periodic_harmonic_material_cartesian_torus_with_two_integrable_world_corrections.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    Kraw=f['controls'];dirs=f['raw_direction'];choices=f['lambdas'];stats=f['prices'];M=f['endpoint_bounds']
    maxima=stats.max(axis=1);minima=stats.min(axis=1)
    energy=np.maximum(1-minima[:,0],maxima[:,1]-1)
    rank=energy+20*np.maximum(0,np.max(maxima[:,2:4],axis=1)-.997)+15*np.maximum(0.,.303-M[:,:2].min(1))
    selected=int(rank.argmin());h,num=choices[selected]
    K=Kraw+(num*dirs[h]+128)//256
    fulltime=f['time'];ids=np.unique(np.r_[np.linspace(0,len(fulltime)-1,35).round().astype(int),len(fulltime)-1])
    ts=fulltime[ids];nt=len(ts);fun=compiled();C=np.zeros((*TARGET,3));al=np.zeros((nt,NW))
    dnum,dd=direct_diameter(K[0]);r=dnum/(10*dd)
    extra=np.unique(f['feet'][selected,::4].reshape(-1,2),axis=0)
    q=np.vstack((points((33,39),.371),extra));B=Basis(q,*SH,2)
    acts=list(np.linspace(0.,1.,len(ts)));rows=[];rhs=[]
    time=f['tau'];shift=f['shift'];prior=[]
    for j,ii in enumerate(ids):
        t=ts[j];tz=mix(time,t,shift);z=(q-tz)%1.;g=material_target(z,old)
        W=B.jets(K[ii].astype(float)/DEN);V=np.array([B.jets(d[ii].astype(float)/DEN) for d in dirs])
        stage=Stage(W,V,q,z,g,C,r,fun);rr,v=stage.build(j,nt,None,None);rows.extend(rr);rhs.extend(v);prior.append(stage.price)
    # Strain columns from both real endpoints enter the signed witnesses.
    za=points(WORK)
    ends=[];dends=[]
    for i,t in ((0,0.),(-1,1.)):
        z=(za+t*shift[-1])%1.;bt=Basis(z,*SH,0)
        X=bt.jets(K[i].astype(float)/DEN)[:,0]
        DV=np.array([bt.jets(d[i].astype(float)/DEN)[:,0] for d in dirs])
        DV=np.concatenate((DV,np.einsum('nd,ajd->anj',X,MAT)))
        ends.append(X);dends.append(DV)
    Dnow=dnum/dd
    for sg,w in zip((1.,-1.),old['motion_weights']):
        val,l0,l1=control_decay(*ends,w,sg)
        row=np.zeros(nt*NW+3*NC+2);row[:NW]=-np.einsum('ni,ani->a',l0,dends[0]);row[(nt-1)*NW:nt*NW]=-np.einsum('ni,ani->a',l1,dends[1])
        rows.append(csr_matrix(row[None]));rhs.append(val-.306*Dnow)
    # Neighbor constraints avoid independent large affine jumps across
    # adjacent times. The dyadic reconstruction will also be evaluated at
    # intermediate times before it can be retained as a new accepted object.
    limit=np.array([.32,.32]+[.021]*6)
    for j in range(1,nt):
        for k in range(NW):
            row=np.zeros(nt*NW+3*NC+2);row[j*NW+k]=1.;row[(j-1)*NW+k]=-1.
            rows.extend([csr_matrix(row[None]),csr_matrix(-row[None])]);rhs.extend([limit[k]]*2)
    P=np.asarray(prior);caps=np.max(P[:,2:4],axis=1)
    lower=min(.996,float(caps.max())-.0008)
    obj=np.r_[np.zeros(nt*NW+3*NC),1.,12.]
    bounds=([(-.52,.52)]*2+[(-.031,.031)]*6)*nt+[(-.095,.095)]*(3*NC)+[(0.,None),(lower,None)]
    sol=linprog(obj,A_ub=vstack(rows,format='csr'),b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError('registered physical epigraph '+sol.message)
    al=sol.x[:nt*NW].reshape(nt,NW);ct=sol.x[nt*NW:-2].reshape(*TARGET,3)
    # The candidate tensor is L0 (I + sum B c) L0^T. The control bound
    # .095 on each component alone gives a positive global eigenfloor .81.
    ds=[]
    for i,t in enumerate(fulltime):
        a=mix(ts,t,al)
        d=a[0]*dirs[0,i]+a[1]*dirs[1,i]+K[i]@np.tensordot(a[2:],MAT,axes=1).T
        ds.append(np.rint(d).astype(np.int64))
    ds=np.array(ds);ct=np.rint(ct*2**32)/2**32
    tq=np.unique(np.r_[fulltime[::3],(np.arange(157)+.672)/157,1.]);held=np.vstack((points((49,57),.699),extra));bt=Basis(held,*SH,2)
    bank=[];witness=[];drecord=[];feet=[]
    for amp in (0,8,24,64,128,256):
        trial=K+(amp*ds+128)//256
        dnum,dd=direct_diameter(trial[0]);D=arb(dnum)/dd
        motion=terminal(trial,old['motion_weights'],shift[-1],D)
        values=[];worst=[]
        for t in tq:
            z=(held-mix(time,t,shift))%1.;g=material_target(z,old)
            st=Stage(bt.jets(mix(fulltime,t,trial)/DEN),None,held,z,g,ct*(amp/256),dnum/(10*dd),fun)
            values.append(st.price);widx=np.argmax(abs(st.edge))//2
            worst.append(held[[st.e[:,0].argmin(),st.e[:,1].argmax(),np.argmax(abs(st.k))//2,widx,st.ids[widx,np.argmax(abs(st.edge[widx]))]]])
        v=np.array(values);reporter=[v[:,0].min(),v[:,1].max(),v[:,2].max(),v[:,3].max()]
        print('finite eight-world and globally positive common metric step',amp,dnum,dd,motion,reporter,flush=True)
        bank.append(v);feet.append(worst);witness.append(motion);drecord.append(dnum)
    np.savez_compressed(o/'actual_full_harmonic_torus_eight_world_directions_and_one_globally_positive_common_tensor.npz',
        selected=selected,path=ts,world=al,target=ct,world_increment=ds,amplitude=np.array([0,8,24,64,128,256]),
        checks=tq,prices=bank,feet=feet,D_numerator=drecord,D_denominator=dd,macro=witness)
    report(o,'six_true_finite_trials_of_the_harmonic_torus_with_free_endpoints_and_one_positive_tensor.json',
        dict(selected=selected,times=len(tq),sites=len(held),target_controls=3*NC,phase_parameters=nt*NW,
             epigraph=sol.x[-2:].tolist(),initial_training_peak=prior[0].tolist(),diameter_numerators=drecord,macro=witness))
if __name__=='__main__':main()
