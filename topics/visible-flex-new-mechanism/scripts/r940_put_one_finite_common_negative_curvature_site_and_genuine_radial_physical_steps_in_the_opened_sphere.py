"""A finite, genuinely nonconvex physical change at one material site on the opened rolling sphere."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_recover_the_actual_anisotropic_entropy_rolling_surface_in_one_physical_ray_and_material_chart import tangent

I=np.eye(2)


def tensors(r,g,H):
    G=r[:,None,None]**2*I+g[:,:,None]*g[:,None,:]
    w=np.sqrt(r*r+(g*g).sum(axis=1))
    II=(r[:,None,None]**2*I+2*g[:,:,None]*g[:,None,:]-r[:,None,None]*H)/w[:,None,None]
    L=np.linalg.inv(np.linalg.cholesky(G));S=L@II@L.transpose(0,2,1)
    return G,II,np.linalg.eigvalsh(S),r*r/w


def taper(p,E,c,r):
    z=p@c;a=1-np.cos(r);x=np.maximum(0.,(z-1+a)/a)
    dz=np.einsum('nki,k->ni',E,c)
    grad=4*x[:,None]**3*dz/a
    hes=12*x[:,None,None]**2*dz[:,:,None]*dz[:,None,:]/a**2-4*(x**3*z/a)[:,None,None]*I
    return x**4,grad,hes


def quadratic(p,E,c,r,A):
    f,g,H=taper(p,E,c,r);vv=p@A.T;v=np.einsum('ni,ni->n',p,vv)
    u=np.einsum('nki,nk->ni',E,vv)
    h=E.transpose(0,2,1)@A@E-v[:,None,None]*I
    return f*v/2, f[:,None]*u+v[:,None]*g/2, f[:,None,None]*h+v[:,None,None]*H/2+g[:,:,None]*u[:,None,:]+u[:,:,None]*g[:,None,:]


def add(x,d,y=1.):
    return tuple(a+y*b for a,b in zip(x,d))


def state(phase,data):
    return add((phase['rho'],phase['g'],phase['H']),data)


def gram(phase,z):
    r,g,H=z;G,II,k,support=tensors(r,g,H)
    J=phase['material'];Q=J.transpose(0,2,1)@G@J
    return Q,k,support


def target(phase,i,rotation):
    r=phase['rho'][i];g=phase['g'][i];h=phase['H'][i];E=phase['E'][i]
    G,II,_,_=tensors(np.array([r]),g[None,:],h[None,:,:]);P=np.linalg.cholesky(G[0])
    L=np.linalg.inv(P);_,V=np.linalg.eigh(L@II[0]@L.T)
    c,s=np.cos(rotation),np.sin(rotation);V=V@np.array([[c,-s],[s,c]])
    T=P@V@np.diag([-.1,.23])@V.T@P.T
    return E@((II[0]-T)*np.sqrt(r*r+g@g)/r)@E.T


def ratios(x,target):
    L=np.linalg.inv(np.linalg.cholesky(target));G=L@x@L.transpose(0,2,1)
    return np.linalg.eigvalsh(G)-1


def donors(phase,mark):
    p=phase['p'];E=phase['E'];D=[];centers=[];radii=[]
    for i,c in enumerate(p):
        if i in mark:continue
        dis=np.arccos(np.clip(p[mark]@c,-1.,1.)).min()
        R=min(.72,.73*dis)
        if R<.22:continue
        D.append(taper(p,E,c,R));centers.append(c);radii.append(R)
    return [np.stack([z[j] for z in D],axis=1) for j in range(3)],np.array(centers),np.array(radii)


def score(phases,maps):
    vals=[];kk=[];flow=[]
    for ph,z in zip(phases,maps):
        Q,k,n=gram(ph,z);vals.append(Q);kk.append(np.max(abs(k)));flow.append(np.min(n))
    errors=[ratios(z,vals[0]) for z in vals]
    return max(np.max(abs(v)) for v in errors),max(kk),min(flow),errors,vals[0]


def step(phase,z,BL,fixed):
    f,g,H=BL;r,u,_=z;J=phase['material']
    sph=r[:,None,None]**2*I+u[:,:,None]*u[:,None,:];L=np.linalg.inv(np.linalg.cholesky(fixed))
    B=L@J.transpose(0,2,1);val,Q=np.linalg.eigh(B@sph@B.transpose(0,2,1))
    v=J@(L.transpose(0,2,1)@Q);v2=np.einsum('nki,nki->ni',v,v)
    du=np.einsum('ni,nij->nj',u,v);db=np.einsum('nci,nij->ncj',g,v)
    D=2*(r[:,None,None]*f[:,:,None]*v2[:,None,:]+du[:,None,:]*db)
    D=D.transpose(0,2,1).reshape(-1,len(f[0]));res=val.ravel()-1;A=np.vstack((D,-D))
    weights=np.ones(len(f[0]));pen=.00015
    # L1 controls and a true spectral epigraph; split the signed coefficient step.
    LP=np.c_[A,-A,-np.ones(len(A))]
    ret=linprog(np.r_[pen*weights,pen*weights,1.],A_ub=LP,b_ub=np.r_[-res,res],
                bounds=[(0,.035)]*(2*len(weights))+[(0,None)],method='highs')
    if not ret.success:return np.zeros(len(weights))
    s=ret.x[:len(weights)]-ret.x[len(weights):-1];return s*min(1.,.065/(abs(s).sum()+1e-16))


def build():
    q=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    files=sorted(base.rglob('phase-*-complete-material-rays.npz'));assert len(files)==3
    raw=[np.load(f) for f in files];N=len(raw[0]['rho']);nm=q['marks']
    good=np.logical_and.reduce([np.isfinite(z['rho'])&np.isfinite(z['spherical_hessian'][:,0,0]) for z in raw])
    ids=np.flatnonzero(good);mark=np.flatnonzero(ids>=N-nm);assert len(mark)==nm
    phases=[]
    for z in raw:
        p=z['p'][good];E=np.stack([tangent(v) for v in p]);J=E.transpose(0,2,1)@z['direction_jac'][good]
        phases.append(dict(p=p,E=E,material=J,rho=z['rho'][good],g=z['spherical_gradient'][good],H=z['spherical_hessian'][good]))
    guards=[dict(p=z['guard_p'],E=np.stack([tangent(v) for v in z['guard_p']]),rho=z['guard_rho'],g=z['guard_g'],H=z['guard_H']) for z in raw]
    gbase=[(v['rho'],v['g'],v['H']) for v in guards]
    basez=[(v['rho'],v['g'],v['H']) for v in phases];initial=score(phases,basez);cand=[]
    for i in range(len(ids)):
        if i in mark:continue
        for rr in (.28,.36,.46,.58):
            patches=[];zz=[];amps=[];saddle=[]
            for j,(ph,z) in enumerate(zip(phases,basez)):
                c=ph['p'][i];dm=np.arccos(np.clip(ph['p'][mark]@c,-1.,1.)).min()
                rad=min(rr,.78*dm)
                if rad<.23:break
                A=target(ph,i,.16*j)
                delta=quadratic(ph['p'],ph['E'],c,rad,A)
                zz.append(add(z,delta));patches.append((c,rad,A))
                amp=np.linalg.norm(A,2)*(1-np.cos(rad))*256/3125;amps.append(float(amp))
                saddle.append(float(np.linalg.det(tensors(*(a[i:i+1] for a in zz[-1]))[1][0])/np.linalg.det(tensors(*(a[i:i+1] for a in zz[-1]))[0][0])))
            if len(zz)!=3 or max(amps)>.112 or amps[0]+amps[-1]>.131:continue
            meas=score(phases,zz);rreq=(9.64+2*amps[0])/10
            gz=[add(k,quadratic(gp['p'],gp['E'],c,r,A)) for gp,k,(c,r,A) in zip(guards,gbase,patches)]
            prices=[tensors(*w) for w in gz]
            if max(meas[1],max(np.max(abs(w[2])) for w in prices))*rreq>=1:continue
            if min(meas[2],min(np.min(w[3]) for w in prices))<=rreq:continue
            # Enlarge the true physical support, preserving both certified material signs.
            objective=min(z[1] for z in patches)+.2*min(amps)-.0001*meas[0]
            cand.append((objective,i,patches,zz,amps,meas,saddle))
    if not cand:
        print('NO ADMITTED FINITE SADDLE',initial[:3],len(ids));return
    _,center,patches,saddled,amps,baseprice,K=max(cand,key=lambda q:q[0]);zlist=list(saddled);tr=[]
    extra=[];cent=[];radi=[];coeff=[];banks=[]
    for ph in phases:
        b,c,r=donors(ph,np.unique(np.r_[mark,center]));banks.append(b);cent.append(c);radi.append(r);coeff.append(np.zeros(len(c)))
    gz0=[add(k,quadratic(gp['p'],gp['E'],c,r,A)) for gp,k,(c,r,A) in zip(guards,gbase,patches)]
    gB=[[np.stack([taper(gp['p'],gp['E'],c,r)[j] for c,r in zip(Cs,Rs)],axis=1) for j in range(3)] for gp,Cs,Rs in zip(guards,cent,radi)]
    support0=.14215-sum([amps[0],amps[-1]]);rreq=(9.64+2*amps[0])/10
    for j in [1,2]:
        ph=phases[j];B=banks[j];start=zlist[j];fixed=gram(phases[0],zlist[0])[0]
        for it in range(12):
            d=step(ph,zlist[j],B,fixed);current=np.max(abs(ratios(gram(ph,zlist[j])[0],fixed)));accepted=False
            for frac in (1.,.5,.25,.125,.0625,.03125):
                c=coeff[j]+frac*d
                if abs(c).sum()>min(.1,.138-amps[0]-amps[j]):continue
                Z=add(start,tuple(np.tensordot(b,c,axes=(1,0)) for b in B))
                Q,k,sm=gram(ph,Z);score_=float(np.max(abs(ratios(Q,fixed))))
                guardprice=tensors(*add(gz0[j],tuple(np.tensordot(b,c,axes=(1,0)) for b in gB[j])))
                if score_<current-1e-7 and rreq*max(np.max(abs(k)),np.max(abs(guardprice[2])))<1 and min(sm.min(),guardprice[3].min())>rreq:
                    zlist[j]=Z;coeff[j]=c;accepted=True;tr.append([j,it,frac,score_]);break
            if not accepted:break
    end=score(phases,zlist);digest=dict(samples=len(ids),missing=N-len(ids),center_address=int(ids[center]),
        saddle_radii=[r for _,r,_ in patches],K=K,amp_bounds=amps,initial_baseline=list(initial[:3]),
        saddle_baseline=list(baseprice[:3]),final=list(end[:3]),extra_sup=[float(abs(c).sum()) for c in coeff],accepted=tr,
        required_radius=rreq,conservative_image_gap=support0-float(abs(coeff[-1]).sum()))
    finalguard=[tensors(*add(z,tuple(np.tensordot(b,c,axes=(1,0)) for b in B))) for z,B,c in zip(gz0,gB,coeff)]
    digest['guard_focal']=rreq*max(np.max(abs(w[2])) for w in finalguard)
    digest['guard_support']=min(w[3].min() for w in finalguard)
    digest['guard_per_phase']=len(gbase[0][0])
    print('FINITE NONCONVEX SPHERE',json.dumps(digest),flush=True);(out/'finite-negative-patch-and-physical-gram-steps.json').write_text(json.dumps(digest,indent=2))
    for j,ph in enumerate(phases):
        c,rad,A=patches[j]
        np.savez_compressed(out/f'physical-nonconvex-{j}.npz',parent_ids=ids,fixed_mark_indices=mark,
            center=c,rad=rad,quadratic=A,other_centers=cent[j],other_radii=radi[j],coeff=coeff[j],
            p=ph['p'],rho=zlist[j][0],gradient=zlist[j][1],hessian=zlist[j][2],material=ph['material'])
if __name__=='__main__':build()
