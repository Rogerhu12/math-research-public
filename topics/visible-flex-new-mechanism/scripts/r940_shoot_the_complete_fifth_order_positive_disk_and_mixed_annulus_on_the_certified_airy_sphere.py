"""Fifth time coefficient of a reflected isometric sphere with a real polar disk.

The polar Darboux equation and derivative jumps are evaluated in material coordinates.
The annulus uses the complete finite angular series at each homogeneous time order.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from numba import njit
from scipy.optimize import least_squares
from r940_change_the_whole_positive_darboux_disk_with_higher_boundary_modes_and_shoot_its_actual_material_reflection_trace import Basis, points


def raw_coefficients(basis, B, order):
    # Cauchy extraction for the explicit polar disk. Use conjugate points together.
    angles=2*np.pi*np.arange(64)/64
    radius=.17
    vals=np.stack([basis.raw(radius*np.exp(1j*a),B) for a in angles])
    return np.stack([np.tensordot(np.exp(-1j*j*angles),vals,axes=(0,0)).real/(64*radius**j) for j in range(order+1)])


class PolarDisk:
    def __init__(self,a,R,radial_order,order,N=32):
        self.a=a
        self.B=2*a*(1-a*a)/R
        self.order=order
        self.theta=theta=2*np.pi*np.arange(N)/N
        self.normal=np.stack([np.cos(theta),np.sin(theta)],axis=1)
        self.tangent=np.stack([-np.sin(theta),np.cos(theta)],axis=1)
        ns=radial_order+7
        nt=17
        rr,tt=np.meshgrid(a*np.sqrt((1-np.cos(np.pi*(np.arange(ns)+.5)/ns))/2),
                          (np.arange(nt)+.5)*np.pi/(2*nt), indexing='ij')
        self.b=Basis(a,points(rr,tt),np.arange(0,max(12,2*order)+1,2),radial_order)
        self.rim=Basis(a,a*self.normal,np.arange(0,max(12,2*order)+1,2),radial_order)
        self.raw=raw_coefficients(self.b,self.B,order)
        self.rawrim=raw_coefficients(self.rim,self.B,order)
        self.geom=(2/self.B*self.b.h)**2
        J=self.raw[0]
        m,n,k=self.b.cov(J).T
        M=self.b.cov(self.b.F)
        L=self.B**2/16*(k[:,None]*M[:,0]+m[:,None]*M[:,2]-2*n[:,None]*M[:,1])
        L+=2*np.einsum('ni,nij->nj',J[:,1:3],self.b.F[:,1:3])/self.geom[:,None]
        self.L=L
        self.inv={}
        for j in range(1,order+1):
            sel=np.array([i for i,(n,o) in enumerate(self.b.ids)
                          if o>=0 and n<=2*j and (2*j-n)%4==0])
            ls=L[:,sel]
            scale=np.linalg.norm(ls,axis=0)
            self.inv[j]=(sel,np.linalg.pinv(ls/scale,rcond=2e-13)/scale[:,None])
        self.hom={}
        for n in range(4,2*order+1,2):
            if n not in (4,6,8,10,12):continue
            sel=np.array([i for i,(m,o) in enumerate(self.b.ids) if m==n and o>=0])
            idx=self.b.ids.index((n,-1))
            c=np.zeros(len(self.b.ids));c[idx]=1.
            ls=L[:,sel];sc=np.linalg.norm(ls,axis=0)
            c[sel]=np.linalg.lstsq(ls/sc,-L[:,idx],rcond=2e-13)[0]/sc
            z=np.stack([self.rawrim[0],self.rim.F@c])
            k,m=self.rim_data(z)
            self.hom[n]=(c,self.coef(k[1],n,False),self.coef(m[1],n,True))

    def coef(self,f,n,sine):
        return 2*np.mean(f*(np.sin(n*self.theta) if sine else np.cos(n*self.theta)))

    def residual(self,js):
        j=len(js)-1
        M=[self.b.cov(h) for h in js]
        out=np.full(len(self.b.h),-1. if j==0 else 0.)
        for i in range(j+1):
            u,v=M[i],M[j-i]
            out+=self.B**2/16*(u[:,0]*v[:,2]-u[:,1]*v[:,1])
            out+=np.sum(js[i][:,1:3]*js[j-i][:,1:3],axis=1)/self.geom
        return out

    def rim_data(self,js):
        lo=(2/self.B*(1-self.a**2))**2
        mu=np.zeros((len(js),len(self.theta)))
        root=np.zeros_like(mu)
        inv=np.zeros_like(mu)
        for j in range(len(js)):
            mu[j]=(1 if j==0 else 0)-sum(np.sum(js[i][:,1:3]*js[j-i][:,1:3],axis=1) for i in range(j+1))/lo
            if j==0:
                root[0]=np.sqrt(mu[0]);inv[0]=1/root[0]
            else:
                root[j]=(mu[j]-sum(root[i]*root[j-i] for i in range(1,j)))/(2*root[0])
                inv[j]=-sum(root[i]*inv[j-i] for i in range(1,j+1))/root[0]
        M=[self.rim.cov(h) for h in js]
        e,v=self.tangent,self.normal
        def bil(m,u,w):
            return m[:,0]*u[:,0]*w[:,0]+m[:,1]*(u[:,0]*w[:,1]+u[:,1]*w[:,0])+m[:,2]*u[:,1]*w[:,1]
        k=np.stack([-sum(bil(M[i],e,e)*inv[j-i] for i in range(j+1))/lo for j in range(len(js))])
        m=np.stack([-sum(bil(M[i],e,v)*inv[j-i] for i in range(j+1))/lo for j in range(len(js))])
        return k,m

    def particular(self,j,cs):
        jets=[self.raw[i]+self.b.F@c for i,c in enumerate(cs)]
        jets.append(self.raw[j])
        sel,inv=self.inv[j];c=np.zeros(len(self.b.ids))
        c[sel]=inv@(-self.residual(jets))
        jets[-1]=self.raw[j]+self.b.F@c
        err=abs(self.residual(jets)).max()
        rim=[self.rawrim[i]+self.rim.F@h for i,h in enumerate(cs+[c])]
        k,m=self.rim_data(rim)
        return c,k,m,err

@njit
def rhs(x,q,j,modes):
    width=2*j+1
    f,h=x[0],x[1]
    den=np.sqrt(1+h*h)
    out=np.zeros_like(x)
    out[0]=h;out[1]=q*f
    a=x[2:2+(j+1)*width].reshape(j+1,width)
    b=x[2+(j+1)*width:2+2*(j+1)*width].reshape(j+1,width)
    da=out[2:2+(j+1)*width].reshape(j+1,width)
    db=out[2+(j+1)*width:2+2*(j+1)*width].reshape(j+1,width)
    n=np.zeros_like(a)
    kbase=1/(f*den)
    n[0,j]=-q*f/den**3
    for degree in range(1,j+1):
        for ell in range(-degree,degree+1,2):
            il=j+ell
            val=-a[degree,il]*n[0,j]
            for s in range(1,degree):
                for l in range(-s,s+1,2):
                    k=ell-l
                    if abs(k)<=degree-s:
                        val-=b[s,j+l]*b[degree-s,j+k]+a[s,j+l]*n[degree-s,j+k]
            n[degree,il]=val/kbase
            da[degree,il]=-den/f*(2*ell)*b[degree,il]+h/f*(n[degree,il]-a[degree,il])
            db[degree,il]=den/f*(2*ell)*n[degree,il]-2*h/f*b[degree,il]
    offset=2+2*(j+1)*width
    for i in range(len(modes)):
        k,m=x[offset+2*i:offset+2*i+2]
        v=-n[0,j]*k/kbase
        out[offset+2*i]=den/f*modes[i]*m+h/f*(v-k)
        out[offset+2*i+1]=-den/f*modes[i]*v-2*h/f*m
    return out


@njit
def transport(x,knots,qv,sub,j,modes):
    for i in range(len(qv)-1):
        dx=(knots[i+1]-knots[i])/sub
        dq=(qv[i+1]-qv[i])/sub
        for k in range(sub):
            q=qv[i]+k*dq
            v=rhs(x,q,j,modes)
            w=rhs(x+.5*dx*v,q+.5*dq,j,modes)
            y=rhs(x+.5*dx*w,q+.5*dq,j,modes)
            z=rhs(x+dx*y,q+dq,j,modes)
            x=x+(dx/6)*(v+2*w+2*y+z)
    return x


def action(knots,q):
    result=0.
    for x,u,v in zip(np.diff(knots),q[:-1],q[1:]):
        if abs(v-u)<1e-12:result+=x*np.sqrt(max(u,0.))
        else:result+=x*(2/3)*(max(v,0.)**1.5-max(u,0.)**1.5)/(v-u)
    return result


class Shoot:
    def __init__(self,cap,knots,sub):
        self.p=cap;self.knots=knots;self.sub=sub

    def __call__(self,q):
        p=self.p
        h=(1-3*p.a**2)/(2*p.a*np.sqrt(1-2*p.a**2))
        R=2/p.B*(1-p.a**2)*p.a
        cs=[np.zeros(len(p.b.ids))]
        traces=[];errs=[];heights=[]
        for j in range(1,p.order+1):
            c,edgek,edgem,error=p.particular(j,cs)
            modes=np.arange(2*j,2,-4,dtype=np.int64)
            a=np.zeros((j+1,2*j+1));b=np.zeros_like(a)
            for order in range(1,j+1):
                for l in range(-order,order+1,2):
                    a[order,j+l]=np.mean(edgek[order]*np.cos(2*l*p.theta))
                    b[order,j+l]=-np.mean(edgem[order]*np.sin(2*l*p.theta))
            lin=np.array([[p.hom[n][1],p.hom[n][2]] for n in modes]).ravel()
            x=np.concatenate(([R,h],a.ravel(),b.ravel(),lin))
            x=transport(x,self.knots,q,self.sub,j,modes)
            ai=2+(j+1)*(2*j+1)
            bb=x[ai:ai+(j+1)*(2*j+1)].reshape(b.shape)
            coeff={}
            for i,n in enumerate(modes):
                response=x[2+2*(j+1)*(2*j+1)+2*i+1]
                if abs(response)<1e-10:raise ArithmeticError('singular released angular mode')
                value=2*bb[j,j+n//2]/response
                c+=value*p.hom[n][0]
                coeff[int(n)]=float(value)
            cs.append(c)
            traces.append(float(-2*bb[j,j+1]) if j%2 else 0.)
            errs.append(float(error))
            heights.append(coeff)
        return np.array([x[1],traces[0],traces[2],action(self.knots,q)-2*np.pi/15,traces[4]]),heights,errs


def main():
    parser=argparse.ArgumentParser();parser.add_argument('cfg');parser.add_argument('out',type=Path)
    args=parser.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(Path(args.cfg).read_text())
    profile=json.loads(Path(cfg['parent_cfg']).read_text())
    knots=np.array(profile['knots'],float);q=np.array(profile['potential'],float)
    models=[]
    def save(label,q,r,info):
        rec={'label':label,'q':q.tolist(),'loads':r[0].tolist(),'heights':r[1],
             'polar_MA_coefficient_residual':r[2],**info}
        models.append(rec)
        (args.out/'summary.json').write_text(json.dumps(models,indent=2))
        print('WHOLE_FIFTH_REFLECTION_LOAD',json.dumps(rec),flush=True)
    solvers=[]
    for radial,steps in cfg['grids']:
        cap=PolarDisk(cfg['a'],cfg['R'],radial,5)
        solver=Shoot(cap,knots,steps)
        solvers.append(solver)
        save('certified_parent_numerical_representative',q,solver(q),{'radial_order':radial,'steps_per_span':steps})
    ids=np.array(cfg['released_nodes'],int)
    scale=np.array(cfg['scale'],float)
    solver=solvers[0]
    if len(ids)==0:return
    def val(x):
        w=q.copy();w[ids]=x
        return solver(w)[0]/scale
    x0=q[ids]
    v0=val(x0)
    J=np.column_stack([(val(x0+np.eye(len(ids))[i]*2e-5)-val(x0-np.eye(len(ids))[i]*2e-5))/(4e-5) for i in range(len(ids))])
    # Split the actual fifth load from all four lower and phase constraints.
    h=J[-1]-J[-1]@np.linalg.pinv(J[:-1])@J[:-1]
    print('WHOLE_FIFTH_PROJECTED_MERIDIAN_DIFFERENTIAL',json.dumps(dict(singular=np.linalg.svd(J,compute_uv=False).tolist(),fifth_projected=h.tolist(),five_loads=(v0*scale).tolist())),flush=True)
    (args.out/'projected-differential.json').write_text(json.dumps(dict(ids=ids.tolist(),J=J.tolist(),scale=scale.tolist()),indent=2))
    last=x0.copy()
    for bound in cfg['allowances']:
        lo=np.maximum(x0-bound,np.where(ids<14,-6.,.005));hi=np.minimum(x0+bound,np.where(ids<14,-.005,6.))
        # Minimum correction of the complete five equations; no penalty forcing an old shape.
        res=least_squares(val,last,method='trf',bounds=(lo,hi),x_scale='jac',ftol=2e-11,xtol=2e-11,gtol=2e-11,
                          diff_step=2e-5,max_nfev=cfg['max_evaluations'],verbose=0)
        last=res.x;new=q.copy();new[ids]=last
        for i,solver2 in enumerate(solvers):
            save('new_common_meridian',new,solver2(new),dict(bound=bound,grid=i,status=int(res.status),jac_calls=res.njev))
        if np.max(np.abs(res.fun))<2e-7:break


if __name__=='__main__':main()
