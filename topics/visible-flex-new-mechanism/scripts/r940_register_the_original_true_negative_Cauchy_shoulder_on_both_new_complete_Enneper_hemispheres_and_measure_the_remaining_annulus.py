"""Evaluate the new complete support splice using previously saved true Cauchy material samples."""
import json
import sys
from math import comb
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline, make_interp_spline
from numpy.polynomial import Polynomial
from broad_profile import H, R, const, mul, lift, inverse_sqrt, RoundedReleasedDisk
from full_plate import evaluate
from all_level_pressure import transpose


def member(root, name):
    values=list(root.rglob(name))
    if len(values)!=1:
        raise ValueError((name, len(values)))
    return values[0]


def periodic(s,x,period,order=5):
    return make_interp_spline(np.r_[s,s[0]+period],np.concatenate([x,x[:1]]),k=order,bc_type='periodic')


def native(root,waist,refine):
    with np.load(member(root,'complete-new-two-waist-parameter-sphere-on-the-original-carrier.npz')) as d:
        W=d['world_six_global_rows']
        y=d['upper_wall_y']
        s=d['material_s'].reshape(-1)
        P=float(d['period'])
    with np.load(member(root,'actual-two-waist-parameter-change-and-jacobian.npz')) as d:
        W.reshape(-1,6,3)[d['active_station_ids']]-=d['physical_change']
    mid=len(W)//2
    ii=np.nonzero((y>=1.08-1e-12)&(y<=1.185+1e-12))[0]
    v=y[ii]-1.08
    iv=np.r_[True,np.diff(v)>1e-8]
    v=v[iv];W=W[mid+ii[iv]]
    if abs(v[0])>1e-9 or v[-1]<.03 or len(v)<4:raise ValueError(('true shoulder rows',v))
    v[0]=0.
    # Subtract the exact nominal curvature rather than interpolate its sharp angular transition.
    ss=np.arange(16384)*P/16384
    _,n=waist.waist_complex(ss)
    th=np.unwrap(np.angle(n[:,0]));th-=th[0]
    k=(n[:,1]*np.conj(1j*n[:,0])).real
    if min(k)<=0 or np.any(np.diff(th)<=0):raise ArithmeticError('true nominal angle inversion')
    q0=periodic(ss,.12**2/k,P)
    shape=(len(v),len(s))
    normal=np.cross(W[:,:,1],W[:,:,2])
    normal/=np.linalg.norm(normal,axis=2)[:,:,None]
    if normal[0,0,0]<0:normal=-normal
    nhr=np.hypot(normal[:,:,0],normal[:,:,2])
    Y=W[:,:,0,1]-1.08-R*normal[:,:,1]
    angle=np.mod(np.angle(normal[:,:,0]+1j*normal[:,:,2]),2*np.pi)
    inverse_s=np.interp(angle,np.r_[th,2*np.pi],np.r_[ss,P])
    E=W[:,:,1];V=W[:,:,2]
    g1=np.linalg.norm(E,axis=2);g2=np.linalg.norm(V,axis=2)
    a=V[:,:,1]/(g2*nhr*g1);b=-E[:,:,1]/(g1*nhr*g2)
    B=-np.sum((a[:,:,None]**2*W[:,:,3]+2*(a*b)[:,:,None]*W[:,:,4]+b[:,:,None]**2*W[:,:,5])*normal,axis=2)
    q=np.empty(shape);q[0]=q0(inverse_s[0])
    q[1:]=(.12*v[1:,None]/Y[1:])**2/(nhr[1:]**3*(B[1:]+R*(.12*v[1:,None])**2))
    if np.min(B)<.00331 or np.any(np.diff(Y,axis=0)<=0):raise ArithmeticError(('native sign or level',np.min(B)))
    # All subsequent evaluations are reconstructions from these native samples.
    count=2048 if refine else 1024
    grid=np.arange(count)*P/count
    mapped=[];levels=[]
    for j in range(len(v)):
        order=np.argsort(inverse_s[j])
        loc=inverse_s[j,order]
        if np.min(np.diff(loc))<=0:raise ArithmeticError('native angular branch')
        # At zero the residual is exactly zero. Away from it only its small true correction is interpolated.
        mapped.append(periodic(loc,q[j,order]-q0(loc),P,3)(np.mod(grid-loc[0],P)+loc[0]))
        levels.append(periodic(loc,Y[j,order],P,3)(np.mod(grid-loc[0],P)+loc[0]))
    mapped=np.array(mapped);levels=np.array(levels);levels[0]=0
    yy=np.linspace(0,.03,11 if refine else 7)
    gx,gw=np.polynomial.legendre.leggauss(16);gx=(gx+1)/2;gw=gw/2
    # h-h0 = Y^4 integral (1-t)t² q(theta,tY) dt.
    HH=np.empty((len(grid),len(yy)))
    for j,sv in enumerate(grid):
        interp=CubicSpline(levels[:,j],mapped[:,j])
        HH[j]=q0(sv)/12+np.sum(gw*(1-gx)*gx**2*interp(yy[:,None]*gx),axis=1)
    # q is smooth with respect to depth. Fit a low-degree polynomial on this true short interval.
    degree=5 if refine else 3
    coefficients=np.linalg.lstsq(np.vander(yy/.03,degree+1,increasing=True),HH.T,rcond=None)[0].T
    coeff=periodic(grid,coefficients,P)
    return coeff,dict(material_s=s,native_v=v,true_six=W,true_normal=normal,
                       true_core_level=Y,native_BTT=B,raw_q=q,registered_s=inverse_s)


