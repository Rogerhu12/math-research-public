"""Reduce the complete physical Gauss defect with compact height modes in true height units, keeping the frozen metric and both endpoint jets."""
import time,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_center_each_latitude_of_the_literally_closed_frozen_cap_by_the_actual_antipodal_pair_and_preserve_both_waist_jets as C
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import Position
class Band:
    def __init__(self,knots,modes):
        self.knots=knots;self.m=modes;t=np.r_[np.repeat(knots[0],5),knots,np.repeat(knots[-1],5)]
        eye=np.eye(len(t)-6)[:,3:-3];self.sp=BSpline(t,eye,5,extrapolate=False);self.n=eye.shape[1]
    def basis(self,y):return [np.nan_to_num(self.sp(y,nu=i)) for i in (0,1,2)]
class Height(Position):
    exact_waist_derivatives=True
    def __init__(self,source,layers):
        self.source=source;self.layers=layers;self.profile=source.profile;self.beta=source.beta;self.height=source.height
        self.k=np.arange(max([int(source.k[-1,0])]+[b.m for b,z in layers])+1)[:,None]
    def wave(self,y):
        s,*raw=self.source.wave(y);out=[np.pad(v,((0,len(self.k)-len(v)),(0,0))) for v in raw]
        for band,coef in self.layers:
            ids=np.flatnonzero((y>band.knots[0])&(y<band.knots[-1]))
            if not len(ids):continue
            u=y[ids];ss=s[ids];z,d,e=[(mat@coef).T for mat in band.basis(u)]
            w=z/u**7;U=d/u**6;Uy=e/u**6-6*d/u**7;wwy=d/u**7-7*z/u**8
            an=w/ss;any0=wwy/ss+4*u**3*w/ss**2
            an[0]=0;any0[0]=0
            for t,v in zip(out,[w,U,Uy,an,any0]):t[:len(v),ids]+=v
        return (s,*out)
def physical(F,y,t):
    s,w,U,Uy,at,aty=F.wave(y);m=F.mass(y);M=F.profile.at(y)["Ms"]+F.beta*(1-2*s);my=-4*y**3*m*M
    r=np.sqrt(s);ry=-2*y**3/r;ryy=-6*y*y/r-4*y**6/r**3
    A=np.hypot(ry,2*m);L=(ry*ryy+4*m*my)/A**2
    k=2*F.k;co=np.cos(k*t);si=np.sin(k*t);v=U.T@co;vy=Uy.T@co;bt=(-k*at).T@si
    d=2*m[:,None]+y[:,None]**6*v;f=y[:,None]**7*s[:,None]*bt
    hyy=((2*my*ry**2-2*m*ry*ryy)/A**2)[:,None]+y[:,None]**5*(6*v+y[:,None]*(vy-L[:,None]*v))
    hyt=y[:,None]**6*((-k*U).T@si)-(ry/r)[:,None]*f
    htt=y[:,None]**7*s[:,None]*((-k*k*at).T@co)+(r*ry/A**2)[:,None]*d
    den=y**6+m*m*s
    J=1-(m*s)[:,None]*v-.25*(s*y**6)[:,None]*v*v
    D=J*(1-(y**14*s)[:,None]*bt*bt)-(d*(y**4*s/2)[:,None]*bt)**2
    if D.min()<=0:raise ArithmeticError("lost true horizontal projection")
    nu=np.sqrt((y**6/den)[:,None]*D)
    a=hyy/(A**2)[:,None]/nu;b=hyt/(A*r)[:,None]/nu;c=htt/s[:,None]/nu
    Kg=m*m*(y**6*(1+2*s*M)+1.5*s*y*y)/den**2;det=a*c-b*b
    return det-Kg[:,None],(a,b,c,det,d,f,nu,r,ry,A,L),D
def metrics(F,y,t):
    g,j,D=physical(F,y,t);a,b,c=j[:3];i=np.unravel_index(abs(g).argmax(),g.shape)
    return dict(Gauss=float(abs(g[i])),Gauss_rms=float(np.linalg.norm(g)/np.sqrt(g.size)),
        at=[float(y[i[0]]),float(t[i[1]])],max_focal=float((abs((a+c)/2)+np.hypot((a-c)/2,b)).max()),min_projection=float(D.min()))
def gram(F,count,nt):
    y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(count)+.493)/count)),1.]
    H=C.frozen.HalfTurn(F.profile,np.array([F.beta]),int(F.k[-1,0]),1,position=F)
    _,arr=H.evaluate(y,nt,6);g,_=C.center(C.Grid(arr,F));return g.price()
