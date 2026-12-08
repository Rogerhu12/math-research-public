"""Optimize admissible convex sections using the actual two-boundary Green stress."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from broad_profile import H, R, RoundedReleasedDisk
from convex_distributions import (ATOMS, POLYS, NPOLY, angular_values, bernstein_matrix,
                                  curvature_coefficients, fields, ring_basis)
from full_plate import S
from joined_material import member
from strong_polar_source import angular_patch, flatten_material, world
from true_two_ends import solve


def scalar_cost(n, w, dw, signed, p):
    normal = (signed*np.conj(n)).real
    tangent = (signed*np.conj(1j*n)).real
    return (w[:, :, None]*normal[None]+dw[:, :, None]*p[None],
            w[:, :, None]*tangent[None])


def price_and_select(n, w, dw, signed, p, mix, choose):
    hp, htp = scalar_cost(n, w, dw, signed, p)
    h, e = angular_values(n.ravel())
    ht = (e*np.conj(1j*n.ravel()[None])).real
    hp = hp.reshape(len(w), -1)
    htp = htp.reshape(len(w), -1)
    prices = hp@h.T + htp@ht.T
    c0 = np.einsum('ak,ak->a', prices[:, :mix.shape[1]], mix)
    if not choose:
        return prices-c0[:, None], []
    nx, nz = n.real.ravel(), n.imag.ravel()
    cs = np.zeros((len(w), NPOLY+1))
    for start in range(0, len(nx), 8192):
        sl = slice(start, start+8192)
        x = np.clip(nz[sl]**2, 0., 1.)
        b = bernstein_matrix(NPOLY, x)
        d = NPOLY*bernstein_matrix(NPOLY-1, x)*(2*nx[sl]*nz[sl])[:, None]
        bp = np.zeros_like(b)
        bp[:, 1:] += d
        bp[:, :-1] -= d
        cs += hp[:, sl]@b + htp[:, sl]@bp
    radii = np.stack([curvature_coefficients(q) for q in np.eye(NPOLY+1)], axis=1)
    fresh = []
    for row in cs:
        result = linprog(row, A_ub=-radii, b_ub=np.full(NPOLY+1, -.012),
                         bounds=[(.35,.35)]+[(.35,1.)]*(NPOLY-1)+[(1.,1.)],method='highs')
        if not result.success:
            raise ArithmeticError(result.message)
        q = np.rint(result.x*1e8).astype('int64')
        if min(q)<35000000 or max(q)>100000000 or q[0]!=35000000 or q[-1]!=100000000 or min(curvature_coefficients(q))<=1000000:
            raise ArithmeticError('rounding lost true curvature or axial support')
        fresh.append(q)
    prices=np.column_stack((prices,cs@(np.asarray(fresh)/1e8).T))
    return prices-c0[:, None], fresh


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4])
    out.mkdir(exist_ok=True)
    with np.load(member(root, 'integer-curvature-and-true-physical-pressure-design.npz')) as d:
        original_polys=d['polynomials'].copy()
    for j in range(2):
        POLYS[:]=list(original_polys)
        with np.load(member(root, f'full-strong-Enneper-closed-carrier-and-all-levels-{j}.npz')) as d:
            strip=d['strip_six'];ts=d['t'];regs=d['registered_s'];s=d['s'];L=float(d['L'])
        with np.load(member(root, f'real-free-polar-annulus-world-deformation-and-raw-six-jets-{j}.npz')) as d:
            patch=d['params'];amp=float(d['amplitude'])
        with np.load(member(root, f'strong-pole-actual-annulus-step-{j}.npz')) as d:
            oldmix=d['mixture'].copy()
        with np.load(member(root,f'actual-selected-annulus-ordinary-six-jets-and-reflection-{j}.npz')) as d:
            W=d['world_side_six']
        with np.load(member(root,f'exact-hard-disk-operator-and-entire-outer-annulus-{j}.npz')) as d:
            V=d['V'];F=d['F'];G=d['G'];n=int(d['n'])
            p0=d['u'][-n:].copy();q0=d['u'][:n].copy()
        if n!=len(s):
            raise ArithmeticError('native angular registration')
        period=n*(s[1]-s[0])
        waist=RoundedReleasedDisk(root,period,cfg)
        begin=len(strip)*n; end=begin+len(ts)*n
        if np.max(abs(V[begin:end]-W[:,:,0].reshape(-1,3)))>4e-10:
            raise ArithmeticError('restored side world or material order')
        hy=2*np.pi*H/period
        from true_two_ends import screen,wall_screen
        _,e=screen(n);_,es=wall_screen(n,hy)
        J0=np.pi*np.sum(e*abs(np.fft.fft(p0)/n)**2)+np.pi*np.sum(es[1:]*abs(np.fft.fft(q0)[1:]/n)**2)
        angles=np.stack([waist.waist_complex(sh)[1][:,0] for sh in regs])
        N=np.cross(W[:,:,1],W[:,:,2]);N/=np.linalg.norm(N,axis=2)[:,:,None]
        if N[0,0,0]<0:N=-N
        nh=np.hypot(N[:,:,0],N[:,:,2])
        wj=np.stack(ring_basis(ts,L)[2]); w=wj[:,0]; dw=wj[:,1]
        top=V[end:].reshape(-1,n,3)
        xy=top[:,:,[0,2]]
        radii=np.linalg.norm(xy,axis=2);rim0=W[-1,:,0][:,[0,2]];ro=np.linalg.norm(rim0,axis=1)
        if min(ro)<=.36:
            raise ArithmeticError('old true rim does not enclose .36')
        nr=len(xy);t=(np.arange(nr)+1)/nr
        blend=(1-t[:,None])*S((radii-.351)/(ro[None,:]-.351))[0]
        GG=G[begin:end].reshape(N.shape)
        signed=GG[:,:,0]+1j*GG[:,:,2]
        Gtop=G[end:].reshape(-1,n,3)
        signed[-1]+=np.sum(blend*(Gtop[:,:,0]+1j*Gtop[:,:,2]),axis=0)
        pressure=-R*nh*(GG[:,:,1]-N[:,:,1]*np.sum(GG*N,axis=2))
        if j>0:POLYS.extend(fresh/1e8)
        prices,new_polys=price_and_select(angles,w,dw,signed,pressure,oldmix,j==0)
        if j==0:
            fresh=np.asarray(new_polys,dtype='int64')
            POLYS.extend(fresh/1e8)
            idx=np.argmin(prices,axis=1)
        baseline=np.pad(oldmix,((0,0),(0,prices.shape[1]-oldmix.shape[1])))
        target=np.eye(prices.shape[1])[idx]
        slope=float(prices[np.arange(len(idx)),idx].sum())
        np.savez_compressed(out/f'eight-true-curvature-cones-and-initial-trace-prices-{j}.npz',prices=prices,indices=idx,
                            rational_polynomials=fresh,old_mixture=baseline,J0=J0,material_period=period)
        print('ACTUAL_TRACE_SUPPORT_LOAD',j,J0,slope,idx.tolist(),flush=True)
        def physical(beta):
            mix=(1-beta)*baseline+beta*target
            # Re-evaluate the physical parallel surface directly, including the exact normal response.
            Z=np.stack([fields(waist,sh,np.full(n,tv),L,mix)[0] for sh,tv in zip(regs,ts)])
            Z[:,:,0,1]+=.03
            hh=Z[-1,:,0][:,[0,2]]-rim0
            pts=xy+blend[:,:,None]*hh[None]
            x,z=flatten_material(pts.reshape(-1,2))
            top_six=world(x,z,H+L+.03)
            P=top_six[:,0].copy()
            P[:,1]+=amp*angular_patch(P,*patch)
            X=np.vstack((V[:begin],Z[:,:,0].reshape(-1,3),P))
            ff=F[(F>=end-n).all(axis=1)]
            tri=X[ff][:,:,[0,2]]
            aa=tri[:,1]-tri[:,0];bb=tri[:,2]-tri[:,0]
            det=aa[:,0]*bb[:,1]-aa[:,1]*bb[:,0]
            ok=np.all(det>0) or np.all(det<0)
            return X,Z,top_six,mix,float(np.min(abs(det))) if ok else -float(np.min(abs(det)))
        # Only use new complete physical shapes. Restore the initial two PDEs and their actual adjoint.
        trials=[];best=J0;best_beta=0.
        for beta in ([.2,.5,1.,.05] if j==0 and slope<-1e-11 else ([chosen] if j==1 and chosen>0 else [])):
            X,Z,top_six,mix,orient=physical(beta)
            if orient<=0:
                trials.append(dict(beta=float(beta),folded=True));continue
            actual,data,u,adj,Gnew=solve(X,F,n,hy)
            trials.append(dict(beta=float(beta),J=float(actual),ratio=data['distortion_screen_ratio'],
                               waist_m2=data['wall_m2_abs'],pole_m2=data['m2_abs'],orientation=orient))
            if actual<best:
                best=actual;best_beta=beta
                np.savez_compressed(out/f'selected-new-entire-trace-controlled-annulus-and-physical-sections-{j}.npz',
                   V=X,F=F,n=n,s=s,strip_six=strip,side_six=Z,polar_before_patch=top_six,patch_params=patch,
                   patch_amplitude=amp,mixture=mix,polys=fresh,u=u,adj=adj,G=Gnew,L=L,registered_s=regs,t=ts)
        if j==0:chosen=best_beta
        dct=dict(initial=float(J0),new=float(best),slope=slope,chosen_beta=float(best_beta),trial=trials,n=n,
                 retained_forward=True,actual_new_forward_per_valid_trial=True,corner_radius_certificate=.93456,
                 curvature_numerator_lower=int(min(min(curvature_coefficients(q)) for q in fresh)),D_upper=9.313473,
                 old_isothermic_completion=False)
        (out/f'whole-trace-driven-support-change-{j}.json').write_text(json.dumps(dct,indent=2))
        print('TRUE_TWO_ENDS_THICK_SUPPORT_CANDIDATE',json.dumps(dct),flush=True)


if __name__=='__main__':
    main()
