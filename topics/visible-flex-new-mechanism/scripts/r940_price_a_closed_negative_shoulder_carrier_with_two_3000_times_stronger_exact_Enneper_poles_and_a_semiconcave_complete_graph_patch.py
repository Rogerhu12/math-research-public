"""Two whole hemispheres with a strong genuine radial pole and a semiconcave hidden inner graph."""
import json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import brentq
from full_plate import evaluate
from broad_profile import H,R,RoundedReleasedDisk
from all_level_pressure import transpose
from joined_material import member

A=.12
C=A*A/3
DEPTH=.003
DEL=.00012
M=.32
P=Polynomial([0,0,0,0,2.5,-3,1])
ORD=[(i,total-i) for total in range(4) for i in range(total,-1,-1)]
INDEX={v:i for i,v in enumerate(ORD)}


class Jet:
    __array_priority__=1000
    def __init__(self,x):
        self.c=x
    @classmethod
    def from_value(cls,v):
        q=np.zeros((10,len(v)))
        q[0]=v
        return cls(q)
    def __add__(self,q):
        if isinstance(q,Jet):return Jet(self.c+q.c)
        o=self.c.copy();o[0]+=q
        return Jet(o)
    __radd__=__add__
    def __neg__(self):return Jet(-self.c)
    def __sub__(self,q):return self+(-q)
    def __rsub__(self,q):return (-self)+q
    def __mul__(self,q):
        if not isinstance(q,Jet):return Jet(self.c*q)
        z=np.zeros_like(self.c)
        for w,(a,b) in enumerate(ORD):
            for i in range(a+1):
                for j in range(b+1):
                    z[w]+=self.c[INDEX[i,j]]*q.c[INDEX[a-i,b-j]]
        return Jet(z)
    __rmul__=__mul__
    def unary(self,f0,f1,f2,f3):
        c=self.c.copy();c[0]=0.;d=Jet(c)
        return Jet.from_value(f0)+d*f1+(d*d)*(.5*f2)+(d*d*d)*(f3/6)
    def power(self,a):
        x=self.c[0]
        return self.unary(x**a,a*x**(a-1),a*(a-1)*x**(a-2),a*(a-1)*(a-2)*x**(a-3))
    def __truediv__(self,q):return self*q.power(-1) if isinstance(q,Jet) else self*(1/q)
    def derivative(self,i,j):
        z=np.zeros_like(self.c)
        for k,(a,b) in enumerate(ORD):
            if (a+i,b+j) in INDEX:z[k]=self.c[INDEX[a+i,b+j]]*((a+1) if i else 1)*((b+1) if j else 1)
        return Jet(z)
    def six(self):return np.stack([self.c[0],self.c[1],self.c[2],2*self.c[3],self.c[4],2*self.c[5]],axis=1)


def smooth_integral(q):
    a=q.c[0];x=np.clip(a,0,1)
    ds=[P(x)+np.maximum(a-1,0),P.deriv()(x),P.deriv(2)(x),P.deriv(3)(x)]
    return q.unary(*ds)


def variables(x,z):
    a=Jet.from_value(x);a.c[1]=1
    b=Jet.from_value(z);b.c[2]=1
    return a,b


def U(x,z):
    rr=x*x+z*z
    gain=(1+A*A*rr)
    gain=(2*R*A)*gain.power(-1)
    return x*(1+gain-C*(x*x-3*z*z)),z*(1-gain+C*(3*x*x-z*z))


def Uvalues(x,z):
    r=x*x+z*z
    g=2*R*A/(1+A*A*r)
    return x*(1+g-C*(x*x-3*z*z)),z*(1-g+C*(3*x*x-z*z))


