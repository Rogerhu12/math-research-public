"""Sample the meridional and angular flux residual of a compact cap design."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.special import roots_jacobi
from finite_cap_response_design import PolynomialWave, CapForm, lagrange

def price(folder, clock, trial, side, target, nodes):
    field=PolynomialWave(folder,folder/'metric6.json',nodes,0.)
    form=CapForm(field,clock,0)
    data=np.load(trial)
    grid=data['grid'];k=data['knots'];U=data['values']
    ords=data['orders'].tolist();U=U[:,:,:, [ords.index(j) for j in target]]
    direction=2*side-1;turn=field.ends[side]
    angular=np.arange(U.shape[2])
    basis=np.cos(np.outer(field.y,angular))*np.where(angular,2**.5,1.)
    deriv=-np.sin(np.outer(field.y,angular))*(angular*np.where(angular,2**.5,1.))*field.jac[:,None]
    freq=np.fft.rfftfreq(nodes)*nodes
    mass=3/field.jac
    def theta(vals):
        return np.fft.irfft((1j*freq)[:,None]*np.fft.rfft(vals,axis=0),axis=0,n=nodes)*field.jac[:,None]
    def rms(vals):return np.sqrt(np.mean(mass[:,None]*vals**2,axis=0))
    def actual(i,z):
        dt=grid[i+1]-grid[i];t=grid[i]+z*dt
        moment=turn+direction*t
        w,u,metricK,_=form.metric(moment);J=w*w
        (v,a,aa),(p,pa,_),q=field.field(moment)
        C=(aa+u*p)/J-1;M=(pa-u*a)/J;X=(q-u*p)/J-1
        W=2*v-(p*p+a*a)/J;F=X*C-M*M-metricK*W/J
        A=-C/W**1.5;D=-1/(J*C*np.sqrt(W));c=-direction*M/C
        pot=(2*metricK+3*J*F/W)/W**1.5
        # The trace vanishes on a neighborhood of both small polar cuts.
        if t<=.55:cut,dcut=1.,0.
        elif t>=1.25:cut,dcut=0.,0.
        else:
            s=(t-.55)/.7;cut=1-s*s*s*(10-15*s+6*s*s);dcut=-30*s*s*(1-s)**2/.7
        lp,ld=lagrange(k,np.array([z]));co=lp[0]@U[i].reshape(4,-1);dot=ld[0]@U[i].reshape(4,-1)/dt
        co=co.reshape(U.shape[-2:]);dot=dot.reshape(U.shape[-2:])
        val=basis@(cut*co);vt=basis@(cut*dot+dcut*co);va=deriv@(cut*co)
        exact=A[:,None]*(vt+c[:,None]*va)
        return val,va,exact,A,c,metricK*D,pot
    num=1+np.searchsorted(grid,1.25)
    num=min(num,len(grid)-1)
    # Shared endpoint flux imposes exact cancellation of all radial jumps.
    endpoints=[actual(0,0.)[2]]
    for i in range(1,num):endpoints.append((actual(i-1,1.)[2]+actual(i,0.)[2])/2)
    endpoints.append(np.zeros_like(endpoints[0]))
    xp=np.r_[0.,(1+roots_jacobi(4,1,1)[0])/2,1.]
    zg,wg=np.polynomial.legendre.leggauss(9);zg=(1+zg)/2;wg=wg/2
    vFlux,dFlux=lagrange(xp,zg)
    peak=np.zeros((2,len(target)));ell=np.zeros_like(peak);maxpanel=[]
    alpha=(1.276,3.043)[side];amp=(2.49,4.30)[side];gain=(1.00002,6.80)[side]
    for i in range(num):
        dt=grid[i+1]-grid[i];P=np.stack([endpoints[i],*[actual(i,x)[2] for x in xp[1:-1]],endpoints[i+1]])
        pdat=P.reshape(len(xp),-1)
        out=(vFlux@pdat).reshape(-1,*P.shape[1:]);dp=(dFlux@pdat/dt).reshape(out.shape)
        rr=[]
        for j,(x,h) in enumerate(zip(zg,wg)):
            t=grid[i]+dt*x;v,va,fl,A,c,kD,V=actual(i,x)
            sig=fl-out[j]
            balance=dp[j]+theta(c[:,None]*out[j]+kD[:,None]*va)+V[:,None]*v
            # Source norm after the transformed-ground-state integration by parts.
            s=rms(sig/np.sqrt(A[:,None]));p=rms(balance)+alpha*rms(sig)
            trace=(24.1*gain*min(np.expm1((1+2*alpha)*t)/(1+2*alpha),amp**2*np.expm1(t)))**.5
            peak=np.maximum(peak,np.stack([s,p]));ell[0]+=h*dt*s*s;ell[1]+=h*dt*trace*p
            rr.append(float(np.max(p)))
        maxpanel.append([float(max(rr)),float(grid[i])])
    error=np.sqrt(ell[0])+ell[1]
    return dict(side=side,angles=nodes,incident=target,activeCut=[.55,1.25],
                momentumL2=np.sqrt(ell[0]).tolist(),balanceWeightedL1=ell[1].tolist(),
                sampledSource=error.tolist(),peak=peak.tolist(),largestBalance=sorted(maxpanel,reverse=True)[:5],
                completeIntervalEnclosure=False)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('clock',type=Path)
    p.add_argument('trial',type=Path);p.add_argument('output',type=Path);p.add_argument('--side',type=int,required=True)
    p.add_argument('--orders',nargs='+',type=int,default=[10,13]);p.add_argument('--angles',type=int,default=512)
    a=p.parse_args();out=price(a.data,a.clock,a.trial,a.side,a.orders,a.angles);print(json.dumps(out),flush=True)
    a.output.write_text(json.dumps(out,indent=2)+'\n')

