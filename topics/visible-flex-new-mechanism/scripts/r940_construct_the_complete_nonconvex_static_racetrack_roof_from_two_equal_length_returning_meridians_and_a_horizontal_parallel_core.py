"""A complete single static sphere with two genuinely returning equal-length mirror meridians."""
import json
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.integrate import quad

config_file,bank_dir,out=map(Path,sys.argv[1:4])
config=json.loads(config_file.read_text());out.mkdir(parents=True,exist_ok=True)
cc=Path(config['carrier_source']).read_text()
saveargs=sys.argv[:]
sys.argv=['carrier',config['carrier_config'],str(out)]
g={}
exec(compile(cc[:cc.rindex('W0=W')],config['carrier_source'],'exec'),g)
sys.argv=saveargs
ref=np.load(next(bank_dir.rglob('complete-static-high-sphere-for-a-rotational-metric-and-one-large-rigid-seat.npz')))
A=float(g['A']);b=float(g['b']);P=float(ref['period']);y0=1.526
r=config['turn_radius'];rho=config['parallel_radius'];leg=config['weak_straight'];e=config['axial_smoothing']
rp=r-rho;rm=r+rho
sample=leggauss(10)
poly=np.polynomial.Polynomial
kernel=poly([1.,0.,-1.])**4;kernel=kernel/(kernel.integ()(1)-kernel.integ()(-1))
def pars(theta):
    D=2*r*np.sin(theta)+leg*np.cos(theta)
    v=b+r-2*r*np.cos(theta)+leg*np.sin(theta)
    alpha=np.arctan2(A-r-v,D)
    return D,v,alpha
theta=brentq(lambda t:np.hypot(A-r-pars(t)[1],pars(t)[0])-2*r*t-leg,.30,1.55)
D,v,alpha=pars(theta)
yc=y0+D;H=yc+r
class Pieces:
    def __init__(self,weak):
        self.weak=weak
        self.a=b if weak else A
        self.beta=theta if weak else -alpha
        self.first_radius=rm if weak else rp
        self.sign=1. if weak else -1.
        self.y1=y0+self.sign*self.first_radius*np.sin(self.beta)
        self.y2=yc-rp*np.sin(self.beta)
        self.knots=[y0,self.y1,self.y2]
    def raw(self,y):
        u=np.zeros((len(y),4));w=self.sign;R=self.first_radius
        masks=[y<=y0,(y>y0)&(y<=self.y1),(y>self.y1)&(y<=self.y2),y>self.y2]
        if np.any(masks[0]):u[masks[0],0]=self.a-rho
        for j,k,c,sg,ox in [(1,R,y0,-w,self.a+w*r),(3,rp,yc,1.,v)]:
            mask=masks[j]
            if np.any(mask):
                d=y[mask]-c;t=np.sqrt(k*k-d*d)
                u[mask]=np.column_stack([ox+sg*t,-sg*d/t,-sg*k*k/t**3,-sg*3*k*k*d/t**5])
        mask=masks[2]
        if np.any(mask):
            m=np.tan(self.beta);u[mask,0]=v+rp/np.cos(self.beta)+m*(y[mask]-yc);u[mask,1]=m
        return u
    def jumps(self):
        R=self.first_radius;w=self.sign;cb=np.cos(self.beta)
        return [(y0,w/R),(self.y1,-w/(R*cb**3)),(self.y2,-1/(rp*cb**3))]
weak=Pieces(True);strong=Pieces(False)
class Top:
    knots=[v]
    def jumps(self):return [(v,-1/rp)]
    def raw(self,x):
        a=np.zeros((len(x),4));a[:,0]=yc+rp
        m=x>v
        if m.any():
            d=x[m]-v;z=np.sqrt(rp*rp-d*d)
            a[m]=np.column_stack([yc+z,-d/z,-rp*rp/z**3,-3*rp*rp*d/z**5])
        return a
