"""Use the actual regular material rim chart and a transverse field vanishing through its full jet on four rails."""
import sys,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
import r940_construct_complete_spatial_caps_by_normalized_true_meridian_arclength_and_exact_scalar_transverse_circumference_matching_before_material_relaxation as base
rail=base.rail;J=base.J;app=base.app
class SafeChart(rail.Chart):
    def __init__(self,rim):
        self.rim=rim;self.grid=np.linspace(0,2*np.pi,385);self.tab={}
    def invert(self,s,b,theta=None):
        key=float(np.asarray(s).ravel()[0]);a=np.asarray(b)%(2*np.pi);ss=np.broadcast_to(s,a.shape)
        if not np.all(ss==key):raise ValueError('material working latitude')
        if key not in self.tab:
            bb=rail.charts(self.rim.jet(np.full(len(self.grid),key),self.grid))[1];v=np.unwrap(bb[0]);v[0]=0.;v[-1]=2*np.pi
            if np.min(np.diff(v))<=0:raise ArithmeticError('true angle orientation')
            self.tab[key]=v
        v=self.tab[key];j=np.clip(np.searchsorted(v,a,side='right')-1,0,len(v)-2);lo=self.grid[j].copy();hi=self.grid[j+1].copy()
        t=lo+(hi-lo)*(a-v[j])/(v[j+1]-v[j])
        for it in range(32):
            X,B,L=rail.charts(self.rim.jet(ss,t));err=(B[0]-a+np.pi)%(2*np.pi)-np.pi
            if abs(err).max()<2e-13:break
            # Already converged entries retain their feet.
            need=abs(err)>1e-13
            hi=np.where(need&(err>0),t,hi);lo=np.where(need&(err<0),t,lo)
            cand=t-err/B[2]
            t=np.where(need,np.where((cand>lo)&(cand<hi),cand,(lo+hi)/2),t)
        if abs(err).max()>2e-10:raise ArithmeticError(('old bearing root',key,abs(err).max()))
        return X,B,L,t,ss
class World(base.World):
    def __init__(self,lam,cfg):
        super().__init__(lam,cfg);self.chart=SafeChart(self.rim)
    def in_original(self,u,t):
        uu=J.param(np.full(len(t),u),1);T=J.param(t,2)
        if u>=1:return super().jet(uu.v[0],t)
        S=J.param(np.full(len(t),app.W),0)
        _,B,_=rail.charts(self.rim.jet(S.v[0],t))
        B[0]=t+(B[0]-t+np.pi)%(2*np.pi)-np.pi
        # Both angle maps are strictly increasing; their convex mixture covers each actual latitude once. The later full arclength map restores the exact boundary material marking.
        b=rail.compose(B,S,T);step=uu.poly(rail.step);b=b+step*(T-b)
        W=super().jet(uu.v[0],b.v[0])
        return np.stack([rail.compose(W[:,:,j],uu,b).v for j in range(3)],axis=2)
    def jet(self,u,t):
        u,t=np.broadcast_arrays(u,t);u=float(u.ravel()[0]);return self.in_original(u,np.asarray(t,dtype=float).ravel())
def mask(t):
    p=J.param(t,2);s=(2*p).sin();return s*s*s*s
def field(w,t):
    h=mask(t);q=w.copy();q[0,:,2]-=base.Z;q[:,:,0]=0
    return np.stack([(J(q[:,:,j])*h).v for j in range(3)],axis=2)
def transform(w,V,pars):
    a,ap,app=pars;z=w+a*V
    z[1]+=ap*V[0];z[3]+=2*ap*V[1]+app*V[0];z[4]+=ap*V[2]
    return z
def calc(w,V,gw,a):
    z=w+a*V;d,_,_=base.derivatives(z);v=d[:,0];vu=d[:,1];T=z[2]/v[:,None]
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    wa=dot(T,V[2]);La=gw@wa;Laa=gw@((dot(V[2],V[2])-wa**2)/v)
    Lua=gw@((dot(z[4],V[2])-vu*wa)/v+dot(T,V[4]))
    return gw@d,La,Laa,Lua
