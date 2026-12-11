"""Dirichlet data of the entire complement of the fixed material rim of the broad rolling saddle."""
import json
import sys
from pathlib import Path
import numpy as np
import triangle
from scipy.interpolate import CubicHermiteSpline
from scipy.linalg import eigh
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.special import betainc, logsumexp
from r940_follow_a_nonreturning_material_saddle_all_the_way_through_the_true_positive_rolling_sphere_cap import ClosedCarrier, load_single, coordinate, rotating, moments, move_actual_shell


def unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def step(x):
    q = np.clip(x, 0, 1)
    return q**3 * (10 - 15*q + 6*q*q)


def primitive(x):
    if x <= 0:
        return 0., 0.
    if x >= 1:
        return x-.5, 1.
    return x**4*(2.5-3*x+x*x), x**3*(10-15*x+6*x*x)


class OuterRays:
    """Convex program for an outward-parallel spatial ray. The final foot is re-evaluated on the literal kernel."""
    def __init__(self, base):
        self.base = base
        s = np.unique(np.r_[np.linspace(0, base.period, 32501),
            base.L + base.dr*np.linspace(-1, 1, 1201),
            base.dl*np.linspace(0, 1, 601), base.period + base.dl*np.linspace(-1, 0, 601)])
        y,t,_ = base.contour(s)
        xy = y-base.C
        th = np.unwrap(np.arctan2(xy[:,1], xy[:,0]))
        e = unit(xy)
        n = np.column_stack([t[:,1], -t[:,0]])
        length = np.linalg.norm(xy, axis=1)
        dn = np.sum(n*e,axis=1)
        de = n[:,1]*e[:,0]-n[:,0]*e[:,1]
        keep = np.r_[True, np.diff(th)>2e-15]
        self.th = th[keep]
        self.radius = CubicHermiteSpline(self.th, length[keep], (-length*de/dn)[keep])
        self.j0 = base.C3-base.O
        clip = base.clip
        normalizer = np.hypot(1,clip['slope'])
        self.planes = np.array([[-clip['slope'],s,0] for s in [-1,1]])/normalizer
        self.pb = (clip['slope']*clip['gate_X']-clip['width'])/normalizer + self.planes@base.C3

    def level(self, q):
        x,y,z = q
        b = self.base
        h = np.hypot(x,z)
        a = self.th[0]+(np.arctan2(z,x)-self.th[0])%(2*np.pi)
        j = min(len(self.th)-2, np.searchsorted(self.th,a,side='right')-1)
        u = a-self.th[j]
        A,B,C,D = self.radius.c[:,j]
        r = ((A*u+B)*u+C)*u+D
        dr = (3*A*u+2*B)*u+C
        g,ds = primitive(4*(h/r-.25))
        v = -.625+.25*g
        if ds:
            f = ds/(r*h)
            dv = np.array([f*(x+z*dr/r),0.,f*(z-x*dr/r)])
        else:
            dv = np.zeros(3)
        p = q+self.j0
        g = (p@p-b.S**2)/(2*b.S)
        dg = p/b.S
        smooth, wt = primitive((v-g+b.nu)/(2*b.nu))
        v,dv = g+2*b.nu*smooth, wt*dv+(1-wt)*dg
        for n,c in zip(self.planes,self.pb):
            l = n@q+c
            smooth, wt = primitive((v-l+b.nu)/(2*b.nu))
            v,dv = l+2*b.nu*smooth, wt*dv+(1-wt)*n
        return v,dv

    def solve(self, v):
        b = self.base
        # All starts are genuine feasible centers up to the kernel bisection tolerance.
        starts = b.ray(v,parallel=0)[0]-b.C3
        feet = []
        statuses = []
        for ray, start in zip(v,starts):
            state = [None, None]
            def inside(var):
                p = var[:3]
                if state[0] is None or np.any(state[0]!=p):
                    state[:] = [p.copy(),self.level(p)]
                return state[1]
            def con(var):
                d = var[3]*ray-var[:3]
                return np.array([-inside(var)[0], b.r*b.r-d@d])
            def jac(var):
                d = var[3]*ray-var[:3]
                return np.array([np.r_[-inside(var)[1],0.],np.r_[2*d,-2*(ray@d)]])
            q = minimize(lambda z:-z[3],np.r_[start,start@ray+b.r],
                jac=lambda z:np.array([0.,0.,0.,-1.]),constraints={'type':'ineq','fun':con,'jac':jac},
                method='SLSQP',options={'maxiter':85,'ftol':3e-13})
            feet.append(q.x[:3]);statuses.append(q.status)
        q = unit(np.array(feet))
        x,n,_ = b.ray(q)
        core = x-b.r*n-b.C3
        vq = np.sum(core*v,axis=1)
        perp = core-vq[:,None]*v
        lo = vq+np.sqrt(np.maximum(0,b.r*b.r-np.sum(perp*perp,axis=1)))
        hi = np.sum((x-b.C3)*n,axis=1)/np.sum(n*v,axis=1)
        residual = np.linalg.norm(x-b.C3-np.sum((x-b.C3)*v,axis=1)[:,None]*v,axis=1)
        return x,n,dict(max_ray_error=float(residual.max()),max_bracket=float((hi-lo).max()),
            out_of_ball=int(np.sum(np.linalg.norm(perp,axis=1)>b.r)),slsqp_nonzero=int(np.count_nonzero(statuses)))


