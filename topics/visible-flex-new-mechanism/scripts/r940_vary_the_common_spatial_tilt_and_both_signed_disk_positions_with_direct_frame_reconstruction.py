"""Variable waist inclination with a common support constraint and two physical lids."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
from scipy import sparse as sp
from scipy.integrate import quad,cumulative_simpson
from scipy.interpolate import CubicSpline
import r940_lift_the_two_positive_winding_mouth_and_its_reverse_side_to_separate_signed_physical_disks_with_a_common_first_ring as disk
import r940_jointly_move_both_poles_and_all_physical_caps_of_the_space_waist_using_cross_diameter_supports as coupled
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import log,solve,norm
Q=np.pi/2
class Source(disk.Source):
    current=.27
    def __init__(self,count=32768):
        self.rb=.345;self.w=.27;self.width=.335;self.lam=2.2
        self.beta=.115*type(self).current;self.incline=.115*type(self).current;self.vend=Q-self.w-.015
        self.r=.2948;self.a1=Q-self.w-self.width
        points=[self.a1,self.a1+.13*self.width,self.a1+.5*self.width,self.a1+.87*self.width,Q-self.w,self.vend]
        def integrate(fun):
            return quad(fun,0,Q,points=sorted(points),epsrel=2e-13,epsabs=2e-13,limit=150)[0]
        I=integrate(lambda x:self.shape(x)[0]*np.sin(x));J=integrate(lambda x:self.shape(x)[0]*np.cos(x))
        self.M=.8845/(I-J);self.major=self.rb+self.M*I;self.minor=self.rb+self.M*J
        a=np.unique(np.r_[np.linspace(0,Q,count+1),points])
        rho=self.rb+self.M*self.shape(a)[0];p=self.slope(a)[0]
        rows=np.stack((-rho*np.sin(a),rho*np.cos(a),rho*p,rho*np.hypot(1,p)),axis=1)
        D=cumulative_simpson(rows,x=a,axis=0,initial=0)
        D[:,0]+=self.major;D[:,2]-=D[-1,2]
        D[0,:2]=self.major,0;D[-1,:2]=0,self.minor
        self.P4=D[-1,-1];self.C=self.P4/Q;self.q=self.beta*self.C
        self.xi=CubicSpline(a,D,axis=0);self.angle=CubicSpline(D[:,-1],a)

def rings(cfg,z):
    Source.current=float(z)
    disk.Source=Source
    return [disk.Rim(dict(s,**{k:v for k,v in cfg.items() if k!='profiles'})) for s in cfg["profiles"]]

def objects(joint):return joint.objs+[v.obj for v in joint.sup]

def extract(joint):
    return [h.Q for h in objects(joint)]+[h.J0 for h in objects(joint)]+[h.rim.X for h in joint.objs]

class Change:
    def __init__(self,cfg,z):
        self.cfg=cfg
        t=np.cos((np.arange(cfg['tilt_nodes'])+.5)*np.pi/cfg['tilt_nodes'])
        self.unit=cfg['tilt_limit'];self.t=t
        self.weights=(-1.)**np.arange(len(t))*np.sqrt(1-t*t)
        self.live=coupled.Joint(rings(cfg,z),cfg)
        self.n=self.live.n
        self.rows=[]
        for v in t:
            q=coupled.Joint(rings(cfg,v*self.unit),cfg)
            self.rows.append(extract(q))
            del q
        self.tables=[np.stack(m).reshape(len(t),-1) for m in zip(*self.rows)]
        self.shapes=[v.shape for v in self.rows[0]]
        del self.rows
    def set(self,z):
        if abs(z)>self.unit:raise ValueError("outside tilt range")
        w=z/self.unit-self.t
        if np.min(abs(w))<1.e-13:
            h=np.zeros(len(w));h[np.argmin(abs(w))]=1.
        else:
            h=self.weights/w;h/=h.sum()
        out=[(h@A).reshape(s) for A,s in zip(self.tables,self.shapes)]
        for i,obj in enumerate(objects(self.live)):
            obj.Q=out[i];obj.J0=out[i+4]
        for i,obj in enumerate(self.live.objs):obj.rim.X=out[i+8]
    def evaluate(self,x,jac=False,info=False):
        z=x[-1];self.set(z)
        if info:
            h=self.live.evaluate(x[:-1],info=True);h['tilt']=float(z)
            return h
        if not jac:return self.live.evaluate(x[:-1])
        f,J=self.live.evaluate(x[:-1],jac=True)
        eps=2.e-6
        left=max(-self.unit,z-eps);right=min(self.unit,z+eps)
        self.set(left);g=self.live.evaluate(x[:-1])
        self.set(right);h=self.live.evaluate(x[:-1]);self.set(z)
        v=(h-g)/(right-left)
        return f,sp.hstack([J,sp.csr_matrix(v[:,None])],format="csr")
    def compare(self,rims,x):
        self.set(x[-1])
        actual=coupled.Joint(rims,self.cfg)
        gap=[float(np.max(abs(a-b))) for a,b in zip(extract(actual),extract(self.live))]
        cost1=self.live.evaluate(x[:-1])
        cost2=actual.evaluate(x[:-1])
        log("DIRECT_FRAME",max_jet=gap,peak_cost_difference=float(np.max(abs(cost1-cost2))),
             actual=actual.evaluate(x[:-1],info=True))
        return np.split(x[:-1],[actual.cut])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    x=None
    logs=[]
    for k,trial in enumerate(cfg['schedule']):
        cfg.update(trial)
        obj=Change(cfg,cfg['tilt_start'] if x is None else x[-1])
        if x is None:
            pair=[np.r_[o.rim.cfg["pole"],np.zeros(o.total-3)] for o in obj.live.objs]
            x=np.r_[pair[0],pair[1],cfg['tilt_start']]
        log("INITIAL",**obj.evaluate(x,info=True))
        x=solve(obj,x,cfg)
        path=dest/f'free-inclination-{k}.npz'
        np.savez_compressed(path,x=x,na=cfg["na"],knots=cfg["knots"])
        sha=hashlib.sha256(path.read_bytes()).hexdigest()
        log("INCLINATION_FILE",stage=k,sha=sha,z=float(x[-1]))
        rr=rings(cfg,x[-1])
        pair=obj.compare(rr,x)
        del obj
        fine=[]
        for r,u in zip(rr,pair):
            row=disk.check(r,r.cfg,u)
            for key in ["spec","focal"]:
                _,v,t,_=row[key]
                cfg["ys"].append(v);cfg["xs"].append(t)
            fine.append(row)
        s=Source()
        ang=np.linspace(0,Q,32769)
        g=s.at(ang,K=cfg['profiles'][0]['start_K'])
        J=s.C
        spare=(s.rb+s.M)*s.w-s.P4*.5
        focus=cfg['R']*.5*(abs(g['k']+g['n'])+np.hypot(g['k']-g['n'],2*g['m']))
        row=dict(stage=k,tilt=float(x[-1]),seat=float(spare),cut=float(focus.max()),C=J,
                north=fine[0],south=fine[1],parts=coupled.measure(rr,pair,cfg),sha=sha)
        logs.append(row)
        (dest/'changed-inclination.json').write_text(json.dumps(logs,indent=2))
        log("BOTH_LIDS",**row)
if __name__=='__main__':main()
