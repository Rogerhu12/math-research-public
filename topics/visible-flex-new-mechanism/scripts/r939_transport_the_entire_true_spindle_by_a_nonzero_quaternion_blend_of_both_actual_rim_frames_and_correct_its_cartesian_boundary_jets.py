"""Transport the actual reference between its two real rim frames with periodic quaternion lifts."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

import r939_preserve_positive_speed_on_every_full_tapered_meridian_by_a_transverse_graph_with_exact_two_end_jets_and_one_scalar_physical_length_root as graph

arc=graph.arc;spec=arc.spec;disk=arc.disk;Jet=disk.Jet
unit=graph.unit


def frame(Y):
    t=unit(Y[1]);n=unit(np.cross(Y[1],Y[2]));e=np.cross(n,t)
    return np.stack((t,e,n),axis=-1)


def lift(R):
    q=Rotation.from_matrix(R).as_quat()
    signs=np.ones(len(q))
    signs[1:]=np.cumprod(np.where(np.sum(q[:-1]*q[1:],axis=1)<0.,-1.,1.))
    q*=signs[:,None]
    seam=float(q[0]@q[-1]);return q,seam


def radial(x,width):
    h0=graph.ramp(x,width);h1=graph.ramp(1-x,width);norm=1-.8*width
    v=(x-h0[4]-(.4*width-h1[4]))/norm
    d=(1-h0[0]-h1[0])/norm;a=(-h0[1]+h1[1])/norm
    v=np.clip(v,0.,1.);d[(x<=0)|(x>=1)]=0.;a[(x<=0)|(x>=1)]=0.
    return v,d,a


def radial_factor(w,x):
    # The same C2 extension into the hard side keeps the reflected correction
    # proportional only to the remaining third-order boundary mismatch.
    h=graph.ramp(x,w);b=np.maximum(0.,1-x/w)
    active=(x>=0)&(x<w);out=np.zeros((2,3,len(x)))
    negative=x<0
    out[0,0,negative]=x[negative];out[0,1,negative]=1.
    out[1,0,negative]=.5*x[negative]**2;out[1,1,negative]=x[negative];out[1,2,negative]=1.
    t=x[active]/w;y=x[active];f=(1-t)**3*(1+3*t)
    fd=-12*t*(1-t)**2/w;fdd=-12*(1-t)*(1-3*t)/w**2
    g=(1-t)**3;gd=-3*(1-t)**2/w;gdd=6*(1-t)/w**2
    out[0,:,active]=np.stack((y*f,f+y*fd,2*fd+y*fdd),axis=1)
    out[1,:,active]=np.stack((.5*y*y*g,y*g+.5*y*y*gd,g+2*y*gd+.5*y*y*gdd),axis=1)
    return out


class World:
    def __init__(self,hard,t,u,centering,wr,wp,wa):
        self.hard=hard;self.t=t;self.u=u;self.wr=wr;self.wp=wp;self.wa=wa
        self.F=spec.integ.Harmonic(u)
        pack=[];lifts=[]
        for which in (False,True):
            x=np.array([float(which)])
            old=hard.get(which,0.,x,u)[:,0];new=hard.get(which,t,x,u)[:,0]
            R=frame(new)@frame(old).transpose(0,2,1)
            q,wrap=lift(R)
            if wrap<.80:raise ArithmeticError('A rim relative-frame loop needs an anti-periodic lift')
            lifts.append(wrap)
            mul=lambda v:np.einsum('nij,nj->ni',R,v)
            anchor=(1-centering)*old[0]+centering*old[0].mean(axis=0)
            center=new[0]+mul(anchor-old[0])
            pack.append([q,anchor,center,new[1]-mul(old[1]),new[3]-mul(old[3])])
        if (pack[0][0]*pack[1][0]).sum(axis=1).mean()<0:pack[1][0]*=-1
        self.spectral=[np.concatenate(item,axis=1) for item in pack]
        self.slack=float(np.sqrt((1.+np.sum(pack[0][0]*pack[1][0],axis=1))/2).min())
        self.seams=lifts;self.cache={}
        if self.slack<.05:raise ArithmeticError('Near-zero interpolating quaternion at a sampled angle')

    def raw(self,x,u,W):
        shape=W.shape
        x=np.asarray(x);n=len(u)
        def rr(values):
            z=np.zeros((6,len(x),n));z[0]=values[0][:,None];z[1]=values[1][:,None];z[3]=values[2][:,None]
            return Jet(z.reshape(6,-1))
        key=(len(u),float(u[0]))
        if key not in self.cache:
            self.cache[key]=[[self.F.periodic(bank,u,k) for k in range(3)] for bank in self.spectral]
        banks=[]
        for v,du,ddu in self.cache[key]:
            f=np.zeros((6,len(x),n,v.shape[1]));f[0]=v;f[2]=du;f[5]=ddu
            banks.append([Jet(f[:,:,:,i].reshape(6,-1)) for i in range(v.shape[1])])
        a,b=banks;beta=rr(radial(x,self.wr));s=rr(radial(x,self.wp))
        q=[(1-beta)*g+beta*h for g,h in zip(a[:4],b[:4])]
        amp=disk.dot(q,q);Q=q[:3];omega=q[3]
        ref=[(1-s)*g+s*h for g,h in zip(a[4:7],b[4:7])]
        center=[(1-s)*g+s*h for g,h in zip(a[7:10],b[7:10])]
        V=[g-h for g,h in zip(disk.vectors(W.reshape(6,-1,3)),ref)]
        cross=disk.cross(Q,[g+omega*v for g,v in zip(disk.cross(Q,V),V)])
        Z=[h+v+2*z/amp for h,v,z in zip(center,V,cross)]
        for which,B in enumerate(banks):
            d=x if not which else (1-x)
            f=radial_factor(self.wa,d)
            if which:
                f[0]*=-1.;f[:,1]*=-1.
            a1,a2=rr(f[0]),rr(f[1])
            Z=[v+a1*T+a2*A for v,T,A in zip(Z,B[10:13],B[13:16])]
        return disk.pack(Z).reshape(shape)

    def eval(self,x,u,W):
        Y=self.raw(x,u,W)
        for which in (False,True):
            edge=float(which);d=1-x if which else x
            hard=d<=0.
            if np.any(hard):Y[:,hard]=self.hard.get(which,self.t,x[hard],u)
            ix=(d>0)&(d<.0009)
            if not np.any(ix):continue
            delta=0.;v=x[ix]-edge
            for j,weight in ((1,6.),(2,-8.),(3,3.)):
                p=edge-j*v
                orig=self.hard.get(which,0.,p,u);target=self.hard.get(which,self.t,p,u)
                diff=target-self.raw(p,u,orig)
                delta+=weight*np.array([1,-j,1,j*j,-j,1])[:,None,None,None]*diff
            deriv=1/.0009 if which else -1/.0009
            Y[:,ix]+=arc.base.mix(np.zeros_like(delta),delta,arc.base.cutoff(1-d[ix]/.0009,deriv))
        return Y


class CachedHard(arc.Hard):
    def __init__(self,a,c):
        super().__init__(a,c);self.replay={}
    def get(self,which,t,x,u):
        key=(which,t,tuple(x),len(u),float(u[0]))
        if key not in self.replay:self.replay[key]=super().get(which,t,x,u)
        return self.replay[key]


def main(a,c):
    start=time.perf_counter();hard=CachedHard(a,c);layouts=[]
    for k in (0,1):
        with np.load(a.input/'saved_reference'/f'clean-reference-{k}.npz') as z:layouts.append((z['x'],z['u'],spec.warp(z['W'])))
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as z:new=(z['x'],z['u'],z['W'])
    u=arc.TAU*np.arange(640)/640;out=dict(status='in progress',rows=[])
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for t in c['quat']['times']:
        best=None;rec=[]
        for par in c['quat']['cases']:
            W=World(hard,t,u,*par);fields=[]
            for x,v,R in layouts:
                Y=W.eval(x,v,R);fields.append(graph.full(Y,R,x,v))
            merit=max(max(abs(np.log(g['mu']))) for g in fields)+1.8*np.log1p(max(0.,.29628*max(max(abs(np.asarray(g['principal']))) for g in fields)-1))+5*max(max(k['penetration'] for k in g['normal_balls']) for g in fields)
            rec.append(dict(parameters=par,frame_seams=W.seams,norm_lower_sample=W.slack,fields=fields,merit=float(merit)))
            if best is None or merit<best[0]:best=merit,par,W
        score,par,W=best;complete=[]
        for i,(x,v,R) in enumerate([*layouts,new]):
            Y=W.eval(x,v,R);info=graph.full(Y,R,x,v)
            info['file']=spec.save_npz(a.out/f'complete-dual-frame-transport-{t}-{i}.npz',x=x,u=v,W=Y)
            complete.append(info)
        out['rows'].append(dict(t=t,cases=rec,selected=par,complete=complete));save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
