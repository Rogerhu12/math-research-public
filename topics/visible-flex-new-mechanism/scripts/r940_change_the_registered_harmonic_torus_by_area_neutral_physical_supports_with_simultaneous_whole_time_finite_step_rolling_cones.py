"""Change the physical balanced parallel in its certified material atlas.

The saved chart, translations and one density are fixed. Raw support
controls between consecutive time knots enter with nonnegative weights.
Each contributing knot direction is capped on the same physical time
bank by a sufficient affine ordinary-ball and focal-matrix inequality.
"""
from pathlib import Path
import ctypes,subprocess,json
import numpy as np
from scipy.optimize import linprog
from geometry import Basis
from registered_harmonic_balanced import PhysicalWorld,mix,jets,WORK,Q,points
from gauss_support_on_two_period_return import physical
from shoot_actual_periods_and_project_contact import Station,material
from joint_after_post_parallel import compiled
from special_conformal_after_periods_and_area import R
from compact_world_parallel_repair import reps
from constant_area_parallel_repair import report

class World(PhysicalWorld):
    def full(self,q):
        st=Station(self.base,self.t,(len(q),1),q,self.area,None)
        x,T,N,D,s=physical(st,self.y);x*=self.scale/s;T*=self.scale/s
        ax=self.axis[:,:3];cut=self.axis[:,3];k=N@ax.T;v=ax[None,:,:]-k[:,:,None]*N[:,None,:]
        z=np.maximum(0.,(k-cut)/(1-cut));f=(1-cut)*z**4/8;df=z**3/2;dd=1.5*z*z/(1-cut)
        h=(f-k*df)@self.c
        x+=h[:,None]*N+(df*self.c)@ax
        T+=h[:,None,None]*D+np.einsum('nk,nsk,nkj->nsj',dd*self.c,D@ax.T,v,optimize=True)
        x-=self.origin;w,gn,X=self.mobius(x,N);b=self.b
        grad=-2*b+2*(b@b)*x
        O=np.eye(3)-2*np.einsum('i,nj->nij',b,x)-np.einsum('ni,nj->nij',X,grad)
        N1=(O@N[...,None])[...,0]
        D1=(D-(gn/w)[:,None,None]*T)@O.swapaxes(1,2)
        T1=self.sigma*(self.gamma*T@O.swapaxes(1,2)/w[:,None,None]+self.d*D1)
        return self.sigma*(self.gamma*X+self.d*N1),T1,N1,D1

