"""Exact-curvature smooth transitions on four physical axial meridians, dense independent geometric prices."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree,distance

q=23/20;r=.49;w=1+q*q;a=.12
def smooth(z):
    z=np.clip(z,0,1);return z**3*(10-15*z+6*z*z)
def basis(x):
    return np.array([np.cos(x),np.sin(x)])
def ray(which,L,R,turn,late,times):
    sign=1 if which=='high' else -1
    x=q-q**3/3;T0=np.array([(1-q*q)/w,sign*2*q/w]);N0=np.array([-sign*2*q/w,(1-q*q)/w])
    k0=sign*2/w**2;k1=-sign/R
    def k(t):
        v=k0+(k1-k0)*smooth(t/.018)
        return v if sign==1 else v+(-late-k1)*smooth((t-turn)/.035)
    def flow(t,Y):return [k(t),*(np.cos(Y[0])*T0+np.sin(Y[0])*N0)]
    sol=solve_ivp(flow,(0,L),[0,x,sign*q*q],t_eval=times,method='DOP853',rtol=2.e-13,atol=2.e-14,max_step=.007)
    t,rho,z=sol.y;cs=np.cos(t)[:,None];si=np.sin(t)[:,None]
    T=cs*T0+si*N0;N=-si*T0+cs*N0
    def embed(u,z):return np.stack((u if sign==1 else u*0,u if sign<0 else u*0,z),axis=1)
    return embed(rho,z),embed(T[:,0],T[:,1]),embed(N[:,0],N[:,1]),np.array([k(t) for t in times])
def hard(theta,p):
    c,s=np.cos(theta),np.sin(theta);ww=1+p*p
    return np.stack((p*c-p**3*np.cos(3*theta)/3,p*s+p**3*np.sin(3*theta)/3,p*p*np.cos(2*theta)),axis=-1),np.stack((-2*p*c/ww,2*p*s/ww,(1-p*p)/ww),axis=-1)
def cap(pose,n):
    axis=[(0.,1.,0.,-2.70),(-20/101,99/101,.12,-2.70),(-8/17,15/17,.9,-2.44)][pose]
    ex,ez,cx,cz=axis
    e=np.array([ex,0.,ez]);x=np.array([ez,0.,-ex]);y=np.cross(e,x)
    L=np.array([cx,0.,cz])
    rr,u=np.meshgrid(np.linspace(0,a,6),2*np.pi*np.arange(n)/n,indexing='ij')
    P=L+rr[...,None]*(np.cos(u)[...,None]*x+np.sin(u)[...,None]*y)
    return P.reshape(-1,3),-np.broadcast_to(e,P.shape).reshape(-1,3),L,e
def rot(V,e,ang):
    return np.cos(ang)*V+np.sin(ang)*np.cross(e,V)+(1-np.cos(ang))*(V@e)[...,None]*e
def data(na,nr,pose):
    p,u=np.meshgrid(np.linspace(0,q,nr),2*np.pi*np.arange(na)/na,indexing='ij')
    p=p.ravel();u=u.ravel();X,N=hard(u,p);Q,NQ,L,e=cap(pose,na//2)
    allMax=[]
    for h in np.arange(4)*np.pi/2:
        cu=complex(q*np.cos(h),q*np.sin(h));z=p*np.exp(1j*u);delta=cu-z;m=(cu+z)/2;d=np.abs(delta)
        b2=d*d*(1-d*d/6+2*abs(m)**2+abs(m*m+delta*delta/12)**2)
        upperB=np.sqrt(np.maximum(0,b2+d**4/3))
        lower=np.zeros(len(Q))
        for tau in np.linspace(0,np.pi/4,65):
            head=hard(h+tau,q)[0];head=L+rot(head-L,e,-tau);lower=np.maximum(lower,np.linalg.norm(head-Q,axis=1))
        allMax.append(np.r_[upperB,lower])
    return np.vstack((X,Q)),np.vstack((N,NQ)),np.array(allMax)
def assess(P,N,t,ids,H,NH,BB,high_end,low_end):
    choose=(t<=np.where(ids%2==0,high_end,low_end)+1.e-13);Y=P[choose];M=N[choose];g=ids[choose];s=t[choose]
    X=np.vstack((Y,H));A=np.vstack((M,NH));C=X-r*A;D=X+r*A;f=len(Y)
    diag={}
    for name,src,dst,lim in [('plus',D,X,r),('minus',C,X,r),('cross',D,C,2*r)]:
        dis,j=cKDTree(dst).query(src);worst=np.argmin(dis);diag[name]=[float(lim-dis[worst]),int(worst),int(j[worst])]
    best=[0,0,0];dynamic=[-100,0,0]
    for i in range(0,f,64):
        b=min(f,i+64);dis=distance.cdist(C[i:b],C);k,l=np.unravel_index(np.argmax(dis),dis.shape)
        if dis[k,l]+2*r>best[0]:best=[float(dis[k,l]+2*r),i+int(k),int(l)]
        d=distance.cdist(Y[i:b],H);need=2*r*np.sin(np.minimum(np.pi/2,np.maximum(0,.999998*BB[g[i:b]]-s[i:b,None])/(2*r)))
        dx=need-d;k,l=np.unravel_index(np.argmax(dx),dx.shape)
        if dx[k,l]>dynamic[0]:dynamic=[float(dx[k,l]),i+int(k),int(l)]
    diag['D']=best;diag['dynamic_orbit_chord']=dynamic
    return diag
def main():
    out=Path('out');out.mkdir(exist_ok=True);cfg=json.loads(Path('input.json').read_text())
    for mode,na,nr,n in [('work',80,17,100),('held',192,41,250)]:
        for pose in range(3):
            H,NH,BB=data(na,nr,pose)
            for code,(R,sw,k2) in enumerate(cfg['curves']):
                times=np.linspace(0,1.6,n+1)
                X,T,N,K=ray('high',1.6,R,sw,k2,times);Y,S,M,KL=ray('low',1.6,R,sw,k2,times)
                P=np.concatenate([X,Y,X*[-1,-1,1],Y*[-1,-1,1]]);A=np.concatenate([N,M,N*[-1,-1,1],M*[-1,-1,1]])
                ids=np.repeat(np.arange(4),len(times));t=np.tile(times,4)
                hi_idx=np.where(T[:,2]<=0)[0][0];hi=times[hi_idx]
                records=[]
                for lo in [.25,.40,.55,.70,.85,1.00,1.25,1.60]:
                    rec=assess(P,A,t,ids,H,NH,BB,hi,lo);rec.update(high=float(hi),low=lo);records.append(rec)
                name=f'{mode}-pose{pose}-curves{code}'
                (out/(name+'.json')).write_text(json.dumps(records,indent=1))
                print('FOUR_TRUE_CURVES',name,hi,json.dumps([[z['low'],z['D'][0],z['plus'][0],z['minus'][0],z['cross'][0],z['dynamic_orbit_chord'][0]] for z in records]),flush=True)
                np.savez_compressed(out/(name+'.npz'),times=times,high=X,high_T=T,high_N=N,high_k=K,low=Y,low_T=S,low_N=M,low_k=KL,receiver_pose=pose,parameters=cfg['curves'][code],max_sampled_height=float(X[:,2].max()))
if __name__=='__main__':main()
