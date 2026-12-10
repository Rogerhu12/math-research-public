"""Apply finite squared-radius corrections to a retained physical cap pair and reprice the induced initial metric."""
from pathlib import Path
from fractions import Fraction
from copy import copy
import json,sys
import numpy as np
from scipy.optimize import linprog
from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import (
    Jmul,Jfun,Jinv,RadialFields,RadialAudit,FiberWorld,FiberRoutes,AnchorField,PhysicalHeight,HeightProfile,
    DiskWorld,make_fields,restore,bank,at,TIMES,TAU,Points,tensor,WaistContacts,boundary_path_envelope)
from r940_move_the_shared_initial_metric_and_true_moving_caps_by_horizontal_contractions_toward_multiple_actual_reflected_vertical_fibers import ReturnedPaths

class SquaredField:
    def __init__(self,radial):self.radial=radial;self.n=radial.n
    def transform(self,Z,packed):
        n=self.n
        basis=self.radial.scalar_columns(Z)
        old=basis@packed[:n];old[:,0]+=1.
        extra=basis@packed[n:]
        avg=Jmul(old,old)+2*extra
        if np.any(avg[:,0]<=0.):raise ArithmeticError('a true squared radius became nonpositive')
        u=avg[:,0];s=Jfun(avg,np.sqrt(u),.5/np.sqrt(u),-.25/u**1.5)
        return np.stack([Jmul(Z[:,:,k],s) for k in range(3)],axis=2)
    def control_bounds(self,raw,d):
        proof=self.radial.proof(raw)
        if not proof['admissible']:raise ArithmeticError('unverified radial parent')
        base=Fraction(proof['radial_derivative_lower'])**2
        limits=[]
        for row in d:
            worst=Fraction()
            for c,(low,high),amp in zip(row.reshape(-1,self.radial.m),self.radial.windows,self.radial.amplitude):
                l,h=Fraction.from_float(low),Fraction.from_float(high);a=Fraction.from_float(amp)
                v=[2*a*Fraction.from_float(float(z)) for z in c]
                upper=1+Fraction(15,8)*h*h/(h*h-l*l)
                worst+=max(Fraction(),-min(v)*upper,max(v)/4)
            u=min(Fraction(1),Fraction(15,16)*base/worst) if worst else Fraction(1)
            limits.append(max(0.,np.nextafter(float(u),0.)))
        return limits,base
    def certificate(self,raw,d,gamma):
        limits,base=self.control_bounds(raw,d)
        return dict(admissible=bool(np.all(gamma>=0.) and np.all(gamma<=limits) and np.all(d[0,self.radial.m:]<=0.)),
                    squared_radius_monotonicity_lower=str(base/16),amplitude_upper=limits)

class SquareWorld(FiberWorld):
    def point(self,t,y,v,parent=None):
        q=copy(self.parent.point(t,y,v));Y,V,J,_=bank.map2(y,v,at(t,self.F.mc))
        original=self.parent.any(0.,np.c_[Y,V]);original=self.field.transform(original.z,self.coef[0])
        a=Points(self.F.W.p,Y,TAU*V).w;b=Points(self.F.W.p,y,TAU*v).w
        tr=J.swapaxes(-1,-2)*np.stack((a[0],TAU*a[1]),axis=1)[:,None,:]/np.stack((b[0],TAU*b[1]),axis=1)[:,:,None]
        flat=tr@original[:,1:3]
        q.inv=np.linalg.inv(np.linalg.cholesky(flat@flat.swapaxes(-1,-2)))
        q.z=self.field.transform(q.z,at(t,self.coef));return q

def affine_tensor_data(X,T,B,dB,c,dirs,w):
    # Axis 1 stores the constant and seven time-control columns of each affine expression.
    h=1.+B@c;u0=h*h;l0=2*h[:,None]*(dB@c)
    U=np.column_stack((u0,2*(B@dirs.T)*w))
    l=np.concatenate((l0[:,None,:],2*(dB@dirs.T).swapaxes(1,2)*w[None,:,None]),axis=1)
    norm=np.linalg.norm(X,axis=1);c0=np.einsum('ni,nji->nj',X,T)[:,None,:,None]
    ell=l[:,:,:,None];q=l0[:,None,:,None]/u0[:,None,None,None]
    L=U[:,:,None,None]*(T@T.swapaxes(-1,-2))[:,None]+.5*(c0@ell.swapaxes(-1,-2)+ell@c0.swapaxes(-1,-2))
    lin=L+(norm*norm/4)[:,None,None,None]*(q@ell.swapaxes(-1,-2)+ell@q.swapaxes(-1,-2)-U[:,:,None,None]*(q@q.swapaxes(-1,-2)))
    return U,l*norm[:,None,None]/2,L,lin

def block(upper,lower,multiplier,perspective_multiplier):
    um,lm,_,linear=upper;u,l,affine,_=lower
    out=np.zeros((*u.shape,3,3))
    out[:,:,:2,:2]=multiplier*linear-perspective_multiplier*affine
    out[:,:,2,:2]=out[:,:,:2,2]=np.sqrt(perspective_multiplier)*l;out[:,:,2,2]=u
    return out

