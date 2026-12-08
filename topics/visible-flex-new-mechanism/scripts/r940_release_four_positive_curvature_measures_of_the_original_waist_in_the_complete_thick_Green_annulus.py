"""Change the contraction of four true summands of the waist core, and retain the full physical annulus."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from scipy.special import comb
from numpy.polynomial.legendre import leggauss
from broad_profile import H,R,eta,delta,meridian,expansion,RoundedReleasedDisk,row,mul,lift,const,inverse_sqrt
from convex_distributions import POLYS,atom,ring_basis,angular_values
from full_plate import S
from true_two_ends import solve,screen,wall_screen
from strong_polar_source import world,flatten_material,angular_patch,patch_six
from joined_material import member


def partition(n):
    u=np.clip(n.imag**2,0.,1.)
    return np.stack([comb(3,j)*u**j*(1-u)**(3-j) for j in range(4)])


def partition_d(n,dp):
    u=np.clip(n.imag**2,0.,1.)
    B=np.stack([comb(2,k)*u**k*(1-u)**(2-k) for k in range(3)])
    return 3*np.diff(np.vstack([B[-1:]*0.,-B,B[-1:]*0.]),axis=0)*(2*n.imag*dp.imag)


class Core:
    def __init__(self,waist,num):
        self.W=waist
        self.P=waist.period
        x=np.linspace(0,self.P,num+1)
        ga,gw=leggauss(5)
        increments=[]
        for start in range(0,num,2048):
            xs=x[start:min(start+2048,num)+1]
            nodes=((xs[:-1]+xs[1:])[:,None]+np.diff(xs)[:,None]*ga)/2
            z,n=waist.waist_complex(nodes.ravel())
            deriv=partition(n[:,0])*(z[:,1]-R*n[:,1])[None]
            increments.append(((deriv.reshape(4,len(xs)-1,-1)*gw).sum(axis=2)*np.diff(xs)[None]/2).T)
        Y=np.vstack([np.zeros(4),np.cumsum(np.vstack(increments),axis=0)])
        self.err_close=float(np.max(abs(Y[-1])))
        Y-=Y[num//4].real
        z,n=waist.waist_complex(x)
        dy=(partition(n[:,0])*(z[:,1]-R*n[:,1])[None]).T
        self.fit=CubicHermiteSpline(x,Y,dy,axis=0)
        self.ax=np.stack([Y[0].real,Y[num//4].imag])
        if min(self.ax.ravel())< -2e-11 or self.err_close>1e-10:
            raise ArithmeticError(('Minkowski summands',self.ax,self.err_close))

    def jets(self,s,z,n):
        val=self.fit(s%self.P).T
        c=z-R*n
        wt=partition(n[:,0]);ds=partition_d(n[:,0],n[:,1])
        q=np.zeros((4,len(s),6),dtype=complex)
        q[:,:,0]=val
        q[:,:,1]=wt*c[:,1]
        q[:,:,3]=wt*c[:,3]+ds*c[:,1]
        err=np.max(abs(q.sum(axis=0)-c))
        if err>3e-9:raise ArithmeticError(('sum of the four true core jets',err))
        return q


def bump(a):
    x,d,e,f=a
    return (x*(1-x),(1-2*x)*d,(1-2*x)*e-2*d*d,(1-2*x)*f-6*d*e)


class Design:
    def __init__(self,root,out,j,waist,core):
        self.out=out;self.j=j;self.waist=waist;self.core=core
        with np.load(member(root,f'selected-new-entire-trace-controlled-annulus-and-physical-sections-{j}.npz')) as z:
            self.V=z['V'];self.F=z['F'];self.n=int(z['n']);self.s=z['s'];self.t=z['t'];self.regs=z['registered_s']
            self.L0=float(z['L']);self.mix=z['mixture'];self.old=z['side_six'];self.strip=z['strip_six']
            self.xtra=z['polys'];self.patch=z['patch_params'];self.amp=float(z['patch_amplitude']);self.G=z['G']
            self.u=z['u'];self.adj=z['adj']
        self.begin=len(self.strip)*self.n;self.end=self.begin+len(self.t)*self.n
        nr=len(self.V[self.end:])//self.n
        self.xy=self.V[self.end:].reshape(nr,self.n,3)[:,:,[0,2]]
        self.rim=self.old[-1,:,0][:,[0,2]]
        rho=np.linalg.norm(self.xy,axis=2);ro=np.linalg.norm(self.rim,axis=1)
        self.blend=(1-(np.arange(nr)+1)/nr)[:,None]*S((rho-.351)/(ro[None]-.351))[0]
        self.polys=POLYS.copy()+list(self.xtra/1e8)
        POLYS[:]=self.polys
        zs=[];ns=[];parts=[]
        for label in self.regs:
            z,n=waist.waist_complex(label)
            zs.append(z[:,0]);ns.append(n[:,0]);parts.append(core.jets(label,z,n)[:,:,0])
        self.base=np.stack(zs)-R*np.stack(ns);self.nvec=np.stack(ns)
        self.part=np.stack(parts,axis=1)
        hs,es=angular_values(self.nvec.ravel());sh=self.nvec.shape
        self.h=(self.mix@hs).reshape(len(self.mix),*sh)
        self.e=(self.mix@es).reshape(len(self.mix),*sh)
        self.hy=2*np.pi*H/waist.period
        m=screen(self.n)[1];m0=wall_screen(self.n,self.hy)[1]
        self.J0=np.pi*((m*abs(np.fft.fft(self.u[-self.n:])/self.n)**2).sum()
                 +(m0[1:]*abs(np.fft.fft(self.u[:self.n])[1:]/self.n)**2).sum())

    def length(self,L,beta):
        k,w=leggauss(64)
        tstar=brentq(lambda t:meridian(t,L)[1][0]-H-.04,0.,1.)
        ts=sorted([0.,delta,tstar,1-delta,1.]);out=0.
        ext=self.core.ax.sum(axis=1)
        allocation=self.core.ax@beta
        for l,r in zip(ts,ts[1:]):
            t=(l+r)/2+(r-l)*k/2
            a,y=meridian(t,L)
            p=(a[1][None]*ext[:,None]+bump(a)[1][None]*allocation[:,None]
               +np.array([eta,1.])[:,None]*expansion(y[0])[1][None]*y[1][None])
            ds=np.hypot(p,y[1][None])
            out+=(w@(ds[0]-ds[1]))*(r-l)/2
        return out+(eta-1)*expansion(H+L)[0]+.000037162472648871736-.00008692129283460834

    def diameter_box(self,L,beta):
        # Monotone rectangular enclosures using already directed original A,b and no angular quadrature.
        e=np.linspace(0,1,8193)
        a,y=meridian(e,L);ac=a[0][:-1];up=y[0][1:]+.030
        al=ac+max(beta)*ac*(1-ac)
        ww=expansion(y[0][1:])[0]
        radius=np.sqrt((al*(4.138661-R)+eta*ww)**2+(al*(1.027986-R)+ww)**2+up**2)
        return max(9.313465,2*(max(radius)+R))+0.000008

    def physical(self,beta):
        L=brentq(lambda l:self.length(l,beta),1.8,2.8,xtol=6e-14)
        a,y,weights=ring_basis(self.t,L)
        wt=np.stack(weights)
        c=np.einsum('j,jab->ab',beta,self.part)
        cc=self.base*a[0][:,None]+c*bump(a)[0][:,None]+np.einsum('jt,jti->ti',wt[:,0],self.e)
        hs=(self.base*np.conj(self.nvec)).real
        ny=-a[1][:,None]*hs-bump(a)[1][:,None]*(c*np.conj(self.nvec)).real-y[1][:,None]*np.einsum('jt,jti->ti',wt[:,1],self.h)
        nh=y[1][:,None]*self.nvec
        norm=np.hypot(abs(nh),ny)
        horiz=cc+R*nh/norm
        Y=y[0][:,None]+R*ny/norm+.030
        W=np.stack((horiz.real,Y,horiz.imag),axis=-1)
        diff=W[-1][:,[0,2]]-self.rim
        xy=self.xy+self.blend[:,:,None]*diff[None]
        xy=xy.reshape(-1,2); x,z=flatten_material(xy)
        cap=world(x,z,H+L+.030)
        cap=patch_six(cap,self.patch,self.amp)
        X=np.vstack((self.V[:self.begin],W.reshape(-1,3),cap[:,0]))
        ff=self.F[(self.F>=self.end-self.n).all(axis=1)]
        tri=X[ff][:,:,[0,2]];a1=tri[:,1]-tri[:,0];a2=tri[:,2]-tri[:,0];ds=a1[:,0]*a2[:,1]-a1[:,1]*a2[:,0]
        return X,L,self.diameter_box(L,beta),cap,(float(min(abs(ds))) if min(ds)*max(ds)>0 else -1.)

    def six(self,beta,L):
        records=[]
        for s,t in zip(self.regs,self.t):
            z,n=self.waist.waist_complex(s);c=z-R*n;nval=len(s)
            part=self.core.jets(s,z,n)
            adjust=np.einsum('i,ijk->jk',beta,part)
            ha=mul(c.real,n.real)+mul(c.imag,n.imag)
            hb=mul(adjust.real,n.real)+mul(adjust.imag,n.imag)
            a,y,weights=ring_basis(np.full(nval,t),L)
            b=bump(a); yy=row(y);yp=row(y[1:])
            hq=mul(row(a[1:]),ha)+mul(row(b[1:]),hb)
            cc=mul(row(a),c)+mul(row(b),adjust)
            hy=const(0.,nval)
            for k in np.flatnonzero(self.mix.sum(axis=0)>0):
                h,E=atom(n,k)
                w,wp,wpp,wppp=sum(w*c for w,c in zip(weights,self.mix[:,k]) if c>0)
                cc+=mul(lift(yy,w,wp,wpp),E)
                hy+=mul(lift(yy,wp,wpp,wppp),h)
            nh=mul(yp,n);ny=-hq-mul(yp,hy)
            norm=inverse_sqrt(mul(nh.real,nh.real)+mul(nh.imag,nh.imag)+mul(ny,ny))
            Z=cc+R*mul(nh,norm);Y=yy+R*mul(ny,norm)
            W=np.stack((Z.real,Y,Z.imag),axis=-1)
            W[:,0,1]+=.030
            records.append(W)
        return np.stack(records)


def linear_traces(V,F,n,height,u,directions):
    """Differentiate the retrieved forward solve in four physical directions with a single factorization."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import splu
    tri=V[F];v=tri[:,1]-tri[:,0];w=tri[:,2]-tri[:,0];cr=np.cross(v,w)
    dn=np.linalg.norm(cr,axis=1);area=dn/2
    grad=np.stack((np.cross(v-w,cr),np.cross(w,cr),np.cross(cr,v)),axis=1)/dn[:,None,None]**2
    matrix=area[:,None,None]*(grad@grad.swapaxes(1,2))
    edge=np.arange(len(V)-n,len(V));belt=np.arange(n)
    T=screen(n)[0];S0=wall_screen(n,height)[0]
    vals=np.r_[matrix.ravel(),T.ravel(),S0.ravel()]
    row=np.r_[np.repeat(F,3,axis=1).ravel(),np.repeat(edge,n),np.repeat(belt,n)]
    col=np.r_[np.tile(F,(1,3)).ravel(),np.tile(edge,n),np.tile(belt,n)]
    K=coo_matrix((vals,(row,col)),shape=(len(V),len(V))).tocsc()
    del vals,row,col,matrix
    rhs=np.zeros((len(V),len(directions)))
    du=np.einsum('fij,fi->fj',grad,u[F]-u[F][:,:1])
    for j,direction in enumerate(directions):
        # World D_a times station gradient; constants cancel before contraction on each facet.
        delta=direction[F]-direction[F][:,:1,:]
        jac=delta.swapaxes(1,2)@grad
        div=np.trace(jac,axis1=1,axis2=2)
        stress=div[:,None]*du-np.einsum('fij,fj->fi',jac+jac.swapaxes(1,2),du)
        for i in range(3):np.add.at(rhs[:,j],F[:,i],-area*(grad[:,i]*stress).sum(axis=1))
    lu=splu(K);deriv=lu.solve(rhs)
    res=float(np.max(abs(K@deriv-rhs)))
    p=np.fft.fft(u[edge])/n;q=np.fft.fft(u[belt])/n
    dp=np.fft.fft(deriv[edge],axis=0)/n;dq=np.fft.fft(deriv[belt],axis=0)/n
    vals=[];der=[]
    for f,df,k in [(q,dq,2),(q,dq,4),(p,dp,2),(p,dp,4)]:
        vals.append(float(abs(f[k])))
        der.append((np.conj(f[k])*df[k]).real/max(abs(f[k]),1e-16))
    jp=2*np.pi*np.real((screen(n)[1][:,None]*np.conj(p[:,None])*dp).sum(axis=0))
    jq=2*np.pi*np.real((wall_screen(n,height)[1][1:,None]*np.conj(q[1:,None])*dq[1:]).sum(axis=0))
    return np.asarray(vals),np.asarray(der),jp+jq,res

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,'selected-new-entire-trace-controlled-annulus-and-physical-sections-0.npz')) as d:
        s=d['s'];P=(s[1]-s[0])*len(s)
    with np.load(member(root,'integer-curvature-and-true-physical-pressure-design.npz')) as d:
        initial=d['polynomials'].copy()
    waist=RoundedReleasedDisk(root,P,cfg)
    pts=P*(np.arange(513)+.314159)/513
    # The preceding run measured a 2.8951e-9 difference at 8192/16384 and stopped before a physical solve.
    # Start the new comparison one full pair finer and retain every completed checkpoint.
    check=Core(waist,32768)
    for count in (65536,131072,262144):
        C=Core(waist,count)
        difference=float(np.max(abs(C.fit(pts)-check.fit(pts))))
        np.savez_compressed(out/f'actual-independent-four-summand-world-check-{count}.npz',
                            physical_s=pts,candidate=C.fit(pts),comparison=check.fit(pts),
                            half_widths=C.ax,maximum_difference=difference)
        print('ACTUAL_CURVATURE_INTEGRAL_CHECK',count,difference,flush=True)
        if difference<=1e-10:break
        check=C
    if difference>1e-10:raise ArithmeticError(('independent four-way integral',difference))
    print('ACTUAL_CURVATURE_MEASURES',C.ax.tolist(),difference,flush=True)
    for j in range(2):
        POLYS[:]=list(initial)
        m=Design(root,out,j,waist,C);zero=np.zeros(4)
        X0,L0,D0,_,_=m.physical(zero)
        err=np.max(abs(X0-m.V))
        if err>2e-8:raise ArithmeticError(('restored exact parent surface or mirror root',j,err,L0,m.L0))
        powers=[];directions=[]
        for i in range(4):
            d=np.eye(4)[i]*.00005
            xt=m.physical(d)[0];xm=m.physical(-d)[0]
            directions.append((xt-xm)/.0001)
            powers.append(float(np.sum(directions[-1]*m.G)))
        tv,tm,jd,res=linear_traces(m.V,m.F,m.n,m.hy,m.u,directions)
        corroboration=float(np.max(abs(jd-powers)))
        if res>2e-7 or corroboration>2e-8:
            raise ArithmeticError(('four independently differentiated physical traces',res,corroboration,jd,powers))
        sv=np.linalg.svd(tm,compute_uv=False)
        from scipy.optimize import lsq_linear
        # Equal absolute Fourier coefficient units at both real ends.
        op=lsq_linear(tm,-tv,bounds=(0.,.5),tol=1e-14).x
        q2inf=tv[0]+.5*np.minimum(tm[0],0).sum()
        np.savez_compressed(out/f'four-real-trace-columns-and-the-complete-mirror-length-corrected-world-map-{j}.npz',
                            measured=tv,matrix=tm,singular_values=sv,linear_Q2_box_lower=q2inf,
                            eight_energy_tests=jd,restored_world_energy_works=powers,bounded_fit=op)
        print('TRUE_FOUR_END_COEFFICIENTS_AND_WHOLE_GEOMETRIC_TRUST',j,
              json.dumps(dict(measured=tv.tolist(),matrix=tm.tolist(),sv=sv.tolist(),lower_linear_q2=q2inf,
                       linear_target=op.tolist(),state_residual=res,energy_reverse_error=corroboration)),flush=True)
        if j==0:
            candidates=[op,.48*(np.array(powers)<0),.5*np.eye(4)[np.argmin(powers)],np.full(4,.45),
                        np.array([.48,.32,.16,0]),np.array([0,.16,.32,.48])]
            candidates=np.unique(np.round(candidates,9),axis=0)
        else:candidates=[winner]
        best=m.J0;rows=[];bestp=zero
        for beta in candidates:
            if max(beta)==0:continue
            X,L,D,cap,mind=m.physical(beta)
            if D>=9.3455 or mind<=0 or L<2.10:
                rows.append(dict(beta=beta.tolist(),D=D,min_projected=mind,L=L,eligible=False));continue
            J,data,u,adj,G=solve(X,m.F,m.n,m.hy)
            rows.append(dict(beta=beta.tolist(),J=J,m2=data['wall_m2_abs'],p2=data['m2_abs'],ratio=data['distortion_screen_ratio'],
                             D=D,L=L,min_projected=mind))
            if J<best:
                best=J;bestp=beta.copy();jets=m.six(beta,L)
                e6=float(np.max(abs(X[m.begin:m.end]-jets[:,:,0].reshape(-1,3))))
                if e6>6e-10:raise ArithmeticError(('changed full six map',j,e6))
                np.savez_compressed(out/f'new-whole-four-measure-contraction-and-actual-both-traces-{j}.npz',
                   V=X,F=m.F,side_six=jets,polar_six=cap,strip_six=m.strip,s=m.s,registered_s=m.regs,
                   t=m.t,L=L,beta=beta,mixture=m.mix,polynomial_supports=m.polys,n=m.n,u=u,adj=adj,G=G)
        if j==0:winner=bestp
        answer=dict(vertices=len(m.V),initial=m.J0,new=best,chosen=bestp.tolist(),actual_works=powers,
                    nonrepeat_parent_error=float(err),actual_axis_parts=C.ax.tolist(),singular_values=sv.tolist(),
                    linear_q2_lower=q2inf,crosscheck=corroboration,trials=rows)
        (out/f'four-distributions-on-the-real-strong-polar-carrier-{j}.json').write_text(json.dumps(answer,indent=2))
        print('FOUR_REAL_WAIST_CURVATURE_DISTRIBUTIONS',json.dumps(answer),flush=True)


if __name__=='__main__':main()
