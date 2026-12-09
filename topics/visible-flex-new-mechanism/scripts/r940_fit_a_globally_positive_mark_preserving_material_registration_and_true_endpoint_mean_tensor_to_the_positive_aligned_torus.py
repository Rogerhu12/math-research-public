"""Fit one all-time anchored material map on the actual aligned torus.

The fixed target after each step is the smooth arithmetic mean of the
two registered endpoint metrics. Each scalar periodic shear fixes all
the material motion markers by an exact rational control elimination.
"""
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
import json
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from geometry import Basis
from canonical_joint_normal import material,report
from co_moving_rational_torus import get_phase
from positive_aligned_rational_pairs import World,base_jet,shape_fields
from new_actual_rational_time_torus import weightjets

SH=(13,17);DEN=2**35
class Physical(World):
    def __init__(self,path):
        super().__init__(path);a=np.load(path/'positive_pairwise_aligned_torus_and_actual_curvature_reserved_world_bows.npz')
        self.c=np.zeros_like(a['control']);self.oldstats=a['sampled_parent'];self.sections={};self.scales={0.:1.};self.area_grid=material((67,73),.368)
    def raw(self,t,z):
        j=min(max(0,int(np.searchsorted(self.time,t,side='right')-1)),len(self.time)-2)
        v=(t-self.time[j])/(self.time[j+1]-self.time[j]);k=min(3,int(v*4));u=4*v-k
        if j not in self.sections:self.sections[j]=self.pieces(j)
        Y,cc=self.sections[j];s,R,o=get_phase(self.sh[j],self.quat[j],cc,v,self.shape);p=(z-s)%1
        B=Basis(p,*self.shape,2);T=base_jet(B.jets(Y[k]),B.jets(Y[k+1]),weightjets(p,self.weights)/32,u)
        if np.any(self.c[j,k]):
            vfield=np.tensordot(self.c[j,k],shape_fields((Y[k]+Y[k+1])/2),axes=1)
            T+=4*u*(1-u)*B.jets(vfield)
        T=T@R.T;T[:,0]+=o
        return T
    def at(self,t,z):
        if t not in self.scales:
            W=self.raw(t,self.area_grid);area=np.linalg.norm(np.cross(W[:,1],W[:,2]),axis=1).mean()
            self.scales[t]=(self.A0/area)**.5
        return self.scales[t]*self.raw(t,z)

def cardinal(q,n):
    x=F(float(q))%1*n;i=x.numerator//x.denominator;u=x-i
    return [((i+r)%n,sum((-1)**j*comb(6,j)*(u+3-r-j)**5 for j in range(4-r))/factorial(5)) for r in range(-2,4)]
class Anchors:
    def __init__(self,p):
        marks=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['exact_material_labels']
        self.m=np.asarray(marks);n,m=SH;M=np.zeros((len(marks),n*m),object)
        for a,(x,y) in enumerate(marks):
            for i,b in cardinal(x,n):
                for j,c in cardinal(y,m):M[a,i*m+j]=b*c
        self.A=np.asarray(M,float);idx=qr(self.A,pivoting=True,mode='economic')[2];self.piv=idx[:len(M)];self.free=np.sort(idx[len(M):])
        S=M[:,self.piv];r=len(S);B=np.column_stack((S,np.eye(r,dtype=int))).astype(object)
        for i in range(r):
            j=next(j for j in range(i,r) if B[j,i]!=0);B[[i,j]]=B[[j,i]]
            B[i]=B[i]/B[i,i]
            for j in range(r):
                if i!=j:B[j]-=B[j,i]*B[i]
        # Multiplication below is rational, even though constant zero/one
        # entries may have originated as integers.
        self.R=-(B[:,r:]@M[:,self.free]);self.M=M
    def exact(self,axis,proposal):
        q=np.rint(proposal[self.free]*DEN).astype(np.int64)
        x=np.zeros(np.prod(SH),object);x[self.free]=[F(int(z),DEN) for z in q];x[self.piv]=self.R@x[self.free]
        if any(z!=0 for z in self.M@x):raise ArithmeticError('exact marked material registration')
        d=np.roll(x.reshape(SH),-1,axis=axis)-x.reshape(SH);L=min(F(1),1+SH[axis]*min(d.ravel()))
        if L<=F(3,5):return None
        return np.array(x,float).reshape(SH),q,float(L),str(L)