def lower_clock(t):
    if t>=1:return (0,0,0)
    q=-.7*64*base.v**3*(1-base.v)**3
    return np.array([q(t),q.deriv()(t),q.deriv(2)(t)])
def target(q,d):
    if abs(d[0])<1e-15:return q.mean(axis=0)
    av=q.mean(axis=0);v=q-av;Y=np.row_stack((v,d));norm=np.sqrt(Y[:,0]@Y[:,0]);p=(Y[:,0]@Y[:,1])/norm
    return av+np.array([norm,p,(Y[:,1]@Y[:,1]+Y[:,0]@Y[:,2]-p*p)/norm])
def pars(w,V,gw,lower,T):
    args=lambda a:np.linalg.norm(w[2]+a*V[2],axis=1)@gw
    a0=lower[0];hi=max(.05,a0+.1)
    while args(hi)<T[0]:hi=hi*1.8+.04
    err=T[0]-args(a0)
    if err< -2e-12:raise ArithmeticError(('physical bracket',a0,T[0],err))
    a=brentq(lambda q:args(q)-T[0],a0,hi,xtol=4e-14) if err>3e-13 else a0
    d,pa,paa,pua=calc(w,V,gw,a)
    if pa<=1e-8:raise ArithmeticError(('perimeter monotonic branch',pa,a))
    ap=(T[1]-d[1])/pa;app=(T[2]-d[2]-2*pua*ap-paa*ap**2)/pa
    return a,ap,app
class Field:
    def __init__(self,M,par):self.M=M;self.par=par
    def jet(self,u,t):
        w=self.M.jet(u,t);return transform(w,field(w,np.asarray(t).ravel()),self.par)
def marking(M,u,edges,b,w,gw,theta):
    n=len(edges)-1;val,B,_=base.derivatives(w);I=(val.reshape(n,-1,3)*gw.reshape(n,-1,1)).sum(axis=1);C=np.row_stack((np.zeros(3),np.cumsum(I,axis=0)))
    L=C[-1];frac=theta/(2*np.pi);q=frac*L[0];ids=np.clip(np.searchsorted(C[:,0],q,side='right')-1,0,n-1)
    a=edges[ids];lo=a.copy();hi=edges[ids+1].copy();ptr=lo+(q-C[ids,0])*(hi-lo)/I[ids,0]
    gl,wh=roots_legendre(4);gl=(gl+1)/2;wh/=2
    for it in range(42):
        t=a[:,None]+(ptr-a)[:,None]*gl;v=M.jet(np.full(t.size,u),t.ravel())
        f=base.derivatives(v)[0];y=C[ids]+(ptr-a)[:,None]*np.einsum('pgi,g->pi',f.reshape(len(q),len(gl),3),wh)
        src=M.jet(np.full(len(q),u),ptr);v,B,vb=base.derivatives(src);diff=y[:,0]-q
        if np.max(abs(diff))<2e-11:break
        need=abs(diff)>1e-11;hi=np.where(need&(diff>0),ptr,hi);lo=np.where(need&(diff<0),ptr,lo)
        new=ptr-diff/v[:,0];ptr=np.where(need,np.where((new>lo)&(new<hi),new,(lo+hi)/2),ptr)
    if np.max(abs(diff))>5e-9:raise ArithmeticError(('marking inverse',float(np.max(abs(diff)))))
    B0=base.derivatives(M.jet(np.array([u]),np.zeros(1)))[1][0]
    p=(frac*L[1]-y[:,1])/v[:,0];z=L[0]/(2*np.pi*v[:,0]);pp=(frac*L[2]-y[:,2]-B+B0-2*v[:,1]*p-vb*p*p)/v[:,0]
    pz=(L[1]/(2*np.pi)-(v[:,1]+vb*p)*z)/v[:,0];zz=-vb*z*z/v[:,0]
    bm=J(np.row_stack((ptr,p,z,pp,pz,zz)));sm=J.param(np.full(len(q),u),1)
    F=np.stack([rail.compose(src[:,:,j],sm,bm).v for j in range(3)],axis=2)
    return F,ptr,np.max(abs(diff)),it+1