def world(x,z,ht):
    ox,oz=variables(x,z);ux,uz=U(ox,oz)
    # Initialize in the exact flat chart. Outside the protected patch no operation changes the plane.
    vertical=Jet.from_value(np.full(len(x),ht+R))
    out=np.stack([ux.six(),vertical.six(),uz.six()],axis=-1)
    hard=(x*x+z*z<=.08**2);ax,az=variables(x[hard],z[hard])
    out[hard]=np.stack([(ax-C*ax*(ax*ax-3*az*az)).six(),
                        (ht+R-DEPTH+A*(ax*ax-az*az)).six(),
                        (az+C*az*(3*ax*ax-az*az)).six()],axis=-1)
    soft=(~hard)&(np.hypot(ux.c[0],uz.c[0])<.351)
    if not np.any(soft):return out
    ax,az=variables(x[soft],z[soft]);xx,zz=U(ax,az)
    rad=(ax*ax+az*az).power(.5)
    k=rad-.015*smooth_integral((rad-.08)/.015)
    kx=k*ax/rad;kz=k*az/rad;px,pz=U(kx,kz)
    dx,dz=xx-px,zz-pz
    den=1+A*A*k*k
    bh=-DEPTH+A*(kx*kx-kz*kz)+2*R*A*A*k*k/den
    bh+=2*A*(kx*dx-kz*dz)/(1-A*A*k*k)+.5*M*(dx*dx+dz*dz)
    h=bh-2*DEL*smooth_integral((bh+DEL)/(2*DEL))
    rx,rz=xx.derivative(1,0),zz.derivative(1,0)
    sx,sz=xx.derivative(0,1),zz.derivative(0,1)
    hr,hs=h.derivative(1,0),h.derivative(0,1)
    det=rx*sz-rz*sx
    fx=(hr*sz-rz*hs)/det;fz=(rx*hs-sx*hr)/det
    w=(1+fx*fx+fz*fz).power(-.5)
    out[soft]=np.stack([(xx-R*w*fx).six(),(h+ht+R*w).six(),(zz-R*w*fz).six()],axis=-1)
    return out


def flatten_material(p):
    """Invert the analytic inner projection, then invert the true outer projection on the compact patch."""
    x,z=p.T.copy()
    for _ in range(12):
        a,b=Uvalues(x,z)
        rx,rz=a-p[:,0],b-p[:,1]
        if max(np.abs(rx).max(),np.abs(rz).max())<3e-14:break
        r=x*x+z*z
        g=2*R*A/(1+A*A*r);c=-2*A*A*g/(1+A*A*r)
        xx=1+g+c*x*x-3*C*(x*x-z*z);xz=c*x*z+6*C*x*z
        zx=-c*x*z+6*C*x*z;zz=1-g-c*z*z+3*C*(x*x-z*z)
        det=xx*zz-xz*zx
        if np.min(det)<=0:raise ArithmeticError('singular inner chart')
        x-=(zz*rx-xz*rz)/det;z-=(-zx*rx+xx*rz)/det
    a,b=Uvalues(x,z)
    if max(np.abs(a-p[:,0]).max(),np.abs(b-p[:,1]).max())>1e-12:raise ValueError('inverse inner chart')
    ids=np.flatnonzero(np.linalg.norm(p,axis=1)<.351)
    active=ids.copy()
    for _ in range(40):
        if not len(active):break
        W=world(x[active],z[active],0)
        e=W[:,0][:,[0,2]]-p[active]
        size=np.linalg.norm(e,axis=1)
        use=size>1e-13
        active=active[use]
        if not len(active):break
        W,e,size=W[use],e[use],size[use]
        xx,xz,zx,zz=W[:,1,0],W[:,2,0],W[:,1,2],W[:,2,2]
        det=xx*zz-xz*zx
        if min(det)<=0:raise ArithmeticError('singular exterior chart')
        dx=(zz*e[:,0]-xz*e[:,1])/det;dz=(-zx*e[:,0]+xx*e[:,1])/det
        unresolved=np.arange(len(active))
        for k in range(18):
            if not len(unresolved):break
            target=active[unresolved];alpha=2.**(-k)
            ax=x[target]-alpha*dx[unresolved];az=z[target]-alpha*dz[unresolved]
            new=world(ax,az,0)[:,0][:,[0,2]]-p[target]
            good=np.linalg.norm(new,axis=1)<size[unresolved]
            x[target[good]]=ax[good];z[target[good]]=az[good]
            unresolved=unresolved[~good]
        if len(unresolved):raise ArithmeticError('outer-chart Newton decrease')
    error=np.linalg.norm(world(x[ids],z[ids],0)[:,0][:,[0,2]]-p[ids],axis=1)
    if error.max(initial=0.)>6e-12:raise ArithmeticError('inverse actual outer projection')
    return x,z


