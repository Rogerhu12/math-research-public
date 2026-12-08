"""Descend the actual positive-disk world fields with the complete supported interior and fixed boundary traces."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize,linprog
from joined_material import member
from physical_cauchy_cap import field,values,radial


def basis(rho,f,fp,L,mmax,parts):
    x=rho*rho
    knots=np.r_[np.zeros(3),np.linspace(0,1,parts+1),np.ones(3)]
    count=len(knots)-4
    spl=BSpline(knots,np.eye(count),3)
    v,d,e=[spl(x,j)[:,:-3] for j in (0,1,2)]
    m=np.arange(mmax+1)[None,:,None];rn=rho[:,None,None]**m;x=x[:,None,None]
    v,d,e=[a[:,None,:] for a in (v,d,e)]
    b=rn*v;u=rn*(m*v+2*x*d);uu=rn*(m*(m-1)*v+(4*m+2)*x*d+4*x*x*e)
    a=(L*f)[:,None,None];fp=fp[:,None,None]
    B=np.stack([b,1j*m*b/a,u/a,(-m*m*b+fp*u)/a**2,1j*m*(u-fp*b)/a**2,
                (uu+(1-fp)*u)/a**2],axis=1)
    # Fix the Cartesian pole position, tangent frame and Hessian of the parent.
    B[:,:,0,:2]=0.;B[:,:,1,:1]=0.;B[:,:,2,:1]=0.
    return B


def setgrid(C,vals,ts,n,num,mmax,parts,scale=None):
    c,R,J,L,lam=vals;rho,f=radial(ts,c);fp=1-2*c*ts**2+c*ts**4
    B=basis(rho,f,fp,L,mmax,parts)
    if scale is None:
        scale=1/np.maximum(.05,np.sqrt((abs(B)**2).mean(axis=0).sum(axis=0)))
        scale=np.minimum(scale,2000)
    B*=scale[None,None,:,:];base=[]
    for q,r,d in zip(rho,L*f,fp):
        X,U,V,UU,UV,VV=field(C,q)
        base.append(np.stack([values(w,n)[::n//num] for w in (X,U/r,V/r,(UU+d*V)/r**2,(UV-d*U)/r**2,(VV+(1-d)*V)/r**2)]))
    base=np.asarray(base)
    kg=4*c*(1-ts**2)/(L**2*(1-2*c*ts**2/3+c*ts**4/5))
    return B,base,kg,scale


def spectral_matrix(weights,vectors):
    return (vectors*weights[...,None,:])@np.swapaxes(vectors,-2,-1)


def price(F,K,ori,weights,r,wgt,need,report=False):
    X,E,V,D11,D12,D22=np.moveaxis(F,1,0)
    c=np.cross(E,V);jac=np.linalg.norm(c,axis=-1)
    N=ori*c/np.maximum(jac,1e-15)[...,None]
    T=np.stack([E,V],axis=-1)
    G=np.swapaxes(T,-2,-1)@T
    II=-np.stack([np.sum(N*d,axis=-1) for d in (D11,D12,D12,D22)],axis=-1).reshape(G.shape)
    eig,vec=np.linalg.eigh(G)
    eig=np.maximum(eig,1e-13);logs=np.log(eig)
    scalar=np.sum(logs**2,axis=-1);gG=spectral_matrix(2*logs/eig,vec)
    Z=D11+D22;hn=np.sum(Z*N,axis=-1)
    tang=Z-hn[...,None]*N;tan2=np.sum(tang**2,axis=-1)
    kg=K[:,None]
    det=II[...,0,0]*II[...,1,1]-II[...,0,1]**2
    diff=det-kg
    adj=np.stack([II[...,1,1],-II[...,0,1],-II[...,1,0],II[...,0,0]],axis=-1).reshape(G.shape)
    gII=2*wgt[1]*r**4*diff[...,None,None]*adj
    loss=scalar+wgt[0]*r**2*tan2+wgt[1]*r**4*diff**2
    psd=0.
    for pencil,Gfac,Ifac in ((G-r*II,1.,-r),(G+r*II,1.,r)):
        ev,vv=np.linalg.eigh(pencil);bad=np.minimum(ev,0.)
        psd+=np.sum(bad**2,axis=-1)
        diffcon=spectral_matrix(2*wgt[2]*bad,vv)
        gG+=Gfac*diffcon;gII+=Ifac*diffcon
    dist=np.linalg.norm(X,axis=-1);over=np.maximum(dist-4.81,0.)
    loss+=wgt[2]*psd+20*over**2
    stats=[float(np.max(abs(logs))),float(eig.min()),float(eig.max()),float(jac.min()),float(tan2.max()**.5),
           float(abs(diff).max()),float(2*dist.max()),float(np.sqrt(psd.max()))]
    if report:
        den=np.maximum(jac**2,1e-24)
        tr=(G[...,1,1]*II[...,0,0]+G[...,0,0]*II[...,1,1]-2*G[...,0,1]*II[...,0,1])/den
        detK=det/den
        km=.5*(abs(tr)+np.sqrt(np.maximum(tr*tr-4*detK,0)))
        stats+= [float(km.max()),float(detK.min())]
    if not need:return np.sum(weights*loss),None,stats
    gT=2*(T@gG)
    qn=-(gII[...,0,0,None]*D11+2*gII[...,0,1,None]*D12+gII[...,1,1,None]*D22)-2*wgt[0]*r*r*hn[...,None]*Z
    qn=ori*(qn-np.sum(qn*N,axis=-1)[...,None]*N)/np.maximum(jac,1e-15)[...,None]
    gE=gT[...,0]+np.cross(V,qn);gV=gT[...,1]+np.cross(qn,E)
    div=2*wgt[0]*r*r*tang
    grad=np.stack([40*(over/np.maximum(dist,1.e-18))[...,None]*X,gE,gV,
                   -gII[...,0,0,None]*N+div,-2*gII[...,0,1,None]*N,-gII[...,1,1,None]*N+div],axis=1)
    grad*=weights[:,None,:,None]
    return float(np.sum(weights*loss)),grad,stats


def unpack(z):
    return z[...,0]+1j*z[...,1]


def add(B,coeff,num):
    fft=np.einsum('rkmj,mjd->rkmd',B,coeff,optimize=True)
    return np.fft.irfft(fft,n=num,axis=2)*num



def raddesign(t,vals,controls=None):
    c,R,J,L,lam=vals
    rho,f=radial(t,c);x=rho*rho
    knots=np.r_[np.zeros(3),np.linspace(0,1,17),np.ones(3)]
    spl=BSpline(knots,np.eye(len(knots)-4),3)
    B,B1,B2=[spl(x,i)[:,2:-3] for i in (0,1,2)]
    lam2=(L*f/rho)**2
    k0=4*c*(1-t*t)/(L**2*(1-2*c*t*t/3+c*t**4/5))
    kop=-2*(B1+x[:,None]*B2)/lam2[:,None]
    if controls is None:return x,B,kop,k0,lam2
    b=B@controls
    return b,np.exp(-b)*(k0+kop@controls),rho,f,lam2


def target(C,old,vals,n,W,N,scale,mm,parts):
    tt=np.unique(np.r_[np.linspace(.0001,1,244),1-np.geomspace(.000001,.05,37)])
    B,F,kg,_=setgrid(C,vals,tt,n,256,mm,parts,scale)
    F+=add(B,old,256);del B
    E,V=F[:,1],F[:,2];D=np.stack([E,V],axis=-1)
    ev=np.linalg.eigvalsh(np.swapaxes(D,-2,-1)@D)
    lo=np.log(np.maximum(ev[...,0].min(1),1e-12));hi=np.log(ev[...,1].max(1))
    obs=.5*np.log(np.maximum(ev.prod(axis=-1),1e-20)).mean(1)
    x,Z,KO,K0,l2=raddesign(tt,vals)
    # Variables are all free radial coefficients, sup log error, and local absolute averaged-log errors.
    Np,k=Z.shape;I=np.eye(Np);zz=np.zeros((Np,Np))
    zcol=np.zeros((Np,1));one=np.ones((Np,1))
    mat=[];rhs=[]
    def rows(A,tcol,other,h):
        mat.append(np.concatenate([A,tcol,other],axis=1));rhs.append(np.broadcast_to(h,(len(A),)))
    rows(Z,-one,zz,lo);rows(-Z,-one,zz,-hi)
    rows(Z,zcol,-I,obs);rows(-Z,zcol,-I,-obs)
    rows(Z,zcol,zz,.37);rows(-Z,zcol,zz,.37)
    rows(KO-1.025*Z,zcol,zz,1.025-K0)
    rows(-KO-1.025*Z,zcol,zz,1.025+K0)
    # The full outer return is allowed to bend negatively. Its sign is a new design choice.
    ix=x>=.50
    neg=.05*(1-x[ix])+.07*np.sin(np.pi*(1-x[ix])/.5)**2
    rows(KO[ix],zcol[ix],zz[ix],-neg-K0[ix]+2.e-12)
    w=np.gradient(tt);w/=w.sum()
    original=np.vstack(mat);right=np.concatenate(rhs)
    extension=np.zeros((len(original),Np))
    augmented=np.block([[original,extension],[-KO,zcol,zz,-I]])
    right=np.r_[right,K0]
    rho,ff=radial(tt,vals[0])
    penalty=(-np.log(rho))*vals[3]**2*ff*np.gradient(tt)
    bounds=[(None,None)]*k+[(0,None)]*(1+2*Np)
    min_cost=linprog(np.r_[np.zeros(k+1+Np),penalty],A_ub=augmented,b_ub=right,bounds=bounds,method='highs')
    if not min_cost.success:raise ArithmeticError(('minimal mixed return potential',min_cost.message))
    budget=max(.135,float(min_cost.fun)*1.025+1.e-6)
    print('LOWEST_SAMPLED_NEGATIVE_RETURN_POTENTIAL_AND_CHOSEN_BUDGET',min_cost.fun,budget,flush=True)
    augmented=np.vstack([augmented,np.r_[np.zeros(k+1+Np),penalty]])
    res=linprog(np.r_[np.zeros(k),1.,.7*w,penalty*.001],A_ub=augmented,b_ub=np.r_[right,budget],bounds=bounds,method='highs')
    if not res.success:raise ArithmeticError(('first genuine mixed target unavailable',res.message))
    controls=res.x[:k]
    tg=np.linspace(.00001,1,8193);b,kg,rho,ff,lam2=raddesign(tg,vals,controls)
    tors=np.trapezoid((-np.log(rho))*np.maximum(-kg,0)*vals[3]**2*ff*np.exp(b),tg)
    lnew=vals[3]*np.trapezoid(np.exp(b/2),tg)
    print('MIXED_RETURN_TARGET_FROM_THE_ACTUAL_55_STEP_DISK',json.dumps(dict(
       new_arc_length=float(lnew),sample_log_objective=float(res.x[k]),negative_torsion=float(tors),
       stiffness_at_M_half=float(2*np.expm1(1)*tors),
       minimum_K=float(kg.min()),maximum_K=float(kg.max()),negative_station_count=int((kg<0).sum()),
       center_and_boundary_change=[float(b[0]),float(b[-1])],coefficients=controls.tolist())),flush=True)
    return controls


def adjust_jets(F,b):
    at=np.exp(-b/2)[:,None,None,None]
    F[:,1:3]*=at;F[:,3:]*=at*at
    return F


def solve(C,vals,n,W,N,tsfull,old,scale,mm,parts,out):
    r=.941;num=192 if n%192==0 else 256
    h=target(C,old,vals,n,W,N,scale,mm,parts)
    ts=np.unique(np.r_[np.linspace(.0001,1,69),1-np.geomspace(.00002,.14,15)])
    B,base,_,_=setgrid(C,vals,ts,n,num,mm,parts,scale)
    base+=add(B,old,num)
    b,kg,rho,ff,lam2=raddesign(ts,vals,h)
    base=adjust_jets(base,b);B=adjust_jets(B,b)
    orient=float(np.sign(np.median(np.sum(np.cross(W[:,1],-W[:,2])*N,axis=-1))))
    targetw=(.12,.18,3.)
    dt=np.gradient(ts);dt/=dt.sum()
    ww=dt*ff*np.exp(b);ww=(ww/ww.sum()/num)[:,None]
    shape=(mm+1,parts,3,2)
    def work(flat,need=True):
        coeff=unpack(flat.reshape(shape))
        FF=base+add(B,coeff,num)
        J,load,report=price(FF,kg,orient,ww,r,targetw,need)
        jaclim=np.linalg.norm(FF[:,2,::num//4,:],axis=-1)
        mass=dt*np.exp(b/2);mass/=mass.sum()
        lens=mass@jaclim-1
        J+=1.8*np.mean(lens*lens)
        if not need:return J,report
        load[:,2,::num//4]+= .9*mass[:,None,None]*lens[None,:,None]*FF[:,2,::num//4]/jaclim[...,None]
        freq=np.fft.rfft(load,axis=2)[:,:,:mm+1,:]
        g=np.einsum('rkmj,rkmd->mjd',np.conj(B),freq,optimize=True)
        g[1:]*=2
        return J,np.stack([g.real,g.imag],axis=-1).reshape(-1)
    z0=np.zeros(np.prod(shape));rng=np.random.default_rng(2659)
    d=rng.standard_normal(len(z0));d/=np.linalg.norm(d)
    J,grad=work(z0);eps=3e-6
    fd=(work(z0+eps*d,False)[0]-work(z0-eps*d,False)[0])/(2*eps)
    if abs(fd-grad@d)>3e-7*max(1,abs(fd)):raise ArithmeticError(('mixed merit derivative',fd,grad@d))
    current=z0;it=0;points=[]
    bw,kfw,rf,ff,_=raddesign(tsfull,vals,h)
    dt_full=np.gradient(tsfull);dt_full/=dt_full.sum()
    fwt=dt_full*ff*np.exp(bw);fwt/=fwt.sum()*n
    for limit in (0,35,65):
        if limit:
            res=minimize(work,current,jac=True,method='L-BFGS-B',options=dict(maxiter=limit,maxls=20,gtol=1e-9,ftol=1e-13,maxcor=16))
            current=res.x;it+=res.nit
        co=old+unpack(current.reshape(shape));full=None;global_J=0.;plen=np.zeros(4)
        for j in range(0,len(tsfull),12):
            s=slice(j,j+12);Bb,init,Kb,_=setgrid(C,vals,tsfull[s],n,n,mm,parts,scale)
            raw=init+add(Bb,co,n)
            plen+=vals[3]*np.einsum('r,ri->i',dt_full[s],np.linalg.norm(raw[:,2,::n//4],axis=-1))
            F=adjust_jets(raw,bw[s])
            fj,none,fr=price(F,kfw[s],orient,fwt[s,None],r,targetw,False,True)
            global_J+=fj
            if full is None:full=fr
            else:full=[min(x,y) if i in (1,3,9) else max(x,y) for i,(x,y) in enumerate(zip(full,fr))]
        ltar=vals[3]*np.dot(dt_full,np.exp(bw/2));global_J+=1.8*np.mean((plen/ltar-1)**2)
        q=dict(iterations=int(it),full_energy=float(global_J),global_log=full[0],min_gram=full[1],max_gram=full[2],
               jac_min=full[3],tangent_Laplacian_peak=full[4],normal_determinant_peak=full[5],diameter_proxy=full[6],
               focal_violation=full[7],principal_peak=full[8],actual_K_min=full[9],axis_lengths=plen.tolist(),target_length=float(ltar),
               working_derivative_errors=[float(fd),float(grad@d)],fixed_mixed_radial_controls=h.tolist())
        points.append(q)
        print('WHOLE_MIXED_CURVATURE_RETURN_AND_PHYSICAL_CAP_AT_THE_RETAINED_FOUR_AXES',json.dumps(q),flush=True)
        np.savez_compressed(out/f'whole-mixed-radial-cap-and-every-physical-world-coefficient-{int(it)}.npz',
             parent_fourier=C,added_bspline=co,scale=scale,parts=parts,mmax=mm,orientation=orient,arc_constants=vals,
             radial_nodes=tsfull,mixed_log_density_coefficients=h)
    (out/'complete-three-mixed-physical-prices.json').write_text(json.dumps(points))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    path=member(root/str(cfg['world_parent']),'complete-world-cap-from-both-material-boundary-jets-and-its-closed-pole-4096.npz')
    other=member(root/str(cfg['mixed_parent']),'complete-supported-physical-cap-after-55-world-steps-4096.npz')
    with np.load(path) as f,np.load(other) as old:
        if not np.array_equal(f['cartesian_fourier_polynomial'],old['parent_fourier']):raise ArithmeticError('incompatible saved physical sources')
        solve(old['parent_fourier'],old['arc_constants'],4096,f['rim_six'],f['rim_normal'],old['radial_nodes'],
              old['added_bspline'],old['scale'],int(old['mmax']),int(old['parts']),out)


if __name__=='__main__':main()
