"""Repair physical focal and remote contact deficits on the actual equal-area movie.

A compact ambient displacement has two independent coefficients at each
contact. One moves the surface and the other changes the normal second
derivative while keeping the center and the differential fixed. Scalars
normalizing area are recomputed for the whole perturbed surface.
"""
from fractions import Fraction
from pathlib import Path
import json
import time
import numpy as np
from flint import ctx
from scipy.optimize import linprog, minimize
from scipy.spatial import cKDTree
import r940_change_the_continuously_thick_torus_by_local_world_maps_under_both_harmonic_periods_prescribed_area_density_and_real_focal_contacts as base

RADIUS = .94865
VALUE_WIDTH = 1.8
CURVATURE_WIDTH = 1.30
NCENTER = 19

def raw_field(world, repair, parent, t, points):
    W,E=base.sampler(world,repair,t,points)
    x=np.array([np.interp(float(t),parent['time'],c) for c in parent['coef'].T])
    return W+np.einsum('pijk,k->pij',E,x)

def physical_columns(W,center,normal):
    """Cartesian field, Jacobian and Hessian contracted with all six surface jets."""
    cols=[]
    for p,n in zip(center,normal):
        d=W[:,0]-p
        dT=np.einsum('pi,pji->pj',d,W[:,1:3])
        tangent=d-(d@n)[:,None]*n
        linear=np.einsum('pi,pji->pj',tangent,W[:,1:3])
        quadratic=np.einsum('pi,pi->p',tangent,tangent)/2
        for width,use_q in ((VALUE_WIDTH,False),(CURVATURE_WIDTH,True)):
            iv=width**-2
            z=np.maximum(0.,1-iv*np.einsum('pi,pi->p',d,d))
            b=z**5
            db=-10*iv*z[:,None]**4*dT
            val=np.zeros(W.shape[:2])
            val[:,0]=b
            val[:,1:3]=db
            if use_q:
                val[:,0]*=quadratic
                val[:,1:3]=db*quadratic[:,None]+b[:,None]*linear
            for a,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
                t0,t1=W[:,1+i],W[:,1+j]
                tt=np.einsum('pi,pi->p',t0,t1)
                d2b=80*iv**2*z**3*dT[:,i]*dT[:,j]-10*iv*z**4*(tt+np.einsum('pi,pi->p',d,W[:,a]))
                if use_q:
                    dq=tt-(t0@n)*(t1@n)+np.einsum('pi,pi->p',tangent,W[:,a])
                    val[:,a]=d2b*quadratic+db[:,i]*linear[:,j]+db[:,j]*linear[:,i]+b*dq
                else:
                    val[:,a]=d2b
            cols.append(val[:,:,None]*n)
    return np.stack(cols,axis=-1)

def corner_pairs(W, params, keep):
    """Separate remote pairs in physical space and retain distinct contacts."""
    # Pair search is diagnostic, so preserve the sampling at which it is taken.
    X=W[:,0];N=base.contacts(W)
    pairs=cKDTree(X).query_pairs(2.30,output_type='ndarray')
    worst=[]
    for start in range(0,len(pairs),32768):
        a,b=pairs[start:start+32768].T
        skip=np.linalg.norm((params[a]-params[b]+.5)%1-.5,axis=1)>.105
        a=a[skip];b=b[skip]
        if not len(a):continue
        d=X[a]-X[b];s=np.einsum('pi,pi->p',d,d)
        x=np.einsum('pi,pi->p',d,N[a]);y=np.einsum('pi,pi->p',d,N[b])
        v=x+y;nn=np.sum((N[a]-N[b])**2,axis=1)
        div=np.maximum.reduce((2*np.abs(x),2*np.abs(y),abs(v)+np.sqrt(v*v+s*nn)))
        rad=s/np.maximum(div,1.e-18)
        ix=np.argsort(rad)[:min(400,len(rad))]
        worst.extend((rad[i],a[i],b[i]) for i in ix)
    worst.sort()
    if not worst:raise ArithmeticError('empty independent contact cloud')
    out=[];pos=[]
    for rad,a,b in worst:
        mid=(X[a]+X[b])/2
        if len(pos) and np.min(np.linalg.norm(np.asarray(pos)-mid,axis=1))<.20:continue
        out.append((float(rad),int(a),int(b)));pos.append(mid)
        if len(out)==keep:break
    return out

