"""Recover a radial rotation, translation and angular phase from each attained three-dimensional latitude."""
from pathlib import Path
import json
from itertools import product
import numpy as np
from scipy.spatial.transform import Rotation

def skew(v):
    M=np.zeros((*v.shape[:-1],3,3))
    for i in range(3):
        j=(i+1)%3;k=(i+2)%3;M[...,k,j]=v[...,i];M[...,j,k]=-v[...,i]
    return M

def periodic(grid,values,at):
    turns=np.floor(at);at=at-turns
    if values.ndim==1:return np.interp(at,grid,values)
    return np.stack([np.interp(at,grid,v) for v in values.T],axis=1)

def normalized(z):
    x,y,v=z[:,0],z[:,1],z[:,2];m=len(z);u=np.arange(m+1)/m
    speed=np.linalg.norm(v,axis=1);sp_y=(v*z[:,4]).sum(1)/speed
    def primitive(f):return np.r_[0.,np.cumsum((f+np.roll(f,-1))/(2*m))]
    L=primitive(speed);Ly=primitive(sp_y);length=L[-1];rate=Ly[-1]/length
    S=L/length;Sy=(Ly-S*Ly[-1])/length
    center=x.mean(0);cy=y.mean(0)
    def sample(a):return periodic(S,np.concatenate((a,a[:1])),u[:-1])
    X=sample(x-center);V=sample(v*length/speed[:,None])
    A=sample(y-cy-v*(Sy[:-1]*length/speed)[:,None])
    return dict(S=S,X=X,V=V,A=A,center=center,cy=cy,length=length,rate=rate)

def make_connection(rows,ref,y,penalty):
    # Body-frame velocities determine the physical pose only after the cross-metric equation.
    beta=0.;T=np.eye(3);D=np.zeros(3);result=[];diagnostics=[]
    n=len(rows[0]['X']);unit=np.arange(n+1)/n
    for j,(now,ini) in enumerate(zip(rows,ref)):
        L=ini['length'];length=now['length'];scale=L/length
        X=scale*now['X'];V=scale*now['V'];A=scale*now['A']+(ini['rate']-now['rate'])*X
        S=ini['S'][:-1]+beta
        lift=np.floor(S)+np.interp(S-np.floor(S),now['S'],unit)
        q=Rotation.from_matrix(T).as_quat()
        if j and q@result[-1][4:8]<0:q=-q
        result.append(np.r_[np.log(scale),now['center'],q,D,lift-unit[:-1]])
        if j==len(y)-1:break
        # Use a bounded radial support for the velocity. No singular polar velocity is integrated.
        def smooth(x):
            x=np.clip(x,0.,1.);return x**3*(10-15*x+6*x*x)
        gate=smooth((y[j]-.038)/.1)*smooth((.985-y[j])/.1)
        if gate==0:continue
        vi=ini['V'];ai=ini['A']+ini['cy']
        F=(vi*ai).sum(1);E=(ai*ai).sum(1)
        F=periodic(unit,np.r_[F,F[0]],unit[:-1]-beta)
        E=periodic(unit,np.r_[E,E[0]],unit[:-1]-beta)
        B=np.cross(X,V).mean(0);size=max(L/(2*np.pi),.08)
        phase=(F.mean()-(A*V).sum(1).mean())/L**2
        D0=A+now['cy']+phase*V
        J=np.concatenate((np.broadcast_to(np.eye(3),(n,3,3)),(-skew(X)-V[:,:,None]*B[None,None,:]/L**2)/size),axis=2)
        cross=np.einsum('ni,nij->nj',V,J)
        hs=np.sqrt(np.maximum(E,.006));w=1/(hs*L);x=np.zeros(6)
        for k in range(5):
            d=D0+np.einsum('nij,j->ni',J,x)
            err=np.r_[((d*V).sum(1)-F)*w,((d*d).sum(1)-E)/(hs*hs)]
            jac=np.vstack((cross*w[:,None],2*np.einsum('ni,nij->nj',d,J)/(hs*hs)[:,None]))
            a=jac.T@jac/n+penalty*np.eye(6);b=jac.T@err/n+penalty*x
            change=np.linalg.solve(a,b);x-=change/max(1.,np.linalg.norm(change)/.20)
        x*=min(1.,.65/max(np.linalg.norm(x),1e-16))
        dc=x[:3];om=x[3:]/size
        rate=gate*(phase-om@B/L**2);wbody=gate*om
        h=y[j+1]-y[j];half=T@Rotation.from_rotvec(.5*h*wbody).as_matrix()
        D+=h*(half@(now['cy']+gate*dc)-now['cy'])
        T=T@Rotation.from_rotvec(h*wbody).as_matrix();beta+=h*rate
        diagnostics.append([float(y[j]),float(rate),float(np.linalg.norm(wbody)),float(np.linalg.norm(dc)),float(np.linalg.norm(err)/np.sqrt(n))])
    return np.asarray(result),diagnostics

