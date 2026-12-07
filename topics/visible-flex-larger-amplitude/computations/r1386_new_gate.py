"""Full Cartesian short A shoulder with five smooth radial Gauss-curvature controls.

The inherited wide waist and its .02-long exact input are unchanged. The radial
variable s increases from the waist to the pole, and q increases from the long
waist axis toward the short one. The normal is es cross eq, positive n=1/R,
and m=V/R is the mixed shape component for the inward (toward-pole) meridian.
"""
import argparse
import json
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from r371_true_hard_shoulder import Hyperbolic, L

CONTROLS = (.30, -.09, -.22, .03, -.106)

class NewFront(Hyperbolic):
    def __init__(self, nq, amplitude=1.):
        self.amplitude = amplitude
        super().__init__(nq, [], .15, .25, L, .012)

    def designK(self, s):
        r, _, rss = self.old.jets(s)
        z = np.clip((s-L)/.15, 0., 1.)
        tail = np.clip((s-.158)/.012, 0., 1.)
        blend = tail**3*(10+tail*(-15+6*tail))
        exponent = np.sin(np.pi*z)**2 * np.dot(CONTROLS, np.cos(np.arange(5)*np.pi*z))
        return (1-blend)*(-rss/r)*np.exp(self.amplitude*exponent) + blend*.25

def order_test(state, phase_count, angle_grid):
    R,V=state[:,:2].T
    nq=len(R)
    # Both n and the periodic primitive Q of r^2 m are even pi-periodic.
    # The positive factor r^2 has no effect on the extrema of Q(q+h)-Q(q).
    frequencies=2*np.arange(1,nq//4)
    ncos=2*np.fft.rfft(1/R).real[frequencies]/nq
    Qcos=2*np.fft.rfft(V/R).imag[frequencies]/(nq*frequencies)
    phases=np.r_[.00001,np.linspace(.0075,np.pi/2,phase_count)]
    y_grid=np.linspace(0,np.pi,angle_grid)
    angular=np.sin(np.outer(y_grid,frequencies))
    shift=-2*np.sin(np.outer(frequencies/2,phases))
    shifted_Q=angular@(Qcos[:,None]*shift)
    answers=[]
    for k,h in enumerate(phases):
        weights=Qcos*shift[:,k]
        # Include every sampled local maximum and refine its position.
        heights=shifted_Q[:,k]
        indices=np.where((heights[1:-1]>=heights[:-2]) & (heights[1:-1]>heights[2:]))[0]+1
        candidates=[]
        for i in indices:
            root=minimize_scalar(lambda y:-np.sin(y*frequencies)@weights,
                    bounds=(y_grid[i-1],y_grid[i+1]),method="bounded",options={"xatol":1e-14})
            y=root.x
            margin=np.sin(y*frequencies)@(ncos*shift[:,k])/np.sin(h)
            candidates.append((-root.fun,float(margin),y-h/2))
        if not candidates:raise ArithmeticError("empty list of primitive maxima")
        maximum=max(row[0] for row in candidates)
        _,margin,q=min((row for row in candidates if row[0]>=maximum-1e-12),key=lambda row:row[1])
        answers.append((margin,float(h),float(q)))
    return answers

def run(nq,steps,phase_count,angle_grid,amplitude,save):
    front=NewFront(nq,amplitude);state=front.ini.copy()
    zero=brentq(lambda s:front.jets(s)[2],.158,.166)
    def speed(s):
        _,p,K=front.jets(s)
        return np.sqrt(max(0.,-K)/(.2**2-p*p))
    optics=quad(speed,0.,zero,points=[L,.158],epsabs=3e-11)[0]
    records=[front.audit(0.,state)];ports=[];now=0.
    for i,s in enumerate((zero+.00001,.166,.1675,.169,.17)):
        count=int(np.ceil((s-now)/(.17/steps)));dt=(s-now)/count
        for j in range(count):
            x=now+j*dt
            a=front.field(x,state)
            b=front.field(x+dt/2,state+dt*a/2)
            c=front.field(x+dt/2,state+dt*b/2)
            d=front.field(x+dt,state+dt*c)
            state+=dt*(a+2*b+2*c+d)/6
            if j%max(5,steps//90)==0:records.append(front.audit(x+dt,state))
        now=s;records.append(front.audit(s,state))
        answers=order_test(state,phase_count,angle_grid)
        margin,h,q=min(answers);r,p,K=front.jets(s)
        ports.append(dict(s=s,r=r,pout=p,K=K,minNormalizedOrder=margin,h=h,q=q))
        if save:
            R,V=state[:,:2].T
            np.savez(save+"-"+str(i)+".npz",q=front.q,rim=state[:,2:].reshape(-1,4,3),
                ell=K*R+V*V/R,n=1/R,mout=-V/R,r=r,pout=p,K=K,
                classes=np.asarray(answers),s=s,amplitude=amplitude)
    return dict(nq=nq, nominalSteps=steps, phaseCount=phase_count+1, angularSearchGrid=angle_grid,
        curvatureControls=CONTROLS,amplitude=amplitude,firstKzero=zero,opticalLength=optics,
        sampledCartesianC=max(x["actualC"] for x in records),sampledGram=max(x["gram"] for x in records),ports=ports)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--nq",type=int,default=1024)
    p.add_argument("--steps",type=int,default=850)
    p.add_argument("--phase",type=int,default=101)
    p.add_argument("--angle-grid",type=int,default=1537)
    p.add_argument("--amplitude",type=float,default=1.)
    p.add_argument("--save")
    a=p.parse_args()
    print(json.dumps(run(a.nq,a.steps,a.phase,a.angle_grid,a.amplitude,a.save)),flush=True)
