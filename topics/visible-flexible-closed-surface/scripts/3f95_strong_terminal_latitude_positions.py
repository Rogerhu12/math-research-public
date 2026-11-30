"""Fit clamped physical tail positions by closing each latitude at its prescribed angular metric."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve


def load_module(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ROOT=Path(__file__).resolve().parent
R=load_module(ROOT/"3f95_strong_terminal_revolution.py")
B=R.B
if B.digest(R.__file__)!="7725fd9ebefcc81327e0c7aa24d9990bf09588239a001ce989a795fcbf927a48":
    raise ValueError("Unknown complete tail position or target source")
FRACTIONS=((1.,1.),(1.,.5),(.5,1.),(.75,.75),(.5,.5),(.25,.25),(0.,0.))
CUTS=((.72,.075),(.75,.09),(.8,.09),(.82,.04),(.86,.065),(.9,.04),(.94,.025))


def primitive(f):
    """Periodic zero-axis primitive of the centered equispaced full-circle field."""
    modes=np.fft.rfft(f,axis=1)
    k=np.arange(1,modes.shape[1])
    modes[:,0]=0.
    modes[:,1:]/=1j*k
    if f.shape[1]%2==0:modes[:,-1]=0.
    p=np.fft.irfft(modes,n=f.shape[1],axis=1)
    return p-p[:,:1]


def angular_derivative(f):
    modes=np.fft.rfft(f,axis=1)
    k=np.arange(modes.shape[1])
    shape=(1,len(k))+(1,)*(f.ndim-2)
    scaled=modes*(1j*k).reshape(shape)
    if f.shape[1]%2==0:scaled[:,-1]=0.
    return np.fft.irfft(scaled,n=f.shape[1],axis=1)


def close_radius(r,rs,ru,rsu,zu,zsu,g,gs):
    speed2=g[:,None]-ru**2-zu**2
    if np.min(speed2)<=0:raise ValueError("No positively winding latitude at some true angular samples")
    a=np.sqrt(speed2);aspeed=(gs[:,None]/2-ru*rsu-zu*zsu)/a
    d=np.mean(a-r,axis=1)
    for i in range(7):
        rho=r+d[:,None]
        if np.min(rho)<=0:raise ValueError("The physical radial graph degenerates")
        q=a/rho
        d+=(np.mean(q,axis=1)-1)/np.mean(q/rho,axis=1)
    rho=r+d[:,None];v=a/rho
    ds=(np.mean(aspeed/rho-v*rs/rho,axis=1)/np.mean(v/rho,axis=1))
    rr=rs+ds[:,None];vs=aspeed/rho-v*rr/rho
    if np.max(abs(v.mean(axis=1)-1))>2e-14 or np.max(abs(vs.mean(axis=1)))>2e-12:
        raise ArithmeticError("The true positive angular speed fails discrete winding one")
    return rho,rr,primitive(v-1),primitive(vs),v


def fixture():
    u=np.arange(2172)*2*np.pi/2172
    def data(s):
        k=np.cos(3*u)[None,:];q=np.sin(3*u)[None,:]
        r=1+.2*s+(.031+.04*s)*k
        rs=.2+.04*k
        ru=-3*(.031+.04*s)*q;rsu=-.12*q
        zu=-3*(.017-.01*s)*q;zsu=.03*q
        g=np.array([1.3+s]);gs=np.array([1.])
        return close_radius(r,rs,ru,rsu,zu,zsu,g,gs),ru,zu,g
    s=.19;h=1e-5
    (r,rs,p,ps,v),ru,zu,g=data(s);a=data(s+h)[0];b=data(s-h)[0]
    errors=[np.max(abs((a[i]-b[i])/(2*h)-j)) for i,j in ((0,rs),(2,ps))]
    metric=np.max(abs(ru**2+zu**2+(r*v)**2-g[:,None]))
    cart=np.stack((r*np.cos(u+p),r*np.sin(u+p),(.017-.01*s)*np.cos(3*u)[None,:]),axis=-1)
    angular=angular_derivative(cart)
    measured=np.max(abs(B.dot(angular,angular)-g[:,None]))
    if max(errors)>3e-9 or metric>2e-14 or measured>2e-11:raise ArithmeticError((errors,metric,measured))
    B.emit("actual-latitude-closure-operator-fixture",radial_and_phase_derivative_fd=errors,
           prescribed_speed_identity=metric,actual_Cartesian_sample_interpolant_angular_gram=measured)


def profile(F):
    x,left=B.greville(F,F.n)
    ix=np.flatnonzero(left>=.72);xx=x[ix]
    edges=np.unique(np.r_[R.PARTS,B.SITES,xx,[c for c,w in CUTS],np.linspace(.72,1.,145),
                         np.linspace(.975,1.,32),1-np.linspace(0,.0001,33),np.linspace(0,1.,F.n+1),
                         np.linspace(0,1.,F.seed[1]+1),np.linspace(0,1.,F.ref[1]+1)])
    edges=edges[edges>=.72]
    gl,gauss_weights=np.polynomial.legendre.leggauss(5)
    rad=(edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*gl/2
    all_t=np.unique(np.r_[rad.ravel(),edges]);nodes=np.searchsorted(all_t,xx)
    if not np.array_equal(all_t[nodes],xx):raise ArithmeticError("Missing an active physical Greville ring")
    u=2*np.pi*np.arange(2172)/2172
    a181=np.arange(1,362,2)
    if np.max(abs(u[a181]-(np.arange(181)+.5)*np.pi/(3*181)))>4e-16:
        raise ArithmeticError("The immutable target's 181 material averaging directions are absent")
    shapes={h:np.empty((len(xx),len(R.desc(F.mo)))) for h in FRACTIONS}
    mean_height=np.empty(len(xx));vel={h:np.empty(len(all_t)) for h in FRACTIONS}
    discs={h:np.empty(len(all_t)) for h in FRACTIONS}
    observed={h:np.zeros(3) for h in FRACTIONS}
    modes=R.desc(F.mo)
    fourier=np.stack([(2 if k else 1)*(np.sin(k*u) if a==1 else np.cos(k*u))/len(u) for a,k in modes])
    engine=F.rp.Replay(F.br,F.real_ends,u)
    jets=((0,0),(1,0),(0,1),(1,1))
    groups=[(n,m,C,{b:F.br.angular(R.desc(m),u,b) for b in (0,1)}) for n,m,C in F.active]
    for start in range(0,len(all_t),6):
        end=min(start+6,len(all_t));t=all_t[start:end]
        P,V,U,M=engine.jets(F.seed,t,jets)
        for (a,b),val in zip(jets,(P,V,U,M),strict=True):
            for n,m,C,A in groups:
                val+=np.einsum("tk,uck->tuc",F.br.radial(t,n,a)@C/F.L**a,A[b],optimize=True)
        e,g,es,gs,_,_=B.target(F.reference,F.ref,t,F.L,F.transition)
        if np.max(abs(F.fixed(F.reference,F.ref,t)-np.stack((e,g),axis=1)))>3e-13:raise ArithmeticError("Wrong frozen target")
        r=np.linalg.norm(P[:,:,:2],axis=-1)
        if r.min()<=.2:raise ValueError("No physical cylinder coordinates")
        rs=B.dot(P[:,:,:2],V[:,:,:2])/r;ru=B.dot(P[:,:,:2],U[:,:,:2])/r
        rsu=(B.dot(V[:,:,:2],U[:,:,:2])+B.dot(P[:,:,:2],M[:,:,:2])-rs*ru)/r
        z,zs,zu,zsu=(v[:,:,2] for v in (P,V,U,M))
        rm,rsm,zm,zsm=(a[:,a181].mean(axis=1)[:,None] for a in (r,rs,z,zs))
        local=np.flatnonzero((nodes>=start)&(nodes<end));read=nodes[local]-start
        mean_height[local]=zm[read,0]
        for hr,hz in FRACTIONS:
            rho,dr,angle,dangle,v=close_radius(rm+hr*(r-rm),rsm+hr*(rs-rsm),hr*ru,hr*rsu,hz*zu,hz*zsu,g,gs)
            fluct=hz*(zs-zsm)
            disc=e-(dr**2+(rho*dangle)**2+fluct**2)[:,a181].mean(axis=1)
            discs[hr,hz][start:end]=disc
            w=.000055*((.675+F.L*(1-t))/.5)**(-17)
            h=R.smooth((t-.99)/.009)
            b=(1-h)*np.sqrt(np.maximum(0,disc))-h*w
            vel[hr,hz][start:end]=b
            # An even-grid Nyquist sine primitive vanishes at every node.
            # Measure the derivative of the interpolant of the stored angles;
            # its derivative can differ from the prescribed speed by that mode.
            vu=1+angular_derivative(angle)
            ug=(hr*ru)**2+(hz*zu)**2+(rho*vu)**2
            mixed=(dr*(hr*ru)+rho**2*dangle*vu+(fluct+b[:,None])*(hz*zu))
            report=np.array([np.max(abs(vu-v)),np.max(abs(ug/g[:,None]-1)),
                             np.max(abs(mixed[:,a181])/np.sqrt(e*g)[:,None])])
            observed[hr,hz]=np.maximum(observed[hr,hz],report)
            if len(local):
                new=np.stack((rho[read]*np.cos(angle[read]),rho[read]*np.sin(angle[read]),
                              zm[read]+hz*(z[read]-zm[read])),axis=-1)
                delta=new-P[read]
                for a in range(3):
                    idx=[i for i,(ax,k) in enumerate(modes) if ax==a]
                    shapes[hr,hz][np.ix_(local,idx)]=delta[:,:,a]@fourier[idx].T
    iedge=np.searchsorted(edges,xx);iq=np.searchsorted(all_t,rad)
    weights=F.L*np.diff(edges)[:,None]*gauss_weights[None,:]/2
    for h in FRACTIONS:
        speed=vel[h];integ=np.sum(weights*speed[iq],axis=1)
        z=1.55-np.r_[np.cumsum(integ[::-1])[::-1],0.]
        neg=discs[h]<=0
        begin=np.flatnonzero(neg&~np.r_[False,neg[:-1]])
        stop=np.flatnonzero(neg&~np.r_[neg[1:],False])
        B.emit("actual-latitude-angular-metric-and-mean-axial-branch",rho_and_height_fractions=h,
               min_mean_square_speed=discs[h].min(),negative_or_zero_sample_runs=[[all_t[i],all_t[j]] for i,j in zip(begin,stop)],
               positive_winding_samples=len(u),fixed_E_average_samples=len(a181),taper=[.99,.999],
               max_sampled_speed_derivative_difference=observed[h][0],max_preprojection_angular_gram=observed[h][1],
               max_preprojection_181_cross_after_axial_taper=observed[h][2])
        vel[h]=z[iedge]-mean_height
    return ix,xx,left,shapes,vel


def directions(F):
    ix,xx,left,shapes,vertical=profile(F)
    z0=R.desc(F.mo).index((2,0))
    for cut,width in CUTS:
        use=np.flatnonzero(left>=cut);rows=np.searchsorted(ix,use)
        mat=F.br.radial(xx[rows],F.n,0)[:,use];weight=R.smooth((xx[rows]-cut)/width)[:,None]
        for h in FRACTIONS:
            for b in (0.,.5,1.):
                rhs=shapes[h][rows].copy();rhs[:,z0]+=b*vertical[h][rows]
                C=np.zeros((F.n-1,len(R.desc(F.mo))))
                C[use]=solve(mat,weight*rhs,assume_a="gen")
                if np.max(abs(mat@C[use]-weight*rhs))>3e-13:raise ArithmeticError("Bad C2 physical projection")
                yield (cut,width,*h,b),C


def report(F,o):
    t=np.unique(np.r_[R.PARTS,B.SITES,.72+.28*(np.arange(329)+.315)/329,np.linspace(0,1,F.n+1)])
    t=t[t>=.72];u=np.r_[0,(np.arange(109)+.5)*np.pi/(3*109),np.pi/3]
    train=R.Tensor(F,t,u,((1,0),(0,1)));e,g=train.g.T;v,w=train.X[1,0],train.X[0,1]
    def ranks(T,Q):
        spec=B.spectral(Q)
        return [float(spec[T.t>=a].max()) for a in (.72,.85,.94,.98)]
    initial=ranks(train,B.normalized(v,w,e,g));best=[None]*4
    for recipe,C in directions(F):
        dv=train.add(C,1,0);dw=train.add(C,0,1)
        for alpha in (.015625,.03125,.0625,.125,.25,.375,.5,.75,1.):
            peak=ranks(train,B.normalized(v+alpha*dv,w+alpha*dw,e,g))
            for i in range(4):
                if (i==0 or peak[0]<=initial[0]*1.02) and (best[i] is None or peak[i]<best[i][0][i]):
                    best[i]=(peak,(*recipe,alpha),alpha*C)
    tv=np.unique(np.r_[B.SITES,R.PARTS,.72+.28*(np.arange(613)+.357)/613,1-np.linspace(0,.0001,43)])
    uv=np.r_[0.,np.pi/3,2*np.pi*(np.arange(577)+.193)/577]
    val=R.Tensor(F,tv,uv,((1,0),(0,1)));ev,gv=val.g.T;vo,wo=val.X[1,0],val.X[0,1]
    old=R.scores(val,B.normalized(vo,wo,ev,gv))
    tg=np.unique(np.r_[B.SITES,R.PARTS,np.linspace(.72,1.,381),1-np.linspace(0,.0001,43)])
    geom=R.Tensor(F,tg,np.r_[0,np.pi/3,(np.arange(193)+.3)*np.pi/(3*193)],R.ALL,False)
    out=o.work/"physical-latitude-closure";out.mkdir(exist_ok=False)
    seen=set()
    for item in best:
        if item is None:continue
        peak,recipe,C=item
        if recipe in seen:continue
        seen.add(recipe)
        final=R.scores(val,B.normalized(vo+val.add(C,1,0),wo+val.add(C,0,1),ev,gv))
        output=out/f"actual-physical-latitude-{len(seen)}.npz"
        np.savez_compressed(output,C=C,n=F.n,modes=F.mo,corrects=F.parent,frozen=F.ids[2],source=B.digest(__file__))
        B.emit("actual-prescribed-angular-metric-physical-projection",recipe=recipe,train_initial=initial,train_final=peak,
               true_parent=F.parent,frozen=F.ids[2],source=B.digest(__file__),sample_geometry=R.geometry(geom,C),
               finite_field=B.digest(output),direction=hashlib.sha256(C.astype("<f8").tobytes()).hexdigest(),
               verified=[dict(from_t=a,parent=b,selected=c) for a,b,c in zip(R.PARTS,old,final,strict=True)],
               full_verification_grid=[len(tv),len(uv)],preserves_both_true_two_jets=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("work",nargs="?",type=Path)
    p.add_argument("--fixture",action="store_true");p.add_argument("--manifest",type=Path);p.add_argument("--legacy-source",type=Path)
    o=p.parse_args();fixture()
    if not o.fixture:
        if o.work is None or (o.manifest is None and o.legacy_source is None):p.error("Supply a real field or the pre-d1 input")
        report(R.collect(o),o)
