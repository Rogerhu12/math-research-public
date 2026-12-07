"""Physical noncircular support sleeves replacing three entire straight collars in the closed inward sphere."""
import json,time
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,minimize
from scipy.special import roots_legendre
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree,ConvexHull,distance
import forearms as f
C=f.C;ETA=.082;BLEND=.10
X,W=roots_legendre(18)
def pulse(v):
    v=np.clip(v,0,1)
    h=np.minimum(v,1-v)*2
    y=2*h;left=y<=1;y=np.minimum(y,2-y)
    z=np.minimum(y,1-y);low=z<BLEND
    # Smooth linear ramp, derivative vanishing at both ends.
    t=np.clip(z/BLEND,0.,1.)
    F=np.where(low,BLEND*f.integral_ramp(t),z-BLEND/2)/(1-BLEND)
    F=np.where(y<=.5,F,1-F);Fp=f.ramp(t)/(1-BLEND)
    M=np.where(v<=.5,F,-F);Mp=np.where(left,1.,-1.)*Fp*4/C
    return M,Mp
BR=np.unique(np.r_[0,1,[j/4+d/4 for j in range(4) for d in (0,.1,.9,1)]])
def primitive(p,v):
    v=np.asarray(v);v=np.minimum(np.clip(v,0,1),1-np.clip(v,0,1));out=np.zeros_like(v)
    for a,b in zip(BR[:-1],BR[1:]):
        if a>=.5:break
        w=np.maximum(0,np.minimum(v,b)-a);z=a+w[...,None]*(X+1)/2
        m=p*pulse(z)[0];out+=C*w/2*np.sum(W*m/np.sqrt(1-m*m),axis=-1)
    return out
def profile(p,v):
    M,Mp=pulse(v);z=p*M;c=np.sqrt(1-z*z)
    return primitive(p,v),z/c,p*Mp/c**3
def hdata(a):
    co=np.cos(2*a);si=np.sin(2*a)
    return 1+ETA*co,-2*ETA*si,1-3*ETA*co,6*ETA*si
def quadrature(n):
    X,W=roots_legendre(n);u=(np.arange(96)+.12)*2*np.pi/96
    v=np.concatenate([a+(b-a)*(X+1)/2 for a,b in zip(BR[:-1],BR[1:])]);wt=np.concatenate([C*(b-a)*W/2 for a,b in zip(BR[:-1],BR[1:])])
    return v,wt,u
V,Q,U=quadrature(14)
def area_k(p):
    b,bs,bss=profile(float(p),V);h,hp,hc,hcp=hdata(U)
    area=np.sum(Q*np.mean((1+b[:,None]*hc)*np.sqrt(1+(bs[:,None]*h)**2),axis=1))*2*np.pi
    neg=4*np.pi*np.mean(h*p/np.sqrt(1+(h*h-1)*p*p))
    return area,neg
# True A and J are defined by the displayed integrals. Interpolation seeds the unique two-scalar projection only.
PV=np.linspace(0,.83,135);TAB=np.array([area_k(p) for p in PV]);nom=PchipInterpolator(TAB[:,1],PV)
P0=np.array([.644,.504,.072]);Y=np.array([area_k(p)[1] for p in P0]);MI=Y.mean();DA=Y-MI
ANGPH=np.arctan2((DA[2]-DA[1])/np.sqrt(3),DA[0]);SW=np.arange(3)*2*np.pi/3
TARGET=sum(area_k(p)[0] for p in P0)
def inv(y):
    p=nom(y)
    for it in range(4):
        h=hdata(U)[0]
        v=4*np.pi*np.mean(h*p/np.sqrt(1+(h*h-1)*p*p));der=4*np.pi*np.mean(h/(1+(h*h-1)*p*p)**1.5)
        p-=(v-y)/der
    return float(p)
@lru_cache(512)
def state(t):
    # A positive path through the connected level curve of total A and J, taking a cyclic permutation.
    d=np.cos(ANGPH+SW-2*np.pi*t/3)
    def amps(r):return np.array([inv(MI+r*u) for u in d])
    hi=min([(.999999*MI/(-u) if u<0 else (TAB[-1,1]-MI)*.999999/u) for u in d if abs(u)>1e-12])
    fun=lambda r:sum(area_k(v)[0] for v in amps(r))-TARGET
    if fun(hi)<0:raise ArithmeticError(('amplitude interval',t,hi,amps(hi),fun(hi)))
    return amps(brentq(fun,0.,hi,xtol=3e-12))
