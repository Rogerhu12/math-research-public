"""Mixed physical latitudes and a joint relative-Gram and curvature trust-region cone."""
import argparse
import hashlib
from pathlib import Path
import numpy as np
import clarabel
from scipy import sparse
from scipy.fft import dct
from scipy.interpolate import BSpline,CubicSpline
from numpy.polynomial import Polynomial
from bbc97128_polar_conformal import Polar
from c9e73f4a_conformal_exchange import emit,transfer
import c9e73f4a_constructive_rayfit as ray
from c9e73f4a_theta_cone import AngularCone


def cosine(v):
    c=dct(v,type=1,axis=-1)/(v.shape[-1]-1)
    c[...,0]*=.5;c[...,-1]*=.5
    return c


def lift(c,q):
    return np.cos(q[:,None]*(2*np.arange(len(c))))@c


def rails(c,z,lc,p,blend,guide):
    x,xt,xq,xtt,xtq,xqq=c.X
    f,ft,fq,ftt,ftq,fqq=[v[...,None] for v in c.amplitudes(z,lc)]
    m=1+f;S=m*xt+ft*x;U=m*xq+fq*x;SS=m*xtt+2*ft*xt+ftt*x
    SU=m*xtq+ft*xq+fq*xt+ftq*x;UU=m*xqq+2*fq*xq+fqq*x
    v=np.linalg.norm(S,axis=-1);A=ray.integrate(v,c.t);A=A[-1:]-A
    if not guide:guide.update(xi=c.xi.mean(1),s=A.mean(1),L=A[0].mean())
    L=float(guide['L']);dl=A[0]-L;t=c.t[:,None];q=c.q
    cut=1-10*t**3+15*t**4-6*t**5;dc=-30*t*t*(1-t)**2;dd=-60*t*(1-t)*(1-2*t)
    s0=A-cut*dl;st0=-v-dc*dl;stt0=-ray.dot(S,SS)/v-dd*dl
    H=CubicSpline(guide['xi'],guide['s'],bc_type=((2,0.),'natural'))
    Sh=H(c.xi);Sht=H(c.xi,1)*c.xit
    k=p.modes;wave=c.u[...,None]*k
    def ev(b,o):return np.einsum('tk,tqk->tq',b*k**o,np.cos(wave+o*np.pi/2))
    h=p.B(c.t)@p.coeff;ht=p.B(c.t,1)@p.coeff;htt=p.B(c.t,2)@p.coeff
    tt=ev(htt,0)+2*ev(ht,1)*c.v+ev(h,2)*c.v*c.v+ev(h,1)*c.ujet[0]
    Shtt=H(c.xi,2)*c.xit*c.xit+H(c.xi,1)*tt
    def jets(z,d):
        z=np.clip(z,0,1);i=(z>0)&(z<1)
        return z**3*(10-15*z+6*z*z),i*30*z*z*(1-z)**2*d,i*60*z*(1-z)*(1-2*z)*d**2
    a,b,dd0=jets(t/.022,1/.022);i,j,dd1=jets((.99-t)/.05,-1/.05)
    inds=np.arange(4)*np.pi;co=blend[:4,None]
    h=np.cos(t*inds)@co;ht=(-np.sin(t*inds)*inds)@co;htt=(-np.cos(t*inds)*inds**2)@co
    g=h*a*i;gt=h*(b*i+a*j)+ht*a*i;gtt=h*(dd0*i+2*b*j+a*dd1)+2*ht*(b*i+a*j)+htt*a*i
    s=s0+g*(Sh-s0);st=st0+g*(Sht-st0)+gt*(Sh-s0)
    stt=stt0+g*(Shtt-stt0)+2*gt*(Sht-st0)+gtt*(Sh-s0)
    if len(blend)>4:
        coef=blend[4:].reshape(-1,6)@np.cos(2*np.arange(1,7)[:,None]*q)
        zz=Polynomial([0.,1.]);poly=(4*zz*(1-zz))**3
        for o,val in enumerate((s,st,stt)):
            val+=np.stack([(poly*(2*zz-1)**j).deriv(o)(c.t) for j in range(len(coef))],axis=1)@coef
    if st.max()>=0:raise ValueError('nonmonotone material latitude')
    sq=s@c.even;stq=st@c.even;tq=-sq/st;tqq=-(sq@c.odd+2*stq*tq+stt*tq*tq)/st
    V=U+S*tq[...,None];w=np.linalg.norm(V,axis=-1);unit=V/w[...,None]
    VV=UU+2*SU*tq[...,None]+SS*tq[...,None]**2+S*tqq[...,None]
    wa=ray.dot(S/st[...,None],VV-unit*ray.dot(VV,unit)[...,None])/w
    ws=ray.dot((SU+SS*tq[...,None])/st[...,None]-S*((stq+stt*tq)/st**2)[...,None],unit)
    def at(val):return np.stack([np.interp(c.radial_fraction*L,s[::-1,j],val[::-1,j]) for j in range(len(q))],axis=1)
    w,wa,ws,f,e=map(at,(w,wa,ws,ray.dot(S,unit)/st,(v/st)**2))
    harm=2*np.arange(1,len(q))
    def anti(v):
        co=cosine(v);return co[:,0,None]*q+(co[:,1:]/harm)@np.sin(harm[:,None]*q),co[:,0,None]
    arc,r=anti(w);flux,av=anti(wa);theta=arc/r;y=flux-theta*av
    dlength,dmean=anti(ws);check=float(np.max(abs(y-(f-dlength+theta*dmean))))
    return w,f,e,y,r,L,theta,check


