"""Use a trace-free Korn solve for all 48 actual world columns before accepting complete shape and material changes."""
import json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.linalg import qr
from scipy.optimize import linprog
import r940_fit_the_actual_full_spherical_metric_ratio_by_inverting_the_transported_signed_gauss_density as green
geo,joint,prev,pair,last,actual=green.geo,green.joint,green.prev,green.pair,green.last,green.actual
col=lambda m:m.swapaxes(-1,-2)

def basis(order):
    samples=joint.sphere(2)[0];a=[];d=[];kind=[]
    for l in range(1,order+1):
        pol=Legendre.basis(l)
        ids=qr(pol(samples@samples.T),pivoting=True,mode='economic')[2][:2*l+1]
        for q in samples[ids]:
            for t in (0,1):a.append(q);d.append(l);kind.append(t)
    return np.array(a),np.array(d),np.array(kind)

def vf(n,J,a,l,t):
    x=n@a;P=Legendre.basis(int(l));d=P.deriv()(x);dd=P.deriv(2)(x);u=a[None,:]-x[:,None]*n;z=a@J
    V=d[:,None]*u
    D=dd[:,None,None]*u[:,:,None]*z[:,None,:]-d[:,None,None]*(x[:,None,None]*J+n[:,:,None]*z[:,None,:])
    if t:
        D=np.stack([np.cross(J[:,:,i],V)+np.cross(n,D[:,:,i]) for i in range(J.shape[2])],axis=2);V=-np.cross(n,V);D=-D
    return V,D

def map_one(n,J,a,l,t,coef):
    if abs(coef)<1e-13:return n,J
    P=Legendre.basis(int(l));p=P.deriv();dp=P.deriv(2)
    # For the meridian map, 1+(1-z²)coef P''(z)>0 follows from the Legendre differential equation.
    count=1 if t else max(1,int(np.ceil(2*abs(coef)*l*(l+1)/.65)))
    alpha=coef/count
    for _ in range(count):
        z=n@a;b=alpha*p(z);db=alpha*dp(z);q=a@J
        if t:
            co=np.cos(b);si=np.sin(b);y=co[:,None]*n+si[:,None]*np.cross(a,n)+((1-co)*z)[:,None]*a
            D=np.stack([co[:,None]*J[:,:,i]+si[:,None]*np.cross(a,J[:,:,i])+((1-co)*q[:,i])[:,None]*a for i in range(J.shape[2])],axis=2)
            J=D+np.cross(a,y)[:,:,None]*db[:,None,None]*q[:,None,:];n=y
        else:
            co=np.cosh(b);si=np.sinh(b);den=co+z*si;num=(co-1)*z+si
            y=(n+num[:,None]*a)/den[:,None]
            dden=si+(si+z*co)*db;dnum=co-1+(z*si+co)*db
            J=(J+(dnum[:,None]*a-dden[:,None]*y)[:,:,None]*q[:,None,:])/den[:,None,None];n=y
    return n,J

def enact(n,J,axes,levels,kinds,steps,factor=1.):
    if abs(factor)<1e-12:return n,J
    for row in steps:
        for i in np.flatnonzero(abs(row)>1e-12):n,J=map_one(n,J,axes[i],levels[i],kinds[i],factor*row[i])
    return n,J

def ambient(sc,p):
    E=joint.local_frame(p);return E@sc.metric(p)[0]@col(E)

