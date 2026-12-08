"""A new same-area target; the previous fixed target and its five world steps stay fully defined."""
import json
import math
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import cg,LinearOperator
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss
import r940_move_the_entire_six_exchange_torus_by_the_measured_total_area_response_and_the_complete_fixed_tensor_under_true_rolling_gates as worldstep
import r940_free_all_periodic_conformal_controls_to_repair_the_actual_curvature_and_compare_every_world_tensor_on_the_six_exchange_torus as fit
base=worldstep.base
SV=BSpline.basis_element(np.arange(7.),extrapolate=False)
R=.94925


def cardinal(n,shift,order):
    x=np.arange(n)+shift;idx=np.floor(x).astype(int)[:,None]+np.arange(-2,4)
    v=np.nan_to_num(SV(x[:,None]-idx+3,nu=order),nan=0.)*n**order
    rows=np.broadcast_to(np.arange(n)[:,None],idx.shape)
    return sparse.csr_matrix((v.ravel(),(rows.ravel(),(idx%n).ravel())),shape=(n,n))


def refine_axis(a,axis):
    m=np.moveaxis(a,axis,0);out=np.zeros((2*len(m),*m.shape[1:]))
    for k in range(7):out[(2*np.arange(len(m))-3+k)%len(out)]+=math.comb(6,k)/32*m
    return np.moveaxis(out,0,axis)


def matrices(c,u):
    nx,ny=u.shape;N=nx*ny;M=sparse.csr_matrix((N,N));K=M.copy();f=np.zeros(N)
    ab,wt=leggauss(3);ab=(ab+1)/2;wt=wt/2
    for x,a in zip(ab,wt):
        for y,b in zip(ab,wt):
            sx=cardinal(nx,x,0);sy=cardinal(ny,y,0)
            V=sparse.kron(sx,sy,format='csr');X=sparse.kron(cardinal(nx,x,1),sy,format='csr')
            Y=sparse.kron(sx,cardinal(ny,y,1),format='csr')
            g=fit.Grid(c,(nx,ny),(x,y));z,d,k=g.values(u)
            rho=g.area;aa,bb,cc=g.fields[:3];omega=a*b
            M+=V.T@V.multiply((omega*rho*np.exp(2*z))[:,None])
            K+=X.T@(X.multiply((omega*rho*aa)[:,None])+Y.multiply((omega*rho*bb)[:,None]))
            K+=Y.T@(X.multiply((omega*rho*bb)[:,None])+Y.multiply((omega*rho*cc)[:,None]))
            f+=V.T@(omega*rho*d)
    return M.tocsr(),((K+K.T)*.5).tocsr(),f


def world_data():
    F,W,ts,p,ms,ww,replay=base.actual_parent();H,cert=base.certified_target();B=np.linalg.inv(np.linalg.cholesky(H(p)))
    loc=worldstep.Centers(F,W,ts,p,B)
    inp=np.load(next(Path('five-world').rglob('area-matched-fixed-target-new-physical-control-knots.npz')))
    if np.max(abs(inp['centers']-loc.C))>1e-10 or np.max(abs(inp['matrices']-loc.A))>1e-9:
        raise ArithmeticError('incorrect five-step world field replay')
    co=inp['controls'];arr=np.stack([loc.deform(z,t,co) for t,z in zip(ts,W)])
    return arr.reshape(len(ts),96,32,6,3),loc.whole(co),ts


