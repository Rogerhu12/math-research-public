"""Use special conformal world maps on the actual near-period-return surface.

All marked harmonic periods survive every shape change. A single scale
restores area. The mean curvature integral, both focal signs, both
ordered finite far-ball extrema, and the fixed full Gram respond to the
same three parameters.
"""
from pathlib import Path
import ctypes,json,subprocess
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,distance
from constant_area_parallel_repair import report
from shoot_actual_periods_and_project_contact import Base,Bank
from anchored_anisotropic_radius import old
from released_world_and_full_metric import sync
R=.265521983
CPP=r'''
#include <cmath>
extern "C" void bounds(int n,const double* X,const double* N,double* C){
  for(int i=0;i<n;i++){
    double lo=1e100,hi=-1e100;
    for(int j=0;j<n;j++){
      double a=X[3*j]-X[3*i],b=X[3*j+1]-X[3*i+1],c=X[3*j+2]-X[3*i+2];
      double q=a*a+b*b+c*c;
      if(q<1e-13)continue;
      double k=2*(a*N[3*i]+b*N[3*i+1]+c*N[3*i+2])/q;
      if(k<lo)lo=k;
      if(k>hi)hi=k;
    }
    C[2*i]=lo;C[2*i+1]=hi;
  }
}
'''
def compiler():
    Path('mobpair.cpp').write_text(CPP)
    subprocess.run(['g++','-O3','-fPIC','-shared','-ffp-contract=off','mobpair.cpp','-o','mobpair.so'],check=True)
    lib=ctypes.CDLL(str(Path('mobpair.so').resolve()));fun=lib.bounds
    pt=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
    fun.argtypes=[ctypes.c_int,pt,pt,pt];fun.restype=None
    return fun

def signs(X,Y,weights):
    out=[]
    for w in weights:
        ids=w['labels'];ww=np.asarray(w['weights']);ww=ww/ww.sum()
        x=X[ids];y=Y[ids];x=x-ww@x;y=y-ww@y
        B=(x*ww[:,None]).T@y;sv=np.linalg.svd(B,compute_uv=False);sg=np.linalg.slogdet(B)[0]*w['sign']
        val=ww@(x*x+y*y).sum(axis=1)-2*(sv[0]+sv[1]+sg*sv[2])
        out.append(np.sqrt(max(0.,val))/2.65521983)
    return np.array(out)

