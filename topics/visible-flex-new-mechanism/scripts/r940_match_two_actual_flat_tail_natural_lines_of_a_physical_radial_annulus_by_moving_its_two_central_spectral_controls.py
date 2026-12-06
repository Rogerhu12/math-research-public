"""Continue two physical low angular modes through two accumulating flat-edge tails."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import simpson, solve_ivp
from scipy.optimize import root
from scipy.special import expit

C0=.25
SIGNS=np.array([1.,1.,-1.,-1.])
J=np.diag(SIGNS)
LN2=np.log(2.)


def unit(x):
    n=np.linalg.norm(x)
    if not np.isfinite(n) or n==0:
        raise ArithmeticError("invalid projective state")
    return x/n


def switch(x):
    if x<=0:
        return 0.
    if x>=1:
        return 1.
    return expit(1/(1-x)-1/x)


def natural_basis_matrix(n):
    j=n*n
    return np.array([[j,1.],[-j*(j-1),1-j]])


def constant_step(n,dx):
    return np.eye(2)+np.expm1(dx)*natural_basis_matrix(n)


def smooth_step(n,dx,ratio,initial_log_slope=0.):
    # Normalized states at both ends are (h,D), D=h_x-j^2 h.
    # The integrated state uses z=(w/sqrt(w_left*w_right)) D, so no w' appears.
    j=n*n; hlog=ratio/2
    def rhs(s,F):
        h=switch(s)
        logw=h*ratio+(1-h)*(initial_log_slope*dx*s)-hlog
        q=np.exp(logw)
        a=np.array([[j,1/q],[-j*(j-1)*q,1-j]])
        return (dx*a@F.reshape(2,2)).ravel()
    z=solve_ivp(rhs,(0,1),np.eye(2).ravel(),method='DOP853',rtol=1e-12,atol=2e-15,
                max_step=.1)
    if not z.success:
        raise ArithmeticError(z.message)
    h=np.exp(-hlog)
    return np.diag([1.,h])@z.y[:,-1].reshape(2,2)@np.diag([1.,h])


def tail(n,sg,start,stop,width,outer):
    # Truncate after a complete mass, two transitions, and one resistance plateau.
    v=unit(np.array(outer,dtype=float))
    records=[]
    for k in range(stop,start-1,-1):
        mass_log=-(k**1.5)*LN2
        low_log=mass_log-8*k*LN2
        next_log=-((k+1)**1.5)*LN2
        length=width*2.**(-k)
        dz=width*2.**(-12*k)
        stages=(constant_step(n,sg*length),
                smooth_step(n,sg*dz,low_log-mass_log),
                constant_step(n,sg*length),
                smooth_step(n,sg*dz,next_log-low_log))
        cumulative=0.
        for S in reversed(stages):
            # Two-dimensional adjugate represents S^{-1} projectively even for large contrast.
            w=np.array([S[1,1]*v[0]-S[0,1]*v[1],S[0,0]*v[1]-S[1,0]*v[0]])
            cumulative+=np.log(np.linalg.norm(w))
            v=unit(w)
        records.append((k,*v,cumulative))
    return v,np.array(records)


class Transfer:
    def __init__(self,new,eta,c,rin,modes,dispersion):
        self.T=np.pi/np.sqrt(dispersion)
        T=self.T
        self.modes=modes
        self.amp=np.sqrt(2/T)
        ek=np.r_[new,dispersion+C0,4*dispersion+C0]
        self.k=np.sqrt(ek-C0)
        self.g0=np.tile(np.eye(2),(4,1,1))
        levels=np.array([0.,1.,modes[0]**2,modes[1]**2])
        def rhs(y,g):
            f=self.amp*np.sin(self.k*y)
            fp=self.amp*self.k*np.cos(self.k*y)
            km=self.k[:,None]-self.k[None,:]
            kp=self.k[:,None]+self.k[None,:]
            D=J+y/T*(np.sinc(y*km/np.pi)-np.sinc(y*kp/np.pi))
            a=np.linalg.solve(D,f)
            potential=C0-4*(fp@a)+2*(f@a)**2
            q=g.reshape(4,2,2)
            out=np.empty_like(q)
            out[:,0]=q[:,1]
            out[:,1]=(potential-levels)[:,None]*q[:,0]
            return out.ravel()
        ode=solve_ivp(rhs,(0,T),self.g0.ravel(),method='DOP853',
                      rtol=1.8e-12,atol=2e-14,max_step=T/120,dense_output=True)
        if not ode.success:
            raise ValueError(ode.message)
        self.ode=ode
        self.data=np.array([[eta,1.],[eta,1.-c*eta]])
        e=self.end(T)
        self.radius_scale=rin*e[0]/e[2]

    def end(self,y):
        f=self.ode.sol(y).reshape(4,2,2)
        a,b=np.einsum('fij,fj->fi',f[:2],self.data)
        return *a,*b,f

    def boundary(self,y,n,sg,line,amp,dx):
        u,du,v,dv,F=self.end(y)
        W=du*v-u*dv
        if min(W,u,v)<=0:
            raise ValueError("unusable central radius")
        # Under exact dilation of the original tail its cut radius becomes the current join end.
        # w_tail(cut)/w_central(boundary)=amp. log w_x=-1/(r_s/r)^2.
        z=W/(u*v)
        join=smooth_step(n,sg*dx,np.log(amp),-1/z**2)
        q=unit(np.array([join[1,1]*line[0]-join[0,1]*line[1],
                         join[0,0]*line[1]-join[1,0]*line[0]]))
        vy=du*q[0]-(q[1]+n*n*q[0])*W/v
        return unit(np.array([u*q[0],vy])),q

    def mismatch(self,lines,amp,dx):
        T=self.T
        mat=self.end(T)[-1]
        diff=[]; result=[]
        for i,n in enumerate(self.modes):
            l,ls=self.boundary(T,n,-1,lines[(n,-1)],amp,dx)
            r,rs=self.boundary(0.,n,+1,lines[(n,1)],amp,dx)
            f=mat[i+2]@r
            diff.append(f[0]*l[1]-f[1]*l[0])
            result.extend([l,r,ls,rs])
        return np.array(diff),np.array(result)

    def table(self):
        y=np.linspace(0,self.T,2049)
        f=self.ode.sol(y).reshape(4,2,2,-1)
        p=np.einsum('eijk,ej->eik',f[:2],self.data)
        u,du=p[0];v,dv=p[1]
        W=du*v-u*dv
        return dict(y=y,fundamental=f,physical_radius=self.radius_scale*v/u,
                    slope_unscaled=self.radius_scale*W)


def solve_design(cfg,out,design):
    modes=design["modes"]
    dispersion=design["dispersion"]
    eps=design["positive_end_value"]
    initial=np.square(modes).astype(float)
    out.mkdir(exist_ok=True)
    result=[]
    for N in cfg["deep_cutoffs"]:
        enc={};history={}
        for n in modes:
            for sg in (-1,1):
                for end in (0,1):
                    v,h=tail(n,sg,cfg["first_cell"],N,cfg["cell_width_factor"],
                             (0,1) if end==0 else (1,0))
                    enc[n,sg,end]=v
                    history[f'cells_{n}_{sg}_{end}']=h
        lines={(n,sg):enc[n,sg,0] for n in modes for sg in (-1,1)}
        angles=[abs(np.linalg.det([enc[n,sg,0],enc[n,sg,1]]))
                for n in modes for sg in (-1,1)]
        for amp in cfg["positive_join_ratios"]:
            dx=cfg["join_factor"]/amp**2
            def F(ee):
                t=Transfer(ee,eps,cfg["end_slope_gap"],design["inner_radius"],modes,dispersion)
                return t.mismatch(lines,amp,dx)[0]
            old=F(initial)
            sol=root(F,initial,tol=3e-10)
            t=Transfer(sol.x,eps,cfg["end_slope_gap"],design["inner_radius"],modes,dispersion)
            resid,ends=t.mismatch(lines,amp,dx)
            d=.00002
            jac=np.column_stack([(F(sol.x+d*v)-F(sol.x-d*v))/(2*d) for v in np.eye(2)])
            tab=t.table()
            if max(abs(resid))>1e-8:
                raise ValueError((sol.x,resid))
            row=dict(modes=modes,dispersion=dispersion,last_cell=N,join_ratio=amp,join_log_radius_width=dx,
                     root=sol.x.tolist(),initial_return=old.tolist(),final_return=resid.tolist(),
                     spectral_control_jacobian=jac.tolist(),jacobian_singular_values=np.linalg.svd(jac,compute_uv=False).tolist(),
                     outer_radius=float(tab['physical_radius'][0]),
                     cutoff_line_sines=angles,nfev=int(sol.nfev),effective_two_sided_lines=ends.tolist())
            result.append(row)
            print("GENUINE_TAIL_MATCH",json.dumps(row),flush=True)
            np.savez_compressed(out/f'two-true-tail-matches-{modes[0]}-{modes[1]}-{N}-{int(amp)}.npz',
                                used_energies=sol.x,normalized_boundary_states=ends,geometry_jacobian=jac,
                                **history,**tab)
            (out/f'returns-{modes[0]}-{modes[1]}.json').write_text(json.dumps(result,indent=2))
    return result


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text()); out=Path(sys.argv[2])
    all_results=[]
    for design in cfg["designs"]:
        all_results.extend(solve_design(cfg,out,design))
        (out/"continuation.json").write_text(json.dumps(all_results,indent=2))
