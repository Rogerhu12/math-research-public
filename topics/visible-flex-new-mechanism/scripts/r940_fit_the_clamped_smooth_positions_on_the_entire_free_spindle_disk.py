"""Actual smooth maps of the complete sphere. All prices below are sampled."""
import argparse
import hashlib
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import csr_matrix, diags, hstack, vstack
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree

ANGLE = 1.734
V_LIMIT = 1.025
R_TARGET = 0.201
EYE = np.eye(3)
GX, GW = leggauss(28)


def step(t):
    t = np.clip(t, 0, 1)
    return t**3 * (10+t*(-15+6*t))


def fibonacci(n, offset=0.0):
    k = np.arange(n, dtype=float)+0.5
    z = 1-2*k/n
    phase = 2*np.pi*(k*((np.sqrt(5)-1)/2)+offset)
    radius = np.sqrt(1-z*z)
    return np.column_stack((radius*np.cos(phase), radius*np.sin(phase), z))


def outside(u):
    x, _, z = u.T
    return np.maximum(np.stack((-x-.157+.29*z, -x-.157-.29*z,
                                z-np.sin(V_LIMIT), -z-np.sin(V_LIMIT)), axis=1), 0)


def basis(u, centers, span, shoulder):
    h4 = np.sum(outside(u)**4, axis=1)
    mask = h4/(shoulder**4+h4)
    r = np.linalg.norm(u[:,None]-centers[None,:],axis=2)/span
    kernel = np.maximum(1-r,0)**6 * (35*r*r+18*r+3)/3
    return csr_matrix(kernel * mask[:,None])


def baseline(u, a):
    """C² position in the spherical material labels; exact on the whole hard chart."""
    s = np.arctan2(u[:,1], u[:,0])
    v = np.arcsin(np.clip(u[:,2],-1,1))
    av = np.abs(v)
    end = np.abs(s)
    width = .14
    k = np.clip((end-ANGLE)/width, 0, 1)
    integral = width*(k**6-3*k**5+2.5*k**4) + np.maximum(end-ANGLE-width,0)
    f = np.sign(s)*(end-np.pi*integral/(np.pi-ANGLE-width/2))
    taper = step((av-1.035)/.30)
    phi = s+(1/a-1)*(1-taper)*f
    z = np.zeros(len(u))
    for left,right in ((0.,1.035),(1.035,1.335),(1.335,np.pi/2)):
        distance = np.clip(av-left,0,right-left)
        x = left+distance[:,None]*(GX+1)/2
        w = step((x-1.035)/.30)
        zp = (1-w)*np.sqrt(np.maximum(0,1-a*a*np.sin(x)**2))+w*np.cos(x)
        z += (zp@GW)*distance/2
    rad = a*np.cos(v)
    return np.column_stack((rad*np.cos(phi),rad*np.sin(phi),np.sign(v)*z))


def local_points(u):
    axis = np.where((abs(u[:,2])<.85)[:,None],EYE[2],EYE[0])
    e = np.cross(axis,u); e /= np.linalg.norm(e,axis=1)[:,None]
    f = np.cross(u,e)
    h = .00013
    def point(i,j):
        p=u+h*(i*e+j*f)
        return p/np.linalg.norm(p,axis=1)[:,None]
    return h, [point(i,j) for i,j in ((0,0),(1,0),(-1,0),(0,1),(0,-1),
                                       (1,1),(1,-1),(-1,1),(-1,-1))]


def jet(value,h):
    a,b,c,d,e,ff,g,i,j = value
    return [a,(b-c)/(2*h),(d-e)/(2*h),(b-2*a+c)/(h*h),
            (ff-g-i+j)/(4*h*h),(d-2*a+e)/(h*h)]


def tangent_matrix(gu,gv):
    return np.stack((np.stack(((gu*gu).sum(1),(gu*gv).sum(1)),axis=1),
                     np.stack(((gu*gv).sum(1),(gv*gv).sum(1)),axis=1)),axis=1)


def affine(coeff, phi):
    return [b@coeff.T for b in phi]


def dot(a,b):
    return np.einsum("ij,ij->i",a,b)