def distinct(idx,points,separation,limit):
    ans=[]
    for i in idx:
        if ans and np.min(np.linalg.norm(points[ans]-points[i],axis=1))<separation:continue
        ans.append(int(i))
        if len(ans)==limit:break
    return ans

def normed(raw,A0):
    return raw*np.sqrt(A0/np.linalg.norm(np.cross(raw[:,1],raw[:,2]),axis=1).mean())

def diameter_guards(W,labels,first):
    if labels is None:return np.empty(0)
    pair=np.linalg.norm(W[labels[0],0]-W[labels[1],0])
    diam=np.linalg.norm(W[labels[2],0]-W[labels[3],0])
    return np.array([pair-first-.6*9.4835-.001,diam-9.4835-.03])

def summary(W,p,rows):
    bad=corner_pairs(W[rows],p[rows],12)
    return float(1/base.scalar(W).max()),bad[0][0]

def variation_bound(coef):
    # 2.081 exceeds max 10 sqrt(z)(1-z)^4. 0.387 bounds
    # max sqrt(z)(1-z)^5 + max 5 z^(3/2)(1-z)^4 from separate maxima.
    return 2.081/VALUE_WIDTH*np.sum(abs(coef[::2]))+.387*CURVATURE_WIDTH*np.sum(abs(coef[1::2]))