top=Top()
def smoother(rec,t):
    # The same positive axial convolution across both side profiles preserves curvature bounds.
    # Return to the analytic shared upper circle on a fixed-width open arc, well past every join.
    t=np.atleast_1d(t);raw=rec.raw(t)
    if isinstance(rec,Top):
        g0=v+.14*rp;g1=v+.30*rp
    else:
        g0=strong.y2+.18*(yc0-strong.y2);g1=strong.y2+.81*(yc0-strong.y2)
    fade=np.clip((g1-t)/(g1-g0),0.,1.)
    active=np.flatnonzero(fade>0.)
    if not len(active):return raw
    base=t[active,None]-e*sample[0]
    conv=np.einsum('ijk,j->ik',rec.raw(base.ravel()).reshape(len(active),len(sample[0]),4),sample[1]*kernel(sample[0]))
    for k,delta in rec.jumps():
        near=np.flatnonzero(abs(t[active]-k)<e)
        for i in near:
            x=t[active[i]]
            interior=[(x-knot)/e for knot in rec.knots if abs(x-knot)<e]
            nodes=np.array(sorted(set([-1.,1.,*interior])))
            z=((nodes[:-1]+nodes[1:])[:,None]/2+(nodes[1:]-nodes[:-1])[:,None]/2*sample[0]).ravel()
            w=((nodes[1:]-nodes[:-1])[:,None]/2*sample[1]).ravel()*kernel(z)
            conv[i]=w@rec.raw(x-e*z)
            for knot,jump in rec.jumps():
                if abs(x-knot)<e:conv[i,3]+=jump*kernel((x-knot)/e)/e
    u=fade[active]
    sp=poly([0,0,0,0,35,-84,70,-20])
    d0=sp(u);ds=[]
    for k0 in range(1,4):
        ds.append(np.where((u>0)&(u<1),sp.deriv(k0)(u)*(-1/(g1-g0))**k0,0.))
    d1,d2,d3=ds;dc=conv-raw[active]
    raw=raw.copy()
    raw[active]+=np.column_stack([d0*dc[:,0],d0*dc[:,1]+d1*dc[:,0],
              d0*dc[:,2]+2*d1*dc[:,1]+d2*dc[:,0],
              d0*dc[:,3]+3*d1*dc[:,2]+3*d2*dc[:,1]+d3*dc[:,0]])
    return raw
Jet=g['Jet'];steps=g['smoothstep']
def jcurve(data):
    return Jet(data[:,0,None],0,data[:,1,None],0,0,data[:,2,None])
def jder(data):
    return Jet(data[:,1,None],0,data[:,2,None],0,0,data[:,3,None])
def src(s):
    G,N,T,k,kd=g['profile'](s)
    h=(G*N).sum(axis=1);ht=(G*T).sum(axis=1);hs=ht*k
    eta=(h-b)/(A-b);etas=hs/(A-b);etass=((1-k*h)*k+ht*kd)/(A-b)
    hst=ht/(A-b);hsts=(1-k*h)/(A-b);hstss=(-kd*h-k*hs)/(A-b)
    angles=np.unwrap(np.arctan2(N[:,1],N[:,0]))
    return dict(eta=Jet(eta,etas,0,etass),et=Jet(hst,hsts,0,hstss),
                th=Jet(angles,k,0,kd),h=h,ht=ht,k=k,eta0=eta)
def entries(pos):
    return np.stack([np.stack(np.broadcast_arrays(*[q.c[i] for q in pos]),axis=-1) for i in range(6)],axis=-2)
def side_data(s,ys):
    ys=np.asarray(ys)
    f=src(s);sw=smoother(strong,ys);ww=smoother(weak,ys)
    U,W=jcurve(sw),jcurve(ww);Uy,Wy=jder(sw),jder(ww)
    Hh=W+(U-W)*f['eta'];Ht=(U-W)*f['et'];Hy=Wy+(Uy-Wy)*f['eta']
    nx,nz=f['th'].cos(),f['th'].sin()
    L=(1+Hy**2)**-.5
    normals=[nx*L,-Hy*L,nz*L]
    Y=Jet(ys[:,None],0,1)
    profile=[Hh*nx-Ht*nz,Y,Hh*nz+Ht*nx]
    pos=[a+rho*n for a,n in zip(profile,normals)]
    mat=entries(pos)
    N=np.stack(np.broadcast_arrays(*[q.v for q in normals]),axis=-1)
    return mat,N
def price(s,ys):
    geom=src(s);H0=geom['h'];ht=geom['ht'];k=geom['k'];eta=geom['eta0'];et=ht/(A-b)
    w=smoother(weak,ys);u=smoother(strong,ys)
    w0,wy,wyy=w[:,:3].T;u0,uy,uyy=u[:,:3].T
    h=w0[:,None]+(u0-w0)[:,None]*eta
    hy=wy[:,None]+(uy-wy)[:,None]*eta
    hyy=wyy[:,None]+(uyy-wyy)[:,None]*eta
    hyt=(uy-wy)[:,None]*et
    rad=h+(u0-w0)[:,None]*(1/k-H0)/(A-b);sg=np.hypot(1,hy)
    k1=1/(rad*sg);m=-hyt/(rad*sg**2)
    n=(-hyy+hyt**2/rad)/sg**3
    lo=(k1+n-np.hypot(k1-n,2*m))/2;hi=(k1+n+np.hypot(k1-n,2*m))/2
    adj=np.stack([lo/(1+rho*lo),hi/(1+rho*hi)],axis=-1)
    xyz_norm=np.sqrt((h+rho/sg)**2+((u0-w0)[:,None]*et)**2+(ys[:,None]-rho*hy/sg)**2)
    ii=np.unravel_index(np.argmin(lo),lo.shape)
    return dict(rad=rad.min(),lower=lo.min(),upper=hi.max(),curvature=np.abs(adj).max(),max_norm=xyz_norm.max(),
                pos=(ys[ii[0]],s[ii[1]]),focal=(1+rho*lo).min(),hmin=h.min())
