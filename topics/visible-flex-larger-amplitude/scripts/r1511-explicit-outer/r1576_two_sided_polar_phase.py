"""Unwrapped two-sided phase and exact frozen-height elimination on wider real collars."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,least_squares
from numpy.polynomial.legendre import leggauss
from r1576_inner_height_buffer import h,K,J,RIM,Window,ivp,basic,regular,audit

OUT=Path('buffer_angle_native')
OUT.mkdir(exist_ok=True)
POT=[p.coef for p in (h,h.deriv(),h.deriv(2))]
GL,GW=leggauss(80)
TAU=.36


class Angles:
    def __init__(self,w):
        self.w=w;self.mid=(w.l+w.u)*.5
        self.b=np.array([w.coeff(t)[0] for t in w.l+(GL+1)*(w.u-w.l)/2])
        self.cache={}
    def project(self,c):
        f=lambda b:(GW@np.exp(self.b@np.r_[b,c]))/2.-1.
        mag=1+sum(np.abs(c));c0=brentq(f,-mag,mag,xtol=2e-14)
        k=np.r_[c0,c];row=(GW*np.exp(self.b@k))@self.b
        derivative=np.vstack([-row[1:]/row[0],np.eye(3)])
        return k,derivative
    def at(self,c):
        w=self.w;key=tuple(c)
        if key in self.cache:return self.cache[key]
        k,der=self.project(c)
        def eq(x,z):
            # Constant angular gauge avoids numeric switching at a=0.
            bb,db=w.coeff(x);vp=k@db
            h0,h1,h2=[np.polynomial.polynomial.polyval(x,v) for v in POT]
            d=1-x*x;b=-x/d+h1/h0;e=-1/d**2-2*x*h1/(d*h0)+h2/h0
            phase=z[:2];si=np.sin(phase);co=np.cos(phase)
            rate=vp*si*co-K*TAU*(e-vp*b)*co**2-si**2/TAU
            dp=vp*(co**2-si**2)+2*(K*TAU*(e-vp*b)-1/TAU)*si*co
            shape=np.outer(si*co+K*TAU*b*co**2,db@der)
            return np.r_[rate,(dp[:,None]*z[2:].reshape(2,3)+shape).ravel()]
        states=[]
        for t,init in [(w.l,w.left),(w.u,w.pole(w.u))]:
            phase=np.arctan2(TAU*init[1::2],init[::2])
            z=ivp(eq,t,self.mid,np.r_[phase,np.zeros(6)],ds=10).y[:,-1]
            states.append(z)
        diff=states[0]-states[1]
        out=(diff[:2],diff[2:].reshape(2,3),k)
        self.cache[key]=out
        return out


def main():
    cen=ivp(basic,0.,.995,RIM,ds=100,dense=True).sol
    pole,_=regular()
    rows=[]
    for l,u in [(.025,.82),(.12,.90),(.22,.94),(.39,.95)]:
        w=Window(l,u,cen,pole);s=Angles(w)
        phase0=s.at([0.,0.,0.])[0]
        n=np.rint(phase0/np.pi)
        for extra in (-1,0,1):
            tgt=np.pi*(n+np.array([0,extra]))
            for seed in ([0.,0.,0.],[-2.3,.85,1.75],[2.4,-1.8,-1.5]):
                opt=least_squares(lambda a:s.at(a)[0]-tgt,seed,jac=lambda a:s.at(a)[1],
                    bounds=(-9.,9.),ftol=3e-12,xtol=3e-12,gtol=3e-12,max_nfev=48)
                ph,jac,v=s.at(opt.x);raw,dj=w.solve(v)
                rec=dict(l=l,u=u,turns=(tgt/np.pi).tolist(),seed=seed,calls=opt.nfev,
                        phase=(ph-tgt).tolist(),coeff=v.tolist(),independent=raw.tolist(),
                        svals=np.linalg.svd(jac,compute_uv=False).tolist(),price=[])
                if max(abs(ph-tgt))<2e-6 and max(abs(raw))<2e-6:
                    rec['price']=[audit(w,v,H) for H in (1.46,1.60)]
                rows.append(rec)
                (OUT/'results.json').write_text(json.dumps(rows,allow_nan=False))
                price=[]
                for z in rec['price']:
                    sets=[p for p in z['finite'] if p['witness']>=.2]
                    price.append(dict(H=z['H'],refCD=z['referenceCD'],support=z['supportOverD'],
                         residual=z['linearGram'],radial=z['maxRadial'],height=z['maxHeight'],
                         bestStrong=min((max(c['minus']['CD'],c['plus']['CD']) for c in sets),default=None),
                         bestC=min(max(c['minus']['CD'],c['plus']['CD']) for c in z['finite'])))
                print('ANGLE_BUFFER '+json.dumps(dict(l=l,u=u,k=extra,seed=seed,calls=opt.nfev,
                         phase=rec['phase'],independent=rec['independent'],
                         coeff=v.tolist(),price=price),allow_nan=False),flush=True)
    print('ALL_ANGLE_BUFFER '+str(len(rows)),flush=True)


if __name__=='__main__':main()
