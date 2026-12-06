"""Two true metric constraints on each returning material ray.

The two physical unknowns are its ambient vertical height and the angular
argument of its horizontal belt development. Both velocities obey the
radial speed and shear prescribed by the complete saved initial metric.
The only remaining metric equation is the angular component.
"""
from pathlib import Path
import sys,json
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import resample
import physical,cap,belt
from physical import dot,rotation,J2,bump,poly
from qreturn import controlled_clock
Baseline=physical.Source

class Recovered(Baseline):
    def __init__(self,t,n):
        if not Path('actual-hard.npz').exists():
            super().__init__(t,n);return
        self.n=n;self.phase=t;self.s=np.arange(n)*cap.PERIOD/n
        arch=np.load('actual-hard.npz');J=arch['jets'][-1];size=len(J)
        phase=np.exp(2j*np.pi*np.fft.fftfreq(size,d=cap.PERIOD/size)*(.32*t/.95))
        J=resample(np.fft.ifft(np.fft.fft(J,axis=0)*phase[:,None,None],axis=0).real,n,axis=0)
        X,V,Ps,VV,Vs,SS=J.transpose(1,0,2);P=np.cosh(.18*.30);E=Ps/P
        N=np.cross(E,V);N/=np.linalg.norm(N,axis=1)[:,None]
        k=dot(SS,N)/P**2;m=dot(Vs,N)/P
        state=np.column_stack((np.arctan((.18+m)/k),np.arctan((.18-m)/k),X,E,V,N))
        self.grid=np.linspace(0,.462,155);mid=100
        if abs(self.grid[mid]-.30)>1.e-12:raise ValueError('hard edge does not coincide with grid')
        q=np.empty((len(self.grid),n,14));q[mid]=state
        freq=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n)
        def ds(a):return np.fft.ifft(np.fft.fft(a,axis=0)*freq[:,None],axis=0).real
        belt.D=.18
        for sign,bound in [(-1,-1),(1,len(q))]:
            y=state.copy()
            for i in range(mid+sign,bound,sign):
                v=self.grid[i-sign];dt=(self.grid[i]-v)/6
                for b in range(6):
                    z=v+b*dt;a=belt.rhs(z,y,ds);h=belt.rhs(z+dt/2,y+dt*a/2,ds)
                    c=belt.rhs(z+dt/2,y+dt*h/2,ds);d=belt.rhs(z+dt,y+dt*c,ds)
                    y+=dt*(a+2*h+2*c+d)/6
                q[i]=y
        self.spline=CubicSpline(self.grid,q,axis=0)

def azimuth_field(source,v,psi):
    n=source.n
    h=cap.PERIOD/n
    b=np.floor(psi/h).astype(int)
    f=psi/h-b
    idx=np.clip(np.searchsorted(source.grid,v)-1,0,len(source.grid)-2)
    c=source.spline.c;t=(v-source.grid[idx])[:,None]
    seq=np.arange(n);result=np.zeros((n,14))
    for k in range(-2,4):
        j=(seq+b+k)%n;w=np.ones(n)
        for l in range(-2,4):
            if l!=k:w*=((f-l)/(k-l))
        val=((c[0,idx,j]*t+c[1,idx,j])*t+c[2,idx,j])*t+c[3,idx,j]
        result+=w[:,None]*val
    a,b=result[:,0],result[:,1];X,E,V,N=[result[:,i:i+3] for i in (2,5,8,11)]
    p,q=np.tan(a),np.tan(b);k=.36/(p+q);m=.18*(p-q)/(p+q);nn=-.36*p*q/(p+q)
    P=np.cosh(.18*v);dp=.18*np.sinh(.18*v)
    return X,P[:,None]*E,V,(-(P*dp)[:,None]*V+(P*P*k)[:,None]*N),dp[:,None]*E+(P*m)[:,None]*N,nn[:,None]*N

