"""Vary a whole positive meridian segment, preserving its polar cap and actual endpoint jets."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import r940_change_a_full_waist_profile_to_test_the_fifth_condition_while_the_closed_mode_and_cubic_remain_on_each_new_metric as design

s=design.s
high=design.high


class CompositeRadius:
    def __init__(self,o,old,num):
        self.o=o;self.old=old;self.n=num
    def __call__(self,z):
        a=np.asarray(z);y=np.atleast_1d(a).ravel()
        lower=y<=self.o.source_rim
        ans=np.empty_like(y,dtype=float)
        if np.any(lower):
            ans[lower]=self.old(y[lower])
        if np.any(~lower):
            zz=y[~lower];scale=self.o.right-self.o.source_rim
            t=(zz-self.o.source_rim)/scale
            P=np.polynomial.polynomial
            B=P.polyval(t,P.polyder(self.o.poly,m=self.n))
            ans[~lower]=self.o.cap(zz)[self.n]+self.o.bulge*scale**(2-self.n)*B
        return ans.reshape(a.shape)


class Surface(s.Closed):
    def __init__(self,x,delta,tau,aspect,bulge,skew):
        super().__init__(x,delta,tau,aspect)
        self.source_rim=self.right
        self.right=self.center+.68*self.H
        self.bulge=bulge
        # [4t(1-t)]^3/12 times the meridional tilt 1+skew*(2t-1).
        self.poly=np.polynomial.polynomial.polymul(np.array([0,0,0,1,-3,3,-1])*64/12,[1-skew,2*skew])
        self.join=CompositeRadius(self,self.join,0)
        self.join_first=CompositeRadius(self,self.join_first,1)
        self.join_second=CompositeRadius(self,self.join_second,2)

    def collar_for(self,n):
        if n in self.shots:
            return self.shots[n]
        wa=self.waist_solution(self.left,n);sol=[]
        for a,b in [(self.left,self.source_rim),(self.source_rim,self.right)]:
            def field(z,Y):
                R=float(self.join(z));d=float(self.join_first(z))
                du=((1-n*n)*d*Y[0]-n*n*Y[1])/R
                return (du,-d*du)
            seg=solve_ivp(field,(a,b),wa,method='DOP853',rtol=4e-12,atol=4e-14,
                          dense_output=True,max_step=(b-a)/10)
            if not seg.success:
                raise ValueError(seg.message)
            sol.append(seg.sol);wa=seg.y[:,-1]
        def value(z):
            original=np.asarray(z);q=np.atleast_1d(original).ravel()
            y=np.empty((2,len(q)));i=q<=self.source_rim
            if np.any(i):y[:,i]=sol[0](q[i])
            if np.any(~i):y[:,~i]=sol[1](q[~i])
            return y.reshape((2,)+original.shape)
        self.shots[n]=SimpleNamespace(sol=value,y=wa[:,None])
        return self.shots[n]

    def material_partition(self,cells):
        zw=np.linspace(0,self.left,cells[0]+1)
        zj=np.linspace(self.left,self.source_rim,cells[1]+1)
        zh=np.linspace(self.source_rim,self.right,cells[2]+1)
        t=np.linspace(self.tb,0,cells[3]+1)
        zc=self.center+self.H*(1-t*t)/(1+t*t)
        z=np.r_[zw,zj[1:],zh[1:],zc[1:]]
        y=(z/self.top)**2;y[0]=0.;y[-1]=1.
        return y,(np.array([0.,self.left,self.source_rim,self.right,self.top])/self.top)**2


def select(tau,lam,bulge,skew,width):
    def obj(x):return Surface(x,width,tau,lam,bulge,skew)
    def gap(x):return obj(x).mismatch(2)
    grid=[.11,.22,.34,.46,.61,.82,1.11,1.40]
    a=grid[0];fa=gap(a)
    for b in grid[1:]:
        fb=gap(b)
        if fa*fb<=0:
            x=brentq(gap,a,b,xtol=8e-13);o=obj(x);o.anchor()
            return o
        a,fa=b,fb
    raise ValueError('The second harmonic did not close on the selected physical family')


def cubic(o,order):
    # Split the original negative-to-positive seam and the entire added
    # intermediate cap at their true interface in every integration.
    fixed=high.FixedFields(o)
    qcuts=np.arcsin(np.array([0.,o.left,o.source_rim,o.right,o.top])/o.top)
    q,w=s.nodes(-1.,1.,order);parts=[];fields={}
    for i,(lo,hi) in enumerate(zip(qcuts,qcuts[1:])):
        zq=(lo+hi)/2+(hi-lo)*q/2;W=w*(hi-lo)/2
        states=fixed.data(zq);az=2*np.pi*np.arange(24)/24
        Ts=[high.tangent_sum(m,az) for m in states]
        f=high.rhs(Ts,3,2,az);A,B,C=f.T
        z,dz,r,p,d,rq,E=high.base.grid(o,zq)
        u,h=states[0][2][:,0],states[0][2][:,2]
        v=np.c_[u*A/(r*dz),u*d*B*dz/r**2,2*(u*p+h)*C/r**2]
        parts.append(W@v)
        fields[str(i)]=np.column_stack((zq,W,v,f,states[0][2],states[1][0],states[1][4]))
    return float(np.sum(parts)),np.asarray(parts).tolist(),fields


def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    raw=[];results=[];cache={}
    def save():
        (out/'continuation.json').write_text(json.dumps(dict(raw=raw,designs=results),indent=2)+'\n')
    def one(tau,lam,bulge,skew):
        key=(float(tau),lam,bulge,skew)
        if key in cache:return cache[key]
        o=select(*key,cfg['width'])
        c,p,field=cubic(o,cfg['cubic_order'])
        D,K=s.geometry(o);name=f'pole-to-pole-period-{len(raw)}.npz'
        np.savez_compressed(out/name,**field)
        meta=dict(tau=tau,aspect=lam,bulge=bulge,skew=skew,seam=o.x,cubic=c,parts=p,D=D,K=K,
                  margin=1/K-D/10,mode2=o.mismatch(2),field=name)
        cache[key]=o,meta;raw.append(meta);save()
        print('INTERMEDIATE_CAP_CUBIC',json.dumps(meta),flush=True)
        return cache[key]
    for lam,bulge,skew,pred in cfg['designs']:
        try:
            # Search adaptively outward from the continued waist-radius estimate.
            ts=[];bracket=None
            for shift in cfg['tau_offsets']:
                ts.append(max(.77,pred+shift))
                o,trial=one(ts[-1],lam,bulge,skew)
                sorted_t=sorted(set(ts))
                for a,b in zip(sorted_t,sorted_t[1:]):
                    if cache[(a,lam,bulge,skew)][1]['cubic']*cache[(b,lam,bulge,skew)][1]['cubic']<=0:
                        bracket=(a,b);break
                if bracket:break
            if bracket is None:
                results.append(dict(aspect=lam,bulge=bulge,skew=skew,reason='no cubic bracket'));save()
                continue
            root=brentq(lambda t:one(t,lam,bulge,skew)[1]['cubic'],*bracket,xtol=7e-10)
            o,meta=one(root,lam,bulge,skew)
            r=dict(reference=meta,modes={str(n):o.mismatch(n) for n in (4,6,8)},levels=[]);results.append(r);save()
            i=len(results)
            for k,cells in enumerate(cfg['levels']):
                r['levels'].append(design.fifth(o,cells,cfg['held_order'],out,10*i+k));save()
            print('NEW_THREE_PERIOD_CAP_DESIGN',json.dumps(dict(tau=o.tau,aspect=lam,bulge=bulge,skew=skew,
                  seam=o.x,margin=meta['margin'],cubic=r['levels'][-1]['cubic'],fifth=[v['fifth'] for v in r['levels']],
                  fine=r['levels'][-1]['fields'])),flush=True)
        except (ArithmeticError,ValueError,FloatingPointError) as error:
            results.append(dict(aspect=lam,bulge=bulge,skew=skew,error=str(error)));save()
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