class Frame:
    def __init__(self,w,t,q,aq,dirs,harm):
        n=len(aq);allq=np.vstack((aq,q));x,T,N,D=w.full(allq)
        a=dirs[:,:3];cut=dirs[:,3];k=N@a.T
        u=np.maximum(0.,(k-cut)/(1-cut));f=(1-cut)*u**4/8;df=u**3/2;dd=1.5*u*u/(1-cut)
        V=a[None,:,:]-k[:,:,None]*N[:,None,:]
        Z=f[:,:,None]*N[:,None,:]+df[:,:,None]*V
        B=(f-k*df)[:,:,None,None]*D[:,None,:,:]+dd[:,:,None,None]*(D@a.T).transpose(0,2,1)[:,:,:,None]*V[:,:,None,:]
        rho=np.linalg.norm(np.cross(T[:n,0],T[:n,1]),axis=1)
        G=T[:n]@T[:n].swapaxes(1,2);dual=np.linalg.solve(G,T[:n])
        ell=np.einsum('n,nsc,nksc->k',rho,dual,B[:n],optimize=True)/n
        e=ell@ell;self.proj=(e*np.eye(len(ell))-ell[:,None]*ell[None,:])/(e+1e-16)
        self.q=q;self.T=T[n:];self.X=x[n:];self.N=N[n:];self.D=D[n:];self.Z=Z[n:];self.B=B[n:]
        U=mix(harm['time'],t,harm['C']);beta=mix(harm['time'],t,harm['shift'])
        zz,J=jets(U,q);f=Basis((zz-beta)%1.,*WORK,0).jets(harm['target_log'])[:,0,0]
        g=J.swapaxes(1,2)@np.linalg.inv(harm['H0'])@J*np.exp(f)[:,None,None]
        self.W=np.linalg.inv(np.linalg.cholesky(g))
    def apply(self,c):
        v=self.proj@c
        return np.einsum('nkd,k->nd',self.Z,v),np.einsum('nksd,k->nsd',self.B,v)
    def at(self,c,rows,fun):
        dX,dT=self.apply(c);X=self.X+dX;T=self.T+dT
        G=T@T.swapaxes(1,2);U=np.linalg.inv(np.linalg.cholesky(G));II=-T@self.D.swapaxes(1,2)
        k,V=np.linalg.eigh(U@II@U.swapaxes(1,2));V=U.swapaxes(1,2)@V
        ee,A=np.linalg.eigh(self.W@G@self.W.swapaxes(1,2));A=self.W.swapaxes(1,2)@A
        edge=np.empty_like(k);part=np.empty(k.shape,np.int32)
        fun(len(X),np.ascontiguousarray(X),np.ascontiguousarray(self.N),edge,part)
        val=[];tag=[];JJ=[];feet=[]
        for l,sg in ((0,-1.),(1,1.)):
            for j,f in [(0,sg*(ee[:,l]-1)),(1,R*sg*k[:,l]),(2,R*sg*edge[:,l])]:
                idx=reps(f,self.q,14 if rows else 1)
                if rows and j==0:idx=np.unique(np.r_[idx,np.argsort(-f)[:75],np.arange(0,len(f),59)])
                for i in idx:
                    tag.append(j);val.append(f[i]);feet.append(self.q[i])
                    if not rows:continue
                    if j<=1:
                        v=(A if j==0 else V)[i,:,l]
                        a=np.einsum('s,ksd->kd',v,self.B[i]);g=2*a@(v@T[i])
                        grad=sg*g if j==0 else -sg*R*(a@(v@self.D[i])+k[i,l]*g)
                    else:
                        o=part[i,l];x=X[o]-X[i];dv=self.Z[o]-self.Z[i]
                        grad=2*sg*R*(dv@self.N[i]-edge[i,l]*(dv@x))/(x@x)
                    JJ.append(grad@self.proj)
        tag=np.array(tag);val=np.array(val)
        return np.array([val[tag==j].max() for j in range(3)]),val,tag,np.array(JJ),np.array(feet)
def propose(st,fun):
    k=st.B.shape[1];c=np.zeros(k)
    def score(z):return z[0]+15*max(0.,z[1:].max()-.995)
    n=0
    for _ in range(5):
        z,v,t,J,_=st.at(c,True,fun)
        A=np.c_[J,-(t==0).astype(float),-(t!=0).astype(float)]
        trust=.0035;cap=.014
        lp=linprog(np.r_[np.zeros(k),1.,15.],A_ub=A,b_ub=-v,
              bounds=list(zip(np.maximum(-trust,-cap-c),np.minimum(trust,cap-c)))+[(0,None),(.995,None)],method='highs')
        if not lp.success:break
        good=False
        for h in (1.,.5,.25,.125,.0625):
            cc=c+h*lp.x[:k];ww=st.at(cc,False,fun)[0]
            if score(ww)<score(z)-2.e-6:c=cc;n+=1;good=True;break
        if not good:break
    return c,n
def limiter():
    source=r'''
#include <cmath>
#include <algorithm>
extern "C" double low(int n,const double*x,const double*m,const double*z,double r) {
 double a=1.;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
 double d[3],v[3],dd=0,dv=0,dm=0,vm=0;
 for(int k=0;k<3;k++){d[k]=x[3*j+k]-x[3*i+k];v[k]=z[3*j+k]-z[3*i+k];
 dd+=d[k]*d[k];dv+=d[k]*v[k];dm+=d[k]*m[3*i+k];vm+=v[k]*m[3*i+k];}
 if(dd<1e-13)continue;
 for(int s: {-1,1}){double m0=dd-2*s*r*dm,der=2*(dv-s*r*vm);
 if(m0< -1e-13*dd)return 0;
 if(der<0)a=std::min(a,std::max(0.,m0)/(-der));}
 }
 return a;
}
'''
    Path('all_linear_cut_bounds.cpp').write_text(source)
    subprocess.run(['g++','-O3','-ffp-contract=off','-shared','-fPIC','all_linear_cut_bounds.cpp','-o','all_linear_cut_bounds.so'],check=True)
    f=ctypes.CDLL(str(Path('all_linear_cut_bounds.so').resolve())).low
    ptr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
    f.argtypes=[ctypes.c_int,ptr,ptr,ptr,ctypes.c_double];f.restype=ctypes.c_double;return f