START=[-C/2,-f.END+(f.ARM-C)/2,C/2+f.BEND+(f.ARM-C)/2]
def read(t,s,u,mode='transfer'):
    s,u=np.broadcast_arrays(s,u);W,N,G=f.native(t,s,u);sh=np.shape(s);s=np.asarray(s).reshape(-1);u=np.asarray(u).reshape(-1);W=W.reshape(-1,6,3);N=N.reshape(-1,3)
    pp=state(float(t)) if mode=='transfer' else np.array([.60,0.,0.])
    for j,x in enumerate(START):
        keep=(s>=x)&(s<=x+C)
        if not np.any(keep):continue
        ss=s[keep];v=(ss-x)/C;b,bs,bss=profile(pp[j],v)
        if j==0:
            ch,chp,chpp=f.twist(ss);a=u[keep]+t*(f.DEL+(f.ANG-2*f.DEL)*ch)
            ap=t*(f.ANG-2*f.DEL)*chp;app=t*(f.ANG-2*f.DEL)*chpp
        else:
            sg=1 if j==2 else -1
            a=u[keep]-sg*t*f.DEL-(f.INITIAL if j==2 else 0.);ap=ss*0;app=ss*0
        ori=(.21 if j==0 else 0.)+(.5*np.pi*t if mode=='spin' and j==0 else 0.)
        h,hp,hc,hcp=hdata(a-ori);n=N[keep];eu=W[keep,2];T=W[keep,1]-ap[:,None]*eu
        vq=h[:,None]*n+hp[:,None]*eu;vq1=hc[:,None]*eu;vq2=hcp[:,None]*eu-hc[:,None]*n
        W[keep,0]+=b[:,None]*vq;W[keep,1]+=bs[:,None]*vq+(b*ap)[:,None]*vq1;W[keep,2]+=b[:,None]*vq1
        W[keep,3]+=bss[:,None]*vq+(2*bs*ap+b*app)[:,None]*vq1+(b*ap**2)[:,None]*vq2
        W[keep,4]+=bs[:,None]*vq1+(b*ap)[:,None]*vq2;W[keep,5]+=b[:,None]*vq2
        N[keep]=(n-(bs*h)[:,None]*T)/np.sqrt(1+(bs*h)**2)[:,None]
    return W.reshape(sh+(6,3)),N.reshape(sh+(3,))
def collar(p,v,a):
    b,bs,bss=profile(p,v);h,hp,hc,hcp=hdata(a);Q=1+b*hc;w=np.sqrt(1+(bs*h)**2)
    g=np.stack([1+bs**2*(h*h+hp*hp),bs*hp*Q,Q**2],axis=-1)
    E=1/(Q*w);F=-bs*hp/(Q*w*w);G=-bss*h/w**3+(bs*hp)**2/(Q*w**3)
    k=np.stack([(E+G-np.hypot(E-G,2*F))/2,(E+G+np.hypot(E-G,2*F))/2],axis=-1)
    return g,k
def path(p,phase,orientation):
    # True embedded paths in the entire support collar; minimize an explicit smooth angular graph profile.
    x,w,u=quadrature(18);S=np.stack([np.sin(j*np.pi*x) for j in range(1,8)],axis=1);dS=np.stack([j*np.pi*np.cos(j*np.pi*x)/C for j in range(1,8)],axis=1)
    def eval(q):
        a=x*phase+S@q-orientation;ap=phase/C+dS@q;g,k=collar(p,x,a)
        return np.sum(w*np.sqrt(g[:,0]+2*g[:,1]*ap+g[:,2]*ap*ap))
    sol=minimize(eval,np.zeros(7),method='BFGS',tol=1e-11)
    b,bs,bss=profile(p,x);lower=np.sum(w*np.sqrt(1+(bs*(1-ETA))**2))
    return dict(trial_path_upper=float(eval(sol.x)),all_paths_axial_lower=float(lower),angular_sine_coefficients=sol.x.tolist())
def far(x):
    v=x[ConvexHull(x).vertices];return float(np.sqrt(max(distance.cdist(v[i:i+320],v,'sqeuclidean').max() for i in range(0,len(v),320))))