def reference(F,x):
    w,f,e,y,r,L,theta,check=F;a2=e-f*f
    return dict(x=x,L=L,E=L*L*(a2.min(1)+a2.max(1))/2,G=r[:,0]**2)


def frame(c,F,ref):
    w,f,e,y,r,L,theta,check=F;x=c.radial_fraction;q=c.q;a=np.sqrt(e-f*f)
    E=CubicSpline(ref['x'],np.log(ref['E']),bc_type=((1,0.),(1,0.)))(x)
    G=CubicSpline(ref['x'],np.log(ref['G']),bc_type=((1,2*ref['L']/c.g.rho),(1,0.)))(x)
    scale=np.exp(G[:,None]/2);j=np.pi*np.arange(4)
    b0=-scale*y/(r*a);c0=np.broadcast_to(scale/r,w.shape)
    return np.exp(E[:,None]/2)/(L*a),b0,c0,scale/a,f/w,scale/w,scale*(q-theta)/a,-scale*f/(a*w)-b0,scale/w-c0,np.cos(x[:,None]*j),-np.sin(x[:,None]*j)*j/L


def basis(x,nr):
    e=np.r_[np.zeros(4),np.linspace(0,1,nr+1)[1:-1],np.ones(4)]
    spline=BSpline(e,np.eye(len(e)-4),3)
    def b(o):
        z=spline(x,o);return np.c_[z[:,3:-2],z[:,-2]+z[:,-1]]
    return b(0),b(1)


def geometry(c,F,ref,phase,nr,nm,bank=False):
    r,b,c0,scale,fw,cq,bs,bn,cn,v,vp=frame(c,F,ref);x=c.radial_fraction;q=c.q;L=F[5]
    A,Ap=basis(x,nr);n=A.shape[1];k=2*np.arange(1,nm+1);S=np.sin(q[:,None]*k);D=k*np.cos(q[:,None]*k)
    if bank:
        def product(a,b):return (a[:,None,:,None]*b[None,:,None,:]).reshape(len(x)*len(q),-1)
        ds=product(Ap/L,S);dq=product(A,D);H=np.repeat(A,len(q),axis=0)
        B=scale.ravel()[:,None]*(ds-fw.ravel()[:,None]*dq);C=cq.ravel()[:,None]*dq
        B=np.c_[B,np.zeros_like(H),(bn[:,:,None]*v[:,None]+bs[:,:,None]*vp[:,None]).reshape(-1,4)]
        C=np.c_[C,np.zeros_like(H),(cn[:,:,None]*v[:,None]).reshape(-1,4)]
        H=np.c_[np.zeros_like(ds),H,np.zeros((len(ds),4))]
        weight=np.r_[np.tile((1+np.arange(1,nm+1))**1.5,n),np.ones(n),np.full(4,.002)]
        return AngularCone(r,b,c0,B,C,r.shape,weight,H)
    co=phase[:n*nm].reshape(n,nm);hc=phase[n*nm:n*(nm+1)];dc=phase[-4:]
    tq=(A@co)@D.T;ts=(Ap@co)@S.T/L;h=(1+A@hc)[:,None]
    b=(b+scale*(ts-fw*tq)+(v@dc)[:,None]*bn+(vp@dc)[:,None]*bs)/h
    cc=(c0+cq*tq+(v@dc)[:,None]*cn)/h
    tensor=np.array([((1+(b/cc)**2)/r**2-1).ravel(),(-b/(r*cc**2)).ravel(),(1/cc**2-1).ravel()])
    return tensor,float(cc.min()),float(h.min())