def cap(st,c,baseratio,fn):
    r=R/max(1.,baseratio+2e-7);Z,B=st.apply(c)
    out=fn(len(Z),np.ascontiguousarray(st.X),np.ascontiguousarray(st.N),np.ascontiguousarray(Z),r)
    g=st.T@st.T.swapaxes(1,2);v=B@st.T.swapaxes(1,2);dg=v+v.swapaxes(1,2)
    for sign in (-1.,1.):
        H=g-sign*r*(st.T@st.D.swapaxes(1,2))
        H=(H+H.swapaxes(1,2))/2
        h=dg-sign*r*(B@st.D.swapaxes(1,2));h=(h+h.swapaxes(1,2))/2
        U=np.linalg.inv(np.linalg.cholesky(H))
        amin=np.linalg.eigvalsh(U@h@U.swapaxes(1,2)).min()
        if amin<-1:out=min(out,-1/amin)
    return max(0.,min(1.,out*.994))

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    w=World(p);ref=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    harm={k:ref[k] for k in ('time','shift','target_log','H0')};harm['C']=ref['control'].astype(float)/Q
    inp=np.load(p/'balanced_signed_parallel_after_the_conformal_marked_period_return.npz')
    ts=np.unique(np.r_[0.,1/16,1/16+15/16*w.base.f.time,np.linspace(0.,1.,43)])
    axes=[]
    for cut,nb in ((.10,23),(.56,37)):
        for j in range(nb):
            x=2*(j+.5)/nb-1;a=j*np.pi*(3-np.sqrt(5))
            axes.append([np.sqrt(1-x*x)*np.cos(a),np.sqrt(1-x*x)*np.sin(a),x,cut])
    dirs=np.array(axes);dirs[:,:3]/=np.linalg.norm(dirs[:,:3],axis=1,keepdims=True)
    feet=np.unique(inp['feet'][::5].reshape(-1,2),axis=0)
    work=np.vstack((material((31,39),.511),feet));aq=material((39,45),.631)
    fine=np.vstack((material((47,57),.447),feet))
    fun=compiled();fn=limiter();zero=np.zeros(len(dirs))
    def get(t,q):w.at(t);return Frame(w,t,q,aq,dirs,harm)
    raw=[];steps=[]
    for t in ts:
        if t<=1/16 or t==1:c,n=zero,0
        else:c,n=propose(get(t,work),fun)
        raw.append(c);steps.append(n)
    raw=np.rint(np.array(raw)*2**36)/2**36
    factors=np.ones(len(ts))
    checks=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,inp['held'][::3]])
    for t in checks:
        st=get(t,fine);base=st.at(zero,False,fun)[0]
        i=np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2)
        for j in (i,i+1):
            if np.any(raw[j]):factors[j]=min(factors[j],cap(st,raw[j],max(base[1:]),fn))
    # Downward dyadic knot factors. The raw controls themselves stay exact.
    gain=np.floor(factors*2**24)/2**24;C=raw*gain[:,None]
    other=np.vstack((material((47,59),.814),feet));ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(127)+.354)/127])
    rows=[];ends=[];hot=[]
    for t in ht:
        st=get(t,other);vv=[st.at(k,False,fun) for k in (zero,mix(ts,t,C))]
        rows.append([z[0] for z in vv]);hot.append(vv[1][-1])
    rows=np.array(rows);peak=rows.max(axis=0)
    summary=dict(nodes=len(ts),accepted=int(sum(steps)),support_directions=len(dirs),cap_times=len(checks),cap_sites=len(fine),
        nontrivial_factors=int(np.sum((gain<.99)&raw.any(axis=1))),minimum_factor=gain.min(),mean_factor=gain.mean(),
        held_times=len(ht),held_sites=len(other),parent_child_peak=peak.tolist(),endpoints_fixed=bool(not np.any(C[[0,-1]])))
    print('whole harmonic metric physical support and finite simultaneous signed cut cones',summary,flush=True)
    np.savez_compressed(o/'new_spherical_support_controls_on_the_registered_balanced_parallel_after_finite_all_pair_caps.npz',
             times=ts,raw=raw,knots=C,gain=gain,dirs=dirs,held=ht,prices=rows,feet=hot)
    report(o,'finite_step_ordered_ball_and_focal_matrix_cone_on_the_fixed_harmonic_material_torus.json',summary)
if __name__=='__main__':main()