def scan(t,s,u,mode):
    q,n=read(t,s,u,mode);x=q[:,0];T=q[:,1:3];g=T@T.transpose(0,2,1);h=-np.einsum('ni,nji->nj',n,q[:,3:]);k=np.linalg.eigvals(np.linalg.solve(g,np.stack([h[:,0],h[:,1],h[:,1],h[:,2]],axis=-1).reshape(-1,2,2))).real
    r=.991;B=[]
    for sign in (-1,1):
        ds=cKDTree(x).query(x+sign*r*n)[0];B.append(float(ds.min()-r))
    do=cKDTree(x-r*n).query(x+r*n)[0];B.append(float(do.min()-2*r))
    verts=[x]
    for side in (-1,1):verts.append(f.polar(t,side,np.zeros((1,2)))[0][:,0])
    return q,g,dict(k=[float(k.min()),float(k.max())],ball_clearances=B,diameter=far(np.vstack(verts)) if t in (0,1) else None,rank=float(np.linalg.det(g).min()))
def main():
    start=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    s=np.unique(np.r_[np.linspace(-f.POLE+.016,f.POLE-.016,141),[x+C*v for x in START for v in np.unique(np.r_[np.linspace(0,1,59),BR])]])
    u=(np.arange(103)+.39)*2*np.pi/103;ss,uu=np.meshgrid(s,u,indexing='ij');s=ss.ravel();u=uu.ravel();ts=np.linspace(0,1,17)
    results={}
    rs=np.array([-6.13,-1.33,.27,3.13,7.53,8.07]);ru=np.array([.13,.51,1.24,2.32,3.71,4.59]);d=1e-5
    check=[]
    for t in (0.,.39,1.):
        base=read(t,rs,ru)[0]
        for v,maps in ((0,((0,1),(1,3),(2,4))),(1,((0,2),(1,4),(2,5)))):
            plus=read(t,rs+(v==0)*d,ru+(v==1)*d)[0];minus=read(t,rs-(v==0)*d,ru-(v==1)*d)[0]
            for i,j in maps:check.append(np.max(abs((plus[:,i]-minus[:,i])/(2*d)-base[:,j])))
    assert max(check)<2e-7,max(check)
    print('THREE_SUPPORT_COLLAR_TRUE_JET_FD',max(check),flush=True)
    for mode in ('transfer','spin'):
        W=[];rows=[];areas=[];ps=[];paths=[]
        for t in ts:
            q,g,row=scan(float(t),s,u,mode);pp=state(float(t)) if mode=='transfer' else np.array([.60,0.,0.])
            av=np.array([area_k(p) for p in pp]);areas.append(av.sum(0));ps.append(pp);row['t']=float(t)
            if t in (0,1) or t==.5:paths.append([float(t),path(pp[0],f.INITIAL+t*f.ANG,.21+(.5*np.pi*t if mode=='spin' else 0))])
            W.append(q);rows.append(row)
        ar=np.asarray(areas);p=np.asarray(ps);W=np.stack(W);G=W[:,:,1:3]@W[:,:,1:3].transpose(0,1,3,2);M=(G[0]+G[-1])/2;cc=np.linalg.inv(np.linalg.cholesky(M));gg=cc[None]@G@cc.transpose(0,2,1)[None];ee=np.linalg.eigvalsh(gg)
        for i,row in enumerate(rows):row['relative_common_error']=float(np.max(abs(ee[i]-1)))
        results[mode]=dict(states=rows,three_amplitude_extents=[float(p.min()),float(p.max())],peak_relative=float(np.max(abs(ee-1))),
            endpoint_p=list(map(list,p[[0,-1]])),area_gauss_variation=np.ptp(ar,axis=0).tolist(),central_paths=paths)
        # Save independently usable nine full fields on every third registered longitude and latitude plus every scientific time in the archive.
        np.savez_compressed(out/('complete-three-nonround-collars-'+mode+'.npz'),six=W[::2,::3],material_s=s[::3],material_u=u[::3],fixed_metric=M[::3],time=ts[::2],all_parameters=p,all_times=ts)
    rec=dict(runtime=time.monotonic()-start,results=results,scope='Full true six-jet sphere at each measured time. Area and Gaussian-curvature variation, curvature, reach prerequisites and every reported path are independently priced. A matching trial path does not prove distance equality or complete common metric.')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    for mode,q in results.items():print('THREE_NONROUND_COLLAR_FULL',mode,json.dumps(q),flush=True)
if __name__=='__main__':main()