def strip(waist,coeff,s,Y):
    Z,N=waist.waist_complex(s)
    rho=1/np.real(N[:,1]*np.conj(1j*N[:,0]))
    # Reciprocal curvature needs two angular derivatives: evaluate its continuous periodic spline.
    grid=np.arange(32768)*waist.period/32768
    if not hasattr(waist,'inverse_k'):
        _,n=waist.waist_complex(grid)
        waist.inverse_k=periodic(grid,1/np.real(n[:,1]*np.conj(1j*n[:,0])),waist.period)
    rr=const(rho,len(s));rr[:,1]=waist.inverse_k(s,1);rr[:,3]=waist.inverse_k(s,2)
    chi=Polynomial([1,0,0,0,-35,84,-70,20])
    y=np.broadcast_to(Y,s.shape)
    cutoff=chi(Polynomial([-1,1/.015]))
    cy=np.empty((len(s),coeff.c.shape[1],4))
    for j in range(coeff.c.shape[1]):
        a=Polynomial([0.]*(4+j)+[.03**(-j)])
        b=a*cutoff
        for k in range(4):
            cy[:,j,k]=np.where(y<=.015,a.deriv(k)(y),np.where(y<.03-1e-14,b.deriv(k)(y),0.))
    d=[[np.sum(coeff(s,nu=i)*cy[:,:,j],axis=1) for j in range(4-i)] for i in range(4)]
    def jet(i,j):
        return np.stack([d[i][j],d[i+1][j],d[i][j+1],d[i+2][j],d[i+1][j+1],d[i][j+2]],axis=1)
    h=jet(0,0);hs=jet(1,0);hy=jet(0,1)
    one=const(1.,len(s));inv=inverse_sqrt(one+mul(hy,hy))
    # At Y=0 the waist world coordinate is already the outer parallel.
    hor=Z+mul(h,N)+1j*mul(mul(hs,rr),N)+R*mul(inv-one,N)
    height=const(H+Y,len(s));height[:,2]=1;height-=R*mul(hy,inv)
    return np.stack((hor.real,height,hor.imag),axis=-1)