yc0=yc+rp*(1+np.sin(alpha))*.5
x0=v+np.sqrt(rp*rp-(yc0-yc)**2)
def top_data(s,t):
    th=src(s)['th']
    x=x0-t
    values=smoother(top,x)
    height=Jet(values[:,0,None],0,-values[:,1,None],0,0,values[:,2,None])
    neg_slope=Jet(-values[:,1,None],0,values[:,2,None],0,0,-values[:,3,None])
    X=Jet(x[:,None],0,-1);S=(1+neg_slope**2)**-.5
    mix=steps((v-X-.1)/.4)
    # On the flat polar disk this is an increasing interpolation of two lifted material angles.
    angle=(1-mix)*th+mix*Jet(2*np.pi*s/P,2*np.pi/P)
    rr=X+rho*neg_slope*S
    mat=entries([rr*angle.cos(),height+rho*S,rr*angle.sin()])
    N=np.stack(np.broadcast_arrays((neg_slope*S*angle.cos()).v,S.v,(neg_slope*S*angle.sin()).v),axis=-1)
    return mat,N
def stations(n):
    knots=np.unique([y0-4*e,y0,yc0,*weak.knots,*strong.knots])
    extra=[]
    for t in np.unique([*weak.knots,*strong.knots]):
        extra.extend(t+e*np.linspace(-3,3,33))
    nodes=np.unique(np.r_[knots,extra]);nodes=nodes[(nodes>=y0-4*e)&(nodes<=yc0)]
    lists=[]
    for a,b1 in zip(nodes[:-1],nodes[1:]):
        m=max(1,int(np.ceil((b1-a)*n/(yc0-(y0-4*e)))))
        if b1-a>.004*rp and max(a,b1)>yc-.8*rp:m=max(m,4)
        lists.append(np.linspace(a,b1,m,endpoint=False))
    return np.r_[np.concatenate(lists),yc0]
def top_stations(n):
    levels=list(np.linspace(0,x0,n))
    levels.extend(x0-(v+e*np.array([-3.,-2.,-1.,-.5,0.,.5,1.,2.,3.])))
    levels.extend(x0-v-np.linspace(0,x0-v,32))
    return np.unique(levels)[1:-1]
def len_sources():
    def diff(y):return float(np.hypot(1,smoother(strong,[y])[0,1])-np.hypot(1,smoother(weak,[y])[0,1]))
    nodes=stations(24)
    return sum(quad(diff,a,b,epsabs=1e-11,epsrel=1e-10,limit=50)[0] for a,b in zip(nodes[:-1],nodes[1:]))