def assemble(F,band,y,t):
    g,j,_=physical(F,y,t);a,b,c,det,hp,ht,nu,r,rr,A,L=j
    m=np.arange(band.m+1)[None,:]*2;cs=np.cos(t[:,None]*m);sn=-m*np.sin(t[:,None]*m);c2=-m*m*cs
    B=band.basis(y);n,K=band.n,band.m+1
    blocks=np.zeros((n,6,K,K));rhs=np.zeros((n,K));high=abs(g).max()
    for i in range(len(y)):
        ac=np.flatnonzero((B[0][i]!=0)|(B[1][i]!=0)|(B[2][i]!=0))
        if not len(ac):continue
        rr0=rr[i]/r[i];A0=A[i];r0=r[i];L0=L[i];f=nu[i];f2=f*f
        v0=a[i]/(r0**2*f);w0=2*b[i]*rr0/(A0*r0*f)+2*det[i]*ht[i]/(r0**2*f2)
        v1=(-c[i]*L0+a[i]*rr0)/(A0*A0*f)+2*det[i]*hp[i]/(A0*A0*f2)
        w1=-2*b[i]/(A0*r0*f);v2=c[i]/(A0*A0*f)
        # Compare the geometric residual in real units on all angles. This finite weight is only a solver choice.
        weight=np.sqrt(.2+np.minimum(4.,abs(g[i])/max(high*.14,1e-30)))
        mats=[weight[:,None]*x for x in (v0[:,None]*c2+w0[:,None]*sn,v1[:,None]*cs+w1[:,None]*sn,v2[:,None]*cs)]
        block=np.array([[u.T@v for v in mats] for u in mats]);target=-weight*g[i]
        loads=np.array([u.T@target for u in mats])
        for x in ac:
            wx=np.array([v[i,x] for v in B]);rhs[x]+=wx@loads;sumx=np.einsum("d,deij->eij",wx,block)
            for e in ac[ac>=x]:
                we=np.array([v[i,e] for v in B]);blocks[x,e-x]+=np.einsum("d,dij->ij",we,sumx)
    tab=[[None]*n for _ in range(n)]
    for i in range(n):
        for e in range(i,min(n,i+6)):
            p=sparse.csc_matrix(blocks[i,e-i]);tab[i][e]=p
            if i!=e:tab[e][i]=p.T
    Q=sparse.bmat(tab,format='csc');sc=1/np.sqrt(np.maximum(Q.diagonal(),1e-40));S=sparse.diags(sc)
    return (S@Q@S).tocsc(),sc*rhs.ravel(),sc
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);p=C.frozen.original.Profile();v=C.load_np(root,'fixed-integral-K20.npz','1cb33155ab26ba212962d67243f12a7fbfd2631b341a5873d6041eee474d561f')
    z=np.r_[v['integral_parameters'].ravel(),v['beta']];w=C.wide.Wide(p,z,20,288);layers=[];F=Height(w,layers);saved={};info=[];begin=time.perf_counter()
    def mesh(n,t,offset):return .004+.992*.5*(1-np.cos(np.pi*(np.arange(n)+offset)/n)),2*np.pi*(np.arange(t)+offset*.27)/t
    grids=[mesh(425,177,.37),mesh(789,251,.63)];initial=[metrics(F,*g) for g in grids];initial_gram=gram(F,419,308)
    for j,(n,M) in enumerate(((65,28),(147,36),(253,44))):
        k=.5*(1-np.cos(np.linspace(0,np.pi,n+1)));e=np.r_[.06,k[(k>.06)&(k<.996)],.996];band=Band(e,M);Q,rhs,sc=assemble(F,band,*grids[j%2])
        base=[metrics(F,*g) for g in grids];g0=gram(F,419,308);best=None;rows=[]
        for reg in (1e-6,1e-9,1e-12,3e-15):
            try:c=(sc*splu(Q+reg*sparse.eye(Q.shape[0],format='csc'),permc_spec='MMD_AT_PLUS_A').solve(rhs)).reshape(band.n,band.m+1)
            except RuntimeError as err:rows.append(dict(regularization=reg,failure=str(err)));continue
            cand=Height(w,layers+[(band,c)]);val=[metrics(cand,*g) for g in grids]
            rr=dict(regularization=reg,maximum_actual_height_coeff=float(abs(c).max()),geometry=val);rows.append(rr)
            peak=max(v['Gauss'] for v in val)
            if peak<max(v['Gauss'] for v in base)*.985:
                G=gram(cand,419,308);rr['real_Gram']=G
                if G['peak']<max(g0['peak']*1.02,8e-15) and (best is None or peak<best[0]):best=peak,c,cand
        if best:
            _,c,F=best;layers=layers+[(band,c)];saved['edges'+str(j)]=e;saved['coeff'+str(j)]=c
        row=dict(cells=n,modes=M,accepted=best is not None,base=base,baseGram=g0,trials=rows,elapsed=time.perf_counter()-begin);info.append(row)
        np.savez_compressed(out/'resolved-physical-height-bands.npz',**saved);(out/'real-height-response.json').write_text(json.dumps(info,separators=(',',':'),allow_nan=False))
        print('ACTUAL ALL ANGULAR PHYSICAL HEIGHT STEP',json.dumps(dict(stage=j,accepted=bool(best),base=base,baseGram=g0,test=[(v['regularization'],v.get('geometry'),v.get('real_Gram')) for v in rows]),separators=(',',':')),flush=True)
    gy=mesh(1320,399,.799);raw=metrics(Height(w,[]),*gy);new=metrics(F,*gy);gb=gram(Height(w,[]),1031,528);gn=gram(F,1031,528)
    final=dict(physical_before=raw,physical_after=new,reconstructed_before=gb,reconstructed_after=gn,initial=initial,initial_finite_gram=initial_gram,history=info)
    (out/'real-height-response.json').write_text(json.dumps(final,separators=(',',':'),allow_nan=False));print("INDEPENDENT FULL REAL HEIGHT AND CENTERED WORLD",json.dumps([raw,new,gb,gn],separators=(',',':')),flush=True)
if __name__=='__main__':main()
