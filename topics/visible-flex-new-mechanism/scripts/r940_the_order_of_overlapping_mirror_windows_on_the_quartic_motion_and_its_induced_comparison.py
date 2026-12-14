"""Ordered pairs of possibly overlapping mirror windows for the eleven
physical fields and the fixed realized comparison. Floating diagnostics
with a separate angular-distance test on each recovered witness.
"""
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
def compile_scan():
    Path('order.cc').write_text(source)
    subprocess.run(['g++','-O3','-std=c++17','-fPIC','-shared','order.cc','-o','order.so'],check=True)
    fn=ctypes.CDLL('./order.so').scan
    fn.argtypes=[ctypes.c_int,ctypes.c_int]+[ctypes.c_void_p]*4
    fn.restype=None
    return fn

def cumsum(t,f):
    return cumulative_trapezoid(f,t,initial=0.)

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

class Gate:
    def __init__(self,axis,labels,metric,mult,count):
        self.labels=labels
        self.axis=axis
        y,s,k,K,d=prep(metric,axis)
        arc=self.arc=cumsum(labels,s*mult)
        self.total=arc[-1]
        t=self.t=np.linspace(0.,arc[-1],count+1)
        step=t[1]
        self.width=np.unique(np.rint(np.geomspace(.008,.46,42)/step)).astype(np.int32)
        assert self.width[0]>0 and self.width[-1]*step<.5*np.pi*R
        self.a=np.minimum(len(t)-1-self.width,np.arange(len(t))[:,None])
        self.b=self.a+self.width
        self.K=K;self.k=k;self.mult=mult
        self.lower=np.where((K!=0.)&(k>0.),R*abs(K),-1./R)
        self.upper=np.where((K!=0.)&(k<0.),-R*abs(K),1./R)
        self.ref=[]
        for w in (self.lower,self.upper):
            ang=cumsum(arc,w)
            pos=cumsum(arc,np.exp(1j*ang))
            self.ref.append(self.measure(pos,ang)[0])

    def measure(self,pos,ang):
        x=CubicSpline(self.arc,pos)(self.t)
        y=CubicSpline(self.arc,ang)(self.t)
        z=x[self.b]-x[self.a]
        p=y[(self.a+self.b)//2]
        phase=p+np.angle(z*np.exp(-1j*p))
        return phase,np.ascontiguousarray(abs(z))

    def solve(self,F):
        pos,s,k,K,d=prep(F,self.axis)
        a,r=self.measure(pos,d)
        lower,upper=self.ref
        worst=0.;record=None;sample=0.
        for mode,W in enumerate((a-lower,upper-a)):
            W=np.ascontiguousarray(W)
            q=np.zeros(3)
            scan(len(self.t),len(self.width),self.width.ctypes.data,W.ctypes.data,r.ctypes.data,q.ctypes.data)
            if q[1]<0:continue
            i,j=map(int,q[1:])
            sample=max(sample,q[0])
            def gap(p):return p.flat[j]-p.flat[i]
            low,up,actual=map(gap,(lower,upper,a))
            left,right=r.flat[i],r.flat[j]
            center=(low+up)/2.
            distance=max(0.,abs(np.angle(np.exp(1j*(actual-center))))-.5*(up-low))
            if distance>=np.pi/2+np.arcsin(min(left,right)/max(left,right)):
                delta=min(left,right)/2
            else:
                delta=.5*left*right*np.sin(distance)/np.hypot(left+right*np.cos(distance),right*np.sin(distance))
            if delta<=worst:continue
            windows=[self.a.flat[i],self.b.flat[i],self.a.flat[j],self.b.flat[j]]
            assert windows[0]<=windows[2] and windows[1]<=windows[3]
            labels=np.interp(self.t[windows],self.arc,self.labels)
            worst=delta
            record=dict(mode=mode,angular=[low,actual,up,distance],lengths=[left,right],
                        labels=labels.tolist(),stations=list(map(int,windows)),estimate=delta)
        miss=np.maximum(self.lower-k,k-self.upper)
        return dict(clock_length=cumsum(self.labels,s*self.mult)[-1],
                    opposite=cumsum(self.arc,(self.k*k<0.).astype(float))[-1],
                    sample=sample,estimate=worst,window=record,
                    curvature_excess=max(0.,miss.max()),worst_label=self.labels[miss.argmax()])

def analyze(setup,grid,plan,base,repairs,w,az,n,count,steps):
    result=[]
    for axes in ((0,),(1,2)):
        if axes[0]==0:D=Domain(setup,setup.sites[:3],az,1)
        else:D=Domain(setup,setup.sites,8,n)
        V=basis(D,grid,False)
        Y=V.X+V.apply(base[-1])+basis(D,w[0],False).apply(w[1])
        def section(axis,X):
            if not axis:return X[:,:,0,:]
            return X[:,:,:,0 if axis==1 else -1]
        gates=[]
        for axis in axes:
            labels=D.N.v if axis else D.N.phi
            mult=D.N.L if axis else D.N.C
            gate=Gate(axis,labels,section(axis,Y),mult,count)
            profile=dict(axis=axis,az=az,rad=n,stations=count,steps=steps,
                         length=gate.total,zeros=labels[:-1][gate.k[1:]*gate.k[:-1]<=0].tolist(),
                         K=[float(gate.K.min()),float(gate.K.max())],trials=[])
            gates.append((gate,profile));result.append(profile)
        for i,(k,t,F,Z) in enumerate(whole(D,grid,plan,base,repairs,steps)):
            for gate,profile in gates:
                item=gate.solve(section(gate.axis,F));item['time']=k+t
                profile['trials'].append(item)
            if i%60==0:report("BASE",axis=axes[0],i=i,seconds=time.monotonic()-start,memory=memory())
        assert i==71*steps
        for gate,profile in gates:
            trials=profile['trials']
            peak=max(trials,key=lambda q:q['estimate'])
            report('WINDOW',axis=gate.axis,count=count,length=gate.total,
                   range=[min(q['clock_length'] for q in trials),max(q['clock_length'] for q in trials)],
                   peak=peak,nonzero=sum(int(q['estimate']>1.e-6) for q in trials),
                   seconds=time.monotonic()-start)
    return result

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
   
   

    global scan
    scan=compile_scan()
    w=loadfield('target-surface.npz')
    result=analyze(setup,grid,plan,base,repairs,w,az,n,2048,1)
    result+=analyze(setup,grid,plan,base,repairs,w,az*2,n*2,4096,steps)
    blob=json.dumps(result,sort_keys=True,default=float).encode()
    Path('windows.json').write_bytes(blob)
    report("SAVE",sha=hashlib.sha256(blob).hexdigest(),seconds=time.monotonic()-start)
if __name__=='__main__':walk()