def spectral(v):
    e,f,g=v
    return .5*(abs(e+g)+np.hypot(e-g,2*f))


def stations(op,shape,thin=1,top=90):
    grid=op.reshape(shape);ir=np.arange(0,shape[0],thin);iq=np.arange(0,shape[1],thin)
    return np.unique(np.r_[np.argsort(-op)[:top],ir*shape[1]+grid[ir].argmax(1),grid[:,iq].argmax(0)*shape[1]+iq])


def settings():
    st=clarabel.DefaultSettings();st.verbose=False;st.max_threads=1;st.max_iter=120
    st.tol_feas=st.tol_gap_abs=st.tol_gap_rel=1.e-9
    return st


def angular(c,phase,rounds):
    upper=c.maximum(phase);lower=c.fixed_floor;history=[]
    for _ in range(rounds):
        eps=(upper+lower)/2;l=1/np.sqrt(1+eps);u=1/np.sqrt(1-eps);r=c.r
        if np.any((r<=l)|(r>=u)):lower=eps;continue
        gu=np.sqrt(u*u-r*r);gl=np.sqrt(r*r-l*l);active=stations(c.matrices(phase)[2],c.shape)
        best=None
        for wave in range(16):
            ix=active;H,B,C=c.H[ix],c.B[ix],c.C[ix];n=len(ix);rad=np.arange(c.shape[0])*c.shape[1]
            M=np.stack((H,B/gu[ix,None],C/u,C,l*B/gl[ix,None],l*H),axis=1)
            v=np.stack((c.h0[ix],c.b0[ix]/gu[ix],c.c0[ix]/u,c.c0[ix],l*c.b0[ix]/gl[ix],l*c.h0[ix]),axis=1)
            A=-sparse.vstack([sparse.csc_matrix(M.reshape(-1,len(phase))),sparse.csc_matrix(c.H[rad])],format='csc')
            b=np.r_[v.ravel(),c.h0[rad]-c.min_h];K=[clarabel.SecondOrderConeT(3) for _ in range(2*n)]
            K.append(clarabel.NonnegativeConeT(len(rad)))
            sol=clarabel.DefaultSolver(sparse.diags(c.weight**2,format='csc'),np.zeros(len(phase)),A,b,K,settings()).solve()
            status=str(sol.status)
            if status not in ('Solved','AlmostSolved'):break
            v=np.array(sol.x);op=c.matrices(v)[2]
            if c.maximum(v)<=eps+5.e-9:best=v;break
            ii=stations(op,c.shape);new=np.unique(np.r_[active,ii[op[ii]>eps+2.e-9]])
            if len(new)==len(active):status='precision';break
            active=new
        if best is None:lower=eps
        else:phase=best;upper=min(upper,c.maximum(phase))
        history.append([eps,status,len(active),upper])
    return phase,history


