"""Sample the complete Hamilton defects of continuous cubic material trials."""
import argparse
import json
from pathlib import Path
import numpy as np
from material_middle_columns import PhysicalCoefficients, approximate_labels, physical_start

def probe(P, labels, side, order, cap, every):
    begin,end=P.ends if side==0 else P.ends[::-1]
    state=physical_start(P,labels,side,[order])[:,0]
    jj=np.fft.fftfreq(P.N)*P.N
    dj=3j*jj
    mask=abs(jj)<=cap
    def der(v):
        return np.fft.ifft(dj*np.fft.fft(v)).real
    def project(v):
        return np.fft.ifft(np.fft.fft(v)*mask).real
    def rhs(z,K):
        h,p=z;c,ai,d,V=K
        return np.stack([-c*der(h)+ai*p,der(d*der(h)-c*p)-V*h])
    def projected(z,K):
        return project(rhs(z,K))
    state=project(state)
    grid=P.clock if side==0 else P.clock[::-1]
    K=P.at(grid[0]); leftDerivative=projected(state,K)
    peak=[0.,0.,0.];worst=[0.,0.,0.];L1=0.;ns=0;steps=0
    for a,b in zip(grid,grid[1:]):
        dd=b-a
        speed=np.max(np.abs(K[0])+np.sqrt(np.maximum(0.,K[1]*K[2])))
        cnt=max(1,int(np.ceil(abs(dd)*3*cap*max(1.,speed)/.64)))
        for j in range(cnt):
            t=a+j*dd/cnt;dt=dd/cnt
            mid=P.at(t+dt/2);nxt=P.at(t+dt)
            v1=leftDerivative
            v2=projected(state+dt/2*v1,mid);v3=projected(state+dt/2*v2,mid)
            v4=projected(state+dt*v3,nxt)
            new=state+dt/6*(v1+2*v2+2*v3+v4)
            v5=projected(new,nxt)
            if steps%every==0:
                # Hermite values and first derivatives at the midpoint.
                center=(state+new)/2+dt*(v1-v5)/8
                dc=(v1+2*v2+2*v3+v4)/4-(v1+v5)/4
                # 1.5*(new-state)/dt -.25*(v1+v5), without cancellation.
                r1,r2=dc-rhs(center,mid)
                c,ai,kD,V=mid
                W,C,B,p,Q,A,w,u,k,kp,F,_=P.at(t+dt/2,True)
                D=-1/(w*w*C*np.sqrt(W))
                cost1=np.sqrt(np.mean(.65*r1*r1+D*der(r1)**2))
                cost2=np.sqrt(np.mean(r2*r2*ai))
                costs=[cost1,cost2,np.hypot(cost1,cost2)]
                for k0,val in enumerate(costs):
                    if val>peak[k0]: peak[k0]=val;worst[k0]=t+dt/2
                L1+=abs(dt)*every*costs[2]
                ns+=1
            leftDerivative=v5;state=new;K=nxt;steps+=1
    return dict(side=side,rootData='physical finite clock and angular projection',steps=steps,samples=ns,
        sampledRH_H=peak[0],sampledRP_dual=peak[1],sampledJoint=peak[2],peakTimes=worst,
        sampledJointL1=L1,endHeightL2=np.sqrt(np.mean(state[0]**2)),endMomentumL2=np.sqrt(np.mean(state[1]**2)))

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('folder',type=Path);a.add_argument('notes',type=Path);a.add_argument('metric',type=Path)
    a.add_argument('output',type=Path);a.add_argument('--sections',type=Path);a.add_argument('--order',type=int,default=10)
    a.add_argument('--angles',type=int,default=768);a.add_argument('--cut',type=int,default=244)
    a.add_argument('--every',type=int,default=1);a.add_argument('--c',type=float,default=-1.0058324694667465e-11)
    a.add_argument('--sides',type=int,nargs='+',default=[0,1])
    a=a.parse_args()
    P=PhysicalCoefficients(a.folder,a.metric,a.angles,a.c);L=approximate_labels(P,a.notes,a.sections)
    result=dict(order=a.order,angles=a.angles,cut=a.cut,every=a.every,shift=a.c,results=[])
    for side in a.sides:
        r=probe(P,L,side,a.order,a.cut,a.every);result['results'].append(r)
        print(json.dumps(r),flush=True);a.output.write_text(json.dumps(result,indent=2)+'\n')
