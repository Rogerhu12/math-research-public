"""Fit smooth positive charts by their conformal equation and evaluate the complete spherical area data."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.special import lpmv,gammaln
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.optimize import least_squares
from flint import arb
import r940_match_free_material_points_on_the_two_integral_spheres_by_intrinsic_windows_and_interpolate_them_by_complete_smooth_twists as base

joint=base.joint


def gauss(order,nt):
    z,w=np.polynomial.legendre.leggauss(order);theta=np.arccos(z)
    a,b=np.meshgrid(theta,2*np.pi*np.arange(nt)/nt,indexing='ij');a=a.ravel();b=b.ravel()
    n=np.c_[np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)]
    e=np.stack((np.c_[np.cos(a)*np.cos(b),np.cos(a)*np.sin(b),-np.sin(a)],np.c_[-np.sin(b),np.cos(b),np.zeros_like(a)]),axis=2)
    return n,e,np.repeat(w/(2*nt),nt)


def basis(n,L):
    z=n[:,2];st=np.sqrt(np.maximum(1e-29,1-z*z));a=np.arctan2(n[:,1],n[:,0])
    H=[];H1=[];H2=[]
    for l in range(L+1):
        for m in range(l+1):
            norm=np.sqrt((2*l+1)*(1 if m==0 else 2)*np.exp(gammaln(l-m+1)-gammaln(l+m+1)))
            q=norm*lpmv(m,l,z);v=np.zeros(len(n)) if m>l-1 else norm*lpmv(m,l-1,z)
            dt=(l*z*q-(l+m)*v)/st
            ang=m*a
            for fun,df in ((np.cos(ang),-m*np.sin(ang)),) if m==0 else ((np.cos(ang),-m*np.sin(ang)),(np.sin(ang),m*np.cos(ang))):
                H.append(q*fun);H1.append(dt*fun);H2.append(q*df/st)
    return np.array(H).T.copy(),np.array(H1).T.copy(),np.array(H2).T.copy()


class Work:
    def __init__(self,ss,L,ng,nt):
        n,E,w=gauss(ng,nt);self.n=n;self.w=w;self.L=L
        g=ss.metric(n)[0];frame=joint.local_frame(n)
        k=frame.transpose(0,2,1)@E;G=k.transpose(0,2,1)@g@k
        A=np.linalg.inv(np.linalg.cholesky(G)).transpose(0,2,1)
        H,P,Q=basis(n,L);self.H=H
        self.P=P*A[:,0,0,None]+Q*A[:,1,0,None]
        self.Q=P*A[:,0,1,None]+Q*A[:,1,1,None]
        self.ad=np.sqrt(np.linalg.det(G));self.mu=w*self.ad;self.mu/=self.mu.sum()
    def jet(self,c):
        z=self.H@c;r=np.linalg.norm(z,axis=1);u=z/r[:,None]
        a,b=self.P@c,self.Q@c
        ap=np.sum(u*a,axis=1);bp=np.sum(u*b,axis=1)
        p=(a-u*ap[:,None])/r[:,None];q=(b-u*bp[:,None])/r[:,None]
        det=np.sum(u*np.cross(p,q),axis=1)
        return u,p,q,r,a,b,ap,bp,det
    def evaluate(self,c,sign):
        u,p,q,r,_,_,_,_,d=self.jet(c);d=d*sign
        en=(p*p+q*q).sum(axis=1);rel=en/np.maximum(1e-30,2*d);K=rel+np.sqrt(np.maximum(0,(rel-1)*(rel+1)))
        return [float(d.min()),float(K.max()),float(self.mu@((K-1)**2))**.5,float(r.min()),float(r.max())]
    def update(self,c,sign,radial,irls,damp,iterations,check):
        H,P,Q=self.H,self.P,self.Q;n=len(H);k=H.shape[1];u,p,q,r,a,b,ap,bp,det=self.jet(c)
        reject=lambda v:v-u*(u*v).sum(axis=1)[:,None]
        d=(q-sign*np.cross(u,p));sc=np.sqrt((p*p+q*q).sum(axis=1)/2)
        rho=self.mu;rel=np.linalg.norm(d,axis=1)/sc
        wt=np.sqrt(n*rho)*(1+irls*rel/max(.015,rel.max()))/np.maximum(sc,.005)
        wr=radial*np.sqrt(n*rho);W=wt[:,None]
        rhs=np.r_[(-W*d).ravel(),-wr*(r-1)]
        def mat(vec):
            dc=vec.reshape(k,3);dz=H@dc;du=reject(dz)/r[:,None];dr=(u*dz).sum(axis=1)
            dp=(reject(P@dc)-du*ap[:,None]-u*(a*du).sum(axis=1)[:,None]-p*dr[:,None])/r[:,None]
            dq=(reject(Q@dc)-du*bp[:,None]-u*(b*du).sum(axis=1)[:,None]-q*dr[:,None])/r[:,None]
            D=dq-sign*(np.cross(du,p)+np.cross(u,dp));return np.r_[(W*D).ravel(),wr*dr]
        def adj(vec):
            f=vec[:3*n].reshape(n,3)*W;fu=-sign*np.cross(p,f);fp=-sign*np.cross(f,u);fq=f;fr=vec[3*n:]*wr
            res=0.
            for v,z,zp,t,J in ((fp,a,ap,p,P),(fq,b,bp,q,Q)):
                fu=fu-(v*zp[:,None]+z*(u*v).sum(axis=1)[:,None])/r[:,None]
                fr=fr-(v*t).sum(axis=1)/r
                res=res+J.T@(reject(v)/r[:,None])
            return (res+H.T@(reject(fu)/r[:,None]+u*fr[:,None])).ravel()
        op=LinearOperator((4*n,3*k),matvec=mat,rmatvec=adj)
        if check:
            rng=np.random.default_rng(18810);x=rng.normal(size=3*k);y=rng.normal(size=4*n)
            err=abs(y@mat(x)-x@adj(y))/max(1.,np.linalg.norm(mat(x))*np.linalg.norm(y));assert err<1e-11
            print('SMOOTH SPHERICAL CHART ADJOINT MATCH',err,flush=True)
        # Scale high harmonic columns by their angular derivative size.
        scales=1/np.repeat(np.concatenate([np.full(2*l+1,max(1,l)) for l in range(self.L+1)]),3)
        scaled=LinearOperator(op.shape,matvec=lambda x:mat(scales*x),rmatvec=lambda y:scales*adj(y))
        h=scales*lsmr(scaled,rhs,damp=damp,atol=3e-7,btol=3e-7,maxiter=iterations)[0]
        old=np.linalg.norm(rhs);current=self.evaluate(c,sign)
        for t in .5**np.arange(10):
            v=c+t*h.reshape(k,3);u1,p1,q1,r1,_,_,_,_,dd=self.jet(v)
            rem=np.r_[(W*(q1-sign*np.cross(u1,p1))).ravel(),wr*(r1-1)]
            if np.min(sign*dd)>0 and np.linalg.norm(rem)<old*(1-2e-7) and self.evaluate(v,sign)[1]<max(1.1,current[1])*1.15:
                return v,t
        return c,0.


def center(u,mu):
    unit=lambda x:x/np.sqrt(1+x@x)
    def act(a):return ((1-a@a)*u+2*(1+u@a)[:,None]*a)/(1+2*(u@a)+a@a)[:,None]
    ans=least_squares(lambda z:mu@act(unit(z)),np.zeros(3),gtol=2e-13,xtol=2e-13,ftol=2e-13)
    a=unit(ans.x);v=act(a)
    return v,a,float(np.linalg.norm(mu@v))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    world=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz');src=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ch=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    term=json.loads(next(root.rglob('true-steiner-corrected-terminal-geometry.json')).read_text())
    ax=world['axes'];m=joint.Model(6);m.centers=list(np.split(ax,np.cumsum([2*j+1 for j in range(6)])))
    a,w=joint.quad(100);tab=m.tab(a);j,t=ch['interval'],ch['local_time'];v=src['donor'];cc=src['coeff']
    c0=(1-t)*cc[j]+t*cc[j+1]+np.mean(ch['beta'])*v
    make=lambda c:base.free.prev.Section(m,c,float(bal['offset']),tab,w,v)
    shapes=[make(c0),make(world['coeff'][-1])]
    for s,r in zip(shapes,(ch,term)):s.s=float(arb(r['s']).mid());s.d=float(arb(r['d']).mid())
    mesh,faces=joint.sphere(cfg['initial_chart'])[:2];matrices=[];jacs=[];rhonorm=[];records=[];harmonic=[]
    for e,ss in enumerate(shapes):
        chart=base.free.Chart(ss,mesh,np.array(faces,int));sg=np.sign(chart.meta[0]);c=None;oldn=0
        for L in cfg['levels']:
            work=Work(ss,L,max(20,2*L+4),max(48,4*L+12))
            raw=chart.at_raw(work.n)[0]
            if c is None:
                c=work.H.T@(work.w[:,None]*raw);sg=float(np.sign(np.median(work.jet(c)[-1])))
                assert sg!=0
            else:
                replace=np.zeros(((L+1)**2,3));replace[:len(c)]=c;c=replace
            for it in range(cfg['iterations']+1):
                report=work.evaluate(c,sg);records.append([e,L,it,*report])
                if it==0 or it==cfg['iterations']:print('ACTUAL SMOOTH SPHERICAL CHART QUASICONFORMALITY',e,L,it,report,flush=True)
                if it==cfg['iterations']:break
                c0n,step=work.update(c,sg,cfg['radial'],cfg['weighted'],cfg['damping'],cfg['linear_iterations'],it==0)
                if not step:break
                c=c0n
            np.savez_compressed(out/('smooth-positive-chart-world-'+str(e)+'-degree-'+str(L)+'.npz'),coefficients=c,orientation=sg,records=records)
        # The independent grid samples the complete spherical material chart and both true parallel metric factors.
        test=Work(ss,L,3*L+13,6*L+25);u,p,q,r,a,b,ap,bp,d=test.jet(c)
        zz,boost,res=center(u,test.mu);bscale=(1-boost@boost)/(1+2*(u@boost)+boost@boost)
        J=test.ad*np.abs(d)*bscale*bscale;density=(test.ad/(test.w@test.ad))/J
        cov=(zz.T*test.mu)@zz;matrices.append(cov);rhonorm.append(float(np.sqrt(test.mu@density)))
        constbasis=basis(zz,10)[0];hm=test.mu@constbasis
        amplitudes=np.array([np.linalg.norm(hm[l*l:(l+1)**2])/np.sqrt(2*l+1) for l in range(1,11)])
        harmonic.append(amplitudes)
        print('UNMARKED PHYSICAL HARMONIC AMPLITUDES, DEGREES ONE THROUGH TEN',e,amplitudes,flush=True)
        ell=test.evaluate(c,sg);jacs.append(ell[1])
        rem=q-sg*np.cross(u,p);defect=test.w@(test.ad*bscale**2*np.sum(rem*rem,axis=1))
        radii=[float(density.min()),float(density.max())]
        print('RECOUPLED INTEGRAL CONFORMAL DEFECT, ACTUAL ANGULAR DENSITY RANGE',e,defect,radii,flush=True)
        print('INDEPENDENT CENTERED CANONICAL AREA DATA',e,ell,res,np.linalg.eigvalsh(cov),rhonorm[-1],J.min(),J.max(),flush=True)
        np.savez_compressed(out/('complete-smooth-chart-and-centered-area-moments-'+str(e)+'.npz'),coefficients=c,orientation=sg,boost=boost,covariance=cov,harmonic_amplitudes=amplitudes,harmonic_moments=hm,center=res,L2density=rhonorm[-1],conformal_energy_excess=defect,density_range=radii,physical_coeff=ss.c,s=ss.s,d=ss.d,angular_axes=ax)
    val=np.linalg.eigvalsh(matrices);lb=np.max(abs(val[0]-val[1]));lk=np.arange(1,11)
    moments=np.abs(harmonic[0]-harmonic[1])/np.sqrt(lk*(lk+1)/2)
    print('ROTATION-FREE HARMONIC TRANSPORT LOWER BOUNDS',moments,flush=True)
    lb=max(lb,moments.max())
    # This is a diagnostic bound until the angular map and integration errors are enclosed.
    delta=2*np.sinh(np.log(jacs[0]*jacs[1]*(1.000001/.999999))/2)
    T=2e-6+np.sqrt(.25+.625*(1+np.sqrt(3))**2)*rhonorm[0]*delta
    I=1-val[1,-1];b=T/I
    bound=T+2*b/(1-b+np.sqrt(1-2*b)) if b<.5 else 2.
    print('ROTATION-INVARIANT SPHERICAL AREA COVARIANCE GAP AND CENTERED TRANSPORT BUDGET',lb,jacs,T,I,bound,flush=True)
if __name__=='__main__':
    main()