def finite_focal_blocks(z,B,c,dirs,w,r,limits,center):
    X=z[:,0];T=z[:,1:3];N=np.cross(T[:,0],T[:,1]);H=np.sum(N*X,axis=1)
    h=1.+B[:,0]@c;dh=B[:,1:3]@c
    du=2*h[:,None]*dh
    U=np.c_[h*h,2*(B[:,0]@dirs.T)*w]
    D=np.concatenate((du[:,None,:],2*(B[:,1:3]@dirs.T).swapaxes(1,2)*w[None,:,None]),axis=1)
    H0=2*h[:,None]*(B[:,3:]@c)+2*np.c_[dh[:,0]**2,dh[:,0]*dh[:,1],dh[:,1]**2]
    DD=np.concatenate((H0[:,None,:],2*(B[:,3:]@dirs.T).swapaxes(1,2)*w[None,:,None]),axis=1)
    cross=U[:,:,None]*N[:,None]+.5*(D[:,:,0,None]*np.cross(X,T[:,1])[:,None]+D[:,:,1,None]*np.cross(T[:,0],X)[:,None])
    norm=np.linalg.norm(cross[:,0],axis=1)
    if np.any(norm<=0) or np.any(h<=0):raise ArithmeticError('singular actual focal parent')
    n=cross[:,0]/norm[:,None];beta=.985*norm/h
    volume=np.einsum('ni,nki->nk',n,cross)-beta[:,None]*U/(2*h[:,None])
    volume[:,0]-=beta*h/2;volume/=norm[:,None]
    K=np.einsum('nki,nji->nkj',cross,z[:,3:])+.5*H[:,None,None]*DD
    K=K[:,:,[0,1,1,2]].reshape(*U.shape,2,2)
    rawT=h[:,None,None]*T+dh[:,:,None]*X[:,None,:]
    inv=np.linalg.inv(np.linalg.cholesky(rawT@rawT.swapaxes(-1,-2)))[:,None]
    dot=np.einsum('ni,nji->nj',X,T)[:,None,:,None]
    ell=D[:,:,:,None];q=du[:,None,:,None]/U[:,0,None,None,None]
    L=U[:,:,None,None]*(T@T.swapaxes(-1,-2))[:,None]+.5*(dot@ell.swapaxes(-1,-2)+ell@dot.swapaxes(-1,-2))
    tangent=q@ell.swapaxes(-1,-2)+ell@q.swapaxes(-1,-2)-U[:,:,None,None]*(q@q.swapaxes(-1,-2))
    out=[]
    for sign in (-1.,1.):
        gain=(beta*np.sum(X*X,axis=1)-sign*3*r*H)/(4*beta)
        top=L+sign*r*K/beta[:,None,None,None]+np.maximum(gain,0.)[:,None,None,None]*tangent
        edge=np.sqrt(np.maximum(-gain,0.))[:,None,None,None]*(inv@ell)
        M=np.zeros((*U.shape,3,3))
        M[:,:,:2,:2]=inv@top@inv.swapaxes(-1,-2)
        M[:,:,:2,2]=M[:,:,2,:2]=edge[:,:,:,0]
        M[:,:,2,2]=U;out.append(M)
    support=None
    if center is not None:
        sign=center['outward_orientation'];origin=np.r_[center['center_xy'],0.];hs=H*sign;C=cross*sign
        lo=np.maximum(0.,U[:,0]+np.minimum(U[:,1:]*limits,0.).sum(axis=1))
        hi=U[:,0]+np.maximum(U[:,1:]*limits,0.).sum(axis=1)
        slope=(lo+hi+np.sqrt(lo*hi))/(np.sqrt(lo)+np.sqrt(hi))
        intercept=lo**1.5-slope*lo;positive=hs>=0.
        slope=np.where(positive,1.5*h,slope);intercept=np.where(positive,-.5*h**3,intercept)
        rhs=(hs*slope)[:,None]*U-np.einsum('nki,i->nk',C,origin)
        rhs[:,0]+=hs*intercept
        # Dimensionless Lorentz residual, using the actual parent area at this station.
        support=np.concatenate((rhs[:,:,None]/bank.RNEW,C),axis=2)/norm[:,None,None]
    return out,volume,support,(U,cross,beta,H)

