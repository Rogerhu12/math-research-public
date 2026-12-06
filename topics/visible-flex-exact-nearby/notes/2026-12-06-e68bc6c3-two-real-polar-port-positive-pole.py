"""Nonlinear angular-shape problem through the entire rounded upper disk.
The free constant is at the measured lower circle. Decrease the artificial polar
radius to test the numerical bounded-pole solution. The result is floating.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.interpolate import CubicSpline

p=Path(__file__).with_name(Path(__file__).name.replace('positive-pole','metric-response'))
sp=importlib.util.spec_from_file_location('two_polar_metric',p)
met=importlib.util.module_from_spec(sp);sp.loader.exec_module(met)
mid=met.mid


class PoleBand(mid.Band):
    def residual(self,x,lam,jac=False):
        out=super().residual(x,lam,jac)
        r=out[0] if jac else out
        start=self.m*self.width
        r[start:start+self.n]-=x[-1]
        r[start+self.n:start+2*self.n]+=x[-1]
        if not jac:return r
        rr=np.arange(start,start+2*self.n);cc=np.full(len(rr),len(x)-1)
        sig=np.r_[-np.ones(self.n),np.ones(self.n)]
        return r,out[1]+sparse.csc_matrix((sig,(rr,cc)),shape=out[1].shape)


def continued(lower,uc,peak,power,kL,kR,skew,params,n,nc,tail_time):
    upper=dict(lower);upper.update(u=uc,q=np.full(len(lower['q']),np.sqrt(1-uc*uc)),
                                  p=np.zeros(len(lower['q'])),J=0.)
    o=PoleBand(lower,upper,peak,power,kL,kR,n,nc,False,skew)
    if params:
        bx=(1-np.cos(np.linspace(0,np.pi,len(params)+2)))/2
        knots=(np.arange(nc)+.5)/nc
        log=CubicSpline(bx,np.r_[0,params,0.],bc_type='natural')(knots)
        met.metric_from_cells(o,o.rad['k']*np.exp(np.clip(log,-7,7)))
    base=o.rad;dt=o.dt;ne=max(8,int(np.ceil(tail_time/dt)));W=base['wEnd']
    q0sq=1-uc*uc
    alpha=2*q0sq-kR
    beta=kR-q0sq
    if not 0<kR<q0sq:raise ValueError('requires 0<kR<1-u_cap^2')
    def cup(x):return np.sqrt(1-alpha*x*x-beta*x**4)
    def speed(x):return -x*cup(x)
    xn=[1.]
    for i in range(ne):
        x=xn[-1];a=speed(x);b=speed(x+dt*a/2);c=speed(x+dt*b/2);d=speed(x+dt*c)
        xn.append(x+dt*(a+2*b+2*c+d)/6)
    xn=np.array(xn);ur=-cup(xn);km=-np.diff(ur)/dt;wNodes=W*xn
    wMid=(wNodes[1:]+wNodes[:-1])/2
    rad=dict(dt=dt,T=(nc+ne)*dt,k=np.r_[base['k'],km],
             u=np.r_[base['u'],(ur[1:]+ur[:-1])/2],
             uNodes=np.r_[base['uNodes'],ur[1:]],w=np.r_[base['w'],wMid],
             wMax=base['wMax'],wEnd=wNodes[-1])
    o.rad=rad;o.m=nc+ne
    o.qrot=np.sqrt(np.maximum(0.,1-rad['uNodes']**2))
    o.qr=np.full(o.n,o.qrot[-1]);o.pr=np.zeros(o.n-1)
    return o,dict(cutIndex=nc,extra=ne,cutW=W,originalWidth=base['wMax'],radiusRatio=xn[-1],
                  capDepth=float(np.sum(wMid*np.sqrt(1-((ur[1:]+ur[:-1])/2)**2))*dt),
                  turnTime=base['T'],capAlpha=alpha,capBeta=beta)


def summarize(obj,data):
    r=obj.solve()
    v=obj.x[:-1].reshape(obj.m+1,obj.width);n=obj.n
    fields=[]
    for i in [0,data['cutIndex'],data['cutIndex']+data['extra']//2,obj.m-1,obj.m]:
        q=v[i,:n];p=v[i,n:]
        fields.append(dict(i=i,qmean=q.mean(),qrot=obj.qrot[i],qA=np.max(abs(q-q.mean())),
                           pA=np.max(abs(p)),qmin=q.min(),qmax=q.max()))
    # Integrate each vertical meridian back from the small regular polar circle.
    # At finite radius the starting polar data use the rotational approximation.
    phi=(np.arange(n)+.5)*np.pi/n
    coeff=(2/n)*np.cos(np.arange(n)[:,None]*phi[None,:])
    coeff[0]/=2
    qaxes=(v[:,:n]@coeff.T)@np.column_stack((np.ones(n),(-1.)**np.arange(n)))
    xe=data['radiusRatio'];alph=data['capAlpha'];bet=data['capBeta']
    xx=xe*(np.arange(128)+.5)/128
    uu=np.sqrt(1-alph*xx*xx-bet*xx**4)
    dep=data['cutW']*xe*np.mean(np.sqrt(1-uu*uu)/uu)
    frames=[]
    for axis in range(2):
        beta=np.pi-np.arcsin(obj.qrot[-1]);R=obj.rad['wEnd'];z=-dep
        for i in range(obj.m-1,-1,-1):
            qm=(qaxes[i,axis]+qaxes[i+1,axis])/2
            new=beta-obj.dt*obj.rad['k'][i]/qm
            R-=obj.dt*obj.rad['w'][i]*np.cos((beta+new)/2)
            z-=obj.dt*obj.rad['w'][i]*np.sin((beta+new)/2)
            beta=new
        actual=obj.lower['axis'][axis]
        frames.append(dict(r=R,zBelowPole=z,beta=beta,deltaR=R-actual[0],
                           deltaBeta=beta-actual[2],northPoleElevationRelativeToLowerRim=actual[1]-z))
    return dict(**data,axisFit=frames,homotopy=r['achieved'],lowerMeanError=obj.x[-1],
                lowerPRms=r['rmsP'][0],polePRms=r['rmsP'][1],
                sampledPeak=r['peakOnRadialCells'],finiteResidual=r['codazziDiscreteResidual'],
                lowPSine=r['first8SineErrors'][0],cuts=fields)


def export_lower(obj,summary,angles=1024):
    n=obj.n;e=obj.width;g=obj.m*e
    x=obj.x
    _,J=obj.residual(x,1.,True)
    rhs=np.zeros((len(x),n));rhs[g:g+n]=np.eye(n)
    dx=splu(J).solve(rhs)
    G=np.vstack((dx[n:e],dx[-1]))
    pp=x[n:e]
    js=np.arange(1,n)
    basis=(2/n)*np.sin(np.pi*js[:,None]*js[None,:]/n)
    allphi=np.arange(angles)*2*np.pi/angles
    P=np.sin(allphi[:,None]*js[None,:])@(basis@pp)
    Q=mid.periodic(obj.lower['q'],allphi)+x[-1]
    return dict(summary=summary,phiQ=((np.arange(n)+.5)*np.pi/n).tolist(),
                phiP=(np.arange(1,n)*np.pi/n).tolist(),qL=Q.tolist(),pL=P.tolist(),G=G.tolist(),
                description="Input is lower measured delta Q at phiQ. Output is predicted delta P at phiP and the scalar change in lower mean correction. Upper disk solves to the indicated small polar radius.")

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('lower')
    ap.add_argument('--n',type=int,default=32);ap.add_argument('--nc',type=int,default=36)
    for key,val in [('cap-u',.626),('peak',5.),('power',12.),('left',.025),('right',.04),
                    ('skew',0.),('tail',3.)]:ap.add_argument('--'+key,type=float,default=val)
    ap.add_argument('--metric-log-controls',default='[]')
    ap.add_argument('--output',default=None)
    ap.add_argument('--trace',default=None)
    a=ap.parse_args()
    re=mid.helper.read_port(a.lower)
    o,base=continued(re,a.cap_u,a.peak,a.power,a.left,a.right,a.skew,
                     json.loads(a.metric_log_controls),a.n,a.nc,a.tail)
    info=summarize(o,base)
    if a.output:Path(a.output).write_text(json.dumps(info))
    if a.trace and info['homotopy']==1:Path(a.trace).write_text(json.dumps(export_lower(o,info),separators=(',',':')))
    print(json.dumps(info))
