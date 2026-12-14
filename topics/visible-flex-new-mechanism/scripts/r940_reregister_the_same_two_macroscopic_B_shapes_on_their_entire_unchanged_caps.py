"""Optimize a smooth material diffeomorphism on the same two complete tagged B shapes.

The archived world embeddings and their two signed curvature peaks do not move.
The pulled-back tensor is evaluated on a separate radial/angular lattice.
"""
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from scipy.interpolate import BSpline, RectBivariateSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.integrate import simpson
import bend
import full
import released
import richer


def get_states():
    with zipfile.ZipFile('prior.zip') as z:
        with np.load(io.BytesIO(z.read('B-common-diameter-rails.npz'))) as data:
            w=data['w'];nr=int(data['nr']);m=int(data['modes'])
    materials=[(bend.source.load_inputs(),a) for a in bend.source.raw_layers()]
    S=[richer.EnrichedSpace(nr,m,False,materials[0][0]),bend.Space(nr,m,True)]
    D=released.datasets(242,129,materials,[0.,1.])
    tables=[]
    for mat,ww in zip(D,w):
        if np.linalg.norm(ww[S[0].size:])>1e-9:
            raise ValueError('expected the horizontally reflected physical artifact')
        U,V=S[0].apply(mat,ww[:S[0].size])
        X=(mat['e']+U)*mat['nx'][:,:,None]
        Y=(mat['f']+V)*mat['ny'][:,:,None]+mat['k'][:,:,None]*X
        d=mat['d'];q=mat['q']
        x=np.sum(X*X,axis=2);y=np.sum(X*Y,axis=2)/(1-d[:,None]);z=np.sum(Y*Y,axis=2)/(1-d[:,None])**2
        assert np.all(np.diff(d)>0)
        # The smooth normalized coefficients have finite limits at both ends.
        # Add endpoint extrapolations for the numerical chart interpolant.
        rows=[]
        for a in (x,y,z):
            q1=np.polynomial.polynomial.polyfit(d[:4],a[:4],3)[0]
            q2=np.polynomial.polynomial.polyfit(1-d[-4:],a[-4:],3)[0]
            rows.append(RectBivariateSpline(np.r_[0,d,1],q,np.vstack([q1,a,q2]),kx=3,ky=3))
        tables.append(rows)
    return tables


def gram(tabs,d,q,deriv):
    v=np.stack([t.ev(d,q) for t in tabs],axis=1)
    r=1-d
    g=v*np.column_stack([np.ones_like(r),r,r*r])
    if not deriv:return g
    gr=np.stack([t.ev(d,q,dx=1) for t in tabs],axis=1)*np.column_stack([np.ones_like(r),r,r*r])
    gr[:,1]-=v[:,1];gr[:,2]-=2*r*v[:,2]
    gq=np.stack([t.ev(d,q,dy=1) for t in tabs],axis=1)*np.column_stack([np.ones_like(r),r,r*r])
    return g,gr,gq


def mats(g):
    return np.stack([g[:,0],g[:,1],g[:,1],g[:,2]],axis=1).reshape(-1,2,2)


def three(M):
    return np.stack([M[:,0,0],np.sqrt(2)*M[:,0,1],M[:,1,1]],axis=1)


def grid(tabs,nr,nq,order,modes):
    dv=(np.arange(nr)+.5)/nr;qv=np.arange(nq)*np.pi/2/(nq-1)
    d,q=np.meshgrid(dv,qv,indexing='ij');d=d.ravel();q=q.ravel();u=d*d
    knots=np.r_[np.zeros(3),np.linspace(0,1,order+1),np.ones(3)]
    nrcoef=len(knots)-4
    B=BSpline(knots,np.eye(nrcoef),3)
    b=B(u);bd=B(u,1)*2*d[:,None]
    Bs=[]
    for axis in (0,1):
        if axis==0:
            idx=2*np.arange(modes+1)
            tri=np.cos(q[:,None]*idx);ang=-np.sin(q[:,None]*idx)*idx
            taper=d*(1-u)**3;dt=(1-u)**3-6*u*(1-u)**2
        else:
            idx=2*np.arange(1,modes+1)
            tri=np.sin(q[:,None]*idx);ang=np.cos(q[:,None]*idx)*idx
            taper=(1-u)**3;dt=-6*d*(1-u)**2
        def product(b,t):return (b[:,:,None]*t[:,None,:]).reshape(len(d),-1)
        v=taper[:,None]*b;dvd=dt[:,None]*b+taper[:,None]*bd
        Bs.append((product(v,tri),product(dvd,tri),product(v,ang)))
    base=mats(gram(tabs[0],d,q,False))
    chol=np.linalg.cholesky(base);P=np.linalg.inv(chol).transpose(0,2,1)
    mass=np.sqrt(np.linalg.det(base));mass[(q==0)|(q==np.pi/2)]*=.5;mass/=mass.sum()
    return d,q,Bs,P,mass


