"""Boundary rotation, translation, degree and moment tests on each parabolic section.
Meridian arclength s, material angle phi. The base arc normal points inward.
All angular fluxes act on the periodic circle, without a poststep closure force.
"""
import numpy as np
from pathlib import Path
import time,json,hashlib,sys
pi=np.pi

def D(a,h):
    return (8*(np.roll(a,-1,axis=0)-np.roll(a,1,axis=0))+
        np.roll(a,2,axis=0)-np.roll(a,-2,axis=0))/(12*h)

def ab(a):return np.sqrt(np.sum(a*a,axis=-1))
def dot(a,b):return np.sum(a*b,axis=-1)

def polar_hulls(X,T,V,N,J,j,k,b):
    from scipy.optimize import linprog
    omega=J*(k[:,None]*V-b[:,None]*T)+j*N
    trans=J*T-np.cross(omega,X)
    rel=omega-np.array([0.,0.,1.])
    n=len(X)
    # Optimize over a real inscribed polytope. Add only currently violated
    # angular inequalities but check the whole discrete rim after every LP.
    take=np.arange(0,n,n//32)
    z=(np.arange(72)+.5)/72
    ph=np.arange(72)*pi*(3-np.sqrt(5))
    a=np.sqrt(1-z*z)
    normals=np.vstack([np.eye(3),np.column_stack([a*np.cos(ph),a*np.sin(ph),z])])
    normals=np.vstack([normals,-normals])
    points=[]
    for d in normals:
        c=trans@d
        R=np.cross(d,rel)
        ids=np.arange(0,n,n//32)
        for step in range(60):
            A=R[ids]@X[take].T
            obj=np.r_[np.zeros(len(take)),1.]
            L=linprog(obj,A_ub=np.column_stack([A,-np.ones(len(A))]),b_ub=-c[ids],
                      A_eq=np.r_[np.ones(len(take)),0.][None],b_eq=[1.],
                      bounds=[(0.,1.)]*len(take)+[(None,None)],method='highs')
            if not L.success:raise ArithmeticError(L.message)
            wt=np.maximum(0.,L.x[:-1])
            wt=wt/wt.sum();P=wt@X[take]
            v=c+R@P;idx=int(v.argmax())
            if v[idx]-L.fun<3e-7 or idx in ids:break
            ids=np.append(ids,idx)
        points.append((float(v.max()),dict(center=P.tolist(),direction=d.tolist(),
              lower=float(L.fun),constraints=len(ids),index=int(v.argmax()),
              coefficients=[[int(t),float(q)] for t,q in zip(take,wt) if q>1.e-10])))
    best=min(points,key=lambda e:e[0])
    return dict(upper=best[0],**best[1])

def unit_price(X,E,V,N,J,q,r,H):
    from scipy.spatial import ConvexHull
    from scipy.optimize import linprog
    # E=real angular velocity, V=real translation at the ambient origin
    n=len(X);all_rows=[]
    for i,sign,mark in [(0,1,0),(1,-1,n//4)]:
        a=X[mark,i];z=X[mark,2];v0=N[mark,2]/N[mark,i]
        be=np.arctan(v0);f=sign*(q*np.hypot(1.,v0)+v0)
        B=sign*(a-J)
        idx=np.arange(-n//4,n//4+1) if i==0 else np.arange(n//2+1)
        triples=np.column_stack([E[idx,2],-sign*E[idx,i],sign*(1-2*i)*V[idx,1-i]])
        K=np.vstack([triples,[E[:,2].min(),0.,0.],[E[:,2].max(),0.,0.]])
        cell=ConvexHull(K)
        F=cell.equations
        # On zeta=1 retain the same joint weight for M and tau.
        u=np.linspace(be,pi/2,257)
        p=r*(np.sin(u)-np.sin(be))
        h=r*(np.cos(u)-np.cos(be)-q*(u-be))
        g=r*(1.-np.sin(u))
        j=r*(np.cos(u)-(pi/2-u))
        if sign<0:p*=0;h*=0
        else:g*=0;j*=0
        # Maximize an admissible B at fixed M and tau, simultaneously.
        D=np.vstack([np.column_stack([F[:,1],F[:,2],np.zeros(len(F))]),
           np.column_stack([z+p,np.ones_like(u),np.ones_like(u)]),
           np.column_stack([g-H,-np.ones_like(u),np.zeros_like(u)])])
        rhs=np.r_[-F[:,0]-F[:,3],-h,-j]
        lp=linprog([0.,0.,-1.],A_ub=D,b_ub=rhs,bounds=[(0.,None),(None,None),(None,None)])
        B0=f*(H-z)-max(0.,float((g*f+j).max())) if f>0 else 0.
        if not lp.success and lp.status!=2:raise ArithmeticError(lp.message)
        interior=float(lp.x[2]) if lp.success else None
        best=max(B0,interior if interior is not None else 0.)
        all_rows.append(dict(required=float(B),entry=float(B0),interior=interior,
                gap=float(best-B),argmax=lp.x[:2].tolist() if lp.success else None))
    return all_rows

def winding(P,Q,orient):
    # The input is a closed path, oriented as the actual boundary.
    A=P[:-1];D=np.diff(P,axis=0);B=P[1:]
    q=np.asarray(Q)
    def dist(z):
        s=np.einsum('ij,ij->i',z-A,D)/np.maximum(1.e-44,np.sum(D*D,axis=1))
        return float(np.linalg.norm(A+D*np.clip(s,0.,1.)[:,None]-z,axis=1).min())
    def wind(z):
        d=P-z
        t=np.arctan2(d[:,1],d[:,0])
        return int(round((np.unwrap(t)[-1]-t[0])/(2*pi)))
    grid=np.unique(P[:,0]);t=(grid[:-1]+grid[1:])*.5
    candidates=[];low=high=0
    for x in t:
        if np.any(A[:,0]==x):continue
        cross=(A[:,0]<x)!=(B[:,0]<x)
        U=A[cross];V=D[cross]
        if not len(V):continue
        yy=U[:,1]+V[:,1]*(x-U[:,0])/V[:,0]
        idx=yy.argsort()
        s=orient*np.sign(V[idx,0]).cumsum()
        eta=yy[idx]
        low=min(low,int(s.min()));high=max(high,int(s.max()))
        for j in np.flatnonzero(s[:-1]<0):
            if eta[j+1]-eta[j]>1.e-11:candidates.append((x,(eta[j]+eta[j+1])*.5))
    best=None
    for z in candidates[::max(1,len(candidates)//450)]:
        z=np.array(z);d=dist(z)
        if best and d<=best['clearance']:continue
        s=orient*wind(z)
        if s<0:best=dict(oriented=s,clearance=d,point=z.tolist())
    area=float(.5*(A[:,0]*B[:,1]-A[:,1]*B[:,0]).sum())
    return dict(check=[wind(q) if dist(q)>1e-11 else None,dist(q)],signed_area=area,oriented_range=[low,high],failure=best)

def both_maps(X,E,V,N,J,q,k,b):
    n=len(X);omega=J*(k[:,None]*V-b[:,None]*E)+q*N
    t=J*E-np.cross(omega,X)
    Z=np.column_stack([omega[:,2],t[:,2]])
    # Use both true mirrors on the first quadrant. Record the size of the parity projection.
    F=Z[:n//4+1].copy()
    h=float(X[:,2].min())
    G=np.column_stack([t[:,1]-h*omega[:,0],-t[:,0]-h*omega[:,1]])[:len(F)]
    error=float(max(abs(F[0,1]),abs(F[-1,1]),abs(G[0,1]),abs(G[-1,0])))
    F[0,1]=F[-1,1]=G[0,1]=G[-1,0]=0.
    Z=np.r_[Z,Z[:1]]
    pole=Z-np.array([1.,0.]);ang=np.unwrap(np.arctan2(pole[:,1],pole[:,0]))
    return dict(vertical=winding(np.vstack([F,F[0]]),[1.,0.],1),
        horizontal=winding(np.vstack([G,[0.,0.],G[0]]),[0.,0.],-1),
        axis_projection=error,full_wind=float((ang[-1]-ang[0])/(2*pi)),
        pole_vertex_distance=float(ab(pole).min()),height=h)

def budget(X,o,t,H):
    def wedge(f,g):
        return float(.5*np.sum(f*np.roll(g,-1)-g*np.roll(f,-1)))
    W=np.array([-wedge(o[:,(i+1)%3],o[:,(i+2)%3]) for i in range(3)])
    I=np.array([wedge(o[:,i],t[:,i]) for i in range(3)])
    R=.5*I.sum()-I;z=X[:,2].min()
    def interval(h):
        S=.5*I.sum()-h*W[2]
        L=-wedge(t[:,0]+h*o[:,1],t[:,1]-h*o[:,0])
        return dict(height=float(h),support=float(S),area=L,
                    room=[float(L-(z-h)*S),float((H-h)*S-L)])
    return dict(normal=W.tolist(),physical=R.tolist(),
                tests=[interval(z),interval(float(X[:,2].max()))],
                intercepts=[float(.5*I.sum()-X[m,2]*W[2]-X[m,i]*R[i]/H)
                    for i,m in enumerate([0,len(X)//4])])

def mirror(X,T,V,N,J,j,k,b,r,cap):
    from scipy.spatial import ConvexHull
    omega=J*(k[:,None]*V-b[:,None]*T)+j*N
    n=len(X)
    records=[]
    for i,mark,sign in [(0,0,1),(1,n//4,-1)]:
        a=X[mark,i];Z=X[mark,2];v0=N[mark,2]/N[mark,i]
        f0=sign*(j*np.hypot(1,v0)+v0)
        sel=np.arange(-n//4,n//4+1) if i==0 else np.arange(n//2+1)
        B=np.vstack([omega[sel][:,[i,2]],[[0.,omega[:,2].min()],[0.,omega[:,2].max()]]])
        B=B[ConvexHull(B).vertices];R=np.roll(B,-1,axis=0)
        m=(B[:,1]-1)*(R[:,1]-1)<=0
        d=B[m];e=R[m];t=(1-d[:,1])/(e[:,1]-d[:,1])
        val=-sign*(d[:,0]+t*(e[:,0]-d[:,0]))
        w=max(0.,float(np.nanmax(val))) if len(val) else 0.;M=max(w,f0)
        beta=np.linspace(np.arctan(v0),pi/2,8193)
        v=np.tan(beta);C=np.cos(beta);P=np.full_like(v,M)
        for sl in np.linspace(-1.,7.,513):
            u=np.max(sign*(sl*(1-B[:,1])-B[:,0]))
            if sl>v0:u=u+np.maximum(0.,sl-v)*(f0-u)/(sl-v0)
            P=np.minimum(P,u)
        loss=r*np.trapezoid((M-P)*C,beta)
        records.append(dict(horizontal=float(np.max(-sign*B[:,0])),unit=float(w),initial=float(f0),
            intercept=float(a),excess=float(sign*(a-J)),loss=float(loss),room=float((cap-Z)*M-loss-sign*(a-J)),
            min_height=float(Z+(sign*(a-J)+loss)/max(M,1e-12))))
    return dict(tilt=records,areas=budget(X,omega,J*T-np.cross(omega,X),cap),maps=both_maps(X,T,V,N,J,j,k,b),joint=unit_price(X,omega,J*T-np.cross(omega,X),N,J,j,r,cap))

def run(cfg,p,scale,stride,output):
    from scipy.special import betaln,betainc
    from scipy.optimize import brentq
    m=scale
    F=p['spatial'][::stride].copy();W=p['field'][::stride].copy()
    n=len(W);h=2*pi/n;t=h*np.arange(n)
    L=cfg['length'];w=np.array(cfg['weights']);ix=np.arange(len(w))
    aa=1+ix;bb=len(w)+1-ix
    f=np.exp(betaln(aa+.5,bb)-betaln(aa,bb))
    J0=float(p['J']);jp=float(p['Jp'])
    def at(s):
        y=1-s/L;x=y*y
        u=betainc(aa,bb,x)
        I=y*u-f*betainc(aa+.5,bb,x)
        Z=2*y*(x**(aa-1))*((1-x)**(bb-1))*np.exp(-betaln(aa,bb))
        J=scale*L*(y-I@w)+(1-scale)*(J0+s*jp)
        j=scale*(u@w-1)+(1-scale)*jp
        return J,j,-scale*(Z@w)/(L*J)
    assert max(abs(at(0)[0]-J0),abs(at(0)[1]-jp))<1e-10
    s0=0.;span=brentq(lambda s:at(s)[2],.195,.245)
    meta=dict(scale=scale,stride=stride)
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
        row['polar']=polar_hulls(X,E,V,N,J,j,kp,b)
        row['slices']=mirror(X,E,V,N,J,j,kp,b,r,cfg['ceiling'])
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
    print('PARABOLIC_END',json.dumps({z:row[z] for z in ['m','span','steps','rim','slices','polar','count'] if z in row}
        | dict(stop=float(s),first=None if cross is None else cross['s'],focal=peak,radius=row['end']['radius'],closure=row['end']['angular_error'])),flush=True)
    path=output/f'outer-band-{m:.3f}-{n}.npz'
    np.savez_compressed(path,s=s,field=W,spatial=F,angle=t,at_peak=best[0],field_peak=best[1],
                          spatial_peak=best[2],J=at(s)[0],Jp=at(s)[1])
    print('RIM_FIELD',path.name,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    path.with_suffix('.json').write_text(json.dumps(row))
    

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    output=Path(sys.argv[2]);output.mkdir(exist_ok=True)
    vals=[]
    for i,e in enumerate(cfg['inputs']):
        fn=Path(e['file']);assert hashlib.sha256(fn.read_bytes()).hexdigest()==e['sha']
        P=np.load(fn,allow_pickle=False)
        J,j=float(P['J']),float(P['Jp'])
        k,b=P['field'].T
        M=mirror(*np.split(P['spatial'],4,axis=1),J,j,k/J,b/J**2,cfg['R'],cfg['ceiling'])
        candidate=polar_hulls(*np.split(P['spatial'],4,axis=1),J,j,k/J,b/J**2)
        vals.append([fn.name,M,candidate])
        print('MIRROR_PRICE',json.dumps(vals[-1]),flush=True)
        if i==cfg['which']:selected=P
    (output/'mirrors.json').write_text(json.dumps(vals,indent=2))
    for strength in cfg['strengths']:
        for stride in cfg['strides']:
            try:run(cfg,selected,strength,stride,output)
            except ArithmeticError as exc:print('LOST',strength,stride,str(exc),flush=True)
if __name__=='__main__':main()