def solve_shape(sc,p,J,L,weights,x0,bank,m,guard,rho,goal,end,need_check):
    A,l,t=bank;D=J@col(L);E=joint.local_frame(p);B=col(E)@D
    H,Y,DY,S,F=sc.metric(p,True);G=E@H@col(E);full=col(B)@H@B
    shape=np.einsum('nia,nkij,njb->nkab',B,S,B);e,Q=np.linalg.eigh(full)
    rr=np.log(e);L1=np.linalg.inv(np.linalg.cholesky(full));tar=L1@(np.eye(2)-full)@col(L1)
    unit=lambda a:a/np.linalg.norm(a,axis=1)[:,None]
    eps=1.6e-5;dG=[]
    for v in (E[:,:,0],E[:,:,1]):dG.append((ambient(sc,unit(p+eps*v))-ambient(sc,unit(p-eps*v)))/(2*eps))
    mt=[];vp=[];dy=[]
    for ax,d,k in zip(A,l,t):
        v,j=vf(p,D,ax,d,k);z=col(D)@G@j
        tensor=z+col(z)+sum(np.einsum('ni,ni->n',E[:,:,i],v)[:,None,None]*(col(D)@dG[i]@D) for i in (0,1))
        mt.append(tensor);vp.append(v);dy.append(np.einsum('nij,njk,nk->ni',DY,col(E),v))
    mt=np.stack(mt,axis=1);vp=np.stack(vp,axis=1);dy=np.stack(dy,axis=1)
    def shear(tensors):
        return np.stack([.5*(tensors[...,0,0]-tensors[...,1,1]),tensors[...,0,1]],axis=-1)
    C=L1[:,None]@mt@col(L1[:,None]);T=L1[:,None]@shape@col(L1[:,None]);dim=len(l);N=len(p);K=shape.shape[1]
    weights0=(1+np.max(abs(rr),axis=1))**2
    P=(weights0[:,None,None]*shear(C)).transpose(0,2,1).reshape(-1,dim)
    X=np.concatenate((shear(tar)[:,None],-shear(T)),axis=1)
    right=(weights0[:,None,None]*X).transpose(0,2,1).reshape(2*N,-1);norm=np.maximum(.1,np.linalg.norm(P,axis=0))
    U,s,V=np.linalg.svd(P/norm,full_matrices=False);cut=max(0,len(s)-6);keep=np.where(s[:cut]>s[0]*1e-8)[0]
    coeff=(V[keep].T@((U[:,keep].T@right)/s[keep,None]))/norm[:,None];ker=V[-6:].T/norm[:,None]
    mag=np.linalg.norm(np.einsum('nmi,mk->nki',vp,ker),axis=2).max(axis=0);ker/=np.maximum(mag,1e-10)
    W=np.c_[coeff,ker];ns=W.shape[1]
    DS=np.einsum('nmij,ma->naij',mt,W);DS[:,1:K+1]+=shape
    deriv=np.einsum('nij,naik,nkj->nja',Q,DS,Q)/e[:,:,None]
    signed,loads=prev.marked(x0,Y,weights)
    dY=np.einsum('nmi,mj->nji',dy,W);dY[:,1:K+1]+=F
    dmark=np.einsum('sni,nai->sa',np.asarray(loads),dY);H0=actual.guards(sc,m.tab(guard),rho)
    ix=np.unique(np.argpartition(H0,25,axis=0)[:25].ravel());g,jg=actual.guards(sc,m.tab(guard[ix]),rho,True)
    DG=np.zeros((g.size,ns));DG[:,1:K+1]=jg.reshape(-1,K)
    speed=np.einsum('nmi,mk->nik',vp,W).reshape(-1,ns)
    reps=deriv.reshape(-1,ns);rv=rr.ravel()
    def block(x,y,sl):
        ex=np.zeros((len(x),3));ex[:,sl]=-1
        return np.c_[x,ex],y
    rows=[block(reps,-rv,0),block(-reps,rv,0),block(-DG,g.ravel(),1)]
    if end:rows.append(block(-dmark,signed-goal,2))
    rows+=[(np.c_[speed,np.zeros((len(speed),3))],np.full(len(speed),.06)),(np.c_[-speed,np.zeros((len(speed),3))],np.full(len(speed),.06))]
    rows+=[(np.c_[W,np.zeros((dim,3))],.28/(l*(l+1))),(np.c_[-W,np.zeros((dim,3))],.28/(l*(l+1)))]
    sol=linprog(np.r_[np.zeros(ns),1,170.,110.],A_ub=np.vstack([x[0] for x in rows]),b_ub=np.concatenate([x[1] for x in rows]),bounds=[(0,.9)]+[(-.003,.003)]*K+[(-.12,.12)]*6+[(0,None)]*3,method='highs')
    if not sol.success:return None
    h=sol.x[:ns];cw=W@h;cs=h[1:K+1];newmark=lambda v:prev.marked(x0,v,weights)[0]
    quality=lambda peak,g,w:peak+170*max(0.,-g.min())+(110*max(0.,goal-w.min()) if end else 0.)
    before=quality(max(abs(rv)),H0,signed)
    if need_check:
        a=1e-5;z1=sc.c.copy();z2=sc.c.copy();z1[1:]+=a*cs;z2[1:]-=a*cs
        vals=[]
        for cc,sgn in ((z1,1.),(z2,-1.)):
            temp=m.make(cc);x,jt=enact(p,J,*bank,[cw],a*sgn);G0,X,_=temp.metric(x);b=col(joint.local_frame(x))@jt@col(L)
            vals.append(col(b)@G0@b)
        err=np.max(abs((vals[0]-vals[1])/(2*a)-np.einsum('naij,a->nij',DS,h)))
        print('FULL PHYSICAL KORN SCHUR DIFFERENTIAL',err,'kept',len(keep),'six singular values',s[-6:],'initial shear and irreducible ratios',np.linalg.norm(right[:,0]),np.linalg.norm(P@coeff[:,0]-right[:,0]),flush=True)
        assert err<.004
    for scale in .5**np.arange(10):
        cc=sc.c.copy();cc[1:]+=scale*cs
        try:temp=m.make(cc)
        except (ValueError,AssertionError):continue
        x,jt=enact(p,J,*bank,[cw],scale);HH,YY,_=temp.metric(x);b=col(joint.local_frame(x))@jt@col(L)
        ev=np.linalg.eigvalsh(col(b)@HH@b);peak=np.max(abs(np.log(ev)));wg=newmark(YY);gg=actual.guards(temp,m.tab(guard),rho)
        if gg.min()<min(0.,H0.min())-1e-4:continue
        if end and wg.min()<min(goal,signed.min())-1e-7:continue
        if quality(peak,gg,wg)<before-3e-6:
            return temp,x,jt,scale*cw,[scale,peak,ev.min(),ev.max(),gg.min(),*wg,sol.x[-3],np.linalg.norm(P@coeff[:,0]-right[:,0])/max(1e-12,np.linalg.norm(right[:,0]))]
    return None

