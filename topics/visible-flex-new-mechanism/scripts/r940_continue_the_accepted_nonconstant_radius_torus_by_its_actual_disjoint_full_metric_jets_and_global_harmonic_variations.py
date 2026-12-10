"""Move the accepted half envelope using controlled material metric jets on the very same signed centers."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from flint import arb,ctx
from actual_nonconstant_radius import Actual,jets,DEN
from attainable_envelope_jets import design,directed_bounds
TERMINAL=None
from parallel_envelope import bump,power_pairs
from actual_second_contact_full_envelope import foot,positive_mass
from finite_cylindrical_world_cones import spectrum,period_data
from physical_conormal_world import focal
from joint_period_physical_torus_step import points,unique_rows,distances,report
from affine_conformal_rows import Periods


def cols(S,terms):
    return tuple(np.stack(a,axis=-1) for a in zip(*(S.response(*bump(S.X,*term)) for term in terms)))


def local_fit(A,t,q,gq,hq,hg,href,targets,limits):
    S=A.frame(t,q);marks=A.frame(t,points((25,29))[A.labels]).X if t==1 else None
    terms,groups,meta=design(S,targets[0],A.r,marks)
    if not terms:return [],[],[],[0.]
    _,dt,_,_=cols(S,terms);errors,L,_,V=spectrum(S.T,targets[0])
    ip,eig=np.unravel_index(np.argsort(errors.ravel())[-200:],errors.shape)
    w=np.einsum('pi,pij->pj',V[ip,:,eig],L[ip])
    z=np.einsum('pi,pia->pa',w,S.T[ip])
    dg=2*(2*eig-1)[:,None]*np.einsum('pi,piam,pa->pm',w,dt[ip],z)
    Z=A.frame(t,gq);_,dT,dnu,dN=cols(Z,terms);k,j,dK=focal(Z.T,Z.N,dT,dN,160)
    rows=[];rhs=[]
    def put(mat,peak,r):
        mat=np.atleast_2d(mat);rows.append(np.column_stack((mat,np.full(len(mat),peak))));rhs.extend(np.atleast_1d(r))
    put(dg,-1.,-errors[ip,eig]);put(A.r*A.r*dK,0.,1.-1e-5-A.r*A.r*k)
    amps=np.stack([bump(Z.X,*term)[0] for term in terms],axis=1)
    tree=cKDTree(Z.X)
    for off,i,j,d,dd,power in power_pairs(Z,Z.F,Z.n,A.r,tree):
        order=np.argsort(power)[:160]
        i,j,d,dd,power=[u[order] for u in (i,j,d,dd,power)]
        nd=np.einsum('pi,pi->p',Z.n[i],d)
        jet=2*(amps[i]*nd[:,None]+(Z.f[i]+off)[:,None]*(np.einsum('pim,pi->pm',dnu[i],d)+amps[i])
               -(Z.f[j]+off)[:,None]*amps[j])/dd[:,None]
        put(-jet,0.,power-1e-6)
    H=A.frame(t,hq);_,hT,_,hN=cols(H,terms)
    T=H.T;G=T@T.swapaxes(-1,-2);J=np.sqrt(np.linalg.det(G))
    area=np.log(J.mean()/targets[1]);areaJ=J@np.einsum('pia,piam->pm',np.linalg.solve(G,T),hT)/J.sum()
    P=Periods(T.reshape(*hg,2,3));eig,v=eigh(P.H,href)
    full=np.zeros((len(hq),6,3,len(terms)));full[:,1:3]=hT
    _,logs,hJ=period_data(T,hg,v.T,[(np.arange(len(hq)),full)])
    delta=np.log(eig);put(np.vstack((hJ,-hJ)),0.,np.r_[limits[0]-delta,limits[0]+delta]+1e-7)
    put(np.stack((areaJ,-areaJ)),0.,[limits[1]-area+1e-7,limits[1]+area+1e-7])
    mass,K=positive_mass(H.n,H.N);m=mass-targets[2]
    mJ=(.5*(1+K/np.hypot(K,.01)))@(
            np.einsum('pi,pim->pm',np.cross(H.N[:,1],H.n),hN[:,0])
           +np.einsum('pi,pim->pm',np.cross(H.n,H.N[:,0]),hN[:,1]))/len(K)
    put(np.stack((mJ,-mJ)),0.,[limits[2]-m+1e-6,limits[2]+m+1e-6])
    mix=np.zeros((len(groups),len(terms)))
    for ii,group in enumerate(groups):mix[ii,group]=1
    put(mix,0.,np.ones(len(groups)))
    load=hJ.T@delta+.8*area*areaJ+.02*m*mJ
    load/=max(1e-12,np.linalg.norm(load,1))
    z=linprog(np.r_[.001*load+1e-8,1.],A_ub=np.vstack(rows),b_ub=rhs,
              bounds=[(0,1)]*len(terms)+[(0,3)],method='highs')
    c=z.x[:-1] if z.success else np.zeros(len(terms))
    ticks=np.floor(np.clip(c,0,1)*DEN).astype(np.int64)
    return terms,ticks.tolist(),groups,[float(errors.max()),int(z.status),meta]


def controls(clock,bank,t):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    a=np.clip((t-clock[j])/(clock[j+1]-clock[j]),0,1)
    terms=bank[j][0]+bank[j+1][0]
    hi=np.asarray(bank[j+1][1],dtype=float)
    if j+1==len(clock)-1:hi=hi*TERMINAL
    return terms,np.r_[(1-a)*np.array(bank[j][1]),a*hi]/DEN


def cohort(A,clock,bank,times,q,gains,geometry=False):
    ref=A.ref.at(q);out=np.zeros((len(gains),6));at=np.zeros((len(gains),3,3))
    for t in times:
        S=A.frame(t,q);terms,c=controls(clock,bank,t);d=jets(S.X,terms,c)
        tree=cKDTree(S.X) if geometry else None
        for j,a in enumerate(gains):
            f,du,n,dn,marg=S.center.evaluate(*(s+a*e for s,e in zip(S.ambient,d)),r=0.)
            if marg.min()<=0:out[j]=np.maximum(out[j],1e10);continue
            e=spectrum(du,ref)[0];k,ix=focal(du,dn,limit=1);p=e.argmax(0)
            vals=np.r_[e[p,np.arange(2)],A.r*np.sqrt(k[0])];inds=np.r_[p,ix[0]]
            for k,v in enumerate(vals):
                if v>out[j,k]:out[j,k]=v;at[j,k]=[t,*q[inds[k]]]
            if geometry:
                out[j,3:5]=np.maximum(out[j,3:5],foot(f,n,A.r))
                out[j,5]=max(out[j,5],*(1-z[-1].min() for z in power_pairs(S,f,n,A.r,tree)))
    return out,at


def global_values(A,times,grid,clock=None,bank=None,gains=(0.,)):
    q=points(grid);href=A.ref.period(grid);out=[]
    for t in times:
        S=A.frame(t,q);terms,c=([],[]) if bank is None else controls(clock,bank,t)
        d=jets(S.X,terms,c);rr=[]
        for gain in gains:
            _,du,n,dn,_=S.center.evaluate(*(s+gain*e for s,e in zip(S.ambient,d)))
            P=Periods(du.reshape(*grid,2,3));mass=positive_mass(n,dn)[0]
            rr.append([float(distances(P.H[None],href)[0]),float(P.density.mean()),mass])
        out.append(rr)
    a=np.array(out);area=a[0,0,1];mass=a[0,0,2]
    return np.stack([a[:,:,0].max(0),np.abs(np.log(a[:,:,1]/area)).max(0),np.abs(a[:,:,2]-mass).max(0)],axis=1),area,mass


def audit(A,clock,q):
    t=clock[len(clock)//2];S=A.frame(t,q);ls,_,_=design(S,A.ref.at(q),A.r)
    if not ls:raise ArithmeticError('no true radius jet for derivative validation')
    h=2**-17;best=np.zeros(4)
    for term in ls[::max(1,len(ls)//8)]:
        j=bump(S.X,*term);d=S.response(*j)
        lo=S.center.evaluate(*(z-h*v for z,v in zip(S.ambient,j)))
        hi=S.center.evaluate(*(z+h*v for z,v in zip(S.ambient,j)))
        for k in range(4):
            best[k]=max(best[k],np.max(abs((hi[k]-lo[k])/(2*h)-d[k]))/(1+abs(d[k]).max()))
    if best.max()>5e-6:raise ArithmeticError(('nonconstant radius response',best))
    return best.tolist()


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Actual(p)
    clock=np.unique(np.r_[A.clock,A.ts[::18]])
    q=unique_rows(np.vstack((points((31,37),.413),A.qh[::7])));gq=unique_rows(np.vstack((points((43,47),.641),A.g['BG'].x[::4])))
    hg=(29,33);hq=points(hg);lim,J0,P0=global_values(A,clock,hg);targets=[A.ref.at(q),J0,P0]
    href=A.ref.period(hg);fd=audit(A,clock,q);bank=[([],[],[],[])];limits=lim[0]
    for t in clock[1:]:bank.append(local_fit(A,t,q,gq,hq,hg,href,targets,limits))
    # Disjoint support balls have disjoint interiors on the whole ambient space.
    global TERMINAL
    marks=A.frame(1.,points((25,29))[A.labels]).X
    TERMINAL=np.array([np.clip((np.min(((marks-np.asarray(a[0]))**2).sum(1))-a[1]**2)/((a[1]+.005)**2-a[1]**2),0,1) for a in bank[-1][0]])
    max_h=max_g=arb(0);terminal=arb(0)
    for j,(terms,ticks,groups,_) in enumerate(bank):
        for ids in groups:
            if sum(ticks[i] for i in ids)>DEN or min(ticks[i] for i in ids)<0:raise ArithmeticError('broken disjoint-jet simplex')
            vals=[arb(0),arb(0)]
            for i in ids:
                d=directed_bounds(terms[i])
                for k in range(2):vals[k]+=arb(ticks[i])*d[k]/DEN
            hh,gg=[z.upper() for z in vals];max_h=max(max_h,hh);max_g=max(max_g,gg)
            if j==len(bank)-1:terminal=max(terminal,(hh+2*A.absf_ub*gg).upper())
    if A.slope+max_g>=.75:raise ArithmeticError('the full continuous square root lost its margin')
    # 1/sqrt(1-.75^2)<2. This bounds the change of the unmarked image everywhere at the terminal time.
    gains=[0.,1.,.5,.25,.125,.0625];tim=np.unique(np.r_[clock,A.ts[::6],(np.arange(27)+.537)/27])
    work,at=cohort(A,clock,bank,tim,q,gains)
    candidate=[0]+[i for i in range(1,len(gains)) if work[i,:2].max()<work[0,:2].max()-1e-8 and work[i,2]<1.008]
    physical=np.unique(np.r_[clock,A.ts[::3],(np.arange(41)+.639)/41])
    invariants,_,_=global_values(A,physical,(43,47),clock,bank,[gains[i] for i in candidate])
    keep=[0]+[i for i,k in enumerate(candidate) if i and invariants[i,0]<=invariants[0,0]+2e-7]
    ids=[candidate[j] for j in keep]
    heldq=unique_rows(np.vstack((A.qh,gq,points((51,57),.513),at.reshape(-1,3)[:,1:])))
    heldt=np.unique(np.r_[clock,A.ts,(np.arange(89)+.713)/89])
    held,where=cohort(A,clock,bank,heldt,heldq,[gains[j] for j in ids])
    ok=[i for i in range(1,len(ids)) if held[i,:2].max()<held[0,:2].max()-1e-8 and held[i,2]<1.]
    if ok:
        fq=unique_rows(np.vstack((gq,where.reshape(-1,3)[:,1:],points((39,43),.521))))
        geom,_=cohort(A,clock,bank,heldt,fq,[gains[ids[i]] for i in ok],True)
    else:geom=np.empty((0,6))
    # The true material marks are excluded at the selected terminal time by the geometric terminal multiplier.
    # Independently charge the entire possible shift to image motion.
    good=[i for i,x in zip(ok,geom) if x[2:].max()<1 and A.img-gains[ids[i]]*terminal>0]
    chosen=ids[min(good,key=lambda i:held[i,:2].max())] if good else 0
    proof=dict(parent=48566364260,source=A.base.world,metric=A.ref.sha,center_offset=A.b,clock=clock.tolist(),
               gains=gains,working=work.tolist(),indices=candidate,held_indices=ids,independent=held.tolist(),
               invariants=invariants.tolist(),geometric_indices=[ids[i] for i in ok],geometry=geom.tolist(),
               selected=chosen,gradient_extra=str(max_g),prior_gradient=str(A.slope),terminal_world_bound=str(terminal),
               signed_lower_over_D=[str(x.lower()) for x in A.signed],image_lower=str((A.img-gains[chosen]*terminal).lower()),
               derivative_errors=fd,grid=[len(heldt),len(heldq)],D=str(A.D))
    report(o,'actual_disjoint_two_jet_envelope_on_the_returned_induced_initial_metric.json',proof)
    report(o,'time_dependent_ambient_sphere_radius_jets_and_true_integer_coefficients.json',dict(clock=clock.tolist(),bank=bank,terminal_factors=TERMINAL.tolist()))
    print('actual nonconstant radius jet step',proof,flush=True)


if __name__=='__main__':main()
