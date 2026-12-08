"""Keep both ends of a nonlinear meridian-length bracket inside the physical rolling cone."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, linprog
from broad_profile import H,R,eta,expansion,RoundedReleasedDisk
from cubic_projected_rolling import ellipse_growth,annular_levels
from signed_support_pressure import LOW,HIGH,DEG,basis,physical_coarea_adjoint
from free_axial_functions import physical,axis_integral,axis_load
from true_two_ends import solve
from convex_distributions import POLYS
from joined_material import member

def geometric_cone(L,axes,C0,strength):
    Q=np.linspace(LOW,HIGH,60);U=np.linspace(0,1,101)
    B,A=basis(Q,U);z=np.sqrt(U);x=np.sqrt(1-U);hmin=np.maximum(3.197*x,.080*z)
    hmax=3.199*x+.089*z; em=np.where(x<=.35,1.,np.minimum(1.,.35*x+.937*z));E=np.hypot(eta*x,z)
    Acur=A[:,0]+4*U*(1-U)*A[:,2]+2*(1-2*U)*A[:,1]
    cons=[];rhs=[]
    def add(t,b):
        t=np.asarray(t);b=np.broadcast_to(b,t.shape[:-1])
        cons.append(t.reshape(-1,2*(DEG+1)));rhs.extend(b.ravel().tolist())
    for i,q in enumerate(Q):
        B0,B1,B2=B[:,0,i],B[:,1,i],B[:,2,i]
        a=1-(q/L-1/49)**3; fr=3*(q/L-1/49)**2/L; sec=6*(q/L-1/49)/L**2
        e,ep,epp,_=ellipse_growth(H+q);w,wp,wpp,_=expansion(H+q)
        vv=[(z0@C0)@A[:,0] for z0 in (B0,B1,B2)]
        vr=(B0@C0)@Acur
        lower=-fr*hmax+wp*z+ep*E+vv[1]; upper=-fr*hmin+wp*em+ep*E+vv[1]
        mid=np.maximum(0,lower)+np.minimum(0,upper)
        D=3*mid*np.sqrt(1+mid*mid)/(2*R)
        M=(1+mid**2)**1.5/(2*R)+sec*hmin-wpp*em-epp*E-vv[2]
        Z=B2[None]-D[:,None]*B1[None]
        margin=np.sqrt((9.341/2-R)**2-(H+q+.03)**2)-a*hmax-w*em-e*E-vv[0]
        for h in (hmin,hmax):
            add(np.c_[h[:,None]*Z,E[:,None]*Z],strength*M)
            add(np.c_[np.outer(h,B0),np.outer(E,B0)],strength*margin)
        # This lower curvature estimate is valid because both multiplying support coefficients stay nonnegative.
        base=.016*a+e*eta**2+vr
        add(np.broadcast_to(-np.r_[.016*B0,eta**2*B0],(len(U),2*len(B0))),strength*base)
        add(-np.r_[B0,0*B0],strength*a);add(-np.r_[0*B0,B0],strength*e)
    if min(rhs)<-1e-9:raise ArithmeticError(('geometry baseline margins',min(rhs)))
    M=np.vstack(cons)
    return M,np.asarray(rhs)

def bracket_shapes(L,axes,C0,works,avoid):
    base=np.zeros((2,DEG+1))
    eq=axis_integral(L,axes,base,linear=True).ravel()
    ans=[];seen=[]
    for strength in (.78,.58):
        G,b=geometric_cone(L,axes,C0,strength)
        cols=G.shape[1]
        lp=linprog(np.r_[np.zeros(cols),1.],A_ub=np.vstack((np.c_[G,np.zeros(len(G))],np.c_[works,-np.ones(2)])),
                   b_ub=np.r_[b,0,0],A_eq=np.r_[eq,0.][None],b_eq=[0.],
                   bounds=[(-.8,.8)]*cols+[(None,None)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        targets=works@lp.x[:-1]
        for claim in (.91,.78,.55,.25):
            cube=np.vstack((G,works)); box=np.r_[b,claim*targets]
            endpoints=[]
            for sign in (-1,1):
                sol=linprog(sign*eq,A_ub=cube,b_ub=box,bounds=(-.8,.8),method='highs')
                if not sol.success:continue
                a=np.rint(sol.x*1e8).astype('int64').reshape(2,-1)
                val=axis_integral(L,axes,a/1e8)
                endpoints.append((a,val))
            if len(endpoints)!=2:continue
            (a,fa),(b_,fb)=endpoints
            if fa*fb>=0:continue
            f=lambda x:axis_integral(L,axes,((1-x)*a+x*b_)/1e8)
            xi=brentq(f,0.,1.,xtol=3e-14)
            z=((1-xi)*a+xi*b_)/1e8
            if any(np.linalg.norm(z-k)<1e-3 for k in seen):continue
            seen.append(z)
            ans.append(dict(a=a.tolist(),b=b_.tolist(),xi=xi,fa=fa,fb=fb,
                            strength=strength,claim=claim,relative_linear=(works@(z-avoid).ravel()).tolist()))
            break
    if not ans:raise ArithmeticError('no full-geometry compensated chord among the trial objectives')
    return ans


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    bounds=cfg['last_continuously_reached_prices']
    for j in range(2):
        with np.load(member(root,f'nonlinear-two-axis-physical-root-and-both-entire-Green-costs-{j}.npz')) as d:
            V,F,W,strip,cap=d['V'],d['F'],d['side_six'],d['strip_six'],d['polar_six']
            regs,ts,s=d['registered_s'],d['t'],d['s'];L=float(d['L'])
            C0=d['previous_C'];mix=d['mixture'];POLYS[:]=list(d['polynomial_supports'])
            bad=d['C']*float(d['factor'])/1e8;bad[1]+=float(d['axis_ellipse_correction'])
            u,GT,T,I,lev,left,right=d['u'],d['G'],float(d['T']),float(d['I']),d['levels'],d['left'],d['right']
            axes=d['axes']
        n=len(s);P=n*(s[1]-s[0]);height=2*np.pi*H/P;waist=RoundedReleasedDisk(root,P,cfg)
        GI,adj,rhs,report=physical_coarea_adjoint(V,F,u,lev,left,right,n,I,height)
        using=slice(len(strip)*n,(len(strip)+len(W))*n)
        works=np.stack([axis_load(W,regs,ts,waist,L,G[using].reshape(len(W),n,3)).ravel()/v for G,v in ((GT,T),(GI,I))])
        if j==0:states=bracket_shapes(L,axes,C0,works,bad)
        print('REGISTERED_BOTH_SIDES_OF_TRUE_LENGTH_ROOT',j,json.dumps(states),flush=True)
        np.savez_compressed(out/f'current-physical-pressure-and-geometrically-eligible-length-brackets-{j}.npz',
                            G=GI,adj=adj,rhs=rhs,works=works,states=json.dumps(states))
        trials=[];best=np.inf;winner=None
        for k,rec in enumerate(states):
            a,b_,xi=np.array(rec['a']),np.array(rec['b']),rec['xi'];z=((1-xi)*a+xi*b_)/1e8
            X,NW=physical(V,W,strip,regs,ts,waist,L,mix,C0,z,0.)
            newT,tdata,nu,na,NG=solve(X,F,n,height)
            newlevels,ll,rr,irep=annular_levels(X,F,nu)
            newI=irep['exact_PL_positive_price']
            value=max(newT/bounds[j][0],newI/bounds[j][1])
            trials.append(dict(index=k,J=newT,I=newI,relative_to_last_certified=value,relative_to_retired=[newT/T,newI/I],
                               q2=tdata['wall_m2_abs'],p2=tdata['m2_abs'],closure=axis_integral(L,axes,z)))
            if value<best:
                best=value;winner=rec
                np.savez_compressed(out/f'actual-compensated-axial-bracket-inside-the-rolling-cone-{j}.npz',
                    V=X,F=F,side_six=NW,strip_six=strip,polar_six=cap,registered_s=regs,t=ts,s=s,previous_C=C0,
                    a=a,b=b_,xi=xi,axes=axes,L=L,mixture=mix,polynomial_supports=np.array(POLYS),
                    T=newT,I=newI,u=nu,adj=na,G=NG,levels=newlevels,left=ll,right=rr)
        if j==0:states=[winner]
        print('NEW_ACTUAL_BOTH_PRESSURES_INSIDE_THE_AXIAL_LENGTH_BRACKET',j,json.dumps(trials),flush=True)


if __name__=='__main__':main()
