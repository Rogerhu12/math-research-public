"""A fixed spherical cap with a finite, exactly isometric parabolic tongue on its receiving annulus."""
from pathlib import Path
import json,sys,math
import numpy as np
from scipy.optimize import brentq,least_squares
from numpy.polynomial.legendre import leggauss
from flint import arb
import base,deep,latitude as old
from deep import rat,box,sq,dot,norm
from latitude import b,rs,R,S,E,cz,edge,params
out=Path('parabolic');out.mkdir(exist_ok=True)
nu0=rat(11,50);co0=(1-nu0*nu0).sqrt();delta=rat(3,1000);a=rs
def parameter(t):return t/100+rat(2,25)*t**512
def whole_gate(t,x,y,wide=False):
    _,mu,_,_,_=params(t)
    if not(mu>0 and mu*E<1 and E/mu<1):return False
    F,N,_=base.sadd(t,x,y,64);A=[v-R*n-(cz if i==2 else 0) for i,(v,n) in enumerate(zip(F,N))]
    rad=sum(sq(v) for v in A);th=parameter(t)
    if rad>b*b:return True
    ph=old.spin(t);cp,sp=ph.cos(),ph.sin()
    # Reflections in both native axes produce four world points. The dangerous horizontal
    # supporting projection is maximized by the sum of absolute projected components.
    xx=abs(A[0]*cp)+abs(A[1]*sp);s=co0*xx+nu0*A[2];g=nu0*xx-co0*A[2]
    # For all cylinder supports z+tan(theta)y <= a-delta-R/cos(theta).
    # A uniform strict gap also separates the two active physical source regions.
    return s+th.tan()*max(arb(0),g.upper())<a-delta-R/th.cos()-rat(1,1000)
def exact_upper_norm():
    g=rat(57,200).acos()
    g0=nu0.acos();bmax=rat(9,100)
    # At nu=.282 all upper sphere directions have support at most b*cos(gap+theta).
    # Prove the material top cap plus a full stationary collar is present.
    gap=g0-rat(282,1000).acos()
    def plane(th):return (a-delta)*th.cos()-R-b*(gap+th).cos()
    for i in range(256):
        q=box(bmax*i/256,bmax*(i+1)/256)
        if not plane(q)>0:raise ValueError(('fixed cap',i,str(plane(q))))
    # At t=0 the cut is strictly between the two exact latitude barriers.
    beta=(1-delta/b).acos()
    assert (g0-beta).cos()<rat(282,1000) and (g0+beta).cos()>edge
    hard=rat(6,100);x=rat(25,1000)
    assert sq(b-delta)+sq(hard)+sq(x)<b*b
    # Directional bounds for the whole planar material tongue in its initial configuration.
    hard_r=(sq(a-delta)+sq(hard)+sq(x)).sqrt()
    assert ((a-delta)*nu0-hard*co0)/hard_r>rat(19,100)
    assert x/((a-delta)*co0-rat(25,1000)*nu0)<rat(34,1000)
    turn=rat(9,100)*(10*rat(3,5)**3-15*rat(3,5)**4+6*rat(3,5)**5)
    assert turn>rat(61,1000) and rat(9,100)/rat(1,10)*rat(15,8)<1/R
    return dict(common_face_end_turn=str(turn),material_face_edge='s=.06,x=+-.025',cut_normal_z=str(nu0),
      support_radius='b-.003',initial_tongue_direction_z_lower='>.19',true_complete_static_collar_z='>=.282',old_mixed_margin='>=.048513')
def route_data():
    olddir=next(Path('input').rglob('all-directed-marked-chord-and-separating-latitude-costs.npz')).parent
    # All eight certified lower label blocks were downloaded into distinct directories.
    fs=list(Path('input').rglob('all-directed-marked-chord-and-separating-latitude-costs.npz'))
    if len(fs)!=8:raise ValueError(('missing earlier distinct blocks',len(fs)))
    return fs
def base_route():
    mm=1000
    for f in route_data():
        z=np.load(f);gap=int((z['initial_lb_units']-z['full_time_node_chord_upper_units']-z['continuum_allowance_units']).min())/int(z['units']);mm=min(mm,gap)
    assert mm>=.0485129
    # At t=0 the original two barrier stations are intact and only the middle leg is shortened.
    # Its radial projection can lose at most pi*delta. The .285 to .282 collar costs
    # two endpoint arcs, on a true sphere throughout; minuscule smoothing loses <.0002.
    fee=arb.pi()*delta+2*a*(rat(282,1000).acos()-rat(285,1000).acos())+rat(2,10000)
    assert fee<rat(25,1000)
    return dict(original_smallest=int(round(mm*1e6))/1e6,extra_allowance=str(fee),remaining_all_393216_rectangles='>.0235')