def test(n):
    s=np.arange(n)*P/n;ys=stations(n//2)
    ws=[]
    for y in np.array_split(ys,max(1,len(ys)//18)):
        ws.append(price(s,y))
    worst=min(ws,key=lambda x:x['lower'])
    return dict(angles=n,layers=len(ys),core_horizontal_radius=min(w['rad'] for w in ws),core_principal_min=worst['lower'],
                core_principal_max=max(w['upper'] for w in ws),offset_principal_max=max(w['curvature'] for w in ws),
                largest_world_radius=max(w['max_norm'] for w in ws),interior_support=min(w['hmin'] for w in ws),worst_core_station=worst['pos'])
def wall_lengths():
    W=.12;turn=.16;ta=.025
    out=[]
    for axis_radius in [1.,300.]:
        def speed(j,h):
            q=axis_radius*g['Psol'](j)[1]
            one_minus_z=q*q/(1+np.sqrt(1-q*q))
            return np.sqrt(1-2*h*(1-h)*one_minus_z)
        val=1.10+W
        val+=quad(lambda z:turn*speed(W+turn/np.pi*np.sin(np.pi*z),np.cos(np.pi*z)),0,1,epsabs=1e-13)[0]
        val+=quad(lambda j:speed(j,-1),ta,W,epsabs=1e-13)[0]
        val+=quad(lambda z:2*ta*speed(ta*(1-z)**3*(1+z),-(1-z)**2*(1+2*z)),0,1,epsabs=1e-13)[0]
        out.append(val+y0-1.525)
    return np.asarray(out)
def reset(t):
    global theta,D,v,alpha,yc,H,weak,strong,top,yc0,x0
    theta=t;D,v,alpha=pars(theta);yc=y0+D;H=yc+r
    weak=Pieces(True);strong=Pieces(False);top=Top();top.knots=[v]
    yc0=yc+rp*(1+np.sin(alpha))*.5;x0=v+np.sqrt(rp*rp-(yc0-yc)**2)
def save():
    before=float(theta);walls=wall_lengths()
    def difference(t):
        reset(t)
        return len_sources()+walls[0]-walls[1]
    a0=difference(before-.00015);a1=difference(before+.00015)
    assert a0*a1<0,(a0,a1)
    root=brentq(difference,before-.00015,before+.00015,xtol=2e-13)
    reset(root)
    print('complete equal-length clock',before,root,'two bracket endpoints',a0,a1,'retained wall lengths',walls.tolist(),flush=True)
    diag=[test(n) for n in config['independent_angles']]
    for d in diag:print('whole core and parallel',d,flush=True)
    s=ref['material_s'];n=len(s);ys=stations(config['export_levels']);xt=top_stations(81)
    yold=ref['upper_wall_y'];start=(len(ref['world_six_global_rows'])-1)//2
    old=ref['world_six_global_rows'][start:start+len(yold)];old_n=ref['world_normal'][start:start+len(yold)]
    M,N=side_data(s,ys);T,TN=top_data(s,xt)
    # An open untranslated copy of the old end cylinder separates the unchanged clock from the new core.
    upper=np.concatenate([old,M,T]);un=np.concatenate([old_n,N,TN])
    refl=np.array([1.,-1.,1.]);full=np.concatenate([upper[:0:-1]*refl,upper]);norm=np.concatenate([un[:0:-1]*refl,un])
    m=len(upper);two=full.copy();two[:m-1,:,[2,4],:]*=-1
    V=np.concatenate([two[:,:,0].reshape(-1,3),[[0.,-H,0.],[0.,H,0.]]]);F=g['sphere_tri'](len(two),n)
    pole=np.zeros((2,6,3));pole[:,0]=V[-2:];pole[0,1]=[1,0,0];pole[0,2]=[0,0,1]
    pole[1,1]=[0,0,1];pole[1,2]=[1,0,0]
    seams=[np.max(np.abs(side_data(s,[yc0])[0][0,:,0]-top_data(s,np.array([0.]))[0][0,:,0])),
           np.max(np.linalg.norm(old[-1,:,2]-np.array([0,1,0]),axis=1))]
    shift=config['material_shift'];soft=np.r_[yold,ys,x0+xt+ys[-1]]
    t=np.clip((soft-1.08)/.25,0,1);mask=(t**3*(10-15*t+6*t*t));mask1=30*t*t*(1-t)**2/.25;mask2=60*t*(1-t)*(1-2*t)/.25**2
    mx=np.vstack([mask,mask1,mask2]).T;mx=np.concatenate([mx[:0:-1]*[1,-1,1],mx])
    axis_diff=len_sources()+walls[0]-walls[1]
    # Support bound of the physical meridian and the complete outer-parallel cylinder around it.
    Dbound=2*(r+max(np.hypot(v,yc),np.hypot(A-r,y0)))+.00020
    hc=np.max(np.abs(np.linalg.norm(np.cross(two[:,:,2],two[:,:,1]),axis=2)))
    print('geometry circle roots',theta,alpha,v,H,'complete pole arclength pre-smoothing',y0+r*np.pi/2+2*r*theta+leg+v,
          'axis length difference after smoothing',axis_diff,'D bound',Dbound,'seam discrepancies',seams,flush=True)
    print('whole mesh',len(V),len(F),'D material from actual chord',A-np.linalg.norm(g['profile'](np.array([shift]))[0][0]),'finite all',np.isfinite(two).all(),'angular center peak',hc,flush=True)
    np.savez_compressed(out/'complete-nonconvex-racetrack-carrier-with-returning-weak-axis-and-horizontal-offsets.npz',
        V=V,F=F,world_six_global_rows=two,world_normal=norm,pole_six=pole,material_s=s,period=P,upper_wall_y=yold,
        upper_core_height=ys,top_inward_radius_coordinate=xt,top_core_start_radius=x0,core_end_height=yc0,
        radial_material_mask_jets=mx,center_initial_s=P/4-shift/2,maximum_material_shift=shift,
        horizontal_core_normal_angles=np.unwrap(np.arctan2(g['profile'](s)[1][:,1],g['profile'](s)[1][:,0])),
        true_waist_half_axes=[A,b],turn_radius=r,parallel_radius=rho,weak_straight=leg,physical_top_height=H,
        terminal_common_core_radius=rp,circular_top_halfwidth=v,smoothing_halfwidth=e,positive_seat_width=2.16)
    (out/'full-returning-shape-summary.json').write_text(json.dumps(dict(diag=diag,theta=theta,alpha=alpha,H=H,v=v,axis_diff=axis_diff,diameter_estimate=Dbound,seam=seams),indent=2))
save()
