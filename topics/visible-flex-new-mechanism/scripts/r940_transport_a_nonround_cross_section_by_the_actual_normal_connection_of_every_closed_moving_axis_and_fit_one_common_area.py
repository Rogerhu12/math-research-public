"""Price periodic cross sections transported by the true normal connection on the two registered spatial axis families."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
import axis
import asym
import support as S
import scalar_graph as g
import anchored as an
from sections import local,signed_witness
from signed import direction
T=2*np.pi
class Transport(asym.Asymmetric):
    def __init__(self,body,m,j,l,pump,theta0):
        self.__dict__.update(body.__dict__)
        self.m=m;self.j=j;self.l=l;self.pump=pump;self.theta0=theta0
        u=np.arange(768)*T/768;integral=body.coeff.antiderivative()
        self.nu=float((integral(T)[3]-integral(0.)[3])/T)
        psi=integral(u)[:,3]-integral(0.)[3]-self.nu*u
        self.psi=g.curve(psi);self.psiu=self.psi.derivative()
    def boundary(self,u,z,sn,cs):
        if isinstance(u,g.J):
            psi=g.W.compose(self.psi,u);dp=g.W.compose(self.psiu,u)
        else:
            psi=self.psi(u%T);dp=self.psiu(u%T)
        freq=self.m;f=self.j*u+freq*psi+self.theta0;df=self.j+freq*dp;d=self.l*u+.43;A=1-self.pump;B=self.pump
        x=A*cs(f)+B*cs(f+d);y=-A*sn(f)-B*sn(f+d)
        xu=-A*sn(f)*df-B*sn(f+d)*(df+self.l)
        yu=-A*cs(f)*df-B*cs(f+d)*(df+self.l)
        return [(x,y,xu,yu,freq)],(0,0,0,0)
    def solve(self,z,target):
        fn=self.support(z,73,47);hi=.92/(self.m**2-1)
        lo=0
        for x in np.linspace(hi/12,hi,12):
            try:v=fn(x)
            except ValueError:
                # Positive projection and radius of curvature are both checked at every bracket.
                break
            if v>=target:return brentq(lambda q:fn(q)-target,lo,x,xtol=1e-13)
            lo=x
        raise ValueError('no regular common area root in the stated amplitude interval')
def packed(ob):return ob.actual[:,[0,0,1],[0,1,1]]
def full(g):return max(float(direction(a,b)[0].max()) for i,a in enumerate(g) for b in g[:i])
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    o=json.loads((Path('previous')/'released-spatial-axes-and-both-true-periods.json').read_text())
    p=np.array(o['p']);R=o['R'];target=o['area_target'];v0,v1=o['previous_pitch'];rr=o['phases'];t=np.array([d['t'] for d in rr]);zs=PchipInterpolator(t,[d['z'] for d in rr],axis=0);C=PchipInterpolator(t,[d['c'] for d in rr],axis=0)
    def source(t,released):return axis.Axis(p,R,(1-t)*v0+t*v1).build(C(t) if released else np.zeros(12))
    rep=dict(p=p.tolist(),radius=R,target=target,profiles=[],held=[],holonomy=[])
    save=lambda:(out/'normal-connection-transported-physical-sections.json').write_text(json.dumps(rep,indent=1))
    us,xs=S.grid(21,31,.23);u43,x43=S.grid(43,55,.31)
    def fit_body(src,spec):return Transport(src,*spec)
    for released in (False,True):
        bases=[source(tt,released) for tt in t]
        dense=[source(a,released) for a in np.linspace(0,1,41)]
        nu=np.array([(b.coeff.antiderivative()(T)[3]-b.coeff.antiderivative()(0.)[3])/T for b in dense])
        row=dict(released=released,values=nu.tolist(),closest={str(m):[int(np.rint((m*nu).min()/2+(m*nu).max()/2)),float(np.max(abs(m*nu-np.rint((m*nu).min()/2+(m*nu).max()/2))))] for m in (2,3,4,5)})
        rep['holonomy'].append(row);print('actual normal holonomy /2pi',released,float(nu.min()),float(nu.max()),row['closest'],flush=True)
        saved=[]
        for m in (2,3,4):
            j=row['closest'][str(m)][0]
            for l in (-1,1):
                for pump in (.18,.45):
                    for theta0 in (.0,1.45):
                        spec=(m,j,l,pump,theta0);gs=[];Ds=[];amps=[];ma=[];cur=[];area=[];G0=None
                        for ti,b0 in zip(t,bases):
                            try:
                                b=fit_body(b0,spec);z=zs(ti);a=b.solve(z,target);W,G,ge=S.actual(b,z,a,us,xs)
                                Ds.append(ge['D']);amps.append(a);gs.append(G);cur.append(ge['focal']/ge['r'])
                                if ti in (0.,1.):ma.append(W[...,0,:].reshape(-1,3))
                                area.append(abs(b.support(z,131,97)(a)-target))
                            except (ValueError,FloatingPointError) as e:break
                        if len(gs)<len(t):
                            rep['profiles'].append(dict(released=released,spec=spec,regular_samples=len(gs)));continue
                        r=Ds[0]/10;focal=max(cur)*r;marks=min(signed_witness(*ma,sg)['lower'] for sg in (1,-1))/Ds[0]
                        d=dict(released=released,spec=spec,amplitude=[min(amps),max(amps)],raw=full(gs),focal=focal,marked=marks,D0=Ds[0],D1=Ds[-1],area_error=max(area));rep['profiles'].append(d)
                        merit=d['raw']+12*max(0,focal-.985)+8*max(0,.309-marks)
                        saved.append((merit,spec,d))
        save()
        print('transport fully regular candidates',released,len(saved),'of 24',flush=True)
        for ir,(_,spec,cheap) in enumerate(sorted(saved,key=lambda a:a[0])[:3]):
            g=[];can=[];stats=[];dd=[];aa=[];end=[];mark=[];cov=[]
            ts=np.linspace(0,1,25)
            u,x=S.grid(73,89,.33);uy,vy=np.meshgrid((np.arange(23)+.29)/23,(np.arange(29)+.21)/29,indexing='ij');yy=np.stack([uy.ravel(),vy.ravel()],-1);r=None
            for i,ti in enumerate(ts):
                b=fit_body(source(ti,released),spec);z=zs(ti);a=b.solve(z,target);w,G,geo=S.actual(b,z,a,u,x,r)
                if i==0:r=geo['r']
                eps=1e-5;fn=b.support(z,131,97);slope=(fn(a+eps)-fn(a-eps))/(2*eps)
                geo['area_excess_error']=abs(fn(a)-target);geo['root_derivative']=slope
                g.append(G);stats.append(geo);aa.append(a)
                if i%3==0:
                    regular=b.six(*S.grid(47,57),z,a);ob=an.ActualDensity(regular,lambda q:(b.six(T*q[:,0],T*q[:,1],z,a),None),yy)
                    can.append(packed(ob));cov.append(axis.inv2(ob.chart.P.H))
                    if i in (0,24):mark.append(ob.W[:,0,:])
                if i in (0,24):end.append(w[::2,::2,0,:].reshape(-1,3));np.savez_compressed(out/f'parallel-shape-{int(released)}-{ir}-{i}.npz',W=w,G=G,z=z,a=a,spec=spec,t=ti)
            d=dict(released=released,spec=spec,amplitudes=aa,raw=full(g),canonical=full(can),period=np.ptp(cov,axis=0).tolist(),focal=max(q['focal'] for q in stats),ball=min(q['ball'] for q in stats),area_error=max(q['area_excess_error'] for q in stats),root_min=min(q['root_derivative'] for q in stats),D0=stats[0]['D'],D1=stats[-1]['D'],marked=min(signed_witness(*end,k)['lower'] for k in (1,-1))/stats[0]['D'],canonical_marked=min(signed_witness(*mark,k)['lower'] for k in (1,-1))/stats[0]['D'],phases=stats)
            rep['held'].append(d);save();print('full transported stiff and soft checks',{k:v for k,v in d.items() if k not in ('phases','amplitudes')},'amp',min(aa),max(aa),flush=True)
    save()
if __name__=='__main__':main()