def sector(band):
    # No old time-distance solver is repeated: new endpoints are a small two-dimensional
    # wedge at the moving tongue rather than the old .285 circle.
    lbids=np.arange(64*band,64*(band+1));n=768;nb=512;Q=old.Q;k=np.arange(n)
    C=np.array([old.round_point(old.circle(edge,i,n),rat(1,1000000)) for i in range(n)],dtype=np.int64)
    G=old.length(np.array([old.round_point(old.lower(arb(0),int(i),nb),rat(75,1000000)) for i in lbids])[:,None],C[None,:])-135
    tt=old.times();world=np.stack([np.array([old.round_point(old.lower(t,int(i),nb),rat(75,1000000)) for i in lbids]) for t in tt])
    result=[];phis=list(range(-4,5))
    for zi in range(20):
        z=rat(190+5*zi,1000);U=np.array([old.round_point(old.circle(z,i,n),rat(1,1000000)) for i in range(n)],dtype=np.int64)
        # All central-band radii lie above a-delta. Also bound the end segment
        # between the first point at this cone and the material endpoint by its Euclidean chord.
        eff=a-delta-rat(1,10000)
        arc=[]
        for i in range(n):
            v=eff*(edge*z+(1-edge**2).sqrt()*(1-z*z).sqrt()*(2*arb.pi()*rat(i,n)).cos()).acos()
            j=int(float(v.lower())*Q)-1
            assert v>rat(j,Q);arc.append(j)
        scale=eff/a
        # (a-delta-.0001)/a = 23119/23150 exactly.
        assert rat(23119,23150)<=scale+rat(1,10**30)
        end=(old.length(U[0],U)-5)*23119//23150
        tail=np.min(np.array(arc)[(k[:,None]-k[None,:])%n]+end[None,:],axis=1)
        L=np.stack([np.min(G+tail[(i-k)%n],axis=1) for i in phis])
        peak=np.stack([np.max(old.length(world,U[i])+136,axis=0) for i in phis])
        # Costs of the two unknown longitudes, lower labels, target azimuth and latitude,
        # all times, radial error of a true tongue source and its finite bending.
        guard=2*arb.pi()/n*(a*(1-edge**2).sqrt()+a*(1-z*z).sqrt())+2*a*arb.pi()/n+S*rat(3,2)*(1+E**2).sqrt()/128+rat(19,1000)+2*a*rat(25,10000)/rat(95,100)+delta+rat(1,10000)+rat(6,100)*rat(9,100)
        gi=int(math.ceil(float(guard.upper())*Q))+1;gap=int(np.min(L-peak-gi))
        assert gap>5000,(band,zi,gap)
        result.append(gap)
    return dict(least_remaining_units=min(result),units=Q,station_prices=len(lbids)*len(phis)*len(result),lower_source=band,time_stations=len(tt),z_guard='.190..285',azimuth_guard='abs(phi)<=.034')
U=np.array([math.sqrt(1-.22**2),0.,.22]);G=np.array([.22,0.,-math.sqrt(1-.22**2)]);L=np.array([0.,1.,0.]);C=np.array([0.,0.,-1.12])
rot=np.stack((L,G,U));A0=2.315-.003
qx,qw=leggauss(16)
def ev(s,t):
    s=np.asarray(s);u=np.clip(s/.1,0,1);amp=.01*t+.08*t**512;th=amp*(10*u**3-15*u**4+6*u**5);rt=amp*300*u**2*(1-u)**2;cv=np.cos(th);sv=np.sin(th)
    h=np.clip(s,0,.1);xi=h[...,None]*(qx+1)*5;tq=amp*(10*xi**3-15*xi**4+6*xi**5)
    Y=np.minimum(s,0)+h/2*(np.cos(tq)@qw)+np.maximum(s-.1,0)*cv
    Z=A0-h/2*(np.sin(tq)@qw)-np.maximum(s-.1,0)*sv
    return Y,Z,cv,sv,rt,Y-.465*sv,Z-.465*cv