def pieces(M):
    from scipy.spatial import cKDTree,ConvexHull
    from scipy.spatial.distance import cdist
    q=np.linspace(0,1,1001);allp={};meta=[]
    for p,rr in enumerate(M.rails):
        X=[j.v for j in rr.values(J.param(q,1))];g=np.arctan2(X[1][1],X[0][1])
        for sig in (-1,1):
            point=np.zeros((len(q),3));point[:,0]=X[0][0];idx=2-p;point[:,idx]=sig*X[1][0];point[:,2]+=base.Z
            N=np.zeros_like(point);N[:,0]=-np.sin(g);N[:,idx]=sig*np.cos(g);allp[f'rail-{p}-{sig}']=(point,N)
        meta.append([float(np.min(X[1][0]-base.r*np.cos(g))),float(np.max(X[1][0]))])
    a,b=np.meshgrid(np.linspace(0,base.alpha,25),np.linspace(0,2*np.pi,192,endpoint=False),indexing='ij')
    N=np.column_stack((np.cos(a.ravel()),(np.sin(a)*np.sin(b)).ravel(),(np.sin(a)*np.cos(b)).ravel()));allp['core']=(np.array([M.c,0,base.Z])+base.S*N,N)
    hard=app.native.disk_obstacles(M.lam);s,u=np.meshgrid(np.linspace(0,app.W,9),2*np.pi*np.arange(625)/625,indexing='ij');f=M.rim.jet(s,u)
    n=np.cross(f[1],f[2]);n/=np.linalg.norm(n,axis=1)[:,None];hard['old-band']=(f[0],n)
    allp.update(hard);tree={key:cKDTree(val[0]) for key,val in allp.items()};worst=(1e9,None)
    for k,(X,N) in allp.items():
        for label,T in tree.items():
            if not(k.startswith('rail-') or label.startswith('rail-')):continue
            for sign in (-1,1):
                y,j=T.query(X+sign*base.r*N);ix=int(np.argmin(y));li=int(j[ix])
                if y[ix]<worst[0]:worst=(float(y[ix]),dict(source=k,target=label,source_id=ix,target_id=li,sign=sign,X=X[ix].tolist(),Y=allp[label][0][li].tolist(),N=N[ix].tolist()))
    allX=np.row_stack([x[0] for x in allp.values()]);names=sum(([key]*len(x[0]) for key,x in allp.items()),[]);H=ConvexHull(allX).vertices;D=(0,None)
    if M.lam==1:
        for ii in range(0,len(H),256):
            m=cdist(allX[H[ii:ii+256]],allX[H]);i,j=np.unravel_index(m.argmax(),m.shape)
            if m[i,j]>D[0]:
                p0,p1=H[ii+i],H[j];D=(float(m[i,j]),[names[p0],names[p1],allX[p0].tolist(),allX[p1].tolist()])
    return dict(lam=M.lam,worst=worst,initial_D=D,mirror_clearance_and_max_R=meta),hard
