"""Continue each actual first wave to a true K=0 section using its saved field."""
import numpy as np
from pathlib import Path
import time,json,hashlib,sys
from r940_propagate_the_two_new_radial_cells_from_every_mark_of_the_positive_closed_waist import D,pi,ab,dot,radius

def run(cfg,p,m,span,output):
    W=p['field'].copy();F=p['spatial'].copy();t=p['angle']
    n=len(W);h=2*pi/n;s0=float(p['s']);e=.5*s0
    c=cfg['C'];k=cfg['k'];meta=dict(C=c,k=k,depth=s0)
    S,ds,dd,hs,_,base=radius(s0,e,c,k,m)
    def at(s):
        x=min(1.,max(0.,(s-s0)/span))
        z=m*(1-x*x)
        H=hs+m*span*(x-x**3/3.)
        I=base+span*x*hs+m*span**2*(x*x/2-x**4/12)
        J=c*(1+k*I)
        return J,c*k*H,c*k*z/J,H,z,I
    dt0=cfg['max_step']/n
    r=cfg["R"]
    def coeff(s,W):
        J,j,d2,*_=at(s)
        Y,T=W.T; b=T/(J*J);a=(b*b-d2)*J/Y
        return J,j,d2,a,b,Y/J
    def rhs(s,W,F,dt):
        J,j,d2,a,b,circ=coeff(s,W)
        g=D(np.column_stack([b,J*a]),h)
        g[:,0]+=j*a
        if cfg['filter']>0:
            R=np.roll(W,-1,axis=0)-2*W+np.roll(W,1,axis=0)
            Q=np.roll(R,-1,axis=0)-2*R+np.roll(R,1,axis=0)
            g+=(cfg['filter']/dt0)*(np.roll(Q,-1,axis=0)-2*Q+np.roll(Q,1,axis=0))
        X,E,V,N=np.split(F,4,axis=1)
        v=b[:,None];u=a[:,None]
        return g,np.column_stack([V,v*N,u*N,-v*E-u*V])
    def details(s,W,F,travel,below):
        J,j,d2,a,b,circ=coeff(s,W)
        X,E,V,N=np.split(F,4,axis=1)
        v=.5*(abs(circ+a)+np.hypot(circ-a,2*b))
        z=int(np.argmax(v))
        def sup(A):return float(ab(A).max())
        err=[
            sup(D(X,h)-J*E),
            sup(D(E,h)+j*V-(J*circ[:,None])*N),
            sup(D(V,h)-j*E-(J*b[:,None])*N),
            sup(D(N,h)+(J*b[:,None])*V+(J*circ[:,None])*E)]
        ar=at(s)
        Y=F[:,3:].reshape(-1,3,3)
        loss=float(np.max(abs(Y@Y.swapaxes(1,2)-np.eye(3))))
        center=n//4
        return dict(s=float(s),minimum_Jc=float(W[:,0].min()),
            focal=float(r*v[z]),worst_angle=float(t[z]),worst_shape=[float(circ[z]),float(b[z]),float(a[z])],
            radius=sup(X),frame=loss,angular_error=err,center=float(a[center]),
            clearance=float(np.max(ab(X+r*N))),
            axis=list(map(float,X[center])))
    travel=0.;s=s0;step=0;stop=s0+span
    samples=[];cross=None;peak=-1;best=None
    X0=F.copy();Y0=W.copy()
    for target in np.linspace(s0,stop,25):
        while s<target-1.e-14:
            J,j,d2,a,b,circ=coeff(s,W)
            speed=np.max((np.sqrt(max(0.,d2))+abs(b))/(J*circ))
            dt=min(target-s,dt0,.4*h/max(.01,speed))
            if dt<1.e-12 or step>n*48:raise ArithmeticError('singular step')
            u,v=rhs(s,W,F,dt)
            p1,q1=rhs(s+dt/2,W+(dt/2)*u,F+(dt/2)*v,dt)
            p2,q2=rhs(s+dt/2,W+(dt/2)*p1,F+(dt/2)*q1,dt)
            p3,q3=rhs(s+dt,W+dt*p2,F+dt*q2,dt)
            W+=(dt/6)*(u+2*p1+2*p2+p3)
            F+=(dt/6)*(v+2*q1+2*q2+q3)
            s+=dt;step+=1
            if not np.isfinite(W).all() or W[:,0].min()<1e-5:
                raise ArithmeticError("circumferential inverse lost")
            J,j,d2,a,b,circ=coeff(s,W)
            focus=r*np.max(.5*(abs(circ+a)+np.hypot(circ-a,2*b)))
            early=False
            if focus>peak:
                peak=float(focus);best=(s,W.copy(),F.copy(),travel,early)
            if focus>1. and cross is None:cross=details(s,W,F,travel,early)
            if focus>cfg['stop_at']:break
        samples.append(details(s,W,F,travel,False))
        if peak>cfg['stop_at']:break
    row=dict(span=span,count=n,m=m,steps=step,goal=stop,start=meta,first=cross,
        worst=details(*best),end=samples[-1],trace=samples)
    if abs(s-stop)<1.e-11:
        J,j,_,a,b,kp=coeff(stop,W)
        X,E,V,N=np.split(F,4,axis=1)
        center=X+r*N
        omega=J*(kp[:,None]*V-b[:,None]*E)+j*N
        # Test signed distance of each center from every plane, and
        # divide by spatial squared separation to distinguish near directions.
        def exposure():
            best=(float("inf"),0,0)
            for i in range(0,n,128):
                g=N[i:i+128];x=center[i:i+128]
                v=center[None,:,:]-x[:,None,:]
                Q=np.einsum("ijk,ik->ij",v,g)
                z=np.einsum("ijk,ijk->ij",v,v)
                q=Q/np.maximum(z,1.e-30)
                q[np.arange(len(g)),i+np.arange(len(g))]=np.inf
                v0,u0=np.unravel_index(q.argmin(),q.shape)
                best=min(best,(float(q[v0,u0]),int(i+v0),int(u0)))
            return best
        nvec=N*(-1)
        az=np.unwrap(np.arctan2(nvec[:,1],nvec[:,0]))
        coslope=np.diff(np.r_[az,az[0]+2*pi])/h
        u=n//4
        row['rim']=dict(rate=j,J=J,closure=float(abs(a*kp-b*b).max()),
                  curvature=float(kp.min()),mixed=float(abs(b).max()),
                  Gauss_slope=float(coslope.min()),
                  weak_graph=float(N[:,2].min()),long_excess=float(X[0,0]-J),
                  rolled_exposure=exposure(),max_center=float(ab(center).max()),
                  x=X[0].tolist(),y=X[u].tolist(),normal_x=nvec[0].tolist(),
                  normal_y=nvec[u].tolist(),om_y=float(omega[:2*u+1,1].min()),
                  om_phi=float(t[omega[:2*u+1,1].argmin()]),
                  sign_y=float(omega[u,1]))
    print('PARABOLIC_END',json.dumps({z:row[z] for z in ['m','span','steps','rim'] if z in row}
        | dict(focal=peak,radius=row['end']['radius'],closure=row['end']['angular_error'])),flush=True)
    path=output/f'true-rim-{m:.3f}-{span:.4f}.npz'
    np.savez_compressed(path,s=s,field=W,spatial=F,angle=t,at_peak=best[0],field_peak=best[1],
                          spatial_peak=best[2],J=at(s)[0],Jp=at(s)[1])
    print('RIM_FIELD',path.name,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    path.with_suffix('.json').write_text(json.dumps(row))
    
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    output=Path(sys.argv[2]);output.mkdir(exist_ok=True)
    for descriptor in cfg['inputs']:
        f=Path(descriptor['file'])
        assert hashlib.sha256(f.read_bytes()).hexdigest()==descriptor['sha']
        p=np.load(f,allow_pickle=False)
        for span in cfg['spans']:
            try:run(cfg,p,descriptor['m'],span,output)
            except ArithmeticError as exc:print('SINGULAR',descriptor['m'],span,str(exc),flush=True)
if __name__=='__main__':main()
