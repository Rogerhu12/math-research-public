"""Resolve peaks between the stored time and material samples of the
unbowed geometric family. The small exact rational witness protocol is
separate from this numerical search."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import BSpline,BarycentricInterpolator
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from positive_aligned_rational_pairs import World,base_jet
from co_moving_rational_torus import aligned
from canonical_joint_normal import material,report
from moving_quadratic_world_recovery import frame

S=BSpline.basis_element(np.arange(7.),extrapolate=False)
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def jet(C,q):
    q=np.atleast_2d(q)%1.;n,m=C.shape[:2];z=q*np.array([n,m]);a=np.floor(z).astype(int);r=np.arange(-2,4)
    ii=(a[:,0,None]+r)%n;jj=(a[:,1,None]+r)%m
    wx=z[:,0,None]-a[:,0,None]-r+3;wy=z[:,1,None]-a[:,1,None]-r+3
    X=[S(wx,nu=k)*n**k for k in range(3)];Y=[S(wy,nu=k)*m**k for k in range(3)]
    val=C[ii[:,:,None],jj[:,None,:]]
    return np.stack([np.einsum('ni,nj,nijc->nc',X[h],Y[k],val) for h,k in ORD],axis=1)

class Piece:
    def __init__(self,f,j,k,q):
        self.j=j;self.k=k;self.f=f
        Y,cc=aligned(f.K[4*j:4*j+5],f.sh[j],f.quat[j]);self.A=Y[k];self.B=Y[k+1]
        self.E=f.weights.astype(float)[:,:,None]/(32*2**20)
        A,B,E=self.fields(q)
        nodes=(1-np.cos(np.pi*np.arange(7)/6))/2;self.area_nodes=[]
        def area(u):
            w=base_jet(A,B,E,u);return np.linalg.norm(np.cross(w[:,1],w[:,2]),axis=1).mean()
        for u in nodes:self.area_nodes.append(area(u))
        self.area=BarycentricInterpolator(nodes,self.area_nodes)
        self.area_check=max(abs(area(u)-self.area(u)) for u in (.099,.371,.759))
    def fields(self,q):return jet(self.A,q),jet(self.B,q),jet(self.E,q)[:,:,0]
    def at(self,u,q):return base_jet(*self.fields(q),float(u))
    def focal(self,u,q):
        W=self.at(u,q);N,d,g,k,V=frame(W)
        return (self.f.cap/10)*np.sqrt(float(self.area(u))/self.f.A0)*abs(k)
    def ball(self,u,q,z):
        W=self.at(u,np.vstack((q,z)));a,b=W[:,0];N=np.cross(W[0,1],W[0,2]);N/=np.linalg.norm(N);d=b-a
        return 2*self.f.cap/10*np.sqrt(float(self.area(u))/self.f.A0)*abs(N@d)/max(1.e-21,d@d)
    def area2(self,u,q):
        W=self.at(u,q);return np.linalg.norm(np.cross(W[:,1],W[:,2]),axis=1).mean()
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=World(p)
    a=np.load(p/'positive_pairwise_aligned_torus_and_actual_curvature_reserved_world_bows.npz');ss=a['sampled_parent']
    old_max={};all_count=0
    for j in range(len(f.time)-1):
        for k in range(4):
            b=ss[(ss[:,1]==j)&(ss[:,2]==k)]
            old_max[j,k]=b[np.argmax(np.maximum(b[:,8],b[:,9]))]
    # Reuse the full old 1248-row table to choose the high regions.
    # Add a distributed control from each block of eight neighboring pieces.
    ranked=sorted(old_max,key=lambda a:max(old_max[a][8:10]),reverse=True)
    selected=set(ranked[:48]);linear=list(old_max)
    for b in range(0,len(linear),8):
        selected.add(max(linear[b:b+8],key=lambda a:max(old_max[a][8:10])))
    regular=material((47,59),.493);aq=material((73,79),.371);fine=material((123,139),.679);records=[];best=[];maxerr=0.
    for j,k in sorted(selected):
        sec=Piece(f,j,k,aq);maxerr=max(maxerr,sec.area_check);u0=float(old_max[j,k][3]);fast=sec.focal(u0,regular)
        chosen=[];seen=set()
        for i in np.argsort(-fast.max(axis=1)):
            key=tuple(np.floor(regular[i]*[13,17]))
            if key not in seen:chosen.append(i);seen.add(key)
            if len(chosen)==3:break
        focbest=(-1.,None)
        for i in chosen:
            x=np.r_[u0,regular[i]]
            def fun(x):return -float(sec.focal(x[0],x[1:])[0].max())
            z=minimize(fun,x,method='L-BFGS-B',bounds=[(0.,1.),(x[1]-.06,x[1]+.06),(x[2]-.06,x[2]+.06)],options={'maxiter':45,'ftol':3.e-14})
            if -z.fun>focbest[0]:focbest=(-z.fun,z.x)
        # Discover direct two-point tests with the partner off the
        # diagonal, including both ordered normal balls.
        W=sec.at(u0,regular);X=W[:,0];N=np.cross(W[:,1],W[:,2]);N/=np.linalg.norm(N,axis=1)[:,None];tree=cKDTree(X);rr=f.cap/10*np.sqrt(float(sec.area(u0))/f.A0)
        best0=[]
        for sign in (-1,1):
            _,idx=tree.query(X+sign*rr*N,k=40);d=X[idx]-X[:,None];ds=(d*d).sum(axis=-1)
            dx=(regular[idx]-regular[:,None]+.5)%1-.5
            val=2*sign*rr*np.einsum('ijk,ik->ij',d,N)/np.maximum(1e-20,ds)
            val[(dx*dx).sum(axis=-1)<.035**2]=-np.inf
            im=np.unravel_index(np.argmax(val),val.shape);best0.append([val[im],im[0],idx[im]])
        ballbest=(-1.,None)
        for _,i,l in best0:
            x=np.r_[u0,regular[i],regular[l]]
            def fun(x):return -sec.ball(x[0],x[1:3],x[3:5])
            def sep(x):return np.sin(np.pi*(x[1:3]-x[3:5]))@np.sin(np.pi*(x[1:3]-x[3:5]))-np.sin(.024*np.pi)**2
            z=minimize(fun,x,method='SLSQP',bounds=[(0.,1.)]+[(v-.07,v+.07) for v in x[1:]],constraints=[{'type':'ineq','fun':sep}],options={'maxiter':48,'ftol':2.e-11})
            if -z.fun>ballbest[0] and sep(z.x)>-1.e-8:ballbest=(-z.fun,z.x)
        def ref(obj):
            score,x=obj;u=round(float(x[0])*2**23)/2**23;p0=(x[1:]%1).tolist();A=sec.area2(u,fine)
            z=sec.focal(u,p0)[0].max() if len(p0)==2 else sec.ball(u,p0[:2],p0[2:])
            return dict(value=float(z*np.sqrt(A/float(sec.area(u)))),segment=j,pair=k,fraction_numerator=int(round(u*2**23)),fraction_denominator=2**23,parameters=p0,
                        true_time_display=float(f.time[j]+(f.time[j+1]-f.time[j])*(k+u)/4),raw_area_recomputed=float(A))
        records.append([ref(focbest),ref(ballbest)])
    focal=max((x[0] for x in records),key=lambda p:p['value']);ball=max((x[1] for x in records),key=lambda p:p['value'])
    rr=dict(selected_pieces=len(selected),total_pieces=len(old_max),previous_all_times=len(np.unique(ss[:,0])),focal=focal,ball=ball,interpolated_area_validation_maximum=float(maxerr),
      radius_cap_over_ten=f.cap/10,native_actual_mid_shape='unbowed positive rational aligned pairs',warning='Candidate feet are rounded to the saved dyadic time and independently reevaluated. They are finite searches until an outward bound is attached.')
    report(out,'localized-continuous-geometry-high-points-on-the-unbowed-positive-rational-torus.json',rr)
    np.savez_compressed(out/'continuous_foot_candidates_of_the_unbowed_five_section_rational_torus.npz',records=np.array([[a['value'],b['value'],a['segment'],a['pair'],a['fraction_numerator'],*a['parameters'],b['fraction_numerator'],*b['parameters']] for a,b in records]))
    print('continuous-high-rational-feet',rr,flush=True)
if __name__=='__main__':main()