def hull(front):
    vertices=1.0001*np.array(front['convex_vertices'],float)
    diff=np.roll(vertices,-1,axis=0)-vertices
    n=unit(np.column_stack([diff[:,1],-diff[:,0]]))
    c=np.sum(n*vertices,axis=1)
    def level(m):
        return .0001*logsumexp((m@n.T-c)/.0001,axis=-1)+.00001*np.sum(m*m,axis=-1)
    return level


def material_rim(theta, level):
    h=np.column_stack([np.cos(theta),np.sin(theta)])
    lo=np.full(len(theta),1.0);hi=np.full(len(theta),4.3)
    for _ in range(52):
        mid=(lo+hi)/2
        inside=level(mid[:,None]*h)<.00058
        lo=np.where(inside,mid,lo);hi=np.where(inside,hi,mid)
    return ((lo+hi)/2)[:,None]*h


def shell_world(raw,normal,base,phi,saddle,level):
    X=raw.copy();N=normal.copy()
    # Literal transverse shear and its inverse-transposed gradient.
    v=np.clip(-2.45-X[:,0],0,1);s=betainc(6,6,v)
    a=(X[:,2]-.91)**2-X[:,1]**2;ds=2772*v**5*(1-v)**5
    grad=2.**-24*np.column_stack([-a*ds,-2*X[:,1]*s,2*(X[:,2]-.91)*s])
    N=unit(N-(N[:,0]/(1+grad[:,0]))[:,None]*grad)
    X[:,0]+=2.**-24*s*a
    # The moving front is on an exposed exact cylinder. Locate its virtual developed coordinate.
    az=(raw-base.C3)[:,[0,2]]
    azn=unit(az+np.where(np.linalg.norm(az,axis=1)[:,None]<1e-14,[1e-18,0.],[0.,0.]))
    # The inner and outer azimuths differ. Invert the OUTER section, keeping the return chord as a separate branch.
    ang=np.arctan2(azn[:,1],azn[:,0])
    nodes=np.unique(np.r_[np.linspace(0,base.period,2049),base.L+base.dr*np.linspace(-1,1,201),
                           base.dl*np.linspace(0,1,101),base.period+base.dl*np.linspace(-1,0,101)])
    V,T,_=base.contour(nodes);xy=V+base.r*np.column_stack([T[:,1],-T[:,0]])-base.C
    th=np.unwrap(np.arctan2(xy[:,1],xy[:,0]));ang=th[0]+(ang-th[0])%(2*np.pi)
    j=np.clip(np.searchsorted(th,ang,'right')-1,0,len(nodes)-2);slo=nodes[j];shi=nodes[j+1]
    for _ in range(30):
        s=(slo+shi)/2;V,T,_=base.contour(s)
        xy=V+base.r*np.column_stack([T[:,1],-T[:,0]])-base.C
        val=xy[:,0]*azn[:,1]-xy[:,1]*azn[:,0]
        slo=np.where(val>=0,s,slo);shi=np.where(val>=0,shi,s)
    s=(slo+shi)/2
    valid=(s>base.dl)&(s<base.L-base.dr)&(np.linalg.norm(xy-az,axis=1)<.0001)
    mat=np.column_stack([s+base.lo,raw[:,1]])@rotating(phi)
    q=np.clip((level(mat)-.0006)/.0007,0,1)
    X-=np.where(valid,2.**-45*(4*q*(1-q))**8,0.)[:,None]*N
    X=move_actual_shell(X,phi,base,saddle)
    return X,N


