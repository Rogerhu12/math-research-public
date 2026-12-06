"""Read the natural Cauchy line and its fixed-material endpoints without new evolution."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import belt,curved,tilted

class Trig:
    def __init__(self,y):
        self.n=len(y);self.values=np.fft.rfft(y,axis=0)/self.n
        self.omega=2*np.pi*np.arange(len(self.values))/belt.PERIOD
    def at(self,s,k=0):
        f=self.values.copy()
        mult=(1j*self.omega)**k*np.exp(1j*self.omega*s)
        mult[1:-1]*=2
        return np.tensordot(mult,f,axes=1).real

def read(file):
    root=file.parent;report=json.loads((root/'return-and-natural-side-status.json').read_text())
    if report['stop']!='full return':return dict(stop=report['stop'],processed=False)
    data=np.load(file);n=report['n'];j=report['last'];phase=report['phase'];eta=report['material_shift']
    s=data['s'];F=data[f'six_{j}'];state=data[f'state_{j}'];R=state[:,2:11].reshape(n,3,3)
    # The reference at the final edge is the original unit-speed planar stadium.
    base=curved.planar(s,0.,0.);P=base[1];Nl=base[2]
    L0=np.linalg.norm(Nl,axis=1);L=L0+state[:,0];M=state[:,1];q=-M/L
    T=np.einsum('nij,nj->ni',R,P);B=R[:,:,1];X=F[:,0]
    actualN=np.cross(F[:,1],F[:,2]);actualN/=np.linalg.norm(actualN,axis=1)[:,None]
    l=np.sum(F[:,3]*actualN,axis=1);m=np.sum(F[:,4]*actualN,axis=1)
    # Keep the rapidly varying known collar analytic when reading an off-grid foot.
    moving=curved.planar(s,phase,eta)
    CX=Trig(X-moving[0]);tx=Trig(T-moving[1]);Bb=Trig(B);qt=Trig(q)
    def point(x,order):
        h=curved.planar(np.array([x]),phase,eta)
        return h[order][0]+(CX if order<1 else tx).at(x)
    def xn(x):return point(x,0)
    def tangent(x):return point(x,1)
    width=tilted.Cap(0,2*n).width().z[0]
    sm=np.arange(16*n)*belt.PERIOD/(16*n)
    qprime=np.array([qt.at(a,1) for a in sm])
    wm=float(max(width))
    minjac=float(min(1+wm*np.minimum(qprime,0)))
    anchors=np.array([0.,belt.PERIOD/2]);w=width[[0,n]]
    output=dict(phase=phase,n=n,processed=True,whole_side_sufficient_minimum_sampled=minjac,
       min_L=float(min(L)),max_q=float(max(abs(q))),direct_second_form_agreement=float(max(abs(q+m/l))),
       tangent_agreement=float(np.linalg.norm(F[:,1]-T,axis=1).max()),
       cos_normal_agreement=float(np.min(np.sum(actualN*np.cross(T,B),axis=1))))
    if minjac<=0:return output
    pos=[];rr=[];feet=[];defect=[]
    for x,v in zip(anchors,w):
        fun=lambda s0:s0+v*float(qt.at(s0))-x
        left=x-v*max(abs(q))-belt.PERIOD
        right=x+v*max(abs(q))+belt.PERIOD
        foot=brentq(fun,left,right);t=tangent(foot);b=Bb.at(foot);r=b+qt.at(foot)*t
        feet.append(foot);rr.append(r);pos.append(xn(foot)+v*r)
        j0=1+v*qt.at(foot,1)
        # F_foot = (1+v q') T only for compatible actual fields.
        h=curved.planar(np.array([foot]),phase,eta)
        c1=h[1][0]+CX.at(foot,1);t1=h[2][0]+tx.at(foot,1)
        fp=c1+v*(Bb.at(foot,1)+qt.at(foot,1)*t+qt.at(foot)*t1)
        defect.append(float(np.linalg.norm(fp/j0-t)))
    chord=pos[1]-pos[0];dist=np.linalg.norm(chord);e=chord/dist;forces=np.stack([-e,e])
    torque=w[:,None]*np.cross(rr,forces)
    np.savez_compressed(root/'two-real-outer-ruling-feet-and-chord-costates.npz',
                        s=s,q=q,L=L,M=M,position=X,T=T,B=B,foot=feet,corner=pos,
                        force=forces,torque=torque,width=w,ruling=rr,
                        angular_ruling_grid=sm,qprime=qprime)
    output.update(foot=[float(a) for a in feet],width=w.tolist(),corners=np.asarray(pos).tolist(),
          chord=float(dist),excess_over_true_initial_path=float(dist-3.827),forces=forces.tolist(),
          torques=torque.tolist(),ruling_compatibility=defect)
    return output
def main():
    for p in Path('.').rglob('one-frozen-return-with-actual-edge-and-shape.npz'):
        result=read(p)
        (p.parent/'actual-ruling-and-costate.json').write_text(json.dumps(result,indent=2))
        print('NATURAL_ACTUAL_RULING',p.parent,json.dumps(result),flush=True)
if __name__=='__main__':main()
