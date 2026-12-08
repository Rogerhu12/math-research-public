"""Release both endpoint shapes of the thick torus at the Gaussian curvature sign changes."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r940_construct_a_global_periodic_intrinsic_distance_calibration_at_the_two_actual_harmonic_markers_of_the_repaired_terminal_torus as previous
repair=previous.repair
chart=previous.chart
F=Fraction
R=.95379
D=9.5379
def sample(endpoint,uv):
    return np.concatenate([endpoint.world(q) for q in np.array_split(uv,max(1,(len(uv)+767)//768))])
def geometry(w):
    tangent=w[:,1:3]
    cross=np.cross(tangent[:,0],tangent[:,1])
    area=np.linalg.norm(cross,axis=1)
    normal=cross/area[:,None]
    b=(w[:,3:]@normal[:,:,None])[:,:,0]
    mass=(b[:,0]*b[:,2]-b[:,1]**2)/area
    gram=tangent@tangent.swapaxes(1,2)
    inv=np.linalg.inv(np.linalg.cholesky(gram))
    form=b[:,[0,1,1,2]].reshape(-1,2,2)
    k,U=np.linalg.eigh(inv@form@inv.swapaxes(1,2))
    v=U.swapaxes(1,2)@inv
    return area,normal,b,mass,k,v
def source_fields(w,count,width):
    area,n,b,mass,k,v=geometry(w)
    mx=np.argmax(abs(k),axis=1)
    aa=np.arange(len(w))
    directions=(v[aa,1-mx,None,:]@w[:,1:3])[:,0]
    score=np.minimum(abs(k[:,0]),abs(k[:,1]))+.16/(.3+np.max(abs(k),axis=1))
    ids=[]
    for i in np.argsort(score):
        if all(np.linalg.norm(w[i,0]-w[j,0])>.68*width for j in ids):ids.append(i)
        if len(ids)==count:break
    i=np.array(ids)
    return w[i,0],n[i],directions[i]
def values(w,fields,width):
    old=repair.WIDTH
    try:
        repair.WIDTH=width
        return repair.columns(w,fields)
    finally:repair.WIDTH=old
def measures(w):
    area,n,b,mass,k,v=geometry(w)
    return [float(np.maximum(-mass,0).mean()),float(area.mean()),float(np.mean(mass)),float(1/np.max(abs(k)))]
def linear(w,cols):
    area,n,b,mass,k,v=geometry(w)
    d0,d1,d2,d3,d4,d5=cols.transpose(1,0,2,3)
    t0,t1=w[:,1],w[:,2]
    dA=np.cross(d1.transpose(0,2,1),t1[:,None,:])+np.cross(t0[:,None,:],d2.transpose(0,2,1))
    a=np.einsum('pki,pi->pk',dA,n)
    dn=(dA-a[:,:,None]*n[:,None,:])/area[:,None,None]
    dB=np.einsum('pjik,pi->pjk',cols[:,3:],n)+np.einsum('pji,pki->pjk',w[:,3:],dn)
    dmass=(b[:,2,None]*dB[:,0]+b[:,0,None]*dB[:,2]-2*b[:,1,None]*dB[:,1]-mass[:,None]*a)/area[:,None]
    dG11=2*np.einsum('pi,pik->pk',t0,d1)
    dG22=2*np.einsum('pi,pik->pk',t1,d2)
    dG12=np.einsum('pi,pik->pk',t0,d2)+np.einsum('pi,pik->pk',t1,d1)
    dk=[]
    for axis in (0,1):
        x,y=v[:,axis].T
        project=lambda p,q,r:x[:,None]**2*p+2*x[:,None]*y[:,None]*q+y[:,None]**2*r
        dk.append(project(*dB.transpose(1,0,2))-k[:,axis,None]*project(dG11,dG12,dG22))
    return (-dmass*(mass[:,None]<0)).mean(0),a.mean(0),k,np.stack(dk,axis=1)
def solve_pair(w0,w1,fields,width):
    W=[w0,w1];n=[len(f[0]) for f in fields];r=[];rhs=[]
    total=sum(n)
    def extend(x,i):
        return np.pad(x,((0,0),(0,n[1])) if i==0 else ((0,0),(n[0],0)))
    gradients=[];areas=[];cols=[]
    for i,w in enumerate(W):
        C=values(w,fields[i],width);cols.append(C)
        m,area,k,dk=linear(w,C);gradients.append(m);areas.append(area)
        for sign in (1,-1):
            ds=sign*dk.reshape(-1,n[i]);slack=1/R-(sign*k).ravel()
            pick=slack<.27
            r.append(extend(ds[pick],i));rhs.append(np.maximum(slack[pick],0.)+.00005)
        # All near ordinary rolling-ball pairs on this material sample. Symmetric
        # signed formulas avoid differentiating a minimum distance.
        area,normal,*_=geometry(w);X=w[:,0]
        for first in range(0,len(w),64):
            ix=np.arange(first,min(first+64,len(w)))
            d=X[None,:,:]-X[ix,None,:]
            dd=np.einsum('pji,pji->pj',d,d);h=np.einsum('pji,pi->pj',d,normal[ix]);side=np.sign(h)
            slack=dd-2*R*abs(h)
            ai,bj=np.where((dd>.14)&(slack<.13))
            if not len(ai):continue
            ai=ix[ai]
            de=X[bj]-X[ai];v=C[bj,0]-C[ai,0];sg=np.sign(np.einsum('pi,pi->p',de,normal[ai]))
            da=np.cross(C[ai,1].transpose(0,2,1),w[ai,None,2])+np.cross(w[ai,None,1],C[ai,2].transpose(0,2,1))
            dn=(da-normal[ai,None,:]*np.einsum('pki,pi->pk',da,normal[ai])[:,:,None])/area[ai,None,None]
            load=2*np.einsum('pi,pik->pk',de,v)-2*R*sg[:,None]*(np.einsum('pi,pik->pk',normal[ai],v)+np.einsum('pi,pki->pk',de,dn))
            r.append(extend(-load,i));rhs.append(np.maximum(np.linalg.norm(de,axis=1)**2-2*R*abs(np.einsum('pi,pi->p',de,normal[ai])),0)+.00005)
        if i==0:
            for first in range(0,len(w),64):
                ix=np.arange(first,min(first+64,len(w)))
                d=X[None,:,:]-X[ix,None,:];dd=np.linalg.norm(d,axis=2)
                ai,bj=np.where(dd>D-.22);ai=ix[ai]
                if len(ai):
                    de=X[bj]-X[ai];length=np.linalg.norm(de,axis=1)
                    load=np.einsum('pi,pik->pk',de,C[bj,0]-C[ai,0])/length[:,None]
                    r.append(extend(load,i));rhs.append(np.maximum(D-length,0.))
    # A common free endpoint area is imposed to first order.
    eq=np.r_[areas[0],-areas[1]][None,:]
    cost=np.r_[gradients[0],-gradients[1]]
    res=linprog(cost,A_ub=np.vstack(r),b_ub=np.concatenate(rhs),A_eq=eq,b_eq=[0.],bounds=(-.18,.18),method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return np.split(res.x,[n[0]]),float(res.fun),len(np.concatenate(rhs))
def diameter(x):
    best=0.
    for i in range(0,len(x),96):best=max(best,np.linalg.norm(x[i:i+96,None]-x[None,:],axis=2).max())
    return float(best)
def chord_inc(w,old):
    return np.linalg.norm(w[1,0]-w[0,0])-np.linalg.norm(old[1,0]-old[0,0])
def main():
    from flint import ctx
    ctx.prec=128;m=previous.ray.FastMovie()
    a=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    m.anchor=a['world_centers'];m.direction=a['world_directions'];co=a['coef']
    C=tuple(a[j][-1] for j in ('focal_centers','focal_normals','focal_tangents'))
    maps=[previous.Endpoint(m,np.zeros_like(co),None,F(0)),previous.Endpoint(m,co,(C,a['repair_proposal'][-1]),F(1))]
    # Change the actual world at both ends. Every compact quadratic has
    # zero value and gradient at its own center, free values elsewhere.
    z=chart.grid(73,39,(.361,.753));w=[sample(ob,z) for ob in maps]
    width=1.22;fields=[source_fields(y,26,width) for y in w]
    coeff,delta,nrows=solve_pair(*w,fields,width)
    rng=np.random.default_rng(715);test=rng.normal(size=len(coeff[0]));dc=values(w[0],fields[0],width)@test
    g,_,_,_=linear(w[0],values(w[0],fields[0],width));h=2e-7
    fd=(measures(w[0]+h*dc)[0]-measures(w[0]-h*dc)[0])/(2*h)
    checks=[];outputs={}
    for i,ob in enumerate(maps):
        p=m.registered(F(i),previous.joint.marks)[2]
        z2=np.vstack((p,chart.grid(111,61,(.273,.193))))
        raw=sample(ob,z2)
        action=np.concatenate([values(x,fields[i],width)@coeff[i] for x in np.array_split(raw,12)])
        outputs['centers'+str(i)],outputs['normals'+str(i)],outputs['tangents'+str(i)]=fields[i]
        outputs['coeff'+str(i)]=coeff[i]
        for step in [0.,.25,.5,1.]:
            Y=raw+step*action
            vals=measures(Y[2:]);d=diameter(Y[2:,0]) if not i else None
            focal=vals[-1];n=geometry(Y[2:])[1];ix=np.arange(0,len(n),3);gauge=m.s.gauge
            k=geometry(Y[2:])[4];ri,ro=previous.ph.par.signed_radii(Y[2:][ix,0],gauge*n[ix],z2[2:][ix],np.sort(gauge*k[ix],axis=1))
            checks.append(dict(t=i,step=step,negative_mass=vals[0],area=vals[1],GB=vals[2],focal=focal,rolling=float(min(ri,ro)),D=d,marked_chord=float(np.linalg.norm(Y[0,0]-Y[1,0]))))
    np.savez_compressed('released-endpoint-parabolic-shape-controls.npz',width=width,**outputs)
    result=dict(controls=[len(x) for x in coeff],rows=nrows,predicted_negative_gap_change=delta,derivative_error=abs(fd-g@test),checks=checks)
    Path('true-endpoint-curvature-transfer-and-physical-prices.json').write_text(json.dumps(result,indent=2))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