def main():
    start=time.monotonic();z=np.load(next(Path('fixed-target').rglob('full-free-conformal-target-for-all-actual-six-exchange-worlds.npz')))
    c=z['base'];u=z['controls'];S,model,ts=world_data()
    g=fit.Grid(c,(96,32),(0.,0.));raw=fit.old.world_spectrum(S,g.G);hist=[];chosen=None;best=np.inf
    work=[(397,199,.31,.73),(557,283,.72,.29)]
    for scale in (1,2):
        if scale>1:u=refine_axis(refine_axis(u,0),1)
        M,K,f=matrices(c,u);last=np.zeros(u.size);pack=[]
        held=[fit.Grid(c,(nx,ny),(sx,sy)) for nx,ny,sx,sy in work]
        larger=held[-1];u0,k0,oldK=larger.values(u);orig_area=np.mean(larger.area*np.exp(2*u0))
        for tau in (.0015,.004,.011,.03,.08,.19):
            left=M+tau*K;rhs=-tau*f
            diag=left.diagonal();pre=LinearOperator(left.shape,matvec=lambda x:x/diag)
            d,status=cg(left,rhs,rtol=4e-10,atol=1.e-13,maxiter=750,M=pre,x0=last)
            if status:print('RESOLVENT SOLVE',scale,tau,status,flush=True)
            last=d;v=u+d.reshape(u.shape)
            uu,kk,k=larger.values(v);a=np.mean(larger.area*np.exp(2*uu));alpha=orig_area/a
            measured=[]
            for h in held:
                x,oldnum,oldK=h.values(u)
                y,num,newK=h.values(v)
                # The exact resolvent residual is e + tau*exp(-2u)*(K_base - Delta_base v).
                defect=(y-x)+tau*num*np.exp(-2*x)
                measured.append(dict(K=[float(newK.min()/alpha),float(newK.max()/alpha)],resolvent_sup=float(abs(defect).max()),
                    raw_area=float(np.mean(h.area*np.exp(2*y))),old_area=float(np.mean(h.area*np.exp(2*x))),
                    positive=float(np.mean(h.area*np.maximum(num,0))),negative=float(np.mean(h.area*np.maximum(-num,0)))))
            wv,_,_=g.values(v);ell=raw-2*wv.reshape(1,96,32,1)-np.log(alpha)
            peak=max(max(abs(t) for t in r['K']) for r in measured)
            pos=min(r['positive'] for r in measured)
            rec=dict(scale=scale,nt=int(u.size),tau=tau,status=int(status),linear_relative_residual=float(np.linalg.norm(left@d-rhs)/np.linalg.norm(rhs)),
                old_area=float(orig_area),scale_preserving_old_area=float(alpha),actual_log=float(abs(ell).max()),actual_relative=float(abs(np.expm1(ell)).max()),
                rms=float(np.sqrt(np.mean(ell**2))),peak_K=peak,minimum_positive=pos,max_control_change=float(abs(d).max()),held=measured)
            pack.append(rec)
            # Prefer a real curvature buffer for the independent enclosure; select by full measured spectral cost among those candidates.
            cost=rec['actual_log']+2.5*max(0.,peak-1.02)+max(0.,4*np.pi+.4-pos)
            if cost<best:
                best=cost;chosen=rec;np.savez_compressed('new-area-preserving-implicit-torus-target-and-original-input.npz',
                    base=c,controls=v,original=u,tau=tau,scale_estimate=alpha)
            print('FIXED AREA REAL',scale,tau,peak,pos,rec['actual_log'],rec['held'][-1]['resolvent_sup'],flush=True)
        hist+=pack
        if min(r['peak_K'] for r in pack)<1.01 and chosen['peak_K']<1.055:break
    z=np.load('new-area-preserving-implicit-torus-target-and-original-input.npz');v=z['controls'];alpha=chosen['scale_preserving_old_area']
    nx,ny=113,53;sx,sy=.307,.491;g=fit.Grid(c,(nx,ny),(sx,sy))
    times=np.linspace(ts[0],ts[-1],57);W=base.parent.old.sample(model,g.x,times).reshape(-1,nx,ny,6,3)
    u,_,_=g.values(v);eig=fit.old.world_spectrum(W,g.G)-2*u.reshape(1,nx,ny,1)-np.log(alpha)
    ret=dict(best=chosen,history=hist,independent=dict(log=float(abs(eig).max()),relative=float(abs(np.expm1(eig)).max()),rms=float(np.sqrt(np.mean(eig**2))),
                 alternative_scale_for_area_237_3=float(alpha*237.3/chosen['old_area'])),
             seconds=time.monotonic()-start)
    Path('area-preserving-curvature-resolution-and-actual-five-step-world-spectrum.json').write_text(json.dumps(ret))
    print('RESULT '+json.dumps(ret,separators=(',',':')),flush=True)
if __name__=='__main__':main()