def triangulate(nrings,na):
    ids=np.arange(nrings*na).reshape(nrings,na)
    a=ids[:-1];b=np.roll(a,-1,axis=1);d=ids[1:];c=np.roll(d,-1,axis=1)
    return np.concatenate([np.stack([a,b,c],axis=-1).reshape(-1,3),
          np.stack([a,c,d],axis=-1).reshape(-1,3),
          np.stack([ids[-1],np.roll(ids[-1],-1),np.full(na,nrings*na)],axis=-1)])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as z:P=float(z['period'])
    waist=RoundedReleasedDisk(root,P,cfg)
    for j in range(2):
        model,source=native(root,waist,j)
        if j==0:
            np.savez_compressed(out/'original-nominal-Cauchy-positions-and-complete-physical-second-jets.npz',**source)
            print('ACTUAL_NATIVE_NEGATIVE_SHOULDER_LEVELS',source['native_v'],flush=True)
        with np.load(member(root,f'whole-broadened-Enneper-field-and-adjoint-{j}.npz')) as base:
            s=base['s'];na=len(s);wall_y=base['wall_y'];tt=base['t'];L=float(base['L'])
        with np.load(member(root,f'curvature-distribution-plus-complete-polar-correction-{j}.npz')) as z:
            old=z['V'];side=z['side_six'];polar=z['polar_six']
        side[:,:,0,1]+=.03;polar[:,0,1]+=.03
        ys=np.unique(np.r_[np.linspace(0,.015,11+j*6),np.linspace(.015,.03,13+j*6)])[:-1]
        W=np.stack([strip(waist,model,s,Y) for Y in ys])
        V=np.vstack([old[:len(wall_y)*na],W[:,:,0].reshape(-1,3),side[:,:,0].reshape(-1,3),polar[:,0]])
        if (len(V)-1)%na:raise ArithmeticError('registered cap mesh topology')
        F=triangulate((len(V)-1)//na,na)
        seam=strip(waist,model,s,.03)
        # Side was sampled at true arclength; endpoint sampling has an independently retained registration.
        join_error=float(np.max(abs(seam[:,0]-side[0,:,0])))
        N=np.cross(W[:,:,1],W[:,:,2]);N/=np.linalg.norm(N,axis=2)[:,:,None]
        neg=-np.sum(W[:,:,3:]*N[:,:,None],axis=3)
        G=W[:,:,1:3]@np.swapaxes(W[:,:,1:3],-1,-2)
        K=(neg[:,:,0]*neg[:,:,2]-neg[:,:,1]**2)/np.linalg.det(G)
        hard_samples=[]
        for i,v in enumerate(source['native_v']):
            if v>.0149:continue
            section=strip(waist,model,source['registered_s'][i],source['true_core_level'][i])
            n=np.cross(section[:,1],section[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
            if np.mean(np.sum(n*source['true_normal'][i],axis=1))<0:n=-n
            b=-np.sum(section[:,3:]*n[:,None,:],axis=2)
            g=section[:,1:3]@section[:,1:3].swapaxes(1,2)
            k=(b[:,0]*b[:,2]-b[:,1]**2)/np.linalg.det(g)
            expected=source['true_six'][i,:,0].copy();expected[:,1]+=.001
            hard_samples.append(dict(v=float(v),max_world=float(np.max(np.linalg.norm(section[:,0]-expected,axis=1))),
                max_normal=float(np.max(np.linalg.norm(n-source['true_normal'][i],axis=1))),
                max_Gauss_error=float(np.max(abs(k+(.12*v)**2)))))
        u,lev,ll,rr,report=evaluate(V,F,na)
        J=report['exact_PL_positive_price']
        np.savez_compressed(out/f'whole-joined-true-shoulder-physical-hemisphere-{j}.npz',V=V,F=F,green=u,
            levels=lev,coarea_left=ll,coarea_right=rr,inner_parallel_levels=ys,strip_s=s,strip_six=W,
            side_six=side,polar_cartesian_six=polar,wall_y=wall_y,t=tt,L=L,strip_sampled_K=K)
        A,adj,unused,details=transpose(V,F,u,lev,ll,rr,na,J)
        np.savez_compressed(out/f'whole-joined-shoulder-all-level-world-adjoint-{j}.npz',world_load=A,adjoint=adj)
        answer=dict(N=len(V),faces=len(F),positive=J,raw=report['exact_PL_raw_price'],PDE=report['linear_residual'],
            join_position_registration=join_error,hard_material_checks=hard_samples,min_strip_rank=float(np.linalg.eigvalsh(G).min()),
            strip_K_range=[float(K.min()),float(K.max())],native_true_levels=source['native_v'].tolist(),
            native_kTT_min=float(source['native_BTT'].min()),adjoint_residual=details['adjoint_residual'],
            exact_Green_of_continuous_surface_proved=False)
        print('ACTUAL_COMPLETE_JOINED_SHOULDER_AND_POLAR_PLATE',json.dumps(answer),flush=True)
        (out/f'actual-joined-body-result-{j}.json').write_text(json.dumps(answer,indent=2))
        if join_error>1e-5 or not np.isfinite(J) or min(np.linalg.eigvalsh(G).ravel())<=0:raise ArithmeticError(answer)

if __name__=='__main__':
    main()