def repair_step(baseW,columns,x,points,area0,search,labels,initial_chord):
    # The last four rows, where present, are exact registered selection labels;
    # they never add weight to the area quadrature.
    n=len(points);flat=columns.reshape(-1,len(x))
    def state(z):
        Z=baseW+(flat@z).reshape(baseW.shape)
        J=np.linalg.norm(np.cross(Z[:n,1],Z[:n,2]),axis=1)
        return Z*np.sqrt(area0/J.mean())
    W=state(x)
    ks=base.scalar(W[:n])
    top=distinct(np.argsort(-ks),W[:n,0],.21,100)
    pairs=corner_pairs(W[search],points[search],42)
    a=search[np.array([q[1] for q in pairs])]
    b=search[np.array([q[2] for q in pairs])]
    # A sign loss on either ordinary sphere or the opposite-side pair contributes.
    def values(field):
        return np.r_[1/RADIUS-base.scalar(field[top]),
                     base.pair_vals(field,a,b)-RADIUS,diameter_guards(field,labels,initial_chord)]
    g=values(W)
    old=max(0.,float(-g.min()))
    if old<=2e-6:return x,[old,old,0.,0.]
    # Restrict evaluation to active material rows while differentiating
    # area using the entire physically registered quadrature.
    raw=baseW+(flat@x).reshape(baseW.shape)
    T=raw[:n,1:3];rawN=np.cross(T[:,0],T[:,1]);J=np.linalg.norm(rawN,axis=1);N=rawN/J[:,None]
    scale=np.sqrt(area0/J.mean());grp=np.unique(np.r_[top,a,b,([] if labels is None else labels)]).astype(int)
    ix=np.searchsorted(grp,top);ia=np.searchsorted(grp,a);ib=np.searchsorted(grp,b)
    lm=None if labels is None else np.searchsorted(grp,labels)
    def localvals(v):
        return np.r_[1/RADIUS-base.scalar(v[ix]),base.pair_vals(v,ia,ib)-RADIUS,diameter_guards(v,lm,initial_chord)]
    jac=[];eps=9e-7
    for k in range(len(x)):
        col=columns[:n,:,:,k]
        dn=np.cross(col[:,1],T[:,1])+np.cross(T[:,0],col[:,2])
        dA=np.einsum('pi,pi->p',N,dn).mean()
        dW=scale*(columns[grp,:,:,k]-raw[grp]*dA/(2*J.mean()))
        jac.append((localvals(W[grp]+eps*dW)-localvals(W[grp]-eps*dW))/(2*eps))
    jac=np.asarray(jac).T
    limit=np.tile([.018,.036],len(x)//2)
    A=np.column_stack((-jac,-np.ones(len(g))));limits=[(-v,v) for v in limit]+[(0.,None)]
    cone=linprog(np.r_[np.zeros(len(x)),1.],A_ub=A,b_ub=g-.00010,bounds=limits,method='highs')
    if not cone.success:return x,[old,old,0.,0.]
    # A strict convex second stage prevents an unconstrained LP face change.
    slack=cone.x[-1]+max(2e-6,.025*max(0.,old-cone.x[-1]))
    def loss(v):return .5*np.sum((v/limit)**2)
    best=minimize(loss,cone.x[:-1],jac=lambda v:v/(limit*limit),bounds=limits[:-1],
                  constraints=[dict(type='ineq',fun=lambda v:g+jac@v+slack-.00010,jac=lambda v:jac)],
                  method='SLSQP',options=dict(maxiter=160,ftol=1e-12))
    direction=best.x if best.success else cone.x[:-1]
    for alpha in (1.,.5,.25,.125,.0625):
        z=x+alpha*direction
        if variation_bound(z)>.78:continue
        v=state(z);gg=values(v)
        # Include all sampled focal stations and newly active remote pairs,
        # not just the sites selected in the finite linear model.
        rr=corner_pairs(v[search],points[search],1)[0][0]
        now=max(0.,float(-gg.min()),float(base.scalar(v[:n]).max()-1/RADIUS),RADIUS-rr)
        if now < old-1e-8:return z,[old,now,alpha,float(cone.x[-1])]
    return x,[old,old,0.,float(cone.x[-1])]

def main():
    tic=time.monotonic();ctx.prec=120
    world=base.h.first.driver.World()
    repair=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    parent=np.load(next(Path('new-physical').rglob('local-equal-area-world-torus-with-two-period-and-unfiltered-harmonic-moment-controls.npz')))
    fit=base.h.grid(153,79,(.491,.729))
    # Use a regular grid at a second offset and two new intermediate times per knot pair.
    held=base.h.grid(191,101,(.137,.381));look=np.arange(len(fit))[::4];indep=np.arange(len(held))[::5]
    report=json.loads(next(Path('genuine-repair').rglob('actual-focal-repair-and-both-time-endpoint-witnesses.json')).read_text())
    farlabels=report['independent']['sampled_diameter_labels'][-1]
    paths=[]
    for k in (0,1):
        atlas=base.h.first.driver.film.atlas;film=world.m.film
        exact=[base.h.registered.ep.chart(film.charts[0],v,atlas.UNIT) for v in [(Fraction(3,8),Fraction(1,4)),(Fraction(7,8),Fraction(1,4))]]
        ph=atlas.inverse(film.chart(float(k)),np.asarray(exact,float)+film.shifts[32*k])[0]
        paths.append(np.vstack((ph,farlabels)))
    cs=[];ns=[];params=[];coeff=[];history=[];initial_chord=None
    for k in range(17):
        t=Fraction(k,16)
        labels=np.arange(len(fit),len(fit)+4) if k==16 else None
        ph=np.vstack((fit,paths[k//16])) if k in (0,16) else fit
        raw=raw_field(world,repair,parent,t,ph)
        if not k:
            area0=np.linalg.norm(np.cross(raw[:len(fit),1],raw[:len(fit),2]),axis=1).mean()
            initial_chord=np.linalg.norm(raw[-4,0]-raw[-3,0])
        curv=base.scalar(raw[:len(fit)]);altern=[]
        near=corner_pairs(raw[look],fit[look],16)
        a=distinct(np.argsort(-curv),raw[:len(fit),0],.55,NCENTER)
        for i in range(max(len(a),len(near))):
            if i<len(a):altern.append(a[i])
            if i<len(near):altern.extend([look[near[i][1]],look[near[i][2]]])
        active=distinct(altern+np.argsort(-curv).tolist(),raw[:len(fit),0],.50,NCENTER)
        centers=raw[active,0];normals=base.contacts(raw[active]);col=physical_columns(raw,centers,normals)
        x=np.zeros(2*len(active));hist=[]
        for step in range(7 if k else 0):
            x,row=repair_step(raw,col,x,fit,area0,look,labels,initial_chord);hist.append(row)
            if row[2]==0:break
        cs.append(centers);ns.append(normals);params.append(fit[active]);coeff.append(x)
        history.append(hist);print('RESTORED ACTUAL PHASE',k,hist,'LIP',variation_bound(x),flush=True)
    cs=np.asarray(cs);ns=np.asarray(ns);coeff=np.asarray(coeff)
    np.savez_compressed('actual-prescribed-area-physical-contact-repair.npz',centers=cs,normals=ns,source_labels=params,coef=coeff,knots=np.arange(17)/16,width=[VALUE_WIDTH,CURVATURE_WIDTH])
    heldrows=[];endpoints=[];L=base.primitives(held,44,26);ref=None
    for j in range(49):
        t=Fraction(j,48);end=j in (0,48)
        pts=np.vstack((held,paths[j//48])) if end else held
        raw=raw_field(world,repair,parent,t,pts);z=raw.copy();lo=min(j//3,15);f=float(t*16-lo)
        for k,a in [(lo,1-f),(lo+1,f)]:
            if a and np.any(coeff[k]):
                z+=a*np.einsum('pijk,k->pij',physical_columns(raw,cs[k],ns[k]),coeff[k])
        n=len(held);det=np.linalg.norm(np.cross(z[:n,1],z[:n,2]),axis=1).mean()
        if j==0:area_held=det
        F=z*np.sqrt(area_held/det)
        if end:endpoints.append([float(np.linalg.norm(F[-4,0]-F[-3,0])),float(np.linalg.norm(F[-2,0]-F[-1,0]))])
        fr,rr=summary(F[:n],held,indep)
        # Keep the input's marked period and density diagnostics also on
        # the newly inserted times, without solving a new density target.
        empty=np.zeros((n,6,3,0))
        v,_,_,_,g,_=base.price(held,L,z[:n],empty,np.empty(0),ref)
        if ref is None:ref=g;v0=v
        row=dict(t=float(t),focal=fr,remote=rr,period=float(np.linalg.norm(v[:2]-v0[:2])),characters=float(np.linalg.norm(v[2:]-v0[2:])),area_raw=float(det))
        heldrows.append(row);print('INDEPENDENT PHYSICAL WITNESS',row,flush=True)
    result=dict(steps=sum(1 for group in history for row in group if row[2]),times=len(heldrows),nodes=len(held),
                contact=min(heldrows,key=lambda r:r['focal']),remote=min(heldrows,key=lambda r:r['remote']),
                max_global_derivative=max(map(variation_bound,coeff)),marked=(endpoints[-1][0]-endpoints[0][0])/2,
                unmarked=(endpoints[-1][1]-9.4835)/2,period=max(r['period'] for r in heldrows),characters=max(r['characters'] for r in heldrows),seconds=time.monotonic()-tic)
    Path('full-held-repair-of-the-equal-area-closed-torus.json').write_text(json.dumps(dict(summary=result,history=history,held=heldrows,endpoints=endpoints)))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