class Model:
    def __init__(self,sec,fun,span,base,t,nmark,marker0,measures):
        self.n=sec.n;self.N=sec.N;self.anchor=sec.x[-nmark];self.x=sec.x-self.anchor
        self.r2=(self.x*self.x).sum(axis=1);self.nx=(self.x*self.N).sum(axis=1)
        self.g=np.linalg.eigvalsh(sec.st.Q@(sec.T@sec.T.transpose(0,2,1))@sec.st.Q.transpose(0,2,1))
        G=sec.T@sec.T.transpose(0,2,1);Q=np.linalg.inv(np.linalg.cholesky(G))
        self.k=np.linalg.eigvalsh(Q@(-sec.T@sec.D.transpose(0,2,1))@Q.transpose(0,2,1))
        self.H=-self.k[:self.n].mean(axis=1);self.area=np.sqrt(np.linalg.det(G[:self.n]))/self.n
        self.ball=np.empty_like(self.k);fun(len(self.x),np.ascontiguousarray(self.x),np.ascontiguousarray(self.N),self.ball)
        # The base quintics use nonnegative weights and the rigid motions
        # preserve diameters. This bound uses the full control hull, not
        # the sampled diameter of the current phase.
        u,_=sync(t);sc=float(base.f.scales[u]);y=sec.incoming
        self.bound=2*sec.s*np.exp(np.linalg.norm(y[:5]))*(sc*span+abs(y[5]))+.26
        self.m=nmark;self.marker0=marker0;self.measures=measures
        self.at_end=(t==1.)
        if self.at_end:
            hull=ConvexHull(self.x).vertices
            d=distance.cdist(self.x[hull],self.x[hull])
            ii,jj=np.unravel_index(np.argsort(d.ravel())[-2600:],d.shape)
            self.ii=hull[ii];self.jj=hull[jj];self.d=d[ii,jj]
    def raw(self,u):
        b=u/self.bound;q=b@b
        w=1.-2*self.x@b+q*self.r2
        if w.min()<=0.:raise ArithmeticError('Möbius pole')
        gn=-2*self.N@b+2*q*self.nx
        weights=self.area/w[:self.n]**2
        gamma=np.sqrt(self.area.sum()/weights.sum())
        return b,w,gn,weights,gamma
    def volume(self,u):
        b,w,gn,_,gamma=self.raw(u);n=self.n
        F=(self.x[:n]-self.r2[:n,None]*b)/w[:n,None]
        N=self.N[:n]-2*self.nx[:n,None]*b-F*gn[:n,None]
        return gamma**3*self.area@((F*N).sum(axis=1)/w[:n]**2)/3
    def marks(self,u):
        b,w,_,_,gamma=self.raw(u)
        Y=gamma*(self.x[-self.m:]-self.r2[-self.m:,None]*b)/w[-self.m:,None]
        sig=signs(self.marker0,Y,self.measures)
        dia=(gamma*self.d/np.sqrt(w[self.ii]*w[self.jj])).max()
        return np.r_[sig,(dia-2.65521983)/2]
    def price(self,u,Mstar,der=False):
        b,w,gn,weights,gamma=self.raw(u);n=self.n
        mm=gamma*(self.area@(self.H/w[:n]-gn[:n]/w[:n]**2))
        er=mm/Mstar-1
        if der:
            dw=(-2*self.x+2*self.r2[:,None]*b)/self.bound
            dg=(-2*self.N+4*self.nx[:,None]*b)/self.bound
            lg=weights@(dw[:n]/w[:n,None])/weights.sum()
            dm=mm*lg+gamma*self.area@(-self.H[:,None]*dw[:n]/w[:n,None]**2-dg[:n]/w[:n,None]**2+
                                      2*gn[:n,None]*dw[:n]/w[:n,None]**3)
        J=[];val=[];tag=[];summary=[]
        for j,arr in enumerate([self.g,self.k,self.ball]):
            zz=[]
            for a,sg in ((0,-1),(1,1)):
                if j==0:v=sg*((gamma/w)**2*arr[:,a]-1.)
                else:v=sg*R*(w*arr[:,a]+gn)/gamma
                zz.append(v.max())
                if der:
                    idx=np.argsort(-v)[:12]
                    if j==0:
                        d=2*(v[idx]+sg)[:,None]*(lg-dw[idx]/w[idx,None])
                    else:
                        d=sg*R*(arr[idx,a,None]*dw[idx]+dg[idx])/gamma-v[idx,None]*lg
                    J.extend(d);val.extend(v[idx]);tag.extend([j]*len(idx))
            summary.append(max(zz))
        m=self.marks(u) if self.at_end else np.array([1.,1.,.2])
        if der:
            for sg in (-1.,1.):
                J.append(sg*dm/Mstar);val.append(sg*er);tag.append(3)
            if self.at_end:
                delta=1.e-5;dd=np.array([(self.marks(u+delta*i)-self.marks(u-delta*i))/(2*delta) for i in np.eye(3)]).T
                for x,z,jj in zip(m,[.301,.301,.005],dd):
                    J.append(-jj);val.append(z-x);tag.append(4)
        return np.array([*summary,er,*m,gamma,w.min()]),np.array(J),np.array(val),np.array(tag,int)
def loss(v):
    return 5*max(0.,max(v[1:3])-.997)+6*abs(v[3])+.08*v[0]+7*max(0.,.301-v[4],.301-v[5],.005-v[6])