def verify_world(X,reference,y,frames):
    # Differentiate the one literal Fourier/quintic world map between nodes.
    # Compare with the target sampled independently at the same shifted rays.
    from math import comb
    n=X.shape[1];omega=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n)
    def az(a,k):
        f=omega**k*np.exp(omega*cap.PERIOD/(2*n))
        # Even grids use the real cosine for their Nyquist coefficient.
        f[n//2]=(((-np.pi*n/cap.PERIOD*1j)**k)*np.exp(-.5j*np.pi)).real
        return np.fft.ifft(np.fft.fft(a,axis=1)*f[None,:,None],axis=1).real
    h=np.diff(y)[:,None,None]
    def control(j):
        x,v,a=j[:,:,0],j[:,:,1],j[:,:,3]
        return np.stack((x[:-1],x[:-1]+h*v[:-1]/5,x[:-1]+2*h*v[:-1]/5+h*h*a[:-1]/20,
            x[1:]-2*h*v[1:]/5+h*h*a[1:]/20,x[1:]-h*v[1:]/5,x[1:]))
    cc=control(X);cr=control(reference)
    def jets(c,z):
        rows=[]
        for order in range(3):
            d=5-order
            B=np.array([comb(d,k)*z**k*(1-z)**(d-k) for k in range(d+1)])
            rows.append(np.tensordot(B,c,axes=(0,0)))
            if order<2:c=np.diff(c,axis=0)*d/h[None]
        x,v,a=rows;return np.stack((az(x,0),az(v,0),az(x,1),az(a,0),az(v,1),az(x,2)),axis=2)
    overall=np.zeros(3);peak=0.;gmax=0.;refmax=0.;nodal=0.
    for z in (.25,.5,.75):
        v=y[:-1]+z*np.diff(y)
        j=jets(cc,z);jr=jets(cr,z);point=[]
        for i,b in enumerate(v):
            idx=min(4,np.searchsorted(frames.split[1:-1],b,side='right'))
            point.append(frames.spl[idx](b))
        point=np.asarray(point);T=np.stack((az(point[:,:,1],0),az(point[:,:,2],0)),axis=2)
        target=T@T.swapaxes(2,3);A=np.linalg.inv(np.linalg.cholesky(target))
        def err(g):return A@(g-target)@A.swapaxes(2,3)
        g=j[:,:,1:3]@j[:,:,1:3].swapaxes(2,3)
        gv=err(g);base=err(jr[:,:,1:3]@jr[:,:,1:3].swapaxes(2,3))
        E=np.linalg.eigvalsh(gv);gmax=max(gmax,float(np.max(abs(E))))
        refmax=max(refmax,float(np.max(abs(np.linalg.eigvalsh(base)))))
        overall=np.maximum(overall,np.max(abs(gv[:,:,[0,0,1],[0,1,1]]),axis=(0,1)))
        N=np.cross(j[:,:,1],j[:,:,2]);N/=np.linalg.norm(N,axis=2)[:,:,None]
        hl=j[:,:,[3,4,4,5]]@N[:,:,:,None];hl=hl.reshape(*hl.shape[:2],2,2)
        W=np.linalg.inv(np.linalg.cholesky(g));peak=max(peak,float(np.max(abs(np.linalg.eigvalsh(W@hl@W.swapaxes(2,3))))))
    return dict(gram=gmax,relative_entries=overall.tolist(),peak=peak,reference_reconstruction_error=refmax,
                independent_sites=int(3*(len(y)-1)*n))

class Sweep:
    def __init__(self,t,n,fine,c):
        physical.Source=Recovered
        self.W=w=physical.PhysicalReturn(t,n,fine);self.s=w.s;self.n=n
        self.c=c
        self.om=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n);self.om[n//2]=0
        self.spect=np.exp(-(np.abs(np.fft.fftfreq(n)*n)/(.32*n))**12)
        self.split=[.30,.34,.94,.98,1.22,1.34];self.spl=[]
        for a,b in zip(self.split,self.split[1:]):
            ix=(w.y>=a-1.e-9)&(w.y<=b+1.e-9);self.spl.append(CubicSpline(w.y[ix],w.ref[ix],axis=0))
        self.low=self.W.S.jets(np.full((1,n),.30))
        self.H0=self.low[0][0,:,1];self.hs=self.low[1][0,:,1];self.hss=self.low[3][0,:,1]
    def ds(self,a,k=1):
        return np.fft.ifft(np.fft.fft(a,axis=0)*(self.om**k*self.spect).reshape((self.n,)+(1,)*(a.ndim-1)),axis=0).real
    def at(self,y,state,record=False):
        w=self.W;m=len(w.modes);co=self.c
        r=np.array([[poly(np.array([y]),i,d)[0] for i in range(3)] for d in range(3)])
        ii=np.array([i for i,k,tr in w.modes]);r=r[:,ii]
        rc=controlled_clock(y,.30,.04,.06);bb=bump(np.array([y]))
        j,jy,jyy=[a+b[0]*w.price+(rad*co[:m])@w.spec for a,b,rad in zip(rc,bb,r)]
        if j.min()< -1.e-7 or j.max()>.462:raise ValueError('curve evaluation exceeded radial range')
        t,ty,tyy=[(rad*co[m:])@w.spec for rad in r];js=self.ds(j);ts=self.ds(t)
        B=w.S;psi,dh=state.T
        sigs=1+self.ds(psi);hs=self.hs+self.ds(dh)
        i=min(4,np.searchsorted(self.split[1:-1],y,side='right'))
        ref=self.spl[i](y);Y0,Q0,P0,QQ0,PQ0,PP0=ref.transpose(1,0,2)
        G0=dot(Q0,Q0);F0=dot(Q0,P0);E0=dot(P0,P0)
        X,U,V,UU,UV,VV=[x[:,[0,2]] for x in azimuth_field(B,j,psi)]
        def rot(X):return rotation(t,X)
        x=rot(X);A=rot(U);v=rot(V);Ds=v*js[:,None]+ts[:,None]*J2(x)
        Dy=v*jy[:,None]+ty[:,None]*J2(x)
        sx=A*sigs[:,None]+Ds;speed=np.linalg.norm(A,axis=1);e=A/speed[:,None]
        off=dot(e,Dy);perp=Dy-e*off[:,None]
        u=dot(e,sx);h=hs;d=F0-dot(perp,sx);den=u*u+h*h
        disc=(G0-dot(perp,perp))*den-d*d
        if min(disc)<=0 or min(den)<1.e-12:raise ValueError(('unavailable real motion branch',y,float(min(disc))))
        root=np.sqrt(disc);speed_along=(d*u-root*h)/den
        hy=(d*h+root*u)/den;sigy=(speed_along-off)/speed
        if min(hy)<=0 or min(sigs)<=0:raise ValueError(('height or angular fold',y,float(min(hy)),float(min(sigs))))
        out=np.column_stack((sigy,hy))
        if not record:return out
        vxy=A*sigy[:,None]+Dy
        def lift(a,h):return np.column_stack((a[:,0],h,a[:,1]))
        J0=lift(x,self.H0+dh);P=lift(sx,hs);Q=lift(vxy,hy)
        ssy=self.ds(sigy);hsy=self.ds(hy)
        def acc(a,b,p,q,t_a,t_b,sig_ab,j_ab,t_ab):
            za=U*a[:,None]+V*p[:,None];zb=U*b[:,None]+V*q[:,None]
            sq=UU*(a*b)[:,None]+UV*(a*q+b*p)[:,None]+VV*(p*q)[:,None]+U*sig_ab[:,None]+V*j_ab[:,None]
            return rot(sq+J2(za)*t_b[:,None]+J2(zb)*t_a[:,None]+J2(X)*t_ab[:,None]-X*(t_a*t_b)[:,None])
        PP=lift(acc(sigs,sigs,js,js,ts,ts,self.ds(psi,2),self.ds(j,2),self.ds(t,2)),self.hss+self.ds(dh,2))
        PQ=lift(acc(sigs,sigy,js,jy,ts,ty,ssy,self.ds(jy),self.ds(ty)),hsy)
        fixed=acc(sigy,sigy,jy,jy,ty,ty,0*sigy,jyy,tyy)
        K=np.stack((np.column_stack((dot(vxy,A),hy)),np.column_stack((dot(sx,A),hs))),axis=1)
        rhs=np.column_stack((dot(Q0,QQ0)-dot(vxy,fixed),dot(Q0,PQ0)+dot(P0,QQ0)-dot(PQ,Q)-dot(sx,fixed)))
        syy,hyy=np.linalg.solve(K,rhs[:,:,None]).squeeze(2).T
        QQ=lift(fixed+A*syy[:,None],hyy)
        J=np.stack((J0,Q,P,QQ,PQ,PP),axis=1);T=J[:,1:3];G=T@T.swapaxes(1,2)
        N=np.cross(Q,P);N/=np.linalg.norm(N,axis=1)[:,None]
        ii=np.stack((dot(QQ,N),dot(PQ,N),dot(PQ,N),dot(PP,N)),axis=1).reshape(-1,2,2)
        Z=np.linalg.inv(np.linalg.cholesky(G));curv=np.linalg.eigvalsh(Z@ii@Z.swapaxes(1,2))
        base=ref[:,1:3]@ref[:,1:3].swapaxes(1,2)
        W=np.linalg.inv(np.linalg.cholesky(base));err=W@(G-base)@W.swapaxes(1,2)
        return J,N,err,curv,np.array([min(sigs),min(disc),min(hy)])
    def run(self,micro):
        s=self.s;y=self.W.y;state=np.zeros((len(s),2));rows=[];fail=None
        for i,h in enumerate(y):
            try:
                if i:
                    dt=(y[i]-y[i-1])/micro
                    for k in range(micro):
                        t=y[i-1]+k*dt
                        a=self.at(t,state);b=self.at(t+dt/2,state+dt*a/2)
                        c=self.at(t+dt/2,state+dt*b/2);d=self.at(t+dt,state+dt*c)
                        state=state+dt*(a+2*b+2*c+d)/6
                rows.append(self.at(h,state,True))
            except (ValueError,np.linalg.LinAlgError) as e:
                fail=str(e);break
        S,N,e,k,g=(np.asarray(a) for a in zip(*rows));metric=np.linalg.eigvalsh(e)
        ids=np.unravel_index(np.argmax(abs(metric)),metric.shape);y=y[:len(rows)]
        directory=Path('out');directory.mkdir(exist_ok=True)
        np.savez_compressed(directory/f'true-radial-and-shear-solution-{self.n}.npz',s=s,y=y,six=S,N=N,gram_error=e,
            curvatures=k,positive_margins=g,field_coefficients=self.c,terminal_shift=state[:,0])
        report=dict(phase=self.W.t,angular=self.n,radial=len(y),last_y=float(y[-1]),failure=fail,
            peak_gram=float(np.max(abs(metric))),gram_entries=np.max(abs(e),axis=(0,1)).tolist(),
            curvature=float(np.max(abs(k))),support=float(np.min(dot(S[:,:,0],N))),positive_margins=np.min(g,axis=0).tolist(),
            terminal_height=[float(S[-1,:,0,1].min()),float(S[-1,:,0,1].max())],
            worst=[float(y[ids[0]]),float(s[ids[1]])])
        if len(rows)>=2:
            report['independent_world']=verify_world(S,self.W.ref[:len(rows)],y,self)
        print('TWO_PHYSICAL_METRIC_CONSTRAINTS',json.dumps(report),flush=True)
        return report
def main():
    t=float(sys.argv[1]);z=np.load('prior-height.npz');c=z['coefficients'];rows=[]
    for n,fine,micro in ((192,False,2),(384,True,2)):
        rows.append(Sweep(t,n,fine,c).run(micro))
    Path('out/report.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
