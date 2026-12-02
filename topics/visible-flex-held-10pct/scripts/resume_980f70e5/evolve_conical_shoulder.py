"""Evolve the original arclength-coordinate Gauss and Codazzi equations from the exact outer cone into the real turning shoulder."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import make_interp_spline
from arc_port_jet import sha,dot,norm,multiply
from compare_conical_endpoint import outer_frame
from true_profile import TrueTurns


class ConePort:
    def __init__(self,initial,R,W,samples=4096):
        with np.load(initial) as z:c=z['jets'][0,:,-1];od=z['odd'];ev=z['even']
        self.R,self.E=R,1+W*W
        t=np.arange(samples)*2*np.pi/samples
        X,A,T,n,b,C0=outer_frame(c,od,ev,R,W,t)
        self.fun=make_interp_spline(np.r_[t,2*np.pi],np.vstack([np.column_stack((X,A,T,n,b,C0)),np.r_[X[0],A[0],T[0],n[0],b[0],C0[0]]]),k=5,bc_type='periodic')
    def at(self,r,phi):
        R,E=self.R,self.E;u=R/r;theta=phi.copy()
        for _ in range(6):
            b=self.fun(theta)[:,12];bp=self.fun(theta,1)[:,12]
            delta=np.arctan(b)-np.arcsin(u*b/np.sqrt(1+b*b))
            jac=1+np.sqrt(E)*(1-u/np.sqrt(1+(1-u*u)*b*b))/(1+b*b)*bp
            theta-=(theta+np.sqrt(E)*delta-phi)/jac
        frame=self.fun(theta);X,A,T,n=np.split(frame[:,:12],4,axis=1);b,C0=frame[:,12],frame[:,13]
        bp=self.fun(theta,1)[:,12];jac=1+np.sqrt(E)*(1-u/np.sqrt(1+(1-u*u)*b*b))/(1+b*b)*bp
        dtheta=np.arctan(b)-np.arcsin(u*b/np.sqrt(1+b*b));ci=np.cos(dtheta);si=np.sin(dtheta)
        z=(r*r-R*R)/(R+np.sqrt(R*R+(1+b*b)*(r*r-R*R)));Y=X+multiply(z*np.sqrt(E),A+multiply(b,T))
        Ar=multiply(ci,A)+multiply(si,T);Tph=multiply(ci,T)-multiply(si,A)
        q=(si-b*ci)/np.sqrt(1+b*b);w=(ci+b*si)/np.sqrt(1+b*b)
        kr=C0*(1+b*b)/(r*jac*(ci+b*si))
        return Y,-Ar,Tph,n,-kr*q*w,kr*w*w


def evolve(a):
    cert=json.loads(a.cone.read_bytes());assert cert['shoulder']==sha(a.initial) and cert['physical_meridian']==sha(a.fixed)
    with np.load(a.initial) as z:physical=TrueTurns(json.loads(a.fixed.read_bytes()),z)
    pieces=physical.pieces
    with np.load(a.field) as z:R,W=z['R'].item(),z['W'].item()
    port=ConePort(a.initial,R,W);N=a.n;M=a.mode
    th=np.arange(N)*2*np.pi/N;kk=np.fft.fftfreq(N)*N;keep=abs(kk)<=M
    assert N>=4*M+1
    def project(x,k=0):return np.fft.ifft(np.fft.fft(x,axis=-1)*keep*(1j*kk)**k,axis=-1).real
    def derivative(x):return np.fft.ifft(np.fft.fft(x,axis=-1)*1j*kk,axis=-1).real
    s=float(pieces[-1]['start'].mid);r=float(pieces[-1]['radius'].mid)
    Y,A,T,n,m,b=port.at(r,th)
    q=project(np.vstack((Y.T,A.T,T.T,n.T,m,b)));records=[];success=True;ranges=[]
    shape=list(q.shape);steps=[];snap=[]
    def diagnostics(t,y,row,final):
        X,A,T,n=y[:3],y[3:6],y[6:9],y[9:12];m,b=y[12:]
        r,ap,K=profile(t,row);xp=derivative(X)
        g=[np.sum(A*A,axis=0)-1,np.sum(xp*A,axis=0)/r,np.sum(xp*xp,axis=0)/r**2-1]
        ell=np.sqrt((g[0]-g[2])**2+4*g[1]**2);err=np.max((abs(g[0]+g[2])+ell)/2)
        P=(K+m*m)/b
        rows=dict(s=float(t),r=r,K=K,metric=float(err),angular_position=float(norm((xp-r*T).T).max()),
                  normal_angle=float(norm((derivative(n)+r*(m*A+b*T)).T).max()),angular_frame=float(norm((derivative(A)-ap*T-r*m*n).T).max()),
                  b_range=[float(b.min()),float(b.max())],principal=float(np.max((abs(P+b)+np.sqrt((P-b)**2+4*m*m))/2)),
                  radius=float(norm(X.T).max()),support=float(np.min(np.sum(n*X,axis=0))),endpoint=bool(final))
        records.append(rows);steps.append(float(t));snap.append(y)
    def profile(t,row):
        start,rad0,ang,p,qp,coef=row;u=t-start
        an=ang+p*u+.5*qp*u*u
        return rad0+np.polynomial.polynomial.polyval(u,coef),np.sin(an),-np.cos(an)*(p+qp*u)/(rad0+np.polynomial.polynomial.polyval(u,coef))
    for j in range(5,-1,-1):
        pc=pieces[j];left=max(a.stop,float(pc['start'].mid))
        if s<=left+1e-14:break
        row=[float(pc[x].mid) for x in ('start','radius','angle','p','q')]+[np.array([float(x.mid) for x in pc['integral']])]
        def evaluate(t,y):
            y=y.reshape(shape);A,T,n=y[3:6],y[6:9],y[9:12];m,b=y[12:];r,ap,K=profile(t,row)
            P=(K+m*m)/b;m_t=derivative(P)/r-2*ap*m/r;b_t=derivative(m)/r+ap*(P-b)/r
            return project(np.vstack((A,n*P,n*m,-P*A-m*T,m_t,b_t))).ravel()
        def stop(t,y):return -np.max(y.reshape(shape)[13])-.012
        stop.terminal=True
        initial=s
        for goal in np.linspace(s,left,max(2,int(np.ceil((s-left)/.0025))+1))[1:]:
            st=solve_ivp(evaluate,(s,goal),q.ravel(),method='DOP853',rtol=a.tol,atol=a.tol*.02,max_step=a.max_step,events=stop,t_eval=[s,goal],dense_output=False)
            hit=bool(len(st.t_events[0]))
            if hit:
                s=float(st.t_events[0][0]);q=st.y_events[0][0].reshape(shape)
            else:
                q=st.y[:,-1].reshape(shape);s=float(st.t[-1])
            diagnostics(s,q,row,True)
            item=dict(piece=j,start=initial,target=left,returns=bool(st.success),event=hit,end=s,nfev=st.nfev)
            ranges.append(item)
            a.out.with_suffix('.partial').write_text(json.dumps(dict(mode=M,reached=s,latest=records[-1],input=sha(a.cone))))
            if records[-1]['metric']>a.max_metric or not st.success or hit:
                success=False;break
        if not success:break
    raw=a.out.with_suffix('.npz');np.savez_compressed(raw,knots=steps,states=np.stack(snap),angles=th)
    result=dict(source=sha(Path(__file__)),cone=sha(a.cone),initial=sha(a.initial),fixed=sha(a.fixed),field=sha(a.field),
                mode=M,collocation=N,target=a.stop,reached=float(s),completed=success,arrays=sha(raw),ode=ranges,checks=records)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(M,s,records[-1],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('initial','cone','fixed','field','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--mode',type=int,default=40);p.add_argument('--n',type=int,default=256);p.add_argument('--stop',type=float,default=1.46)
    p.add_argument('--max-metric',type=float,default=3e-5);p.add_argument('--tol',type=float,default=2e-11);p.add_argument('--max-step',type=float,default=.0015)
    evolve(p.parse_args())