def map_at(t,p,layers):
    z=p.copy();J=np.broadcast_to(np.eye(2),(len(z),2,2)).copy();s=t*t*(3-2*t)
    for axis,C in layers:
        b=Basis(z,*SH,1);a=b.jets(C)[:,:,0];M=np.broadcast_to(np.eye(2),J.shape).copy()
        M[:,axis,:]+=s*a[:,1:3];z[:,axis]+=s*a[:,0];z%=1.;J=M@J
    return z,J
def state(f,t,p,layers):
    z,J=map_at(t,p,layers);W=f.at(t,z);T=J.transpose(0,2,1)@W[:,1:3]
    return z,J,W,T@T.transpose(0,2,1)
def loads(st,t,ids,vec,axis):
    z,J,W,_=st;w=(J[ids]@vec[:,:,None])[:,:,0];Z=W[ids];Tv=(w[:,None,:]@Z[:,1:3])[:,0]
    H=Z[:,[3+axis,4+axis]];A=2*np.einsum('ni,ni->n',Tv,(w[:,None,:]@H)[:,0]);B=2*np.einsum('ni,ni->n',Tv,Z[:,1+axis])
    bb=Basis(z[ids],*SH,1).b
    return (bb[0].multiply(A[:,None])+bb[1].multiply((B*w[:,0])[:,None])+bb[2].multiply((B*w[:,1])[:,None]))*(t*t*(3-2*t))
class Grid:
    def __init__(self,f,shape,off,times,extra):
        self.f=f;self.p=np.vstack((material(shape,off),extra));self.t=np.unique(np.r_[0.,times,1.])
        self.initial=state(f,0.,self.p,[]);self.region=np.floor(self.p*[17,19]).astype(int)@np.array([19,1])
    def price(self,layers,axis=None):
        ep=state(self.f,1.,self.p,layers);h=(self.initial[3]+ep[3])/2;P=np.linalg.inv(np.linalg.cholesky(h))
        vals=[];rows=[];rhs=[];sites=[]
        for t in self.t:
            st=self.initial if t==0 else ep if t==1 else state(self.f,t,self.p,layers)
            ev,V=np.linalg.eigh(P@st[3]@P.transpose(0,2,1));V=P.transpose(0,2,1)@V
            vals.append([t,ev[:,0].min(),ev[:,1].max()])
            lo,hi=ev[:,0].argmin(),ev[:,1].argmax();sites.append([t,*self.p[lo],*self.p[hi]])
            if axis is None:continue
            for i,sg in ((0,-1),(1,1)):
                val=sg*(ev[:,i]-1);chosen=[];seen=set()
                for k in np.argsort(-val):
                    if self.region[k] in seen:continue
                    chosen.append(k);seen.add(self.region[k])
                    if len(chosen)==14:break
                ids=np.asarray(chosen);vv=V[ids,:,i]
                d=loads(st,t,ids,vv,axis)-loads(ep,1.,ids,vv,axis).multiply((.5*ev[ids,i])[:,None])
                rows.append(sg*d);rhs.extend(-val[ids])
        return np.array(vals),np.array(sites),vstack(rows,format='csr') if rows else None,np.array(rhs)
