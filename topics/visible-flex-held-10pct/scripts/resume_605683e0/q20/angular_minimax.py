"""Minimize the unprojected Darboux defect in the low-A core under a maximum bound over the full, C2-fixed window."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev
from scipy.interpolate import RectBivariateSpline,CubicSpline
from scipy.optimize import linprog

def bases(x,degree,scale):
    w=Polynomial([1,0,-1])**3
    polys=[w*Chebyshev.basis(k).convert(kind=Polynomial) for k in range(degree+1)]
    return [np.array([z.deriv(n)(x)/scale**n for z in polys]).T for n in range(3)]

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--work',type=Path,required=True)
    ap.add_argument('--verify-from',type=Path);ap.add_argument('--degree',type=int,default=8);ap.add_argument('--iterations',type=int,default=60)
    opts=ap.parse_args();p=opts.work;n=opts.degree+1
    with np.load(p/'cartesian-patch.npz') as f:r,t,Z=(f[k] for k in ('r','theta','original_X'))
    rows=json.loads((p/'angular-pull.json').read_text())['seq']
    r0,t0=r[len(r)//2],t[len(t)//2];dr=(r[-1]-r[0])/2;dt=(t[-1]-t[0])/2
    source=[RectBivariateSpline(t,r,z,kx=5,ky=5,s=0) for z in Z]
    def setup(nt,nr):
        tt=np.linspace(t[0],t[-1],nt);rr=np.linspace(r[0],r[-1],nr)
        E,Ep,K=[CubicSpline(r,[u[k] for u in rows])(rr) for k in ('E','Ep','K')]
        tx=np.linspace(-1,1,nt);rx=np.linspace(-1,1,nr)
        T=bases(tx,opts.degree,dt);R=bases(rx,opts.degree,dr)
        # Enforce exact polynomial endpoint zeros in floating evaluation too.
        for a in T+R:a[[0,-1],:]=0
        op=[(0,0),(0,1),(1,0),(0,2),(1,1),(2,0)]
        base=[source[2](tt,rr,dx=i,dy=j) for i,j in op]
        core=(abs(tt-t0)[:,None]<=.0005+1e-14)&(abs(rr-r0)[None,:]<=.00023+1e-14)
        def evaluate(c):
            jets=[v+1e-10*(T[i]@c@R[j].T) for v,(i,j) in zip(base,op)]
            z,pr,v,prr,pv,vv=jets
            A=prr-Ep*pr/(2*E);B=vv+rr*pr/E;C=pv-v/rr;D=E*(1-(v/rr)**2)-pr*pr
            F=(A*B-C*C-K*rr*rr*D)/(rr*rr*E*E)
            factor=1/(rr*rr*E*E)
            multipliers=[0,(-Ep*B/(2*E)+A*rr/E+2*K*rr*rr*pr)*factor,
                         (2*C/rr+2*K*E*v)*factor,B*factor,-2*C*factor,A*factor]
            return F,multipliers,jets
        def jac(idx,mul):
            i,j=np.unravel_index(idx,core.shape);J=np.zeros((len(i),n,n))
            for (kt,kr),v in zip(op[1:],mul[1:]):
                J+=v[i,j,None,None]*(T[kt][i,:,None]*R[kr][j,None,:])
            return J.reshape(len(i),n*n)*1e-4
        def geom(c,jets):
            grads=[np.stack([source[k](tt,rr,dx=i,dy=j) for k in (0,1)]+[jets[l]]) for l,(i,j) in enumerate(op)]
            _,a,b,ar,br,bt=grads;dot=lambda u,v:np.sum(u*v,axis=0)
            aa,ab,bb=dot(a,a),dot(a,b),dot(b,b);cross=np.cross(a,b,axisa=0,axisb=0,axisc=0);cross/=np.sqrt(dot(cross,cross))
            x,y,z=dot(ar,cross),dot(br,cross),dot(bt,cross)
            det=aa*bb-ab**2;mean=(x*bb+z*aa-2*y*ab)/(2*det)
            curv=abs(mean)+np.sqrt(np.maximum(0,mean**2-(x*z-y*y)/det))
            g=aa/E-1;m=ab/(rr*np.sqrt(E));h=bb/rr**2-1
            return dict(metric=float(np.max((abs(g+h)+np.sqrt((g-h)**2+4*m**2))/2)),curvature=float(curv.max()))
        return core,evaluate,jac,geom
    mid,evaluate,jac,_=setup(193,1025);c=np.zeros((n,n));F0,_,_=evaluate(c);limit=np.max(abs(F0))*1e6
    # An exchange set contains both quadratures, all fixed edges, and adaptive peaks.
    index=np.arange(F0.size).reshape(F0.shape);seeds=index[::12,::24].ravel().tolist()+index[::6,::10][mid[::6,::10]].tolist()
    active=set(seeds);history=[];previous_core=np.max(abs(F0[mid]))*1e6
    if opts.verify_from:
        with np.load(opts.verify_from) as old:c=old['coefficients']
        assert c.shape==(n,n)
    for it in range(0 if opts.verify_from else opts.iterations):
        f,mul,_=evaluate(c);idx=np.array(sorted(active));J=jac(idx,mul);val=f.ravel()[idx]*1e6;inner=mid.ravel()[idx]
        cone=np.zeros((len(idx),1));cone[inner]=-1
        b=np.where(inner,0,limit)
        A=np.vstack([np.hstack([J,cone]),np.hstack([-J,cone])]);rhs=np.r_[b-val,b+val]
        lp=linprog(np.r_[np.zeros(n*n),1.],A_ub=A,b_ub=rhs,bounds=[(max(-.65,-10-z),min(.65,10-z))for z in c.ravel()]+[(0,limit)],method='highs')
        if not lp.success:raise ValueError(lp.message)
        dc=lp.x[:-1].reshape(n,n);test=c+dc;new,_,_=evaluate(test);v=new*1e6
        excess=np.where(mid,abs(v)-lp.x[-1],abs(v)-limit)
        extra=np.argsort(excess.ravel())[-40:];active.update(map(int,extra))
        # Retain the nonlinear step only if its full-grid feasibility and core objective are acceptable.
        ok=False
        for h in (1, .5, .25, .125, .0625, .03125):
            fq,_,_=evaluate(c+h*dc);mv=float(np.max(abs(fq)))*1e6;mi=float(np.max(abs(fq[mid])))*1e6
            if mv<=limit+2e-4 and mi<previous_core-1e-5:
                c=c+h*dc;previous_core=mi;ok=True;break
        history.append(dict(iteration=it,working_points=len(active),objective=float(lp.x[-1]),accepted=ok,inner=previous_core))
        if not ok and np.max(excess)<.0001:break
    if opts.verify_from:
        # A quadratic Darboux polynomial gives every scaled trial without a new solve.
        candidates=[1.,.95,.90,.85,.80,.75,.70,.65,.60,.50,.40,.30,.20,.10,.05]
        for nt,nr in ((241,1281),(257,1537)):
            _,fe,_,_=setup(nt,nr);u0=fe(0*c)[0];u1=fe(c)[0];uh=fe(.5*c)[0]
            b=2*(u1+u0-2*uh);l=u1-u0-b
            candidates=[v for v in candidates if np.max(abs(u0+v*l+v*v*b))<=np.max(abs(u0))+1e-14]
        if not candidates:raise ValueError('No independently admissible correction')
        line_factor=.95*max(candidates);c=c*line_factor
    else:line_factor=1.
    audits=[]
    for nt,nr in (((241,1281),(257,1537),(289,1665)) if opts.verify_from else ((49,257),(97,513),(193,1025))):
        sel,ev,_,gm=setup(nt,nr);f0,_,j0=ev(0*c);f,_,jets=ev(c)
        audits.append(dict(grid=[nt,nr],old_all=float(np.max(abs(f0))),new_all=float(np.max(abs(f))),old_core=float(np.max(abs(f0[sel]))),new_core=float(np.max(abs(f[sel]))),geometry=gm(c,jets),original_geometry=gm(0*c,j0)))
    dest=p/('minimax-confirmed.npz' if opts.verify_from else 'minimax-correction.npz')
    np.savez_compressed(dest,coefficients=c,r_range=r[[0,-1]],theta_range=t[[0,-1]],physical_coefficient_scale=1e-10)
    out=dict(degree=opts.degree,independent_line_factor=line_factor,source_sha256=hashlib.sha256((p/'cartesian-patch.npz').read_bytes()).hexdigest(),correction_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),iterations=history,returns=audits)
    (p/('minimax-independent.json' if opts.verify_from else 'minimax-receipt.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