def metric_area(tabs):
    d=np.linspace(0,1,801);q=np.linspace(0,np.pi/2,257)
    D,Q=np.meshgrid(d,q,indexing='ij')
    g=gram(tabs,D.ravel(),Q.ravel(),False)
    area=np.sqrt(np.maximum(0,g[:,0]*g[:,2]-g[:,1]**2)).reshape(D.shape)
    return 8*simpson(simpson(area,x=q,axis=1),x=d)


def solve(tabs,rescale):
    if rescale:
        areas=[metric_area(t) for t in tabs]
        world_scale=np.sqrt(areas[0]/areas[1])
    else:world_scale=1.
    coarse=grid(tabs,58,39,14,8)
    fine=grid(tabs,137,97,14,8)
    d,q,B,P,mass=coarse
    n=B[0][0].shape[1]+B[1][0].shape[1];w=np.zeros(n)
    def assemble(ctx,w,need):
        d,q,B,P,mass=ctx;cut=B[0][0].shape[1]
        wd,wq=w[:cut],w[cut:]
        dd=d+B[0][0]@wd;qq=q+B[1][0]@wq
        jac=np.empty((len(d),2,2));jac[:,0,0]=1+B[0][1]@wd;jac[:,0,1]=B[0][2]@wd
        jac[:,1,0]=B[1][1]@wq;jac[:,1,1]=1+B[1][2]@wq
        if np.min(np.linalg.det(jac))<.65 or np.any(dd<=0) or np.any(dd>=1) or qq.min() < -1.e-9 or qq.max()>np.pi/2+1.e-9:raise ValueError('chart')
        JM=jac@P
        Y=gram(tabs[1],dd,np.clip(qq,0,np.pi/2),need)
        G=mats(Y[0] if need else Y)*world_scale**2
        a=JM.transpose(0,2,1)@G@JM
        e=three(a-np.eye(2));ev=np.linalg.eigvalsh(a)
        report=dict(peak=float(np.abs(ev-1).max()),rms=float(np.sqrt(np.sum(mass*np.max(np.abs(ev-1),axis=1)**2))),jacobian_min=float(np.min(np.linalg.det(jac))))
        if not need:return e,report
        h=JM.transpose(0,2,1)@G
        cols=[]
        for j,fields in enumerate(B):
            coord=three(JM.transpose(0,2,1)@mats(Y[j+1])@JM)*world_scale**2
            row=coord[:,:,None]*fields[0][:,None,:]
            for k in (0,1):
                outer=h[:,:,j,None]*P[:,None,k,:]
                row+=three(outer+outer.transpose(0,2,1))[:,:,None]*fields[k+1][:,None,:]
            cols.append(row)
        return e,report,np.concatenate(cols,axis=2)
    start=assemble(fine,w,False)[1];damping=1.e-6
    for it in range(23):
        e,rep,J=assemble(coarse,w,True)
        gain=np.maximum(1,np.sum(e*e,axis=1)/(3*rep['rms']**2+1e-30))**(.5 if it>=8 else 0.)
        mw=np.sqrt(mass*gain)
        A=(J*mw[:,None,None]).reshape(-1,n)
        b=(e*mw[:,None]).ravel();old=b@b
        M=A.T@A
        cf=cho_factor(M+np.diag(damping*np.maximum(1.e-10,np.diag(M))))
        step=cho_solve(cf,-A.T@b)
        for t in (1.,.5,.25,.125,.0625,.03125):
            try:other=assemble(coarse,w+t*step,False)[0]
            except ValueError:continue
            if np.sum((other*mw[:,None])**2)<old*(1.-1.e-11):
                w+=t*step;damping=max(1.e-10,damping*.5);break
        else:
            damping*=10
            if damping>.2:break
    end=assemble(fine,w,False)[1]
    return dict(area_normalization=rescale,final_world_scale=world_scale,original=start,registered=end),w


if __name__=='__main__':
    tabs=get_states();areas=[metric_area(t) for t in tabs]
    o=dict(sampled_areas=areas,sampled_area_obstruction=abs(areas[0]-areas[1])/sum(areas),runs=[])
    for flag in (False,True):
        rr,w=solve(tabs,flag);o['runs'].append(rr)
        np.savez_compressed('B-fixed-physical-gauge-%d.npz'%flag,w=w)
        print('B_PHYSICAL_REGISTRATION',json.dumps(rr),flush=True)
    print('B_AREA_REGISTRATION',json.dumps(o),flush=True)
    Path('B-registration.json').write_text(json.dumps(o,indent=2))