def fit(f,seed,M):
    c=seed.copy();num=0
    for _ in range(9):
        old,J,v,tag=f.price(c,M,True)
        A=np.c_[J,-(tag==0).astype(float),-np.isin(tag,[1,2]).astype(float),-(tag==3).astype(float),-(tag==4).astype(float)]
        sol=linprog(np.r_[np.zeros(3),.08,5.,6.,7.],A_ub=A,b_ub=-v,
             bounds=[(max(-.05,-.18-x),min(.05,.18-x)) for x in c]+[(0,None),(.997,None),(0,None),(0,None)],method='highs')
        if not sol.success:break
        for a in (1.,.5,.25,.125,.0625):
            cc=c+a*sol.x[:3]
            if loss(f.price(cc,M)[0])<loss(old)-2.e-7:c=cc;num+=1;break
        else:break
    return c,num

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);fun=compiler();base=Base(p)
    a=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    sh=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    prev=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    yy=PchipInterpolator(sh['times'],sh['controls'],axis=0);ww=PchipInterpolator(prev['time'],prev['control'],axis=0)
    # Every rational interpolation of the aligned quintic positions lies in
    # the convex hull of the two bounding sections.
    span=max(np.max(np.linalg.norm(base.f.pieces(j)[0].reshape(-1,3),axis=1)) for j in range(len(base.f.time)-1))
    span=1.+float(span)
    meta=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    marks=np.array(meta['exact_material_labels']);nm=len(marks)
    ts=prev['time'];hot=np.argsort(-prev['held_metrics'][:,1,3:5].max(axis=1))[:23]
    ts=np.unique(np.r_[ts,prev['held'][hot]]);extra=np.unique(prev['feet'][::5,1].reshape(-1,2),axis=0)
    def bank(sh,off):return Bank(base,sh,off,np.vstack((extra,marks)),float(a['common_scalar']),a['tensor'])
    def section(b,t):
        y=yy(t);sec=old(b.at(t),y,ww(t),prev['axes']);sec.incoming=y
        return sec
    def experiment(b,t):return Model(section(b,t),fun,span,base,t,nm,section0,meta['signed_measures'])
    b=bank((29,37),.396);section0=section(b,0.).x[-nm:]
    orig=experiment(b,0.);M=orig.area@orig.H;out=[];cnt=[];wk=[];zero=np.zeros(3)
    for t in ts:
        f=experiment(b,t)
        seed=out[-1] if out else zero
        seed=min([zero,seed],key=lambda c:loss(f.price(c,M)[0]))
        c,n=(zero.copy(),0) if t==0. else fit(f,seed,M)
        c=np.rint(c*2**36)/2**36;out.append(c);cnt.append(n);wk.append(f.price(c,M)[0])
    out=np.array(out);clk=PchipInterpolator(ts,out,axis=0)
    fine=bank((41,53),.721);section0=section(fine,0.).x[-nm:];first=experiment(fine,0.);Mf=first.area@first.H
    ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(127)+.489)/127]);result=[]
    for t in ht:
        f=experiment(fine,t);result.append([f.price(zero,Mf)[0],f.price(clk(t),Mf)[0]])
    r=np.array(result)
    z=dict(controls=len(ts),accepted=sum(cnt),held=len(ht),materials=len(fine.q),M_work=M,M_held=Mf,
       geometry_and_gram_before_after=r[:,:,:3].max(axis=0).tolist(),max_relative_M_error=abs(r[:,:,3]).max(axis=0).tolist(),
       terminal=r[-1].tolist(),minimum_w=r[:,:,8].min(axis=0).tolist(),max_control=float(abs(out).max()),
       volume_initial_and_terminal=[first.volume(zero),f.volume(zero),f.volume(clk(1.))],
       span=span,marked_periods_unchanged_by_conformality=True)
    print('conformal world with full ordered contact and true marked periods',z,flush=True)
    np.savez_compressed(o/'complete_special_conformal_torus_with_fixed_area_and_both_marked_periods.npz',
          times=ts,beta=out,held=ht,prices=r,counts=cnt,work=wk,global_control_span=span)
    report(o,'special_conformal_world_and_both_contact_signs_of_the_two_period_return.json',z)
if __name__=='__main__':main()