class Solve:
    def __init__(self,n,basis_n,span,shoulder,times,offset=0.0,centers=None,extra=None):
        self.u=fibonacci(n,offset)
        if extra is not None:
            self.u=np.vstack((self.u,extra))
        if centers is None:
            cloud=fibonacci(basis_n,.07)
            # Exclude centers well inside the hard disk but keep nearby shoulders.
            is_free=np.max(outside(cloud),axis=1)>0
            near=cKDTree(cloud[is_free]).query(cloud)[0]<.55*span
            centers=cloud[near]
        self.centers=centers
        self.times=np.asarray(times)
        self.nbase=len(centers)
        self.coeff=np.zeros((3,3,self.nbase))
        self.use=np.max(outside(self.u),axis=1)>0
        h,v=local_points(self.u)
        self.phi=jet([basis(x,centers,span,shoulder) for x in v],h)
        for b in self.phi: b.eliminate_zeros()
        self.base=[]
        self.reference_normal=[]
        self.weights=[]
        for t in self.times:
            self.weights.append(np.array([(1-t)**2,2*t*(1-t),t*t]))
            g=jet([baseline(x,1-.34*t) for x in v],h)
            self.base.append(g)
            ders=np.cross(g[1],g[2])
            self.reference_normal.append(ders/np.maximum(1e-12,np.linalg.norm(ders,axis=1))[:,None])

    def row(self,k,terms):
        cols=[]
        for axis in range(3):
            part=None
            for basis_mat,v in terms:
                item=basis_mat.multiply(v[:,axis,None])
                part=item if part is None else part+item
            cols.append(part.tocsr())
        pos=hstack(cols).tocsr()
        return hstack([w*pos for w in self.weights[k]]).tocsr()

    def states(self):
        poses=[]
        for b,w in zip(self.base,self.weights):
            c=np.einsum("i,ijm->jm",w,self.coeff)
            v=[a+d for a,d in zip(b,affine(c,self.phi))]
            cross=np.cross(v[1],v[2])
            jac=np.linalg.norm(cross,axis=1)
            normal=cross/np.maximum(1e-12,jac[:,None])
            poses.append((v,normal,jac))
        return poses

    def system(self,penalty,with_jac=True):
        poses=self.states()
        residuals=[]; jacobians=[]
        def record(r,j=None):
            residuals.append(np.asarray(r).ravel())
            if with_jac: jacobians.append(j)
        free=self.use
        # Four fixed frame directions recover the full Gram on every training point.
        for u,v in ((1.,0.),(0.,1.),(.7071067811865476,.7071067811865476),
                    (.7071067811865476,-.7071067811865476)):
            bs=(u*self.phi[1]+v*self.phi[2])[free]
            values=[];js=[]
            for k,(g,_,_) in enumerate(poses):
                t=u*g[1][free]+v*g[2][free]
                values.append(dot(t,t))
                if with_jac: js.append(self.row(k,[(bs,2*t)]))
            values=np.asarray(values)
            mean=values.mean(0)
            # The common comparison form is free and eliminated pointwise.
            # Do not differentiate the positive preconditioner during GN.
            sc=1/np.maximum(.55,mean)
            if with_jac: jmean=sum(js)/len(js)
            for k in range(len(poses)):
                record((values[k]-mean)*sc,(js[k]-jmean).multiply(sc[:,None]) if with_jac else None)

        for k,(g,n,jac) in enumerate(poses):
            p,xu,xv,xx,xy,yy=g
            base=self.base[k]
            rn=self.reference_normal[k]
            orientation=dot(np.cross(xu,xv),rn)
            required=.30*np.linalg.norm(np.cross(base[1],base[2]),axis=1)
            low=(orientation<required)&free
            if np.any(low):
                support=np.flatnonzero(low)
                jj=self.row(k,[(self.phi[1][support],np.cross(xv[low],rn[low])),
                               (self.phi[2][support],np.cross(rn[low],xu[low]))]) if with_jac else None
                record(2*(orientation[low]-required[low]),2*jj if with_jac else None)
            for alpha in np.arange(6)*np.pi/6:
                u,v=np.cos(alpha),np.sin(alpha)
                der=u*xu+v*xv
                hess=u*u*xx+2*u*v*xy+v*v*yy
                second=dot(n,hess)
                speed2=dot(der,der)
                defect=np.abs(second)-4.65*speed2
                hot=(defect>0)&free
                if not np.any(hot): continue
                sign=np.sign(second[hot])[:,None]
                normal=n[hot]; z=hess[hot]
                l=(z-dot(z,normal)[:,None]*normal)/np.maximum(jac[hot,None],1e-9)
                cost=.35/np.maximum(.40,speed2[hot])
                if with_jac:
                    b1,b2,b3,b4,b5=[b[hot] for b in self.phi[1:]]
                    jj=self.row(k,[(u*u*b3+2*u*v*b4+v*v*b5,sign*normal),
                                   (b1,sign*np.cross(xv[hot],l)-9.30*u*der[hot]),
                                   (b2,sign*np.cross(l,xu[hot])-9.30*v*der[hot])]).multiply(cost[:,None])
                record(defect[hot]*cost,jj if with_jac else None)
            # The signed rolling inequality is tested on all sampled nearby pairs.
            pairs=cKDTree(p).query_pairs(.42,output_type="ndarray")
            a,b=pairs.T
            use=(free[a]|free[b])&(np.linalg.norm(p[a]-p[b],axis=1)>1e-8)
            a,b=a[use],b[use]
            for i,j in ((a,b),(b,a)):
                d=p[j]-p[i]
                d2=dot(d,d)
                proj=dot(n[i],d)
                excess=2*R_TARGET*abs(proj)-d2
                hot=excess>0
                if not np.any(hot): continue
                ii=i[hot]; jj=j[hot]; load=d[hot]; normal=n[ii]
                sign=2*R_TARGET*np.sign(proj[hot])[:,None]
                scale=.16/np.maximum(.006,d2[hot])
                if with_jac:
                    l=(load-dot(normal,load)[:,None]*normal)/np.maximum(jac[ii,None],1e-8)
                    rr=self.row(k,[(self.phi[0][jj]-self.phi[0][ii],sign*normal-2*load),
                                   (self.phi[1][ii],sign*np.cross(xv[ii],l)),
                                   (self.phi[2][ii],sign*np.cross(l,xu[ii]))]).multiply(scale[:,None])
                record(excess[hot]*scale,rr if with_jac else None)
            if k==0:
                norm=np.linalg.norm(p,axis=1)
                mask=(norm>1.0006)&free
                if np.any(mask):
                    jj=self.row(k,[(self.phi[0][mask],p[mask]/norm[mask,None])]) if with_jac else None
                    record(12*(norm[mask]-1.0006),12*jj if with_jac else None)
        record(penalty*self.coeff.ravel(),penalty*diags(np.ones(self.coeff.size)) if with_jac else None)
        return np.concatenate(residuals), vstack(jacobians).tocsr() if with_jac else None

    def evaluate(self):
        poses=self.states()
        gs=np.asarray([tangent_matrix(d[1],d[2]) for d,_,_ in poses])
        train=[np.argmin(abs(self.times-s)) for s in np.linspace(0,1,5)]
        gbar=np.mean(gs[train],axis=0)
        b=np.linalg.inv(np.linalg.cholesky(gbar))
        spectra=np.linalg.eigvalsh(b@gs@np.swapaxes(b,-1,-2))
        dev=np.max(np.abs(spectra-1),axis=-1)
        report=[]
        for k,(g,normal,jac) in enumerate(poses):
            p=g[0]; first=gs[k]
            b=np.linalg.inv(np.linalg.cholesky(first))
            s00,s01,s11=(dot(normal,d) for d in g[3:])
            second=np.stack((np.stack((s00,s01),axis=-1),np.stack((s01,s11),axis=-1)),axis=1)
            shape=np.linalg.eigvalsh(b@second@np.swapaxes(b,-1,-2))
            fp=1/np.max(np.abs(shape))
            pairs=cKDTree(p).query_pairs(.43,output_type="ndarray")
            i,j=pairs.T; delta=p[j]-p[i]
            nn=np.maximum(abs(dot(normal[i],delta)),abs(dot(normal[j],delta)))
            far=np.min(dot(delta,delta)/np.maximum(2*nn,1e-20)) if len(i) else 1000
            tang=np.cross(g[1],g[2])
            report.append(dict(t=float(self.times[k]),
                peak_full_tensor=float(np.max(dev[k])), median_free_tensor=float(np.median(dev[k,self.use])),
                min_area=float(np.min(jac)),min_reference_orientation=float(np.min(dot(tang,self.reference_normal[k]))),
                peak_focus_ratio=float(R_TARGET/fp),smallest_sampled_rolling_radius=float(min(far,fp)),
                max_world_radius=float(np.max(np.linalg.norm(p,axis=1)))))
        return report

    def run(self,steps,seed):
        rng=np.random.default_rng(seed)
        self.coeff+=rng.normal(0,.0002,self.coeff.shape)
        trail=[]
        for penalty in (.4,.16):
            for iteration in range(steps):
                r,j=self.system(penalty)
                merit=np.dot(r,r)
                dd=np.maximum(1,np.sqrt(j.power(2).sum(axis=0)).A1)
                damping=.065 if iteration<2 else .03
                aug=vstack((j,diags(damping*dd))).tocsr()
                stepvec=lsmr(aug,np.r_[-r,np.zeros(self.coeff.size)],
                             atol=1e-5,btol=1e-5,maxiter=180)[0].reshape(self.coeff.shape)
                stepvec*=min(1,.045/max(np.max(np.abs(stepvec)),1e-20))
                old=self.coeff.copy()
                accepted=False
                for t in (1.,.5,.25,.125,.0625,.03125):
                    self.coeff=old+t*stepvec
                    new,_=self.system(penalty,False)
                    if np.dot(new,new)<merit:
                        accepted=True
                        break
                trail.append([float(merit),float(t if accepted else 0)])
                if not accepted:
                    self.coeff=old
                    break
            print("TRAIN",penalty,json.dumps(self.evaluate()),flush=True)
        return trail