def verify_mesh(t):
    # Restore the true spherical-sector and lower-body meshes. Only the replaced
    # upper window has a new radial position; every other physical vertex is reused.
    files=list(Path('input').rglob('entire-surface-all-six-charts-with-the-fixed-spherical-cap-and-moving-saddle.npz'))
    f=next(q for q in files if abs(float(np.load(q)['phase'])-t)<1e-10);geo=np.load(f);X=geo['world'].copy();N=geo['world_normal'].copy();faces=geo['faces']
    di=(X-C)@rot.T;rho=np.linalg.norm(di,axis=1);uv=di/rho[:,None]
    ids=np.flatnonzero((abs(rho-2.315)<1e-9)&(uv[:,2]>.956));nfil=ncyl=0;maxres=0.
    def eq(s):
        *_,Y,Z=ev(s,t);return Y*Y+Z*Z-1.85**2
    s0=-math.sqrt(1.85**2-(1.85-.003)**2);s1=brentq(eq,.10,.85,xtol=1e-15)
    def boundary(phi,sg):
        s=(s0+s1)/2-(s1-s0)*np.cos(phi)/2;Y,Z,c,v,k,u,w=ev(s,t);x=sg*np.sqrt(np.maximum(0,1.85**2-u*u-w*w))
        Q=np.stack(np.broadcast_arrays(x,u,w),axis=-1);D=np.stack(np.broadcast_arrays(0*x,v,c),axis=-1)
        return Q,D
    def fillet(phi,mix,sg):
        Q,D=boundary(phi,sg);B=Q/1.85;ab=np.arccos(np.clip((B*D).sum(axis=-1),-1,1));dv=np.sin(ab)
        v=(np.sin((1-mix)*ab)[...,None]*B+np.sin(mix*ab)[...,None]*D)/dv[...,None]
        return Q+.465*v,v
    seedph=np.linspace(0,np.pi,145);f0,_=fillet(seedph,.5,1);dd=f0[:,:2]/f0[:,2,None]
    for i in ids:
        d=uv[i];gx,gy,gz=d
        sf=brentq(lambda s:ev(s,t)[5]-1.85*gy,-2.5,2.5)
        if 1.85*gz<=ev(sf,t)[6]+1e-15:continue
        sc=brentq(lambda s:ev(s,t)[0]*gz-ev(s,t)[1]*gy,-2.5,2.5)
        Y,Z,c,v,kk,yy,zz=ev(sc,t);xx=Z*gx/gz
        if xx*xx+yy*yy+zz*zz<=1.85**2:
            pos=np.array([xx,Y,Z]);nr=np.array([0.,v,c]);ncyl+=1
        else:
            sg=1 if gx>=0 else -1;target=np.array([abs(gx),gy])/gz;ph=seedph[np.argmin(np.linalg.norm(dd-target,axis=1))]
            def residual(p):
                q,_=fillet(p[0],p[1],sg);return q[:2]/q[2]-d[:2]/gz
            sol=least_squares(residual,[np.clip(ph,.00001,np.pi-.00001),.5],bounds=([0.,0.],[np.pi,1.]),gtol=1e-14,xtol=1e-14,ftol=1e-14,max_nfev=60)
            res=np.linalg.norm(sol.fun);maxres=max(maxres,res);pos,nr=fillet(*sol.x,sg);nfil+=1
        X[i]=C+pos@rot;N[i]=nr@rot
    if maxres>2e-7:raise ValueError(('mixed radial residual',maxres))
    u=np.linspace(-.025,.025,32);s=np.linspace(-.025,.06,57);ss,xx=np.meshgrid(s,u,indexing='ij')
    y,z,c,v,k,_,_=ev(ss,t);zero=np.zeros_like(y);J=lambda l,g,n:np.stack((l,g,n),axis=-1)@rot
    W=np.stack((J(xx,y,z)+C,J(zero,c,-v),J(zero+1,zero,zero),J(zero,-k*v,-k*c),J(zero,zero,zero),J(zero,zero,zero)),axis=-2)
    VN=J(zero,v,c);T=W[...,1:3,:];err=np.max(np.abs(T@T.swapaxes(-1,-2)-np.eye(2)))
    assert err<1e-13
    np.savez_compressed(out/'entire-new-parabolic-geometry-and-real-material-tongue.npz',world=X,world_normals=N,faces=faces,core_direction=uv,phase=t,
        tongue_s=s,tongue_x=u,tongue_W=W,tongue_N=VN,original_fixed_cap_min_z=.285)
    tri_area=np.linalg.norm(np.cross(X[faces[:,1]]-X[faces[:,0]],X[faces[:,2]]-X[faces[:,0]]),axis=1).sum()/2
    oldX=geo['world'];oldarea=np.linalg.norm(np.cross(oldX[faces[:,1]]-oldX[faces[:,0]],oldX[faces[:,2]]-oldX[faces[:,0]]),axis=1).sum()/2
    return dict(phase=t,all_points=len(X),all_faces=len(faces),whole_physical_triangle_area=float(tri_area),original_triangle_area=float(oldarea),changed_cylinder=ncyl,changed_mixed_round=nfil,largest_radial_equation_residual=maxres,
                tongue_metric_error=float(err),terminal_normal_angle=float(np.arccos(VN[-1,0]@U)),tongue_real_end_world=W[-1,15,0].tolist())
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='analytic':outcome=exact_upper_norm();outcome['lower_separation']=base.sweep(whole_gate,'star')
    elif mode=='old-rim':outcome=base_route()
    elif mode.startswith('sector'):outcome=sector(int(mode[6:]))
    else:outcome=verify_mesh(float(mode))
    print(json.dumps(outcome,indent=2));(out/'result.json').write_text(json.dumps(outcome,indent=2))