def step(c,guard,z,leaf,phase,p,guide,nr,nm,trust):
    def score(state,ph,include_world=True):
        shape=state[:len(z)];alpha=state[len(z):]
        fld=rails(c,shape,None,p,alpha,guide);ref=reference(fld,c.radial_fraction)
        t,cc,h=geometry(c,fld,ref,ph,nr,nm)
        value=float(spectral(t).max()) if cc>0 and h>.01 else np.inf
        if not include_world:return t,value
        coeff=cosine(c.last_lamb);_,k,mat=guard.values(shape,lift(coeff,guard.q))
        return t,value,k,mat
    state=np.r_[z,leaf];n=len(state);t,peak,k,mat=score(state,phase);top=float(np.max(abs(k)))
    F=rails(c,z,None,p,leaf,guide);ref=reference(F,c.radial_fraction);con=geometry(c,F,ref,None,nr,nm,True)
    b,cc,_=con.matrices(phase);h=con.unscaled(phase)[2];r=con.r
    db=(con.B-b[:,None]*con.H)/h[:,None];dc=(con.C-cc[:,None]*con.H)/h[:,None]
    P=np.stack([2*(b/(r*cc)**2)[:,None]*db-2*(b*b/(r*r*cc**3))[:,None]*dc,
               -db/(r*cc**2)[:,None]+2*(b/(r*cc**3))[:,None]*dc,-2*dc/(cc**3)[:,None]])
    ik=np.flatnonzero(abs(k)>9.67);nt=t.shape[1];J=np.empty((3,nt,n+len(phase)));J[:,:,n:]=P
    K=np.zeros((len(ik),n+len(phase)));dmat=np.zeros(n+len(phase));del P,db,dc
    for j in range(n):
        d=5.e-7 if j<len(z) else (1.e-4 if j<len(z)+4 else 3.e-7);v=state.copy();v[j]+=d
        if j<len(z):
            t1,_,k1,mat1=score(v,phase)
            K[:,j]=(k1[ik]-k[ik])/d;dmat[j]=(mat1-mat)/d
        else:t1,_=score(v,phase,False)
        J[:,:,j]=(t1-t)/d
    bounds=np.r_[trust/(1+(.15*np.tile(2*np.arange(c.nm+1),c.nd))**2),.12/(1+np.arange(4))**1.4,
                 np.tile(.0017/(1+.2*np.arange(1,7)**2),(len(leaf)-4)//6),.007/np.maximum(1.,con.weight)]
    bounds[-4:]=.25/(1+np.arange(4));J*=bounds[None,None,:];K*=bounds;dmat*=bounds;nvar=len(bounds)
    for cap in [max(9.990,top-.005),max(9.994,top-.001),max(9.997,top-.00018)]:
        active=stations(spectral(t),con.shape,3,45)
        for wave in range(12):
            idx=active;E,F,G=J[:,idx];e,f,g=t[:,idx];m=len(idx);A=[];bvec=[]
            for sign in (-1.,1.):
                bvec.append(np.stack((sign*(e+g)/2,(e-g)/2,f),axis=1).ravel())
                jac=np.stack((sign*(E+G)/2,(E-G)/2,F),axis=1).reshape(m*3,-1)
                col=np.zeros(3*m);col[::3]=1.;A.append(-sparse.csc_matrix(np.c_[jac,col]))
            I=np.eye(nvar);U=np.vstack([I,-I,K,-K,-dmat[None,:]])
            A.append(sparse.csc_matrix(np.c_[U,np.zeros(len(U))]));bvec.append(np.r_[np.ones(2*nvar),cap-k[ik],cap+k[ik],mat-.20004])
            cones=[clarabel.SecondOrderConeT(3) for _ in range(2*m)]+[clarabel.NonnegativeConeT(len(U))]
            sol=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(nvar,6.e-8),0.],format='csc'),np.r_[np.zeros(nvar),1.],
                 sparse.vstack(A,format='csc'),np.concatenate(bvec),cones,settings()).solve()
            if str(sol.status) not in ('Solved','AlmostSolved'):break
            d=np.array(sol.x[:-1]);pred=spectral(t+np.einsum('ijk,k->ij',J,d));ii=stations(pred,con.shape,3,45)
            add=ii[pred[ii]>sol.x[-1]+6.e-7]
            if not len(add):break
            add=add[np.argsort(-pred[add])[:32]]
            active=np.unique(np.r_[idx,add])
        if str(sol.status) not in ('Solved','AlmostSolved'):continue
        d*=bounds;best=None;old_merit=peak+.35*max(0.,top-9.997)
        for frac in (1.,.7,.45,.27,.13,.06):
            ns=state+frac*d[:n];ph=phase+frac*d[n:]
            try:_,op,kk,mm=score(ns,ph)
            except ValueError:continue
            kd=float(np.max(abs(kk)));merit=op+.35*max(0.,kd-9.997)
            if mm<.20002 or kd>max(9.998,top-.00001) or op>peak+.00012:continue
            if merit<old_merit-5.e-7 and (best is None or merit<best[0]):
                best=(merit,ns,ph,dict(before=peak,Gram=op,kD=kd,material=mm,alpha=frac,stations=len(idx),predicted=float(pred.max()),parent_kD=top))
        if best is not None:
            _,ns,ph,log=best;return ns[:len(z)],ns[len(z):],ph,log
    return z,leaf,phase,dict(before=peak,kD=top,stalled=True)