def seam_check():
    theta = (np.arange(88)+.31)*2*np.pi/88
    lo=np.full(len(theta),.5)
    hi=np.full(len(theta),np.pi)
    modes=np.column_stack((np.cos(theta),np.sin(theta)))
    def position(angle):
        return np.column_stack((-np.cos(angle),np.sin(angle)[:,None]*modes))
    for _ in range(55):
        mid=(lo+hi)/2
        out=np.max(outside(position(mid)),axis=1)>0
        lo=np.where(out,mid,lo); hi=np.where(out,hi,mid)
    return np.vstack([position((lo+hi)/2-d) for d in (.001,.012,.03,.065,.12,.24)])


if __name__=="__main__":
    par=argparse.ArgumentParser(description=__doc__)
    par.add_argument("--count",type=int,default=575)
    par.add_argument("--centers",type=int,default=120)
    par.add_argument("--span",type=float,default=.70)
    par.add_argument("--shoulder",type=float,default=.10)
    par.add_argument("--steps",type=int,default=9)
    par.add_argument("--seed",type=int,default=302)
    args=par.parse_args()
    fit=Solve(args.count,args.centers,args.span,args.shoulder,np.linspace(0,1,5))
    start=fit.evaluate()
    trail=fit.run(args.steps,args.seed)
    audit=Solve(1901,args.centers,args.span,args.shoulder,np.linspace(0,1,9),.261,
                centers=fit.centers,extra=seam_check())
    audit.coeff=fit.coeff.copy()
    after=audit.evaluate()
    print("FREE_DISK_AUDIT",json.dumps(after),flush=True)
    np.savez_compressed("smooth-return-disk.npz",coeff=fit.coeff,centers=fit.centers,
                        span=args.span,shoulder=args.shoulder)
    sha=hashlib.sha256(open("smooth-return-disk.npz","rb").read()).hexdigest()
    open("smooth-return-summary.json","w").write(json.dumps(dict(
        options=vars(args),source="clamped world positions on the full unit material sphere",
        initial=start,training=fit.evaluate(),full_disk_validation=after,
        objective_history=trail,coefficient_sha256=sha,
        diagnostics="finite angular, spatial and time samples, no interval certificate"),indent=2))