def columns(n):
    eye=np.eye(3);x,y,z=n.T
    q=np.stack([1+0*x,x,z,x*z,x*x-z*z,y],axis=1)
    dq=np.zeros((len(n),6,3))
    dq[:,1]=eye[0];dq[:,2]=eye[2];dq[:,3]=z[:,None]*eye[0]+x[:,None]*eye[2]
    dq[:,4]=2*x[:,None]*eye[0]-2*z[:,None]*eye[2];dq[:,5]=eye[1]
    t=np.maximum(0,-y-.25);psi=t**4;dp=-4*t[:,None]**3*eye[1]
    grad=dq*psi[:,None,None]+q[:,:,None]*dp[:,None,:]
    return (psi[:,None]*q)[:,:,None]*n[:,None,:]+grad-np.sum(grad*n[:,None,:],axis=-1)[:,:,None]*n[:,None,:]


def energy(x, tri, nbd, theta, full=False):
    sides=np.stack([x[tri[:,1]]-x[tri[:,0]],x[tri[:,2]]-x[tri[:,0]]],axis=2)
    metric=sides.transpose(0,2,1)@sides
    density=.5*np.linalg.norm(np.cross(sides[:,:,0],sides[:,:,1]),axis=1)
    inverse=np.linalg.inv(metric)
    A=density[:,None,None]*inverse
    D=np.array([[-1,1,0],[-1,0,1]])
    local=D.T@A@D
    row=np.broadcast_to(tri[:,:,None],local.shape).ravel();col=np.broadcast_to(tri[:,None,:],local.shape).ravel()
    K=coo_matrix((local.ravel(),(row,col)),shape=(len(x),len(x))).tocsc()
    trace=np.stack([f(j*theta) for j in range(1,7) for f in (np.cos,np.sin)],axis=1)
    harmonic=np.vstack([trace,-splu(K[nbd:,nbd:]).solve(K[nbd:,:nbd]@trace)])
    E=harmonic.T@(K@harmonic);E=(E+E.T)/2
    if not full:return E
    du=harmonic[tri[:,1:]]-harmonic[tri[:,0,None]]
    def shape(v,bank):
        p=du@v
        a=(inverse@p[:,:,None])[:,:,0]
        area_grad=density[:,None,None]*(sides@inverse)
        egrad=area_grad*np.sum(p*a,axis=1)[:,None,None]-2*density[:,None,None]*(sides@a[:,:,None])*a[:,None,:]
        d=bank[tri[:,1:]]-bank[tri[:,0,None]]
        return np.einsum('fsi,fijs->j',egrad,d),np.einsum('fsi,fijs->j',area_grad,d)
    return E,shape,density.sum()


