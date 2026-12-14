import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
from itertools import chain

def loadfield(path):
    with np.load(path,allow_pickle=False) as p:
        return dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p['y']


import ctypes,subprocess
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
R=.29866
source=r'''
#include <vector>
#include <algorithm>
#include <cmath>
extern "C" void scan(int n,int m,const int* width,const double *angle,
                     const double *length,double *out){
    const int N=n*m;
    std::vector<double> b(N);
    std::vector<int> arg(N);
    double left=0.,right=.01;
    int s=-1,t=-1;
    for(int turn=0;turn<22;turn++){
        double d=turn?.5*(left+right):0.;
        double gap=0.;int u=-1,v=-1;
        for(int i=0;i<n;i++)for(int k=0;k<m;k++){
           int pos=i*m+k;
           if(i+width[k]>=n)break;
           double penalty=length[pos]>2*d?std::asin(2*d/length[pos]):10.;
           b[pos]=angle[pos]-penalty;arg[pos]=pos;
           auto merge=[&](int j){
              if(b[j]>b[pos]){b[pos]=b[j];arg[pos]=arg[j];}
           };
           if(i)merge(pos-m);
           if(k)merge(pos-1);
           if(k+1<m && i>=width[k+1]-width[k])merge(pos-(width[k+1]-width[k])*m+1);
           double e=b[pos]-angle[pos]-penalty;
           if(e>gap){gap=e;u=arg[pos];v=pos;}
        }
        if(gap>0.){
            left=d;s=u;t=v;
        }else {
            right=d;
            if(!turn)break;
        }
    }
    out[0]=left;out[1]=s;out[2]=t;
}
'''
def cumsum(t,f):return cumulative_trapezoid(f,t,initial=0.)

def prep(F,axis):
    # Each jet is at one mirror and the material angle has the usual
    # increasing direction, including at the second meridian.
    x,u,v,a,b,c=F
    n=np.cross(u,v,axis=0);n/=np.sqrt(dot(n,n))
    K=(dot(n,a)*dot(n,c)-dot(n,b)**2)/(dot(u,u)*dot(v,v)-dot(u,v)**2)
    if axis==0:j,l=0,1;d,e=v,c
    else:j,l=axis-1,2;d,e=u,a
    pos=x[j]+1j*x[l];speed=np.hypot(d[j],d[l])
    curvature=(d[j]*e[l]-d[l]*e[j])/speed**3
    return pos,speed,curvature,K,np.unwrap(np.angle(d[j]+1j*d[l]))


from scipy.optimize import isotonic_regression
from scipy.interpolate import BSpline
L=1.534398

def run(setup,grid,plan,base,repairs,w,az,steps):
    D=Domain(setup,setup.sites[:3],az,1)
    V=basis(D,grid,False)
    labels=D.N.phi
    mult=D.N.C
    Y=V.X+V.apply(base[-1])+basis(D,w[0],False).apply(w[1])
    n=960
    h=L/n
    x=np.linspace(0.,L,n+1)
    profiles={};summary={}
    probes=np.array([0.,.01,.02,.03,.035,.04,.045,.05,.06,.08,.12,.2,.4,.6,.8,1.,1.4,1.5,1.55,np.pi/2])
    for floor in [.00005,.005,.03,.08]:
        profiles[floor]=[]
    for i,(k,t,F,Z) in enumerate(whole(D,grid,plan,base,repairs,steps)):
        pos,speed,curve,K,ang=prep(F[:,:,0,:],0)
        arc=cumsum(labels,mult*speed)
        u=arc*L/arc[-1]
        trans=np.interp(probes,labels,K/np.where(abs(curve)>1.e-10,curve,np.nan))
        alpha=np.interp(x,u,ang-np.pi/2)
        alpha[0]=0.;alpha[-1]=np.pi/2
        if i in [0,4,76,120,142,168,178,192,248,280,284]:
            report("OLD",time=k+t,lo=float(curve.min()),hi=float(curve.max()),
               length=float(arc[-1]),bend=np.round(np.interp(probes,labels,curve),6).tolist(),
               transverse=np.round(trans,5).tolist())
        for floor,vals in profiles.items():
            a=isotonic_regression(alpha-floor*x).x
            a=floor*x+np.clip(a,0.,np.pi/2-floor*L)
            # Enforce both bounds by a common tilt towards the circle.
            top=np.max(np.diff(a))/h
            rate=1./.298675
            if top>rate:
                step=(top-rate)/(top-np.pi/2/L)
                a=(1.-step)*a+step*x*np.pi/2/L
            assert abs(a[0])<1.e-14 and abs(a[-1]-np.pi/2)<1.e-14
            vals.append((a,arc[-1],pos.real[0],pos.imag[-1],np.interp(x,u,pos.real),np.interp(x,u,pos.imag)))
    assert i==284
    out={}
    for floor,vals in profiles.items():
        a=np.array([z[0] for z in vals])
        a[-1]=.5*(a[-1]+np.pi/2-a[-1,::-1])
        coeff=np.concatenate([-a[:,1:2],a,np.pi-a[:,-2:-1]],axis=1)
        spline=BSpline((np.arange(n+7)-3)*h,coeff,3,axis=1)
        assert np.max(abs(spline([0.,L])-np.array([0.,np.pi/2])))<1.e-13
        m=n*12
        z=np.linspace(0.,L,m+1)
        C=spline(z)
        U=cumulative_trapezoid(np.sin(C),z,initial=0.)
        V=cumulative_trapezoid(np.cos(C),z,initial=0.)
        X=U[:,-1,None]-U[:,::12];Y=V[:,::12]
        E=np.hypot(X-np.stack([v[-2] for v in vals]),Y-np.stack([v[-1] for v in vals]))
        gap=X[0,0]-Y[0,-1]
        dX=X[:,0]-np.array([v[2] for v in vals])
        dY=Y[:,-1]-np.array([v[3] for v in vals])
        curvature=np.diff(a,axis=1)/h
        report("NEW",minimum=floor,interval=[float(curvature.min()),float(curvature.max())],
               gap=float(gap),initial=[float(X[0,0]),float(Y[0,-1])],peak=float(E.max()),
               where=np.unravel_index(E.argmax(),E.shape)[0].item(),first=float(E[0].max()),
               middle=float(E[-1].max()),axis=float(max(abs(dX).max(),abs(dY).max())))
        out['p%d'%round(floor*1.e6)]=a
    np.savez("positive-waist.npz",**out)
    report('HASH',sha=hashlib.sha256(Path("positive-waist.npz").read_bytes()).hexdigest(),
           seconds=time.monotonic()-start)
def walk():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af)
    plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    az,n,steps=map(int,sys.argv[6:9])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
    base=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
   
    repairs=restore()
    report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
           total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
    assert len(setup.sites)==103 and az%240==0
   
   


    w=loadfield('target-surface.npz')
    run(setup,grid,plan,base,repairs,w,az,steps)
if __name__=='__main__':walk()