def run(actual,grid,cylinder,r,output,previous,parent,times,cubic,cutoff,pullback,map_identity,fast_contact):
    ny=44;nu=96;ys=np.arange(ny+1)/ny;ys[0]=.00019;ys[-1]=.99981
    theta=np.arange(nu)/nu
    y0,v0=np.meshgrid(ys,theta,indexing='ij');fit=np.c_[y0.ravel(),v0.ravel()]
    levels=(.10,.55);bank=[[] for p in levels];diagnostics=[[] for p in levels]
    import os
    further=list((Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary').rglob('six-physical-latitude-velocities-and-one-complete-arclength-phase-on-the-fifth-sphere.json'))
    if len(further)>1:raise ValueError('ambiguous true six-velocity field')
    if further:
        measured=json.loads(further[0].read_text())
        saved=np.load(further[0].parent/'true-radial-connection-poses-angle-lifts-and-circle-lengths.npz')
        if not np.array_equal(saved['times'],times) or not np.array_equal(saved['levels'],levels):raise ValueError('wrong six-velocity knot grid')
        bank=saved['controls'];diagnostics=measured['connection_diagnostics']
    else:
        for t in times:
            raw=actual(float(t),fit).reshape(ny+1,nu,6,3);rows=[normalized(z) for z in raw]
            if t==0:reference=rows
            for k,penalty in enumerate(levels):
                coefficients,diag=make_connection(rows,reference,ys,penalty)
                # Fixed open collars give the same Cartesian two-jet at both polar representations.
                coefficients[-3:,1:11]=coefficients[-3,1:11]
                coefficients[:3,4:8]=[0.,0.,0.,1.];coefficients[:3,8:11]=0.
                if t==0:
                    coefficients[:,0]=0.;coefficients[:,4:8]=[0.,0.,0.,1.];coefficients[:,8:]=0.
                bank[k].append(coefficients);diagnostics[k].append(diag)
        bank=np.asarray(bank)
    # All interpolation of angle is a convex combination of degree-one increasing lifts.
    lifts=bank[:,:,:,11:]+theta
    lower=float(nu*np.min(np.diff(np.concatenate((lifts,lifts[:,:,:,:1]+1.),axis=3),axis=3)))
    minq=float(bank[:,:,:,7].min())
    if lower<=0 or minq<=.1:raise ArithmeticError(('positive latitude pose/angle charts',lower,minq))
    output=Path(output);coeffile=output/'true-radial-connection-poses-angle-lifts-and-circle-lengths.npz'
    if not further:np.savez_compressed(coeffile,times=times,levels=levels,controls=bank)
    dest=output/'six-physical-latitude-velocities-and-one-complete-arclength-phase-on-the-fifth-sphere.json'
    rec=dict(actual_parent=parent,angular_derivative_lower=lower,quaternion_component_lower=minq,work=[],fresh=[])
    def save():
        tmp=dest.with_suffix('.partial');tmp.write_text(json.dumps(rec,separators=(',',':')));tmp.replace(dest)
    if not further:save()
    def chart(t,q,level,gain,physical):
        i=int(np.clip(np.searchsorted(times,t,'right')-1,0,len(times)-2));v=(t-times[i])/(times[i+1]-times[i])
        control=(1-v)*bank[level,i]+v*bank[level,i+1]
        iy,wy=cubic(q[:,0],ny,False);ia,wa=cubic(q[:,1],nu,True);w=cutoff(q[:,0])
        b=np.array([np.einsum('nk,nkd->nd',p,control[iy,:11]) for p in wy])
        pole=q[:,0]>=.997
        b[1:,pole,1:11]=0.
        l,ly,lyy=b[:,:,0];c=b[:,:,1:4];Q=b[:,:,4:8];D=b[:,:,8:11]
        if not physical:
            surface=control[iy[:,:,None],11+ia[:,None,:]]
            def part(i,j):return np.einsum('nk,nkl,nl->n',wy[i],surface,wa[j])
            f,fy,fu,fyy,fyu,fuu=[part(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
            m=np.array([w[0]*f,w[1]*f+w[0]*fy,w[0]*fu,w[2]*f+2*w[1]*fy+w[0]*fyy,w[1]*fu+w[0]*fyu,w[0]*fuu]).T
        d=map_identity(q)
        if not physical:d[:,:,1]+=gain*m;d[:,0,1]%=1.
        ln=gain*w[0]*l;dn=gain*(w[1]*l+w[0]*ly);ddn=gain*(w[2]*l+2*w[1]*ly+w[0]*lyy)
        s=np.exp(ln);sy=s*dn;syy=s*(ddn+dn**2)
        Q=Q*gain;Q[0,:,3]+=(1-gain);D=D*gain
        n=np.linalg.norm(Q[0],axis=1)[:,None];h=Q[0]/n;dot=np.sum(h*Q[1],axis=1)[:,None];h1=(Q[1]-dot*h)/n
        h2=(Q[2]-h*np.sum(Q[2]*h,axis=1)[:,None]-2*dot*h1)/n-h*np.sum(h1*h1,axis=1)[:,None]
        U,U1,U2=map(skew,(h[:,:3],h1[:,:3],h2[:,:3]));a,b1,b2=[z[:,3,None,None] for z in (h,h1,h2)]
        R=np.eye(3)+2*(a*U+U@U);R1=2*(b1*U+a*U1+U1@U+U@U1);R2=2*(b2*U+2*b1*U1+a*U2+U2@U+2*U1@U1+U@U2)
        H=s[:,None,None]*R
        Hy=sy[:,None,None]*R+s[:,None,None]*R1
        Hyy=syy[:,None,None]*R+2*sy[:,None,None]*R1+s[:,None,None]*R2
        return d,(c,D,H,Hy,Hyy)
    def apply(z,d,terms):
        c,D,H,Hy,Hyy=terms;v=pullback(z,d)
        def left(T,x):return np.einsum('nij,nj->ni',T,x)
        f=v[:,0]-c[0];fy=v[:,1]-c[1]
        Y=np.einsum('nij,nkj->nki',H,v)
        Y[:,0]=left(H,f)+c[0]+D[0]
        Y[:,1]=left(H,fy)+left(Hy,f)+c[1]+D[1]
        Y[:,3]=left(H,v[:,3]-c[2])+2*left(Hy,fy)+left(Hyy,f)+c[2]+D[2]
        Y[:,4]+=left(Hy,v[:,2])
        return Y
    def position(t,q,model,physical=False):
        k,g=model
        if g==0 or t==0:return actual(float(t),q)
        d,terms=chart(t,q,k,g,physical)
        return apply(actual(float(t),d[:,0]),d,terms)
    if further:
        from r940_change_the_nonrigid_spatial_latitudes_by_matching_the_actual_initial_radial_velocities_and_the_entire_first_form import run as solve_nonrigid
        def old_merit(row):
            g,f,b,c=row['peak'];return g+1.5*max(f-1.,0.)+1.2*max(b-1.,0.)+2*max(c,0.)
        prior=min(measured['fresh'],key=old_merit)['model']
        def physical(t,q):return position(float(t),q,prior)
        return solve_nonrigid(physical,grid,cylinder,r,output,measured,dict(circumference=parent,pose=prior),times,fast_contact)
    test=np.array([[.2313,.36617],[.51923,.16913],[.82113,.57271]])
    vec=np.array([.36,-.248]);t=.731;model=(0,.68);z=position(t,test,model);errs=[]
    for eps in (4e-5,1e-5):
        zp=position(t,test+eps*vec,model);zm=position(t,test-eps*vec,model)
        derivative=(zp[:,1:3]-zm[:,1:3])/(2*eps)
        direct=np.stack((vec[0]*z[:,3]+vec[1]*z[:,4],vec[0]*z[:,4]+vec[1]*z[:,5]),axis=1)
        errs.append(float(np.max(abs(derivative-direct)/(1+abs(direct)))))
    if min(errs)>2e-4:raise ArithmeticError(('composed material and pose Hessian differs',errs))
    rec['derivative_check']=errs;rec['connection_diagnostics']=diagnostics;save()
    hot=[]
    for row in previous['fresh']:
        for q in row['contacts']:hot.extend(q)
    tw=np.unique(np.r_[times,.9253472222222222,.9930555555555556]);work=grid(17,33,.679,hot)
    def price(q,tt,models,phase):
        z0=actual(0.,q);rows={model:dict(model=model,rows=[],contacts=[]) for model in models}
        for t in tt:
            raw=actual(float(t),q);cy=cylinder(float(t),q)
            for k,g in models:
                zr=raw if g==0 or t==0 else position(float(t),q,(k,g))
                take,I=fast_contact(zr,z0,r,cy);loc=[q[np.argmax(I['gram_error'])].tolist()]
                if g and t:
                    d,terms=chart(t,q,k,g,True);phys=apply(raw,d,terms)
                    b,J=fast_contact(phys,z0,r,cy)
                else:b,J=take,I
                for label,j in (('focal',1),('dscore',2)):
                    joint=J if b[j]>take[j] else I
                    i=int(np.argmax(joint[label]));loc.append(q[i].tolist())
                    if j==2:loc.append(q[joint['endpoint'][i]%len(q)].tolist())
                row=rows[(k,g)];score=np.r_[take[0],np.maximum(take[1:],b[1:])]
                row['rows'].append([float(t),*score.tolist()]);row['contacts'].append(loc)
        for v in rows.values():v['peak']=np.asarray(v['rows'])[:,1:].max(0).tolist()
        rec[phase]=list(rows.values());save()
        return rows
    models=[(0,0.),*product(range(len(levels)),(.125,.4,.75,1.))]
    working=price(work,tw,models,'work')
    def merit(row):
        g,f,b,c=row['peak'];return g+1.5*max(f-1.,0.)+1.2*max(b-1.,0.)+2*max(c,0.)
    best=sorted(models[1:],key=lambda p:merit(working[p]))[:2]
    print('INTEGRATED TRUE SIX-VELOCITY FIFTH LATITUDE MOTIONS',errs,[(v,working[v]['peak']) for v in best],flush=True)
    for row in working.values():
        for q in row['contacts']:hot.extend(q)
    fresh=grid(25,57,.318,hot);tt=np.unique(np.r_[tw,(tw[1:]+tw[:-1])/2,.157,.521,.843,.974])
    res=price(fresh,tt,[(0,0.),*best],'fresh');pick=min(best,key=lambda v:merit(res[v]))
    rec['selected']=pick;save()
    print('FRESH ENTIRE FIFTH CONNECTION AND BOTH PHYSICAL FEET',parent,pick,res[(0,0.)]['peak'],res[pick]['peak'],flush=True)