def polar_mesh_report(V,F,first_rim_vertex):
    faces=F[(F>=first_rim_vertex).all(axis=1)]
    tri=V[faces][:,:,[0,2]]
    a,b=tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]
    area=a[:,0]*b[:,1]-a[:,1]*b[:,0]
    return dict(count=len(faces),bad=int(min(np.count_nonzero(area<=0),np.count_nonzero(area>=0))),
                least_absolute_double_area=float(np.min(np.abs(area))))


def angular_patch(P, radius, angle, width, jets=False):
    """A smooth, axial-mirror orbit of real physical vertical deformations with opposite signs on the two caps."""
    p=P[:,[0,2]]
    result=np.zeros(len(P))
    if jets:
        g=np.zeros((len(P),3));h=np.zeros((len(P),3,3))
    y=P[:,1];u=np.clip(np.abs(y)-2.1,0,1)
    sig=np.sign(y)
    chi=sig*u**3*(10+u*(-15+6*u))
    chi1=30*u*u*(1-u)**2
    chi2=sig*60*u*(1-u)*(1-2*u)
    for ax,az in [(1,1),(-1,1),(1,-1),(-1,-1)]:
        d=p-radius*np.array([ax*np.cos(angle),az*np.sin(angle)])
        u1=1-np.sum(d*d,axis=1)/width**2
        ix=np.nonzero((u1>0)&(np.abs(y)>2.1))[0]
        t=u1[ix];dd=d[ix];s=t**4
        result[ix]+=chi[ix]*s
        if not jets:continue
        gs=(-8/width**2*t**3)[:,None]*dd
        hs=(-8/width**2*t**3)[:,None,None]*np.eye(2)+(48/width**4*t*t)[:,None,None]*dd[:,:,None]*dd[:,None,:]
        g[ix,0]+=chi[ix]*gs[:,0];g[ix,2]+=chi[ix]*gs[:,1];g[ix,1]+=chi1[ix]*s
        h[ix,1,1]+=chi2[ix]*s
        for i,ii in enumerate([0,2]):
            h[ix,ii,1]+=chi1[ix]*gs[:,i];h[ix,1,ii]+=chi1[ix]*gs[:,i]
            for j,jj in enumerate([0,2]):h[ix,ii,jj]+=chi[ix]*hs[:,i,j]
    return (result,g,h) if jets else result


