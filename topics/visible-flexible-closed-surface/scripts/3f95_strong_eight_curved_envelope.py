"""Eight phase-balanced packets on a shaped C3 envelope; honest native six-jet observer."""
from pathlib import Path
import hashlib,json,argparse,types
import numpy as np
from scipy.interpolate import BSpline
HERE=Path(__file__).resolve().parent
SOURCE=HERE/'3f95_strong_packet_physical_seed.py'
PHASES=np.array([0,23,-20,43])*np.pi/40
ENVELOPE=np.array([.025,.039,.114,.158,.264,.147,.160])
def build():
    text=SOURCE.read_text()
    if hashlib.sha256(text.encode()).hexdigest()!='391960258c8ba130031f325af3ae610e7a11c4ce49cc977decbbc0cd0929a070':raise ValueError('exact six-jet parent')
    for old,new,count in [
        ('for j in range(3)','for j in range(4)',2),
        ('2*np.pi*np.arange(3)/3','PHASES',1),
        ('np.tile(weights,3)/3','np.tile(weights,4)/4',1),
        ('np.tile(q,3)','np.tile(q,4)',1),
        ('np.minimum(np.abs(y)/WIDTH,3)','np.minimum(np.abs(y)/WIDTH,4)',1),
        ('np.minimum(np.floor(loc).astype(int),2)','np.minimum(np.floor(loc).astype(int),3)',1),
        ('2*np.pi*num/3','PHASES[num]',1),
        ('ys>-3*WIDTH','ys>-4*WIDTH',1),('ys<3*WIDTH','ys<4*WIDTH',1),('gamma[:,0]=-3*WIDTH','gamma[:,0]=-4*WIDTH',1)]:
        if text.count(old)!=count:raise ValueError(('native constructor',old,text.count(old)))
        text=text.replace(old,new)
    mod=types.ModuleType('native_eight');mod.__dict__['PHASES']=PHASES
    exec(compile(text,str(SOURCE),'exec'),mod.__dict__)
    bare=mod._taper
    knot=np.r_[np.zeros(8),np.arange(1,8)/8,np.ones(8)]
    B=BSpline(knot,np.r_[np.zeros(4),ENVELOPE,np.zeros(4)],7)
    def taper(x):
        raw=bare(x);s=(abs(x)-mod.FLAT)/mod.LENGTH
        use=(s>0)&(s<1)
        for j in range(4):
            raw[j,use]+=B(s[use],j)/mod.LENGTH**j*(np.sign(x[use]) if j%2 else 1)
        return raw
    mod._taper=taper
    return mod
def observe(o):
    s=build();x=np.unique(np.r_[np.linspace(s.FLAT,s.END,o.x),s.FLAT+(s.END-s.FLAT)*np.r_[.04,.46,.54,.96,np.arange(9)/8],0])
    y=np.unique(np.r_[s.Y_KNOTS,np.linspace(-4*s.WIDTH,4*s.WIDTH,o.y)])
    # Preserve one registered time target at all requested observation resolutions.
    g=s.frozen_metric(x,y,12);K=err=nx=ny=height=0.;where=None;det=1.
    phases=np.unique(np.r_[s.FROZEN_PHASES,np.pi*(np.arange(o.times)+.37)/o.times,np.pi])
    for t,js in zip(phases,s.iter_phases(x,y,phases,12)):
        p,v,u,a,b,c=js;h=s.first_form(js);d=h-g;e0,f0,g0=np.moveaxis(g,-1,0);k=f0/e0;z=g0-f0*k
        E,F,G=np.moveaxis(d,-1,0)
        xx=E/e0;xy=(F-k*E)/np.sqrt(z*e0);yy=(G-2*k*F+k*k*E)/z
        peak=(abs(xx+yy)+np.hypot(xx-yy,2*xy))/2
        if np.max(peak)>err:
            err=float(np.max(peak));i,j=np.unravel_index(np.argmax(peak),peak.shape);where=[float(x[i]),float(y[j]),float(t)]
        N=np.cross(v,u);den=np.linalg.norm(N,axis=-1);n=N/den[...,None]
        dot=lambda x:np.einsum('ijk,ijk->ij',x,n)
        ae,af,ag=dot(a),dot(b),dot(c);e,f,gg=np.moveaxis(h,-1,0)
        hh=(ae*gg+ag*e-2*f*af)/(2*den**2);ga=(ae*ag-af**2)/den**2
        K=max(K,float(np.max(abs(hh)+np.sqrt(np.maximum(0,hh**2-ga)))))
        nx=max(nx,float(abs(n[...,0]).max()));ny=max(ny,float(abs(n[...,1]).max()))
        height=max(height,float(abs(p[...,2]).max()));det=min(det,float(N[...,2].min()))
    return dict(x=len(x),y=len(y),phases=len(phases),peak=err,where=where,normal=[nx,ny],K=K,min_projection=det,height=height,phase_rational_pi=[0,'23/40','-1/2','43/40'],envelope=ENVELOPE.tolist(),scope='native position, sampled, new complete target mean on 48 true phases')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--x',type=int,default=39);p.add_argument('--y',type=int,default=117);p.add_argument('--times',type=int,default=19)
    print(json.dumps(observe(p.parse_args())))