def actual_signed_chord_windows(base,actual,facts,xy,limits,weights,r):
    from scipy.spatial import cKDTree
    U,C,beta,H=facts
    X=base[:,0];Z=actual[:,0];nn=np.cross(actual[:,1],actual[:,2]);nn/=np.linalg.norm(nn,axis=1)[:,None]
    allp=[];allq=[];allref=[];n=len(X)
    for reflected in (False,True):
        scale=np.array([1.,1.,-1. if reflected else 1.]);target=Z*scale
        tree=cKDTree(target)
        groups=[np.arange(n)]+[np.flatnonzero(((4*(xy[:,1]%1)).astype(int)==j)) for j in range(4)]
        for quadrant,subset in enumerate(groups):
            if not len(subset):continue
            use=tree if quadrant==0 else cKDTree(target[subset])
            k=min(18 if quadrant==0 else 3,len(subset))
            for sign in (-1.,1.):
                _,j=use.query(Z+sign*r*nn,k=k)
                if k==1:j=j[:,None]
                jp=subset[j].ravel();ip=np.repeat(np.arange(n),k)
                metric=target[jp]-Z[ip];dist2=np.sum(metric*metric,axis=1)
                vdiff=abs((xy[ip,1]-xy[jp,1]+.5)%1.-.5)
                keep=(dist2>(.018*r)**2)&(dist2<(2.7*r)**2)
                if not reflected:keep&=(abs(xy[ip,0]-xy[jp,0])+.65*vdiff>.029)
                ip,jp,metric,dist2=ip[keep],jp[keep],metric[keep],dist2[keep]
                if not len(ip):continue
                score=2*r*abs(np.einsum('ni,ni->n',nn[ip],metric))/dist2
                ix=np.argsort(score)[-80:];allp.extend(ip[ix]);allq.extend(jp[ix]);allref.extend([reflected]*len(ix))
    if not allp:return None
    ids=np.unique(np.column_stack((allp,allq,allref)),axis=0);p,q,refl=ids.T
    Y=X[q].copy();Y[refl.astype(bool),2]*=-1.
    active=np.flatnonzero(weights)
    ratios=[]
    from itertools import product
    for mult in product((0.,1.),repeat=len(active)):
        v=np.zeros(len(limits));v[active]=np.asarray(mult)*np.asarray(limits)[active]
        value=U@np.r_[1.,v]
        if np.min(value)<=0:raise ArithmeticError('nonpositive corner of a common squared radius box')
        ratios.append(value[q]/value[p])
    lo=np.maximum(0.,np.sqrt(np.min(ratios,axis=0))*(1.-1e-12));hi=np.sqrt(np.max(ratios,axis=0))*(1.+1e-12)
    vu=beta[p,None]*U[p];xx=X[p];A=vu*np.sum(Y*Y,axis=1)[:,None]
    B=-2*vu*np.sum(xx*Y,axis=1)[:,None];D=vu*np.sum(xx*xx,axis=1)[:,None]
    nr=2*r*np.einsum('nki,ni->nk',C[p],Y)
    hd=2*r*(U[p]*H[p,None])
    base_chord=np.sqrt(U[q,0,None])*Y-np.sqrt(U[p,0,None])*xx
    den=beta[p]*np.sum(base_chord**2,axis=1)
    if np.min(den)<=0:raise ArithmeticError('a retained signed chord is zero')
    poly=[]
    ratio=np.sqrt(U[q,0]/U[p,0]);actual_dot=np.einsum('ni,ni->n',nn[p],base_chord)
    for sign in (-1.,1.):
        P=np.stack((A,B-sign*nr,D+sign*hd),axis=2)/den[:,None,None]
        old=(P[:,0,0]*ratio+P[:,0,1])*ratio+P[:,0,2]
        ref=1-sign*(2*r/.985)*actual_dot/np.sum(base_chord*base_chord,axis=1)
        err=float(np.max(abs(old-ref)/(1+abs(ref))))
        if not err<6e-8:raise ArithmeticError(('signed chord polynomial and actual retained normal disagree',err))
        poly.append(P)
    return np.concatenate(poly),np.tile(lo,2),np.tile(hi,2)

def chord_separation(chords,z):
    poly,lo,hi=chords
    v=np.einsum('nki,k->ni',poly,np.r_[1.,z]);a,b,c=v.T
    if np.min(a)<0:raise ArithmeticError('loss of the convex signed-chord polynomial')
    k=np.where(b>0,lo,hi).copy();nonzero=a>0;k[nonzero]=np.clip(-b[nonzero]/(2*a[nonzero]),lo[nonzero],hi[nonzero])
    forms=poly[:,:,0]*k[:,None]**2+poly[:,:,1]*k[:,None]+poly[:,:,2]
    return forms,forms@np.r_[1.,z]