def patch_six(W,params,amount):
    sh=W.shape;w=W.reshape(-1,6,3)
    f,g,h=angular_patch(w[:,0],*params,jets=True)
    out=w.copy()
    out[:,0,1]+=amount*f
    for i in (1,2):out[:,i,1]+=amount*np.sum(g*w[:,i],axis=1)
    for i,j,k in [(1,1,3),(1,2,4),(2,2,5)]:
        out[:,k,1]+=amount*(np.sum(g*w[:,k],axis=1)+np.einsum('bi,bij,bj->b',w[:,i],h,w[:,j],optimize=True))
    return out.reshape(sh)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as d:period=float(d['period'])
    waist=RoundedReleasedDisk(root,period,cfg)
    from broad_profile import lengths
    from numpy.polynomial.legendre import leggauss
    gamma=waist.gamma(np.array([0.,period/4]))[0]
    def extra():
        ans=[]
        q,w=leggauss(96)
        for axis in range(2):
            total=0.
            # Piecewise analytic compact clipping layer, independently refined below by direct world sampling.
            for a,b in zip(np.linspace(0,.46,121)[:-1],np.linspace(0,.46,121)[1:]):
                t=(a+b)/2+(b-a)*q/2
                x,z=(t,np.zeros_like(t)) if axis==0 else (np.zeros_like(t),t)
                W=world(x,z,0);ux,uz=Uvalues(np.array([b]),np.array([b]) *0) if axis==0 else Uvalues(np.array([0.]),np.array([b]))
                old=Uvalues(np.array([a]),np.array([0.])) if axis==0 else Uvalues(np.array([0.]),np.array([a]))
                total+=(b-a)/2*np.dot(w,np.linalg.norm(W[:,1+axis],axis=1))-float((ux if axis==0 else uz)[0]-old[axis][0])
            ans.append(total)
        return np.array(ans)
    # A rigid upward shift of the already priced side contributes equally to the two axes.
    correction=extra()
    print('TRUE_STRONG_POLE_AXIS_CORRECTIONS',correction,flush=True)
    L=brentq(lambda t:np.diff(lengths(t,gamma[0,0],gamma[1,2])+correction)[0],2.10,2.30)
    from convex_distributions import fields,POLYS
    with np.load(member(root,'integer-curvature-and-true-physical-pressure-design.npz')) as d:
        POLYS.extend(d['polynomials'])
    for j in range(2):
        with np.load(member(root,f'whole-joined-true-shoulder-physical-hemisphere-{j}.npz')) as d:
            old=d['V'];F=d['F'];Wstrip=d['strip_six'];wall_y=d['wall_y'];s=d['strip_s'];t=d['t']
        with np.load(member(root,f'whole-broadened-Enneper-field-and-adjoint-{j}.npz')) as d:
            regs=d['registered_s'].copy()
        with np.load(member(root,f'accepted-global-support-function-and-both-Cartesian-charts-{j}.npz')) as d:mix=d['mixture']
        na=len(s)
        side=np.stack([fields(waist,sh,np.full(na,tv),L,mix)[0] for tv,sh in zip(t,regs)])
        side[:,:,0,1]+=.03
        rim=side[-1,:,0][:,[0,2]];nf=max(30,na//12);fr=np.arange(nf-1,0,-1)/nf
        xy=np.vstack([(rim[None]*fr[:,None,None]).reshape(-1,2),np.zeros(2)])
        x,z=flatten_material(xy)
        top=world(x,z,H+L+.03)
        V=np.vstack([old[:na*len(wall_y)],Wstrip[:,:,0].reshape(-1,3),side[:,:,0].reshape(-1,3),top[:,0]])
        if len(V)!=len(old):raise ArithmeticError('retained material mesh order')
        first_rim=na*(len(wall_y)+len(Wstrip)+len(t)-1)
        polar_report=polar_mesh_report(V,F,first_rim)
        if polar_report['bad']:raise ArithmeticError(('actual whole projected polar triangles',polar_report))
        u,lev,ll,rr,rep=evaluate(V,F,na);J=rep['exact_PL_positive_price']
        np.savez_compressed(out/f'full-strong-Enneper-closed-carrier-and-all-levels-{j}.npz',V=V,F=F,s=s,t=t,registered_s=regs,L=L,
            strip_six=Wstrip,side_six=side,polar_six=top,polar_parameter=np.stack([x,z],axis=1),
            wall_y=wall_y,green=u,levels=lev,coarea_left=ll,coarea_right=rr)
        G,adj,_,checks=transpose(V,F,u,lev,ll,rr,na,J)
        np.savez_compressed(out/f'full-strong-Enneper-all-level-adjoint-{j}.npz',G=G,adjoint=adj)
        want=x*x+z*z<=.08**2
        g=top[want,1:3]@top[want,1:3].swapaxes(1,2)
        gram=np.max(abs(g-(1+A*A*(x[want]**2+z[want]**2))[:,None,None]**2*np.eye(2)))
        if gram>3e-12 or not np.isfinite(J):raise ArithmeticError('true pole or full physical field')
        # The whole attached negative shoulder and the complete curved graph are both kept literal under this step.
        from convex_distributions import angular_values,ring_basis
        w0=np.stack(ring_basis(t,L)[2]);w=w0[:,0];wy=w0[:,1]
        N=np.cross(side[:,:,1],side[:,:,2]);N/=np.linalg.norm(N,axis=2)[:,:,None]
        if N[0,0,0]<0:N=-N
        nh=np.hypot(N[:,:,0],N[:,:,2])
        angles=np.stack([waist.waist_complex(ri)[1][:,0] for ri in regs])
        hs,es=angular_values(angles.ravel())
        hs=hs.reshape(-1,len(t),na);es=es.reshape(hs.shape)
        h0=np.einsum('ji,its->jts',mix,hs,optimize=True)
        e0=np.einsum('ji,its->jts',mix,es,optimize=True)
        begin=na*(len(wall_y)+len(Wstrip));end=begin+len(t)*na
        GG=G[begin:end].reshape(N.shape)
        signed=GG[:,:,0]+1j*GG[:,:,2]
        pressure=-R*nh*(GG[:,:,1]-N[:,:,1]*np.sum(GG*N,axis=2))
        radial=np.linalg.norm(xy[:-1],axis=1).reshape(len(fr),na)
        rrim=np.linalg.norm(rim,axis=1)
        from full_plate import S
        blend=fr[:,None]*S((radial-.36)/(rrim[None,:]-.36))[0]
        Gt=(G[end:-1,0]+1j*G[end:-1,2]).reshape(len(fr),na)
        signed[-1]+=np.sum(blend*Gt,axis=0)
        prices=np.empty_like(mix)
        for a0 in range(len(mix)):
            for k0 in range(len(hs)):
                e=es[k0]-e0[a0];h=hs[k0]-h0[a0]
                prices[a0,k0]=np.sum(w[a0,:,None]*(signed*np.conj(e)).real+wy[a0,:,None]*pressure*h)
        if j==0:
            direction=np.eye(len(hs))[prices.argmin(axis=1)]-mix
        slope=float(np.sum(direction*prices))
        if slope>=0:raise ArithmeticError(('uniform physical pressure direction',j,slope))
        best=J;trials=[]
        for beta in ([.12,.35,.65,1.,.035] if j==0 else [chosen]):
            xx=np.einsum('jk,jt,ktn->tn',beta*direction,w,es,optimize=True)
            zz=np.einsum('jk,jt,ktn->tn',beta*direction,wy,hs,optimize=True)
            nn=N.copy();nn[:,:,1]-=nh*zz;nn/=np.linalg.norm(nn,axis=2)[:,:,None]
            Wp=side[:,:,0]+R*(nn-N);Wp[:,:,0]+=xx.real;Wp[:,:,2]+=xx.imag
            mover=(blend*xx[-1][None,:]).ravel()
            p=xy.copy();p[:-1,0]+=mover.real;p[:-1,1]+=mover.imag
            tx,tz=flatten_material(p);Tp=world(tx,tz,H+L+.03)
            vp=np.vstack([V[:begin],Wp.reshape(-1,3),Tp[:,0]])
            ff=F[(F>=end-na).all(axis=1)]
            tri=vp[ff][:,:,[0,2]];ab=tri[:,1]-tri[:,0];ac=tri[:,2]-tri[:,0]
            det=ab[:,0]*ac[:,1]-ab[:,1]*ac[:,0]
            if not (np.all(det>0) or np.all(det<0)):
                trials.append(dict(beta=beta,folded=True));continue
            uu,lvl,lft,rgt,rep2=evaluate(vp,F,na);candidate=rep2['exact_PL_positive_price']
            trials.append(dict(beta=beta,actual=candidate))
            if candidate<best:
                best=candidate
                if j==0:chosen=beta
                np.savez_compressed(out/f'strong-pole-actual-annulus-step-{j}.npz',V=vp,F=F,green=uu,levels=lvl,coarea_left=lft,
                    coarea_right=rgt,mixture=mix+beta*direction,polar_six=Tp,coefficients=direction,source_L=L)
        if j==0 and best==J:chosen=0.
        if best<J:
            newmix=mix+chosen*direction
            Wp=np.stack([fields(waist,sh,np.full(na,tv),L,newmix)[0] for tv,sh in zip(t,regs)])
            Wp[:,:,0,1]+=.03
            with np.load(out/f'strong-pole-actual-annulus-step-{j}.npz') as held:
                err=float(np.max(abs(held['V'][begin:end]-Wp[:,:,0].reshape(-1,3))))
            if err>3e-11:raise ArithmeticError(('accepted new annulus six-jet equality',err))
            np.savez_compressed(out/f'actual-selected-annulus-ordinary-six-jets-and-reflection-{j}.npz',
                world_side_six=Wp,original_joined_strip=Wstrip,registered_s=regs,t=t,L=L,lower_reflection=[1.,-1.,1.],
                maximum_position_map_error=err)
        if best<J:
            with np.load(out/f'strong-pole-actual-annulus-step-{j}.npz') as bp:
                ref=bp['V'];gu=bp['green'];gv=bp['levels'];gl=bp['coarea_left'];gr=bp['coarea_right'];pt=bp['polar_six']
            newG=transpose(ref,F,gu,gv,gl,gr,na,best)[0]
            outer=Wp
        else:
            ref=V;pt=top;outer=side;newG=G
        bp=[(rr,np.deg2rad(ang),.08) for rr in [.19,.21,.23] for ang in [35,45,55]]
        prices2=np.asarray([newG[:,1]@angular_patch(ref,*par) for par in bp])
        if j==0:
            patch_index=int(np.argmax(abs(prices2)))
            patch_sign=-np.sign(prices2[patch_index])
        pp=bp[patch_index]
        # w=.08, disjoint reflections. Absolute Lipschitz <=27, Hessian <=1356, max displacement <=amount.
        # For amount<=3.5e-6 the actual rolling radius remains above .934 even after starting at .939.
        f1=angular_patch(ref,*pp)
        patch_trials=[];patch_best=best
        for mag in ([3.5e-6,1.75e-6] if j==0 else [patch_chosen]):
            amp=patch_sign*mag
            trial=ref.copy();trial[:,1]+=amp*f1
            if mag==0:continue
            uu,lvl,lft,rgt,repr2=evaluate(trial,F,na);val=repr2['exact_PL_positive_price']
            patch_trials.append([float(amp),float(val)])
            if val<patch_best:
                patch_best=val
                if j==0:patch_chosen=mag
                np.savez_compressed(out/f'real-free-polar-annulus-world-deformation-and-raw-six-jets-{j}.npz',
                    V=trial,F=F,six_top=patch_six(pt,pp,amp),six_outer=patch_six(outer,pp,amp),six_strip=Wstrip,
                    green=uu,levels=lvl,coarea_left=lft,coarea_right=rgt,params=pp,amplitude=amp)
        if j==0 and patch_best==best:patch_chosen=0.
        res=dict(vertices=len(V),positive=J,raw=rep['exact_PL_raw_price'],linear_residual=rep['linear_residual'],
                projected_polar_triangles=polar_report,true_axis_root=L,core_axis_corrections=correction.tolist(),hard_polar_Gram=float(gram),
                hard_pole_kappa=.24,hard_radius=.08,adjoint_residual=checks['adjoint_residual'],
                free_top_work=float(patch_sign*prices2[patch_index]),free_top_trials=patch_trials,free_top_actual=patch_best,
                selected_beta=chosen,annular_work=slope,annular_actual=best,finite_trials=trials,
                diameter_bound=9.313465,reach_bound=.94,whole_metric_passed=False)
        (out/f'full-strong-polar-result-{j}.json').write_text(json.dumps(res,indent=2))
        print('REAL_COMPLETE_STRONG_POLAR_CARRIER',json.dumps(res),flush=True)


if __name__=='__main__':main()