def disk(base,oracle,front,saddle,phase,nbd,target):
    theta=2*np.pi*np.arange(nbd)/nbd;mat=material_rim(theta,front);mp=mat  # Source and both forward ruling families lie beyond facet 10 of this rim.
    xrim=coordinate(base,mp@rotating(phase).T)[0];pole=unit(coordinate(base,np.zeros((1,2)))[0][0]-base.C3)
    ey=np.array([0.,1.,0.]);ex=np.cross(ey,pole)
    wn=unit(xrim-base.C3);uv=(wn@np.stack([ex,ey]).T)/(1-wn@pole)[:,None]
    area=.5*abs(np.sum(uv[:,0]*np.roll(uv[:,1],-1)-uv[:,1]*np.roll(uv[:,0],-1)))
    mesh=triangle.triangulate(dict(vertices=uv,segments=np.column_stack([np.arange(nbd),np.roll(np.arange(nbd),-1)])),
        'pq24a%.13fYQ'%(area/target))
    uvall=mesh['vertices'];assert np.max(abs(uvall[:nbd]-uv))<1e-12
    uu,vv=uvall.T;r2=uu*uu+vv*vv
    ray=(2*uu[:,None]*ex+2*vv[:,None]*ey+(r2-1)[:,None]*pole)/(1+r2)[:,None]
    x,n,check=oracle.solve(ray)
    rimerr=float(np.max(np.linalg.norm(x[:nbd]-xrim,axis=1)))
    # On the exact exposed part use the literal closed-form rim and normal.
    x[:nbd]=xrim;n[:nbd]=coordinate(base,mp@rotating(phase).T)[1][:,:,2]
    x,n=shell_world(x,n,base,phase,saddle,front)
    bank=columns(n);tr=mesh['triangles']
    E,grad,area=energy(x,tr,nbd,theta,True)
    return dict(x=x,n=n,bank=bank,tr=tr,theta=theta,nbd=nbd,E=E,grad=grad,
                readout=dict(phase=phase,n=len(x),faces=len(tr),rim_error=rimerr,area=area,**check))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    saddle=json.loads(Path(sys.argv[2]).read_text())
    wa=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    base=ClosedCarrier(wa[pg['waist']],pg)
    oracle=OuterRays(base);front=hull(cfg)
    reports=[];saved=[]
    for nbd,target in cfg['meshes']:
        ds=[]
        for ph in cfg['phases']:
            d=disk(base,oracle,front,saddle,ph,nbd,target);ds.append(d)
            print('DISK',json.dumps(d['readout']),flush=True)
            np.savez_compressed(out/('disk-%d-%.3f.npz'%(nbd,ph)),x=d['x'],n=d['n'],tri=d['tr'],theta=d['theta'],E=d['E'])
        saved.append(ds);initial=ds[0]
        for d in ds[1:]:
            ev,V=eigh(d['E'],initial['E']);i=int(np.argmax(abs(np.log(ev))));v=V[:,i];sg=np.sign(np.log(ev[i]))
            grad,da=d['grad'](v,d['bank'])
            coef=grad[1:]-grad[0]*da[1:]/da[0]
            j=int(np.argmax(abs(coef)));sgn=-float(np.sign(coef[j])*sg)
            col=d['bank'][:,j+1]*sgn;psi=d['bank'][:,0]
            def actual(amp):
                # Recompute the area in the true physical trial positions at this mesh, keeping its area fixed.
                lam=-amp*sgn*da[j+1]/da[0]
                for _ in range(3):
                    xx=d['x']+amp*col+lam*psi
                    side=xx[d['tr'][:,1:]]-xx[d['tr'][:,0,None]]
                    nn=unit(np.cross(side[:,0],side[:,1]))
                    direction=psi[d['tr'][:,1:]]-psi[d['tr'][:,0,None]]
                    dl=.5*np.sum(nn*(np.cross(direction[:,0],side[:,1])+np.cross(side[:,0],direction[:,1])))
                    ar=.5*np.sum(np.linalg.norm(np.cross(side[:,0],side[:,1]),axis=1))
                    lam-=(ar-d['readout']['area'])/dl
                xx=d['x']+amp*col+lam*psi
                EE=energy(xx,d['tr'],d['nbd'],d['theta']);return eigh(EE,initial['E'],eigvals_only=True),float(v@EE@v),lam
            a=cfg['physical_step'];vals,en,lam=actual(a)
            _,ep,_=actual(a*.2);_,em,_=actual(-a*.2)
            row=dict(mesh=nbd,phase=d['readout']['phase'],initial=initial['readout'],terminal=d['readout'],
                eigen=ev.tolist(),control=j+1,sign=sgn,directed_slope=float(sgn*coef[j]),area_ratio=float(da[j+1]/da[0]),
                difference_slope=(ep-em)/(.4*a),new_eigen=vals.tolist(),actual_area_offset=lam,old_energy=float(ev[i]),new_energy=en)
            reports.append(row);print('ENERGY',json.dumps(row),flush=True)
        (out/'complement-energy-and-physical-directions.json').write_text(json.dumps(reports,indent=2))

    # Freeze one actual terminal direction and extend it over the whole continuous phase by a fixed smooth ramp.
    chosen=reports[-1];chosen_index=chosen['control'];sgn=chosen['sign']
    fixed=[]
    for ds in saved:
        for d in ds:
            amp=cfg['physical_step']*step(d['readout']['phase']/.86)
            baseE=ds[0]['E'];ev,vec=eigh(d['E'],baseE);v=vec[:,np.argmax(abs(np.log(ev)))]
            _,da=d['grad'](v,d['bank'])
            lam=-amp*sgn*da[chosen_index]/da[0]
            col=sgn*d['bank'][:,chosen_index];ps=d['bank'][:,0]
            for _ in range(3):
                xx=d['x']+amp*col+lam*ps
                side=xx[d['tr'][:,1:]]-xx[d['tr'][:,0,None]]
                di=ps[d['tr'][:,1:]]-ps[d['tr'][:,0,None]]
                cr=np.cross(side[:,0],side[:,1])
                der=.5*np.sum(unit(cr)*(np.cross(di[:,0],side[:,1])+np.cross(side[:,0],di[:,1])))
                lam-=(.5*np.linalg.norm(cr,axis=1).sum()-d['readout']['area'])/der
            xx=d['x']+amp*col+lam*ps
            E=energy(xx,d['tr'],d['nbd'],d['theta'])
            fixed.append(dict(boundary=d['nbd'],phase=d['readout']['phase'],step=amp,lambda_increment=lam,
                before=ev.tolist(),after=eigh(E,baseE,eigvals_only=True).tolist()))
    (out/'one-fixed-world-control.json').write_text(json.dumps(dict(index=chosen_index,sign=sgn,rows=fixed),indent=2))
    print('ONE WORLD',chosen_index,sgn,json.dumps(fixed[-1]),flush=True)

if __name__=='__main__':main()
