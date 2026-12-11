"""Fit the two marked conformal coordinates, two positive material shears and a physical conformal factor on the attained compact-jet torus."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
import geometry as E
from density_mob import data
from normal_density import transform
from harmonic_world import grid
import fit_disjoint_cartesian_first_jets_to_the_actual_quartic_tensor_peaks as stage
import target_harmonic_chart_by_two_true_positive_shears as chart
from attained_first_jet_quartic_movie_before_harmonic_chart_transfer import ID,ZIP

old=stage.old;op=stage.op;reach=stage.reach;mat=stage.mat;DEN=2**29
OUT='complete_harmonic_transfer_and_conformal_physical_prices_of_the_attained_quartic_jet_world.json'
PAR='retained_complete_harmonic_material_two_shears_period_corrections_and_real_conformal_poles.npz'


def load(p):
    i,z=stage.ID,stage.ZIP
    try:
        stage.ID,stage.ZIP=ID,ZIP
        values=stage.load(p)
    finally:stage.ID,stage.ZIP=i,z
    rec=json.loads((p/stage.OUT).read_text());k=rec['choice']
    if not rec['finished'] or rec['source']!=i or k is None:raise ArithmeticError('no attained first-jet world')
    with np.load(p/stage.PAR,allow_pickle=False) as f:
        if int(f['source'])!=i or int(f['den'])!=reach.DEN or int(f['original'])!=values[-1]:raise ArithmeticError('different actual Cartesian world')
        j=np.array(f['knots']);cent=f['centers'];ops=f['operators'];c=f['bank'][k]
    return values,j,list(zip(cent,ops)),c,int(k),rec['proof'][k]


class Actual:
    def __init__(self,s,b,ci,ref,clock,mk,M,W,sh,kn,bank,coeff):
        self.s=s;self.base=stage.Phase(s,b,ci,ref,clock,(mk,M),W,sh);self.kn=kn;self.bank=bank;self.coeff=coeff
        x=self.add(self.base.w);J=np.linalg.norm(np.cross(x[:,1],x[:,2]),axis=1)
        self.scale=np.sqrt(s.ref[1]/J.mean());self.raw=self.scale*x
    def add(self,X):
        V,i=stage.load_time(self.s.t,self.kn,self.bank,X)
        return X+reach.contract(V,self.coeff.ravel()[i]/reach.DEN)
    def registered(self,q):
        Z,J,G=self.base.registered(q);return self.scale*self.add(Z),J,G


def calibrate(A,goal,sh):
    tangent=A.raw[:,1:3];L=np.eye(3);c=np.zeros(5)
    for k in range(7):
        w=A.raw@L.T;P=op.hp.Periods(w[:,1:3].reshape(*sh,2,3))
        if goal is None:goal=P.H[0].copy()
        e=P.H[0]-goal
        if abs(e).max()<4.e-12:break
        rates=op.hloads(P).reshape(2,-1,2,3)
        J=np.einsum('apui,puj,kij->ak',rates,tangent,op.SHAPE_DIR)
        d=np.linalg.lstsq(J,-e,rcond=2.e-12)[0];c+=d
        if np.linalg.norm(c)>.045:raise ArithmeticError('two real periods require a wider affine field')
        L=np.eye(3)+np.einsum('k,kij->ij',c,op.SHAPE_DIR)
    if abs(e).max()>3.e-8:raise ArithmeticError(('two marked periods',e))
    return np.rint(DEN*c).astype(np.int64),goal


def calibrated(A,c):
    L=np.eye(3)+np.einsum('k,kij->ij',c,op.SHAPE_DIR)
    w=A.raw@L.T;measure=np.linalg.norm(np.cross(w[:,1],w[:,2]),axis=1)
    L*=np.sqrt(A.s.ref[1]/measure.mean())
    return L,A.raw@L.T


def pole(w,Jworld,T,target,r,trust):
    # The full registered tensor determines the upper and lower rows. Every physical ball/focal
    # charge is evaluated on the uniform raw-material surface independent of registration.
    area,N,G,k,_=data(w);mean=(area/area.sum())@w[:,0];ell=Jworld[:,0]-mean
    W=np.linalg.solve(np.linalg.cholesky(target),T);ev=np.linalg.eigvalsh(W@W.swapaxes(1,2))
    rows=[];rhs=[]
    for ix,sgn in ((0,-1.),(1,1.)):
        e=sgn*(ev[:,ix]-1);a=np.argsort(e)[-32:]
        rows.extend(np.c_[sgn*4*ev[a,ix,None]*ell[a],-np.ones(len(a)),np.zeros(len(a))]);rhs.extend(-e[a])
    feet=op.extrema(w[:,0],N,k);h=np.c_[k,feet[:,0],-feet[:,1]]
    for sign in (-1.,1.):
        ix,j=np.unravel_index(np.argsort((sign*h).ravel())[-34:],h.shape);charge=sign*r*h[ix,j]
        grad=-2*sign*r*(h[ix,j,None]*(w[ix,0]-mean)+N[ix])
        rows.extend(np.c_[grad,np.zeros(len(ix)),-np.ones(len(ix))]);rhs.extend(.9997-charge)
    v=linprog([0.,0.,0.,1.,25.],A_ub=np.asarray(rows),b_ub=rhs,bounds=[(-trust,trust)]*3+[(0,None),(0,.02)],method='highs')
    return np.rint(DEN*v.x[:3]).astype(np.int64) if v.success else np.zeros(3,np.int64)


def upper(z):
    from math import isqrt
    x=F(z);n=isqrt(x.numerator*10**30//x.denominator)
    return F(n+1,10**15)


def cost_bounds(T,C,W,jet,bank,ep,oldrow,prior_ep,aff,pol):
    oldsize=old.first.bounds_for_old_parent();size=max(row[-1] for row in oldsize)
    b=max(upper(sum(F(int(v),old.first.DEN)**2 for v in row)) for row in C)
    if size*b>=1:return None
    size=(1+size*b)**2*size/(1-size*b)
    a=F(0);sup=F(0);l=F(0)
    for row in W:
        mat=np.einsum('k,kij->ij',row[-5:],op.SHAPE_DIR).astype(np.int64)
        affnorm=upper(sum(F(int(v),op.DEN)**2 for v in mat.ravel()))
        sup0=max(upper(sum(F(int(v),op.DEN)**2 for v in u)) for u in row[:-5].reshape(-1,3))
        a=max(a,affnorm+2*sup0/F(5,16));l=max(l,affnorm);sup=max(sup,sup0)
    if a>=1:return None
    size=((1+l)*size+sup)/(1-a)
    m=max(reach.sup_bound(row,K) for row,(_,K) in zip(jet,bank))
    if m>=1:return None
    size=(size+m*reach.R/4)/(1-m)
    def linear(c):
        z=np.einsum('k,kij->ij',c,op.SHAPE_DIR).astype(np.int64)
        return upper(sum(F(int(y),DEN)**2 for y in z.flat))
    ang=max(map(linear,aff));last=linear(aff[-1])
    if np.any(aff[0]) or np.any(pol[[0,-1]]) or ang>=1:raise ArithmeticError('unexpected endpoint motion or singular map')
    move=2*last*size/(1-last);size=size*(1+ang)/(1-ang)
    low=F(ep['D_lower']);r=F(ep['R'])*(1-ang)**2/(1+ang)**2
    b=max(upper(sum(F(int(x),DEN)**2 for x in row)) for row in pol);bb=b*size
    if bb>=1:return None
    r=r*(1-bb)**2/((1+bb)**2+2*r*b*(1+bb))
    down=lambda x:float(np.nextafter(float(x),-np.inf))
    out=dict(D_upper=ep['D_upper'],D_lower=ep['D_lower'],R=down(r),signed=[[sg,down(F(v)-move/low)] for sg,v in ep['signed']],
             image=down(F(ep['image'])-move),pole_product=float(np.nextafter(float(bb),np.inf)))
    out['valid']=min(v for _,v in out['signed'])>.3 and out['image']>0
    return out


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    value,kn,bank,coeff,selected,ep=load(p);T,C,controls,fam,clock,W,M,ci,mk0,ep0,oldrow,_=value
    sh=(45,51);nodes=np.unique(np.r_[T,kn]);qh=grid(*sh).reshape(-1,2);q=grid(41,47,.317).reshape(-1,2)
    mk=mat.FixedMarks(mk0.q,(13,17));fit=chart.Fit(mk,q);reference=None;goal=None;outer=[];clocks=[];poles=[];match=[];target=None
    rad=np.nextafter(ep['D_upper']/10,np.inf)
    for s,b in old.frames(fam,controls,T,C,nodes,sh):
        u=Actual(s,b,ci,reference,clock,mk0,M,W,sh,kn,bank,coeff)
        if reference is None:
            reference=u.base.refx
            v=E.Basis(qh+s.material_shift,81,89,2).jets(s.original_spline)
            t=(transform(v@s.return_matrix.T,s.old_pole)*s.old_scale)[:,1:3]
            target,_=chart.coordinates(t,sh)
        lin,goal=calibrate(u,goal,sh);outer.append(lin);L,raw=calibrated(u,lin/DEN)
        w,J,_=u.registered(qh);src,_=chart.coordinates(J@(w[:,1:3]@L.T),sh)
        # Common angular gauge minimizes the mean discrepancy at the true protected labels.
        gap=chart.map_at(src,mk.q)-chart.map_at(target,mk.q)
        shift=np.angle(np.exp(2j*np.pi*gap).mean(0))/(2*np.pi)
        pair=[];pv=[];stat=[]
        for factor,reg in [(0.,.0002),(1.,.0003),(.5,.001)]:
            mm,fitstats=fit.step(src,target,factor*shift,reg)
            zz,Ja=mk.warp(q,mm/mat.DEN);a,J0,_=u.registered(zz);a=a@L.T
            pp=pole(raw,a,Ja@J0@a[:,1:3],reference(q),rad,.009)
            if s.t in (0.,1.):pp[:]=0
            pair.append(mm);pv.append(pp);stat.append(fitstats)
        clocks.append(pair);poles.append(pv);match.append(stat)
    outer=np.array(outer);clocks=np.array(clocks);poles=np.array(poles)
    # Identity chart keeps the original material endpoints and gives a direct comparison with the saved parent.
    zero=np.zeros_like(outer);mc=np.zeros_like(clocks[:,0]);pc=np.zeros_like(poles[:,0])
    cases=[(zero,mc,pc),(outer,mc,pc)];ids=['true original','new affine periods']
    for j in range(3):
        for z,h in ((1.,0.),(1.,1.),(.75,.5),(.5,1.),(.25,.5)):
            m=np.rint(z*clocks[:,j]).astype(np.int64);pp=np.rint(h*poles[:,j]).astype(np.int64)
            cases.append((outer,m,pp));ids.append([j,z,h])
    cert=[cost_bounds(T,C,W,coeff,bank,ep,oldrow,ep0,l,p) for l,m,p in cases]
    jac=[mk.certify(m) for l,m,p in cases]
    ok=[i for i in range(len(cases)) if cert[i] and cert[i]['valid'] and min(jac[i])>0]
    np.savez_compressed(o/PAR,world_affine=[v[0] for v in cases],material_fields=[v[1] for v in cases],world_poles=[v[2] for v in cases],
        clock=nodes,world_den=DEN,material_den=mat.DEN,source=ID,old_jet=selected,labels=mk.q,material_shape=mk.shape)
    S=dict(finished=False,parent=ID,source_zip=ZIP,old_jet=selected,programs=ids,proof=cert,material_jacobian=jac,
           harmonic_inverse_fits=np.max(match,axis=0).tolist(),choice=None)
    fs=(53,59);qs=np.vstack((grid(65,71,.415).reshape(-1,2),q,mk.q))
    ax=2*np.pi*(np.arange(9)+.133)/9;ring=np.column_stack((np.cos(ax),np.sin(ax)))
    qs=np.vstack((qs,*((x+mk.h*radial*ring)%1 for x in mk.q for radial in (.22,.45,.68,.91))))
    fine=np.unique(np.r_[T,nodes,(nodes[1:]+nodes[:-1])/2,(np.arange(81)+.414)/81]);Wh=np.linalg.inv(np.linalg.cholesky(reference(qs)))
    maxima=np.zeros((len(cases),10));S['grid']=[len(fine),len(qs),*fs]
    for it,(s,b) in enumerate(old.frames(fam,controls,T,C,fine,fs)):
        u=Actual(s,b,ci,reference,clock,mk0,M,W,fs,kn,bank,coeff)
        memo={};measures={};regs={};vals=np.zeros((len(cases),10))
        for ix in ok:
            l,mm,pp=cases[ix]
            la,pv,mm0=[stage.joint.interp(s.t,nodes,x)/de for x,de in [(l,DEN),(pp,DEN),(mm,mat.DEN)]]
            lk=la.tobytes();pk=(lk,pv.tobytes());ck=mm0.tobytes()
            if lk not in memo:memo[lk]=calibrated(u,la)
            L,Z=memo[lk]
            if pk not in measures:
                z=transform(Z,pv);J,N,G,k,_=data(z);scale=np.sqrt(s.ref[1]/J.mean());laws=op.moments_and_loads(z,fs,False)[0]
                geom=np.r_[rad*abs(k).max()/scale,rad*op.extrema(z[:,0],N,k).max(0)/scale]
                measures[pk]=(scale,geom,laws)
            if ck not in regs:
                x,Ja=mk.warp(qs,mm0);a,J0,_=u.registered(x);regs[ck]=(a,Ja@J0)
            scale,geom,laws=measures[pk];a,K=regs[ck]
            y=transform(a@L.T,pv)[:,1:3];V=Wh@(K@y)*scale;ev=np.linalg.eigvalsh(V@V.swapaxes(1,2))
            vals[ix]=np.r_[1-ev[:,0].min(),ev[:,1].max()-1,geom,laws]
        if it==0:start=vals[:,5:].copy()
        maxima[:,:5]=np.maximum(maxima[:,:5],vals[:,:5]);maxima[:,5:]=np.maximum(maxima[:,5:],abs(vals[:,5:]-start))
        if (it+1)%12==0:S.update(priced=it+1,maxima=maxima.tolist());(o/OUT).write_text(json.dumps(S))
    valid=[i for i in ok if i and max(maxima[i,2:5])<1 and max(maxima[i,:2])<max(maxima[0,:2])-1e-9]
    sel=min(valid,key=lambda i:max(maxima[i,:2]),default=None);best=min(ok,key=lambda i:max(maxima[i,:2]))
    S.update(finished=True,choice=sel,feasible=valid,best_tensor=best,maxima=maxima.tolist(),endpoint_errors=abs(vals[:,5:]-start).tolist())
    (o/OUT).write_text(json.dumps(S))
    print('continuous anchored harmonic transfer of the two-period corrected physical jet world',selected,S['grid'],'base',maxima[0].tolist(),
          'chosen',sel,None if sel is None else [ids[sel],maxima[sel].tolist(),cert[sel],jac[sel]],'best',best,ids[best],maxima[best].tolist(),flush=True)


if __name__=='__main__':main()