def err(v):return max(1-v[:,1].min(),v[:,2].max()-1)
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Physical(p);anc=Anchors(p)
    z=np.empty((0,2));g0=Grid(f,(29,37),.217,np.r_[np.arange(9)/8.,.004464285714285714,.9955357142857143],z)
    a=g0.price([]);feet=np.unique(a[1][:,1:].reshape(-1,2),axis=0)
    g1=Grid(f,(37,43),.793,(np.arange(12)+.539)/12,feet)
    tracks=[];layers=[];exact_rows=[];history=[];mins=[]
    for it in range(10):
        axis=it%2;zz=[g.price(layers,axis) for g in (g0,g1)]
        old=max(err(k[0]) for k in zz);J=vstack([g[2] for g in zz]);rhs=np.concatenate([g[3] for g in zz]);n=J.shape[1]
        J=hstack([J,-J,-np.ones((J.shape[0],1))],format='csr')
        eq=np.column_stack((anc.A,-anc.A,np.zeros(len(anc.A))))
        lim=.0075;lp=linprog(np.r_[np.full(2*n,.00038),1.],A_ub=J,b_ub=rhs,A_eq=eq,b_eq=np.zeros(len(eq)),bounds=[(0,lim)]*(2*n)+[(0,4.)],method='highs')
        if not lp.success:history.append([it,False,lp.message]);continue
        d=lp.x[:n]-lp.x[n:2*n];ok=False;trials=[]
        for scale in (1.,.5,.25,.125,.0625):
            ex=anc.exact(axis,scale*d)
            if ex is None:continue
            C,q,L,Ltext=ex;new=layers+[(axis,C)];nc=max(err(g.price(new)[0]) for g in (g0,g1));trials.append([scale,nc,L])
            if nc<old-2.e-6:
                layers=new;tracks.append(axis);exact_rows.append(q);mins.append(Ltext);ok=True;break
        history.append([it,ok,old,trials])
    extra=np.unique(np.vstack([g.price(layers)[1][:,1:].reshape(-1,2) for g in (g0,g1)]),axis=0)
    hot=f.oldstats[[np.argmax(f.oldstats[:,8]),np.argmax(f.oldstats[:,9]),np.argmax(f.oldstats[:,7]),np.argmin(f.oldstats[:,6])],0]
    held=Grid(f,(59,71),.583,np.r_[f.time,(f.time[:-1]+f.time[1:])/2,(np.arange(29)+.712)/29,hot],extra)
    before=held.price([]);after=held.price(layers)
    anchors_before=map_at(1.,anc.m,layers)[0]
    np.savez_compressed(out/'exactly_anchored_material_shears_and_one_endpoint_midpoint_tensor_on_the_positive_physical_pairs.npz',shape=SH,denominator=DEN,
        axes=tracks,free_columns=anc.free,pivot_columns=anc.piv,free_numerators=np.asarray(exact_rows),decimal_controls=np.array([c for j,c in layers]),
        anchor_material=anc.m,initial_and_final_tables=[before[0],after[0]],held_sites=after[1],initial_areas=[f.A0,f.A0/f.scales[1.]**2])
    res=dict(accepted=len(layers),global_lower_determinants=float(np.prod([float(F(v)) for v in mins])),per_layer_positive_bounds=mins,
        anchored_count=len(anc.m),anchoring_all_exact=True,binary_reconstruction_coordinate_error=float(abs((anchors_before-anc.m+.5)%1-.5).max()),
        times=len(held.t),sites=len(held.p),complete_registered_metric_error=[err(before[0]),err(after[0])],
        endpoint_only_minimax_ordinary=[err(before[0][[0,-1]]),err(after[0][[0,-1]])],true_images_unchanged_at_every_time=True,
        target='arithmetic mean of the two actual pullback endpoint tensors, which is the exact two-endpoint ordinary minimax choice at each material point',
        history=history)
    report(out,'full-time-rigid-landmark-preserving-shears-and-the-induced-endpoint-mean-metric.json',res)
    print('endpoint-metric-and-full-chart',{k:v for k,v in res.items() if k not in ('history','per_layer_positive_bounds')},flush=True)
if __name__=='__main__':main()