def finite_correction(parent,field,raw,d,limits,eps,kept,focal_target,centers):
    hi=[];lo=[];negative=[];positive=[];normal=[];supports=[];feet=[];tab=np.eye(len(TIMES));zero=np.zeros(len(TIMES));check=0.
    y,v=np.meshgrid(np.unique(np.r_[.0005,.003,.01,.024,.052,.087,.12,.23,.52,.87,.965,.997,(np.arange(24)+.39)/24]),
                    (np.arange(59)+.371)/59,indexing='ij');base=np.c_[y.ravel(),v.ravel()]
    for t in np.unique(np.r_[TIMES,np.linspace(0.,1.,15)]):
        t=float(t);add=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((base,add[add[:,0]<1.]))
        y,v=xy.T;Y,V,J,_=bank.map2(y,v,at(t,parent.F.mc))
        a=Points(parent.F.W.p,Y,TAU*V).w;b=Points(parent.F.W.p,y,TAU*v).w
        tr=J.swapaxes(-1,-2)*np.stack((a[0],TAU*a[1]),axis=1)[:,None,:]/np.stack((b[0],TAU*b[1]),axis=1)[:,:,None]
        z0=parent.any(0.,np.c_[Y,V]).z;z1=parent.any(t,xy).z
        B0=field.scalar_columns(z0);B1=field.scalar_columns(z1)
        u0=tr@field.transform(z0,raw[0])[:,1:3];actual=field.transform(z1,at(t,raw));u1=actual[:,1:3]
        inv=np.linalg.inv(np.linalg.cholesky(u0@u0.swapaxes(-1,-2)))
        P=inv@tr
        A=affine_tensor_data(z0[:,0],P@z0[:,1:3],B0[:,0],P@B0[:,1:3],raw[0],d,tab[0])
        B=affine_tensor_data(z1[:,0],inv@z1[:,1:3],B1[:,0],inv@B1[:,1:3],at(t,raw),d,at(t,tab))
        UP=block(A,B,1+eps,1.);LO=block(B,A,1.,1-eps)
        def schur(H):return H[:,:2,:2]-H[:,:2,2:3]@H[:,2:3,:2]/H[:,2:3,2:3]
        g=inv@u1;g=g@g.swapaxes(-1,-2)
        check=max(check,np.max(abs(schur(UP[:,0])-((1+eps)*np.eye(2)-g))),
                  np.max(abs(schur(LO[:,0])-(g-(1-eps)*np.eye(2)))))
        eligible=[q for q in centers if q.get('valid') and q['minimum']>0]
        center=min(eligible,key=lambda row:abs(row['time']-t)) if eligible else None
        foc,vol,sup,facts=finite_focal_blocks(z1,B1,at(t,raw),d,at(t,tab),bank.RNEW/focal_target,np.asarray(limits),center)
        if sup is not None:supports.append(sup)
        chords=actual_signed_chord_windows(z1,actual,facts,xy,limits,at(t,tab),bank.RNEW)
        if chords is not None:feet.append(chords)
        nraw=np.cross(u1[:,0],u1[:,1]);nraw/=np.linalg.norm(nraw,axis=1)[:,None]
        II=np.einsum('ni,nji->nj',nraw,actual[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
        left=np.linalg.inv(np.linalg.cholesky(u1@u1.swapaxes(-1,-2)))
        test=(bank.RNEW/(.985*focal_target))*(left@II@left.swapaxes(-1,-2))
        for k,sign in enumerate((-1.,1.)):
            check=max(check,float(np.max(abs(schur(foc[k][:,0])-(np.eye(2)+sign*test)))))
        hi.append(UP);lo.append(LO);negative.append(foc[0]);positive.append(foc[1]);normal.append(vol)
        parent.cache.clear();parent.parent.cache.clear()
    if check>3e-8 or not np.isfinite(check):raise ArithmeticError(('full Schur blocks and true retained Gram disagree',check))
    banks=tuple(np.concatenate(x) for x in (hi,lo,negative,positive));normal=np.concatenate(normal)
    support=np.concatenate(supports) if supports else None;chords=tuple(map(np.concatenate,zip(*feet))) if feet else None
    del hi,lo,negative,positive,supports,feet
    rows=[];rhs=[];z=zero.copy();hist=[];slack=np.zeros(4)
    for it in range(32):
        violation=0.
        for j,bank_ in enumerate(banks):
            slot=j//2
            val=np.einsum('nbij,b->nij',bank_,np.r_[1.,z])
            val[:,0,0]+=slack[slot];val[:,1,1]+=slack[slot]
            e,v=np.linalg.eigh(val);ix=np.argsort(e[:,0])[:65]
            violation=max(violation,float(-e[ix[0],0]))
            q=v[ix,:,0]
            form=np.einsum('ni,nbij,nj->nb',q,bank_[ix],q)
            coeff=np.zeros((len(ix),4));coeff[:,slot]=-np.sum(q[:,:2]**2,axis=1)
            rows.append(np.c_[-form[:,1:],coeff]);rhs.extend(form[:,0])
        volume=normal@np.r_[1.,z];ix=np.argsort(volume)[:65]
        violation=max(violation,float(-volume[ix[0]]))
        rows.append(np.c_[-normal[ix,1:],np.zeros((len(ix),4))]);rhs.extend(normal[ix,0])
        if support is not None:
            cone=support[:,0]+np.einsum('nki,k->ni',support[:,1:],z)
            norm=np.linalg.norm(cone[:,1:],axis=1);res=norm-cone[:,0];ix=np.argsort(res)[-65:]
            violation=max(violation,float(res[ix[-1]]-slack[2]))
            ray=cone[ix,1:]/np.maximum(norm[ix,None],1e-30)
            form=np.einsum('ni,nki->nk',ray,support[ix,:,1:])-support[ix,:,0]
            aux=np.zeros((len(ix),4));aux[:,2]=-1.
            rows.append(np.c_[form[:,1:],aux]);rhs.extend(-form[:,0])
        if chords is not None:
            form,value=chord_separation(chords,z);ix=np.argsort(value)[:65]
            violation=max(violation,float(-value[ix[0]]-slack[3]))
            aux=np.zeros((len(ix),4));aux[:,3]=-1.
            rows.append(np.c_[-form[ix,1:],aux]);rhs.extend(form[ix,0])
        hist.append((violation,slack.tolist()))
        if it and violation<2e-9:break
        res=linprog(np.r_[np.zeros(len(z)),1.,2.3,.55,1.55],A_ub=np.vstack(rows),b_ub=np.array(rhs),
                    bounds=[(0.,float(v)) for v in limits]+[(0.,None)]*4,method='highs')
        if not res.success:raise ArithmeticError(res.message)
        z=res.x[:-4];slack=res.x[-4:]
    extrema=[]
    for bank_ in banks:
        H=np.einsum('nbij,b->nij',bank_,np.r_[1.,z])
        if not np.all(H[:,2,2]>0):raise ArithmeticError('a squared-radius Schur pivot lost positivity')
        extrema.append(float(np.max(np.linalg.eigvalsh(-schur(H))[:,1])))
    support_peak=None
    if support is not None:
        h=np.einsum('nki,k->ni',support,np.r_[1.,z]);support_peak=float(np.max(np.linalg.norm(h[:,1:],axis=1)-h[:,0]))
    return z,dict(signed_foot_windows=0 if chords is None else len(chords[0]),worst_signed_chord_margin=None if chords is None else float(np.min(chord_separation(chords,z)[1])),
                  star_support_cones=0 if support is None else len(support),worst_support_cone=support_peak,
                  all_symmetric_three_by_three_blocks=4*len(banks[0]),focal_target=focal_target,min_affine_normal_volume=float(np.min(normal@np.r_[1.,z])),support_iterations=hist,
                  verified_two_metric_and_two_focal_residuals=extrema,parent_full_matrix_identity_error=float(check))

class ZeroField:
    n=1
    def columns(self,Z):return np.zeros((*Z.shape,1))

class FixedRoutes(FiberRoutes):
    def graph(self,V,data):
        P=bank.Graph.__new__(bank.Graph);P.W=V;P.e=self.e;P.i,P.j=self.e.T
        P.L=self.length(np.zeros(1))[0];P.pts={}
        xy=data['coord'][1:];P.y=np.maximum(0.,1.-np.sum(xy*xy,axis=1));P.y[P.y<1e-12]=0.
        P.v=np.arctan2(xy[:,1],xy[:,0])/TAU
        z,_=P.native(0.);P.lower=2*bank.RNEW*np.sin(np.minimum(np.pi/2,bank.mag(z[P.i]-z[P.j])/(2*bank.RNEW)))
        return P

def physical_squared_response(z, field, coef):
    B=field.scalar_columns(z)
    h=B@coef;h[:,0]+=1.
    if np.any(h[:,0]<=0.):raise ArithmeticError('nonpositive parent radius in physical response')
    U=Jmul(B,Jinv(h[:,:,None]))
    dy=np.stack([Jmul(z[:,:,k:k+1],U) for k in range(3)],axis=2)
    return field.transform(z,coef),dy

def quadratic_form_columns(T,dT):
    return np.einsum('nik,njkd->nijd',T,dT)+np.einsum('njk,nikd->nijd',T,dT)

def full_physical_radius_direction(parent,field,raw,kept,candidates):
    # Generalized spectral derivatives use the actual moving initial inverse, including t=0.
    knots=np.asarray(TIMES);k=len(knots);m=field.n;times=np.unique(np.r_[knots,.5*(knots[:-1]+knots[1:])]);variation_error=None
    grid=np.meshgrid(np.unique(np.r_[.0005,.004,.01,.024,.055,.09,.13,.2,.7,.95,.99,(np.arange(12)+.47)/12]),
                     (np.arange(31)+.391)/31,indexing='ij')
    grid=np.column_stack([v.ravel() for v in grid]);eye=np.eye(k);banks=[[],[]];vals=[[],[]]
    for t in times:
        t=float(t);w=at(t,eye)
        add=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((grid,add[add[:,0]<1.]))
        y,v=xy.T;Y,V,J,_=bank.map2(y,v,at(t,parent.F.mc))
        a=Points(parent.F.W.p,Y,TAU*V).w;b=Points(parent.F.W.p,y,TAU*v).w
        tr=J.swapaxes(-1,-2)*np.stack((a[0],TAU*a[1]),axis=1)[:,None,:]/np.stack((b[0],TAU*b[1]),axis=1)[:,:,None]
        src0=parent.any(0.,np.c_[Y,V]).z;src1=parent.any(t,xy).z
        z0,d0=physical_squared_response(src0,field,raw[0]);z1,d1=physical_squared_response(src1,field,at(t,raw))
        T0=tr@z0[:,1:3];T=z1[:,1:3];iv=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(-1,-2)))
        def add_forms(slot,value,derivative,initial=None):
            for side in (-1.,1.):
                price=side*value;ii=np.argsort(price)[-24:]
                out=w[None,:,None]*derivative[ii,None,:]
                if initial is not None:out[:,0,:]+=initial[ii]
                banks[slot].append(side*out.reshape(len(ii),k*m));vals[slot].append(price[ii])
        def rows(dual,forms):
            return np.einsum('ni,nijd,nj->nd',dual,forms,dual)
        dG=quadratic_form_columns(T,d1[:,1:3]);dG0=quadratic_form_columns(T0,np.einsum('nij,njkd->nikd',tr,d0[:,1:3]))
        Tstar=iv@T;ev,P=np.linalg.eigh(Tstar@Tstar.swapaxes(-1,-2));P=iv.swapaxes(-1,-2)@P
        for j in (0,1):
            e=P[:,:,j];add_forms(0,ev[:,j]-1.,rows(e,dG),-ev[:,j,None]*rows(e,dG0))
        C=np.cross(T[:,0],T[:,1]);norm=np.linalg.norm(C,axis=1);normal=C/norm[:,None]
        dC=np.cross(d1[:,1].swapaxes(-1,-2),T[:,1,None])+np.cross(T[:,0,None],d1[:,2].swapaxes(-1,-2))
        dn=(dC-normal[:,None,:]*np.einsum('nmk,nk->nm',dC,normal)[:,:,None])/norm[:,None,None]
        II=np.einsum('ni,nji->nj',normal,z1[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
        dII=np.einsum('nmi,nji->njm',dn,z1[:,3:])+np.einsum('ni,njim->njm',normal,d1[:,3:])
        dII=dII[:,[0,1,1,2]].reshape(-1,2,2,m)
        if t==float(knots[k//2]):
            idx=np.linspace(1,len(y)-2,17,dtype=int);step=2.e-6;test=SquaredField(field)
            e0=np.sin(.73+np.arange(m));e1=np.cos(.63*np.arange(m));direct=[]
            for sg in (-1.,1.):
                a=test.transform(src0[idx],np.r_[raw[0],sg*step*e0]);d=test.transform(src1[idx],np.r_[at(t,raw),sg*step*e1])
                v0=tr[idx]@a[:,1:3];v1=d[:,1:3];normal1=np.cross(v1[:,0],v1[:,1])
                normal1/=np.linalg.norm(normal1,axis=1)[:,None]
                ii=np.einsum('nj,nij->ni',normal1,d[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
                direct.append(np.stack((v0@v0.swapaxes(-1,-2),v1@v1.swapaxes(-1,-2),ii)))
            measured=(direct[1]-direct[0])/(2*step);formula=np.stack((dG0[idx]@e0,dG[idx]@e1,dII[idx]@e1))
            variation_error=float(np.max(abs(formula-measured)/(1+abs(formula))))
            if not np.isfinite(variation_error) or variation_error>1.5e-5:raise ArithmeticError(('actual squared-radius metric and focal response',variation_error))
        iv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        ev,P=np.linalg.eigh(iv@II@iv.swapaxes(-1,-2));P=iv.swapaxes(-1,-2)@P
        for j in (0,1):
            e=P[:,:,j];add_forms(1,bank.RNEW*ev[:,j],bank.RNEW*(rows(e,dII)-ev[:,j,None]*rows(e,dG)))
        parent.cache.clear();parent.parent.cache.clear()
    A=[np.vstack(a) for a in banks];b=[np.concatenate(q) for q in vals];h=k*m
    bounds=[(-.2,0. if j//m==0 and j%m>=field.m else .2) for j in range(h)]
    # L1 regularization chooses a bounded physical proposal if an immovable station attains the peak.
    from scipy.sparse import csr_matrix,eye as speye,hstack,vstack
    stat=[]
    for j,(a,value) in enumerate(zip(A,b)):
        end=np.zeros((len(value),2));end[:,j]=-1.
        stat.append(hstack((csr_matrix(a),csr_matrix((len(value),h)),csr_matrix(end))))
    I=speye(h);Z=csr_matrix((h,2))
    constraints=vstack((*stat,hstack((I,-I,Z)),hstack((-I,-I,Z)))).tocsr()
    res=linprog(np.r_[np.zeros(h),np.full(h,.0003),1.,1.45],A_ub=constraints,
                b_ub=np.r_[-b[0],1.-b[1],np.zeros(2*h)],bounds=bounds+[(0.,.2)]*h+[(0.,None)]*2,method='highs')
    if not res.success:raise ArithmeticError(('actual all-column squared-radius direction',res.message))
    full=res.x[:h].reshape(k,m)
    def expected(z):
        u=z.ravel();peak=float(max(b[0]+A[0]@u));focus=float(max(b[1]+A[1]@u))
        return peak+1.45*max(0.,focus-1),peak,focus
    items=[('all world columns',full)]+[('retained world direction '+str(i),x[1]) for i,x in enumerate(candidates)]
    prices=[(expected(u*f),name,float(f),u*f) for name,u in items if np.max(abs(u))>1e-10 for f in (1.,.5,.25)]
    if not prices:return None,dict(variables=h,actual_three_tensor_variation_error=variation_error,active_station_direction_rows=list(map(len,b)),parent=expected(np.zeros_like(raw)))
    price,name,f,direction=min(prices,key=lambda r:r[0][0])
    return direction,dict(variables=h,actual_three_tensor_variation_error=variation_error,active_station_direction_rows=list(map(len,b)),parent=expected(np.zeros_like(raw)),
                          row_model_score_metric_focal=price,selected_family=name,selected_fraction=f,
                          true_full_gram_and_focal_linear_program=float(res.fun),all_column_direction=full.tolist())


def main(root,aux,out):
    def read(name):return json.loads(next(aux.rglob(name)).read_text())
    initial,rim,_,tab,_=restore(root,aux)
    h=read('one_jointly_attained_initial_vertical_metric_and_all_true_waist_cap_phases.json')
    f=read('initial_convex_fibers_and_true_two_sided_control_of_every_relative_gram.json')
    r=read('angular_radial_actual_fifth_waist_world_and_its_induced_initial_metric.json')
    if any('independent' not in item for item in (h,f,r)):raise ValueError('all three actual retained families are required')
    ext=make_fields(initial,rim,np.array(h['angular_controls']),h['waist_extension_order'])[0]
    co=np.array(h['world_coefficients']);base=DiskWorld(initial,co,ext,h['waist_extension_sigma'])
    shape=PhysicalHeight(base,HeightProfile(np.array(h['height_breaks']),h['degree']),np.array(h['coef']))
    anchors=AnchorField(lambda xy:shape.any(0.,xy).z,f['collar_height'],np.array(f['anchor_material']))
    parent=FiberWorld(shape,anchors,np.array(f['coef']))
    low,high=r['physical_height_windows'][-1];pr=r['proof']
    cap=Fraction(pr['diameter_upper']);outer=Fraction(pr['initial_radius_upper'])
    bank.RNEW=max(bank.RNEW,np.nextafter(float(cap/10),np.inf))
    field=RadialFields(r['support_radii'][0],r['protected_height'],outer,cap,(low,high-low,r['near_waist_focal_witness']))
    field.windows=tuple(tuple(v) for v in r['physical_height_windows']);field.amplitude=tuple(r['amplitudes'])
    field.angular_rate=tuple(r['angular_rates']);field.e=np.asarray(r['angular_directions'])
    raw=np.asarray(r['coef']);raw_proof=field.proof(raw)
    if raw_proof!=pr or raw.shape!=(len(TIMES),field.n):raise ArithmeticError('the exact parent radius window changed')
    out.mkdir(exist_ok=True);file=out/'squared_radius_correction_of_the_attained_actual_fifth_sphere.json'
    rec=dict(parent=r['independent'],radius_bound=pr,real_raw_coefficients=raw.tolist(),steps=[],trials=[])
    def save():file.write_text(json.dumps(rec))
    save()
    candidates=[]
    for q in r['trials']:
        p=np.asarray(q['coef']);delta=p-raw;delta[0,field.m:]=np.minimum(delta[0,field.m:],0.)
        if np.max(abs(delta))<1e-8:continue
        score=q['gram']+1.4*max(0.,q['focus']-1)+1.5*max(0.,q['contact'])
        candidates.append((score,delta))
    if r['steps']:
        prev=np.asarray(r['steps'][-2]['coef']) if len(r['steps'])>1 else np.zeros_like(raw)
        delta=raw-prev;delta[0,field.m:]=np.minimum(delta[0,field.m:],0.)
        if np.max(abs(delta))>1e-8:candidates.append((r['independent']['gram']+.2,delta))
    kept={}
    for t,y,v in r['kept']:
        if y<1.:kept.setdefault(t,set()).add((y,v))
    d,all_response=full_physical_radius_direction(parent,field,raw,kept,candidates)
    rec['physical_full_world_direction']=all_response;save()
    if d is None:
        rec['unresolved']='the actual all-column and retained directions both vanish';save();return
    F=SquaredField(field);limits,_=F.control_bounds(raw,d)
    gamma,guide=finite_correction(parent,field,raw,d,limits,max(.002,.9*r['independent']['gram']),kept,max(.99,r['independent']['focus']-.025),r['independent']['sampled_support_centers'])
    rec.update(direction=d.tolist(),proposed_time_amplitudes=gamma.tolist(),finite_metric_guide=guide);save()
    if np.max(abs(gamma[:,None]*d))<1e-9:
        rec['unresolved']='the finite squared-radius guide retained the parent';save()
        print('FINITE SQUARED-RADIUS CORRECTION RETAINED THE ACTUAL PARENT',guide,flush=True);return
    jet_error=0.;gram_error=0.
    rng=np.random.default_rng(61237);p=np.c_[rng.uniform(.002,.996,61),rng.random(61)]
    for t in (0.,.479,1.):
        z=parent.any(t,p).z;packed=np.r_[at(t,raw),at(t,gamma[:,None]*d)]
        T=field.scalar_columns(z);old=1+T[:,0]@packed[:field.n];val=old**2+2*T[:,0]@packed[field.n:]
        exact=F.transform(z,packed)
        for e in ([1.,0.],[0.,1.],[.46,-.71]):
            e=np.array(e);ee=np.array([e[0]**2,2*e[0]*e[1],e[1]**2]);span=np.einsum('i,nij->nj',e,z[:,1:3])
            bend=np.einsum('i,nij->nj',ee,z[:,3:]);db=np.einsum('i,nij->nj',e,T[:,1:3])
            slope=2*(old*(db@packed[:field.n])+db@packed[field.n:])
            gq=val*np.sum(span*span,axis=1)+np.sum(z[:,0]*span,axis=1)*slope+np.sum(z[:,0]**2,axis=1)*slope**2/(4*val)
            oq=np.einsum('i,nij->nj',e,exact[:,1:3]);second=np.einsum('i,nij->nj',ee,exact[:,3:])
            gram_error=max(gram_error,float(np.max(abs(gq-np.sum(oq**2,axis=1))/(1+abs(gq)))))
            def sample(v):
                zu=np.zeros_like(z);zu[:,0]=z[:,0]+v*span+v*v*bend/2;zu[:,1]=span+v*bend
                w=F.transform(zu,packed);return w[:,0],w[:,1]
            step=2e-7;pp,tp=sample(step);pm,tm=sample(-step)
            jet_error=max(jet_error,float(np.max(abs((pp-pm)/(2*step)-oq)/(1+abs(oq)))),
                          float(np.max(abs((tp-tm)/(2*step)-second)/(1+abs(second)))))
    if not np.isfinite(jet_error+gram_error) or jet_error>8e-6 or gram_error>3e-10:
        raise ArithmeticError(('squared radial position, full tangent, or acceleration check',jet_error,gram_error))
    rec.update(independent_squared_gram_formula_error=gram_error,world_two_jet_check=jet_error);save()
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    zero=np.zeros_like(co)
    def audit(z,ns,ny,nu,order,es,foot_iters):
        proof=F.certificate(raw,d,z)
        if not proof['admissible']:raise ArithmeticError('unverified actual squared-radius time field')
        V=SquareWorld(parent,F,np.c_[raw,z[:,None]*d])
        route=FixedRoutes(V,ZeroField(),data,order)
        P=route.graph(V,data);E=bank.MatrixEnergy(V,*es);A=RadialAudit(V,ny,nu,.441)
        times=np.unique(np.r_[TIMES,np.linspace(0.,1.,ns),tab['time']])
        val=A.aggregate(zero,times,P,E,kept,True,foot_iters)
        y,v=np.meshgrid(np.unique(np.r_[.0005,.007,.017,.053,.119,.179,.31,.47,.699,.89,.979,.997,(np.arange(ny)+.39)/ny]),(np.arange(nu)+.273)/nu,indexing='ij')
        grid=np.c_[y.ravel(),v.ravel()];peak=-np.inf;w=None
        for t in times:
            t=float(t);extra=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((grid,extra[extra[:,0]<1.]))
            q=V.any(t,xy).z
            B=WaistContacts(V,t,[],V.sigma,2*nu+1,tensor,bank.RNEW)
            hi,lo,*_=B.price(q,np.zeros((*q.shape,0)));idx=np.unravel_index(np.argmax(hi),hi.shape)
            if hi[idx]>peak:peak=float(hi[idx]);w=[t,(-1,1)[idx[0]],xy[idx[1]].tolist(),peak,float(lo[idx])]
            sites=kept.setdefault(t,set())
            for j in np.argsort(hi.max(axis=0))[-3:]:sites.add(tuple(xy[j]))
            V.cache.clear();parent.cache.clear();shape.cache.clear()
        old=val['contact'];val['contact']=max(old,peak);val['score']+=1.5*(val['contact']-old);val['all_cylinder']=w
        response=ReturnedPaths(V,ZeroField(),aux);response.record(val,np.zeros(1))
        return V,P,val
    baseline=r['steps'][-1] if r['steps'] else r['first']
    rec['matching_parent_grid']={key:baseline[key] for key in ('gram','focus','contact','score')};save()
    accepted=None
    for factor in (1.,.5,.25,.125,.0625):
        z=gamma*factor;V,P,metric=audit(z,15,31,93,10,(16,39),7)
        row=dict(factor=factor,time_amplitudes=z.tolist(),gram=metric['gram'],focus=metric['focus'],
                 contact=metric['contact'],network=metric['network_peak'],energy=metric['energy_peak'],
                 score=metric['score'],worst_focal=metric['worst_focal'],all_cylinder=metric['all_cylinder'],
                 all_time_radius_monotonicity=F.certificate(raw,d,z))
        rec['trials'].append(row);save()
        if metric['score']<baseline['score']-2e-6 and metric['gram']<baseline['gram']-1e-7 and metric['focus']<=baseline['focus']+.0003 and metric['contact']<=baseline['contact']+.0003:
            accepted=z;rec['steps'].append(row);rec['time_amplitudes']=z.tolist();save();break
    if accepted is None:
        rec['unresolved']='no actual finite correction passed the joint physical checks';save();return
    V,P,ind=audit(accepted,35,63,195,18,(27,71),21)
    p=r['independent'];rec['independent_successor']=bool(ind['score']<p['score']-2e-6 and ind['gram']<p['gram']-1e-7 and ind['focus']<=p['focus']+.0003 and ind['contact']<=p['contact']+.0003)
    rec.update(independent=ind,all_waist_paths=boundary_path_envelope(P,rim,V),kept=[[t,*v] for t,vv in kept.items() for v in sorted(vv)])
    save()
    from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import common,five_phase_meridian_circuits
    yy,vv=np.meshgrid(np.linspace(.12,.88,9),(np.arange(17)+.283)/17,indexing='ij');yy=yy.ravel();vv=vv.ravel()
    try:rec['retained_meridian_five_phase_circuits']=five_phase_meridian_circuits([common(V,float(t),yy,vv)[0] for t in TIMES],yy,vv)
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:rec['retained_meridian_five_phase_circuits']={'unresolved':str(exc)}
    save()
    if r.get('terminal_projection_table_sha256'):
        from r940_enclose_every_initial_waist_pair_through_one_common_actual_cap_point_and_compare_the_true_terminal_diameter import fixed_waist_phase_tests
        inherited=dict(f,anchor_points=anchors.points.tolist(),spatial_normalization_radius=anchors.R)
        if not np.any(accepted[0]*d[0]) and r.get('directed_waist_phase_paths',{}).get('data'):
            prior=r['directed_waist_phase_paths'];rec['directed_waist_phase_paths']=dict(
                exact_same_initial_and_terminal_waist=True,
                material_paths=prior.get('fixed_material_paths'),
                data=[dict(row,initial='attained_squared_radius_initial') for row in prior['data'] if row['initial']=='attained_radial_initial'])
        else:
            try:rec['directed_waist_phase_paths']=fixed_waist_phase_tests(root,aux,rim,h,inherited,r,squared=rec)
            except (ArithmeticError,ValueError) as exc:rec['directed_waist_phase_paths']={'unresolved':str(exc)}
        save()
    print('INDEPENDENT ACTUAL SQUARED RADIUS WITH THE INDUCED INITIAL METRIC',ind['gram'],ind['focus'],ind['contact'],ind['network_peak'],ind['energy_peak'],flush=True)

if __name__=='__main__': main(*(Path(p) for p in sys.argv[1:4]))