def main(cfg,out):
    out.mkdir(exist_ok=True);start=time.perf_counter();movies=[World(float(l),cfg) for l in cfg['phases']];hard=[];wire=[]
    for M in movies:
        z,h=pieces(M);wire.append(z);hard.append(h);print('TRUE_FOUR_MERIDIAN_OBSTACLES',json.dumps(z),flush=True)
    (out/'wire-tests.json').write_text(json.dumps(wire)+'\n');rows=[]
    for j,(n,nr,nu,phase) in enumerate(cfg['layouts']):
        gn,gw=roots_legendre(4);gn=(gn+1)/2;gw/=2;ds=2*np.pi/n;x=np.arange(n+1)*ds;b=(x[:-1,None]+ds*gn).ravel();ww=np.tile(gw,n)*ds
        t=np.unique(np.r_[np.linspace(.017,.984,nr),0,.00025,.002,.008,.975,.997,1,1.13,1.47,1.85,1.97]);theta=2*np.pi*(np.arange(nu)+phase)/nu
        check=2*np.pi*(np.arange(n*5)+.277)/(n*5);allw=[[] for _ in movies];zraw=[[] for _ in movies];checkw=[[] for _ in movies];params=[];marks=[];audit=[];P=[];seam=[];preserve=[];maxroot=0;maxit=0
        for ix,u in enumerate(t):
            baseW=[M.jet(np.full(len(b),u),b) for M in movies];fv=[field(w,b) for w in baseW];low=lower_clock(u)
            atlo=np.stack([base.integrate(transform(w,V,low),ww) for w,V in zip(baseW,fv)]);T=target(atlo,-.095*np.array(low))
            pp=[];angles=[];partial=[];markcheck=[]
            for i,(M,w,V) in enumerate(zip(movies,baseW,fv)):
                if u==0 or u>=1:par=(0.,0.,0.)
                else:par=pars(w,V,ww,low,T)
                N=Field(M,par);Wc=transform(w,V,par);f,beta,err,its=marking(N,u,x,b,Wc,ww,theta)
                raw=M.jet(np.full(len(check),u),check);checkw[i].append(raw);val=base.integrate(transform(raw,field(raw,check),par),np.full(len(check),2*np.pi/len(check)))
                if u==0:seam.append(np.max(abs(f-M.rim.jet(np.full(len(theta),app.W),theta)),axis=(1,2)).tolist())
                if u<1:
                    ang=np.arange(4)*np.pi/2;wa=M.jet(np.full(4,u),ang);wt=transform(wa,field(wa,ang),par);markcheck.append(float(np.max(abs(wt-wa))))
                angles.append(beta);pp.append(par);partial.append(val);allw[i].append(f);zraw[i].append(w);maxroot=max(maxroot,err);maxit=max(maxit,its)
            params.append(pp);marks.append(angles);audit.append(partial);P.append(T);preserve+=markcheck
            if ix%8==0:print('MASKED_PHYSICAL_AND_MATERIAL_LATITUDE',j,ix,len(t),float(u),np.array(pp)[:,0].tolist(),maxroot,maxit,flush=True)
        X=[np.concatenate(v,axis=1) for v in allw];F=[app.fundamental(w) for w in X];G=np.stack([z[1] for z in F]);M0=G.mean(axis=0);Li=np.linalg.inv(np.linalg.cholesky(M0));ev=np.linalg.eigvalsh(Li@G@Li.swapaxes(1,2))-1
        t0=np.repeat(t,nu);theta0=np.tile(theta,len(t));signed,diam=app.cap_stats(X,hard,np.maximum(2-t0,.0001));K=[]
        for i,z in enumerate(F):
            loc=np.unravel_index(np.argmax(abs(z[5])),z[5].shape)[0];K.append([float(np.max(abs(z[5]))),float(t0[loc]),float(theta0[loc])])
            np.savez_compressed(out/f'mirror-preserving-registered-cap-{j}-{i}.npz',t=t0,theta=theta0,parent_coordinate=np.array(marks)[:,i].ravel(),W=X[i],N=z[2],II=z[4],K=z[5],G=z[1],Gmean=M0,relative_eigen=ev[i])
            np.savez_compressed(out/f'whole-native-angle-source-{j}-{i}.npz',t=t,b=b,weights=ww,W=np.stack(zraw[i]),held_b=check,W_held=np.stack(checkw[i]))
        P=np.array(P);au=np.array(audit);pars0=np.array(params);delta=au[:,:,0]-P[:,None,0]
        np.savez_compressed(out/f'actual-layer-circumferences-and-labels-{j}.npz',t=t,theta=theta,all_labels=marks,all_scales_and_two_derivatives=pars0,target=P,independent=au)
        row=dict(layout=cfg['layouts'][j],latitudes=len(t),new_phase_peak=[float(np.max(abs(q))) for q in ev],kappa=K,signed=signed,initial_diameter_lower=diam,seam=seam,retained_four_meridian_sixjet_error=max(preserve),angle_inverse=maxroot,angle_iterations=maxit,defined_G22_spread=float(np.max(np.ptp(G[:,:,1,1],axis=0)/M0[:,1,1])),held_perimeter_relative=float(np.max(abs(delta)/P[:,None,0])),coeff_range=[float(pars0[:,:,0].min()),float(pars0[:,:,0].max())])
        rows.append(row);print('ACTUAL_MIRROR_PRESERVING_WHOLE_CAP',json.dumps(row),flush=True);(out/'summary.json').write_text(json.dumps(dict(rows=rows,wires=wire,seconds=time.perf_counter()-start))+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