def main():
    q=json.loads(Path(sys.argv[1]).read_text());rt=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda s:np.load(next(rt.rglob(s)))
    path=get('actual-time-dependent-physical-coefficient-bridge.npz');parent=get('whole-time-spherical-shapes-with-physical-area-moment-directions.npz')
    gold=get('transported-signed-curvature-green-physical-motion.npz');conn=get('connected-physical-amplitudes-before-and-after-the-signed-curvature-update.npz')
    endraw=get('actual-signed-potential-and-metric-on-the-reconstructed-spherical-motion.npz');route=get('whole-sphere-motion-along-the-geometrically-connected-physical-level-set.npz')['records']
    par=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    old=get('complete-sampled-physical-bridge-and-new-material-layers.npz');end=get('new-terminal-physical-sphere-and-registered-clock.npz')
    axes=get('analytic-reciprocal-sphere-6-0.npz')['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*z+1 for z in range(6)])))
    donor=path['donor'];target=float(path['target']);ref=path['reference'];delta=float(path['delta']);ang,w=joint.quad(q['quad']);tab=m.tab(ang)
    m.make=lambda c:prev.Section(m,prev.fit_mass(c,donor,tab,w,target)[0],delta,tab,w,donor,ref)
    kn=gold['stations'];newstates=[];dc=[];history=[];bank=basis(q['degree']);guard=joint.sphere(q['guard'])[0]
    def param(s):
        t,a,b=[np.interp(s,route[:,0],route[:,j]) for j in (1,2,6)];i=min(len(kn)-2,max(0,np.searchsorted(kn,s,'right')-1));h=(s-kn[i])/(kn[i+1]-kn[i])
        prevA=np.interp(s,conn['parent_times'],conn['parent_amplitudes']);postA=np.interp(s,conn['new_times'],conn['new_amplitudes'])
        c=(1-a)*last.mix(t,path['base'])+a*(last.mix(t,path['old'])+last.late(t)*path['end_correction'])+b*donor
        for wt,ss in ((prevA,parent),(postA,gold)):c+=wt*((1-h)*ss['corrections'][i]+h*ss['corrections'][i+1])
        return t,i,h,prevA,postA,c
    def maps(n,t,i,h,pa,ga):
        p,J=pair.maps(par,cur,bal,n,t);j=min(31,int(t*32));s=t*32-j
        p,J=joint.fixed_layers(p,J,old['centers'],old['layer_'+str(j)],1-s);p,J=joint.fixed_layers(p,J,old['centers'],old['layer_'+str(j+1)],s)
        p,J=joint.fixed_layers(p,J,end['centers'],end['steps'],last.late(t))
        for amplitude,ss in ((pa,parent),(ga,gold)):
            for k,ra in ((i,1-h),(i+1,h)):p,J=joint.fixed_layers(p,J,ss['centers'],ss['layer_'+str(k)],amplitude*ra)
        return p,J
    ids=np.flatnonzero(endraw['weights'].max(axis=0)>1e-9);nw=joint.sphere(q['work'])[0];n=np.vstack((nw,endraw['material'][ids]));weights=np.zeros((2,len(n)));weights[:,-len(ids):]=endraw['weights'][:,ids];weights/=weights.sum(axis=1)[:,None]
    initial=m.make(param(0)[-1]);G,x0,_=initial.metric(n);L=np.linalg.inv(np.linalg.cholesky(G));D0=actual.diameter(m,initial.c,ang)[0]*initial.s+2*initial.d
    rho=.1*D0+q['reserve'];macro=.3*D0+q['mark_pad'];checked=False
    for ci,s in enumerate(kn):
        t,i,h,pa,ga,c=param(s);p,J=maps(n,t,i,h,pa,ga);sc=m.make(c);base=sc.c.copy();steps=[];rec=[]
        for it in range(0 if s<1e-7 else q['steps']):
            ret=solve_shape(sc,p,J,L,weights,x0,bank,m,guard,rho,macro,s>1-1e-8,not checked);checked=True
            if ret is None:break
            sc,p,J,st,row=ret;steps.append(st);rec.append(row)
        dc.append(sc.c-base);newstates.append(np.asarray(steps).reshape(-1,len(bank[0])));history.append(rec)
        print('ACCEPTED KORN-CONDENSED WORLD AND MATERIAL STEPS',s,len(steps),rec[-1:] if rec else [],flush=True)
        np.savez_compressed(out/'korn-condensed-physical-section-{:02d}.npz'.format(ci),coeff=sc.c,steps=newstates[-1],history=rec)
    Q=last.RawGeometry(axes,ang);RG=last.RawGeometry(axes,guard);tracker=green.ConnectedCorrection(Q.B,RG.B,w,donor,target,ref,delta)
    def fields(s):
        t,i,h,pa,ga,c=param(s);return c,(1-h)*dc[i]+h*dc[i+1]
    time,am,rad,sel=tracker.schedule(np.unique(np.r_[conn['new_times'],kn]),fields,D0,q['amplitudes'])
    np.savez_compressed(out/'complete-korn-condensed-sphere-position-and-integrated-material-registration.npz',axes=bank[0],degrees=bank[1],kinds=bank[2],stations=kn,corrections=dc,clock=time,amplitudes=am,radii=rad,selected=sel,**{'layers_'+str(i):u for i,u in enumerate(newstates)})
    nn=joint.sphere(q['test'])[0];g0,X0,_=initial.metric(nn);L=np.linalg.inv(np.linalg.cholesky(g0));geom=last.RawGeometry(axes,joint.sphere(q['guard']+1)[0]);measured=[]
    ts=np.unique(np.r_[np.linspace(0,1,q['times']),kn,time[::8],time[np.flatnonzero(np.diff(am)!=0)]])
    for s in ts:
        t,i,h,pa,ga,c=param(s);lam=np.interp(s,time,am);sc=m.make(c+lam*((1-h)*dc[i]+h*dc[i+1]));p,J=maps(nn,t,i,h,pa,ga)
        for k,ra in ((i,1-h),(i+1,h)):p,J=enact(p,J,*bank,newstates[k],lam*ra)
        H,Y,_=sc.metric(p);B=col(joint.local_frame(p))@J@col(L);ev=np.linalg.eigvalsh(col(B)@H@B)
        measured.append([s,t,ev.min(),ev.max(),*geom.budget(sc)])
    W,marks=actual.measures(X0,Y,240);a=np.array(measured)
    print('RECONSTRUCTED FULL KORN-WORLD SPHERICAL MOTION',len(measured),sum(map(len,newstates)),a[:,2].min(),a[:,3].max(),a[:,4:].min(axis=0),D0,marks,flush=True)
    np.savez_compressed(out/'metric-signed-radii-and-material-witnesses-of-the-korn-sphere.npz',validation=a,material=nn,weights=W)
if __name__=='__main__':main()