def archived(g,p,parent):
    with np.load(parent/'rays.npz') as data:
        t=data['t'];q=data['angle'];u=data['native_angle'];ut=data['native_derivative']
    original_mesh,original_rays=ray.mesh,ray.rays
    try:
        ray.mesh=lambda g,n:t
        ray.rays=lambda g,p,t,q:(u,ut)
        return ray.RayChart(g,p,100,len(q),3,11)
    finally:
        ray.mesh,ray.rays=original_mesh,original_rays


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('source','shape','parent','output'):ap.add_argument(name,type=Path)
    ap.add_argument('--official',type=Path);ap.add_argument('--resume',type=Path)
    for name,value in [('rounds',5),('bisect',5),('nr',9),('nm',8),('levels',131),('leaf-radial',3),('fine-nt',219),('fine-nq',131)]:
        ap.add_argument('--'+name,type=int,default=value)
    a=ap.parse_args();o=a.output;o.mkdir(parents=True,exist_ok=True)
    _,g=transfer(a.source,a.shape);p=Polar(g,32,4);p.coeff=np.load(a.parent/'field.npy')
    c=archived(g,p,a.parent);c.equal=True;c.target=1.82693;c.radial_fraction=np.linspace(0,1,a.levels)
    guard=ray.RayChart(g,p,169,105,3,11)
    z=np.load(a.parent/'physical.npy');lc=np.load(a.parent/'metric.npz')['lambda_cosine']
    if a.official:
        st=np.load(a.official);z=st['z'];lc=st['lambda_cosine']
        emit('previous_cone_design',sha256=hashlib.sha256(a.official.read_bytes()).hexdigest())
    guide={};leaf=np.r_[.5,np.zeros(3+6*a.leaf_radial)]
    fld=rails(c,z,lift(lc,c.q),p,leaf,guide);ref=reference(fld,c.radial_fraction)
    phase=np.zeros(len(geometry(c,fld,ref,None,a.nr,a.nm,True).weight));phase[-4]=1.
    if a.resume:
        st=np.load(a.resume);z=st['z'];lc=st['lambda_cosine'];leaf=st['leaf'];phase=st['phase']
        guide=dict(xi=st['guide_xi'],s=st['guide_s'],L=st['guide_L'])
        if int(st['nr'])!=a.nr or int(st['nm'])!=a.nm:raise ValueError('different phase bank')
    emit('initial_whole_world',physical=guard.report(z,lift(lc,guard.q)),phase_count=len(phase),physical_count=len(z),leaf_count=len(leaf))
    for j in range(a.rounds+1):
        F=rails(c,z,None,p,leaf,guide);ref=reference(F,c.radial_fraction);bank=geometry(c,F,ref,None,a.nr,a.nm,True)
        phase,hist=angular(bank,phase,a.bisect)
        emit('mixed_full_angular_cones',turn=j,Gram=bank.maximum(phase),radial_floor=bank.fixed_floor,history=hist,phase_check=F[-1])
        del bank
        if j<a.rounds:
            z,leaf,phase,report=step(c,guard,z,leaf,phase,p,guide,a.nr,a.nm,.0005*(.88**j))
            emit('mixed_joint_physical_step',turn=j+1,profile=leaf.tolist(),**report)
        F=rails(c,z,None,p,leaf,guide);ref=reference(F,c.radial_fraction);lc=cosine(c.last_lamb)
        np.savez(o/('step%d.npz'%j),z=z,lambda_cosine=lc,leaf=leaf,phase=phase,nr=a.nr,nm=a.nm,
                 guide_xi=guide['xi'],guide_s=guide['s'],guide_L=guide['L'],**ref)
    for tag,nt,nq,nlevels in [('design',0,len(c.q),a.levels),('independent',a.fine_nt,a.fine_nq,401)]:
        if nt:
            import gc
            del guard,c;gc.collect();c=ray.RayChart(g,p,nt,nq,3,11)
        c.radial_fraction=np.linspace(0,1,nlevels);lf=lift(lc,c.q)
        F=rails(c,z,lf,p,leaf,guide);t,orientation,h=geometry(c,F,ref,phase,a.nr,a.nm)
        op=spectral(t);ix=np.unravel_index(op.argmax(),F[0].shape)
        if min(orientation,h)<=0:raise ValueError('folded angular reference')
        physical=c.report(z,lf)
        emit('frozen_mixed_graph',resolution=tag,Gram=float(max(op)),orientation=orientation,min_inverse_radius=h,
             station=[int(i) for i in ix],latitude=c.radial_fraction[ix[0]],angle=c.q[ix[1]],physical=physical,phase_check=F[-1])
    emit('actual_normal_chords',**c.normal_screen(z,lf,physical['D_sample']))


if __name__=='__main__':main()
