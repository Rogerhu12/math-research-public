"""Find paired interior physical sheets, invert their actual Gauss maps and test common compact support changes."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss
import r940_move_the_physical_sixth_degree_sphere_on_an_exact_gauss_support_area_level_and_reprice_the_entire_material_metric as base
core,joint,free=base.core,base.joint,base.free
Sites,clock,surface,normal_frame,transpose=base.Sites,base.clock,base.surface,base.normal_frame,base.transpose

def jets(sc,axes,rays):
    raw=free.first.last.RawGeometry(axes,rays)
    x,N,D,dN,E=surface(raw,rays,sc)
    tangent=core.frames(N);J=transpose(tangent)@D;JN=transpose(tangent)@dN
    S=JN@np.linalg.inv(J)
    return x,N,J,JN,S,E

def invert(sc,axes,center,start,targets):
    guess=np.tile(start,(len(targets),1))
    target_frame=normal_frame(targets)
    for k in range(15):
        x,n,J,JN,S,E=jets(sc,axes,guess)
        F=np.einsum('nxi,nx->ni',target_frame,n-targets)
        if np.max(np.linalg.norm(n-targets,axis=1))<5e-12:break
        deriv=transpose(target_frame)@core.frames(n)@JN
        delta=np.linalg.solve(deriv,F[...,None])[:,:,0]
        limit=np.minimum(1.,.10/np.maximum(1e-30,np.linalg.norm(delta,axis=1)))
        guess=core.normalize(guess-np.einsum('nxi,ni->nx',E,delta)*limit[:,None])
    x,n,J,JN,S,E=jets(sc,axes,guess)
    err=np.max(np.linalg.norm(n-targets,axis=1))
    if err>2e-9 or np.min(guess@start)<.90:raise ArithmeticError('inverse escaped or failed')
    rot=transpose(core.frames(targets))@core.frames(n)
    R=rot@J@np.linalg.inv(JN)@transpose(rot)
    return guess,x,R,err

def disk(n0,angle,nr,na):
    a,w=leggauss(nr);lo=np.cos(angle);z=lo+(1-lo)*(a+1)/2
    ang=2*np.pi*(np.arange(na)+.17)/na
    rr=np.sqrt(1-z*z)
    E=normal_frame(n0[None])[0]
    tau=np.cos(ang)[:,None]*E[:,0]+np.sin(ang)[:,None]*E[:,1]
    n=(z[:,None,None]*n0+rr[:,None,None]*tau).reshape(-1,3)
    weight=(w[:,None]*(1-lo)*np.pi/na*np.ones((1,na))).ravel()
    return n,weight

def bump(n,n0,angle):
    fr=normal_frame(n0[None])[0];k=1-np.cos(angle);ng=n0/k;T=core.frames(n)
    v=np.maximum(0,1-(1-n@n0)/k)
    f=[];disp=[];Q=[]
    for power,axis in [(6,None),(7,None),(6,fr[:,0]),(6,fr[:,1])]:
        if axis is None:
            s=np.ones(len(n));ds=np.zeros(3)
        else:
            ds=axis/np.sin(angle);s=n@ds
        F=k*v**power*s
        grad=k*power*v[:,None]**(power-1)*s[:,None]*ng+k*v[:,None]**power*ds
        h0=(F-np.sum(n*grad,axis=1))
        U=np.einsum('nxi,x->ni',T,ng);V=np.einsum('nxi,x->ni',T,ds)
        H=k*(power*(power-1)*v**(power-2)*s)[:,None,None]*U[:,:,None]*U[:,None,:]
        H+=k*(power*v**(power-1))[:,None,None]*(U[:,:,None]*V[:,None,:]+V[:,:,None]*U[:,None,:])
        f.append(F);disp.append(n*h0[:,None]+grad);Q.append(H+h0[:,None,None]*np.eye(2))
    return np.stack(f,axis=1),np.stack(disp,axis=1),np.stack(Q,axis=1)

def interior(points,eq):
    return np.concatenate([-np.max(x@eq[:,:3].T+eq[:,3],axis=1) for x in np.array_split(points,max(1,(len(points)+149)//150))])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda n:np.load(next(root.rglob(n)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'].copy();rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    def coefficients(t):
        a=(1-t)*rawfield[0]+t*rawfield[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(rawfield)-2)*np.arccos(2*t-1)),rawfield[2:])
        a[:mat.shape[1]]+=np.einsum('j,jab->ab',clock(t)[1:],mat)
        return a
    def material(t,n):
        a=coefficients(t)
        H,Px,Py=core.smooth.basis(n,L);v=H@a;z=np.linalg.norm(v,axis=1);R=v/z[:,None]
        F=np.stack((Px@a,Py@a),axis=2)
        F=(F-R[:,:,None]*np.einsum('ni,nij->nj',R,F)[:,None,:])/z[:,None,None]
        return Sites(axes,R,F)
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c):return free.prev.Section(model,c,off,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    original=joint.sphere(cfg['sphere_level'])[0]@Rotation.from_rotvec([.052,-.029,.066]).as_matrix()
    hullray=joint.sphere(cfg['hull_level'])[0]@Rotation.from_rotvec([-.018,.035,-.043]).as_matrix()
    domains=[];changes=[];saved_source=[]
    for t in cfg['times']:
        sc=section(clock(t)@P)
        x,N,J,JN,S,E=jets(sc,axes,original)
        anchors=jets(sc,axes,hullray)[0]; hull=ConvexHull(anchors);eq=hull.equations
        room=interior(x,eq);k=np.linalg.eigvalsh((S+transpose(S))/2)
        sigma=np.minimum(abs(k[:,0]),abs(k[:,1]));prod=k[:,0]*k[:,1]
        good=np.where((room>cfg['interior_min'])&(prod>0)&(sigma>.018))[0]
        neg=np.where((room>cfg['interior_min'])&(prod<0)&(sigma>.018))[0]
        if len(good)==0 or len(neg)==0:
            print('NO ROBUST SEPARATE SAMPLED BRANCH',t,len(good),len(neg),flush=True);continue
        tree=cKDTree(N[good]);dist,other=tree.query(N[neg],k=min(10,len(good)))
        if dist.ndim==1:dist=dist[:,None];other=other[:,None]
        candidates=[]
        for ii,i in enumerate(neg):
            for sep,ind in zip(dist[ii],other[ii]):
                j=good[ind]
                if sep>.055 or original[i]@original[j]>.975:continue
                rank=min(room[i],room[j])**.55*min(sigma[i],sigma[j])**.45/(1+18*sep)
                candidates.append((rank,int(i),int(j)))
        candidates.sort(reverse=True);targets=[];tested=0
        for _,i,j in candidates:
            n0=N[i]
            if any(n0@nold>.981 for nold in targets):continue
            tested+=1
            if tested>cfg['candidate_limit']:break
            try:
                _,xp,rpos,_=invert(sc,axes,n0,original[j],n0[None])
                _,xm,rneg,_=invert(sc,axes,n0,original[i],n0[None])
                if np.linalg.det(rpos[0])<=0 or np.linalg.det(rneg[0])>=0:continue
                if min(interior(xp,eq).min(),interior(xm,eq).min())<=cfg['interior_min']:continue
            except (ArithmeticError,np.linalg.LinAlgError):continue
            for ang in cfg['angle_trials']:
                try:
                    def evaluate(nr,na):
                        n,w=disk(n0,ang,nr,na);f,d,Q=bump(n,n0,ang)
                        gp,xp,Rp,ep=invert(sc,axes,n0,original[j],n)
                        gm,xm,Rm,em=invert(sc,axes,n0,original[i],n)
                        if np.min(np.linalg.det(Rp))<=0 or np.max(np.linalg.det(Rm))>=0:raise ArithmeticError('sign')
                        gap=min(interior(xp,eq).min(),interior(xm,eq).min())
                        if gap<cfg['interior_min']/2:raise ArithmeticError('interior')
                        row=(w*np.trace(Rp-Rm,axis1=1,axis2=2))@f
                        return n,w,f,d,Q,Rp,Rm,xp,xm,row,gap,max(ep,em)
                    n,w,f,d,Q,Rp,Rm,xp,xm,row,gap,err=evaluate(7,16)
                    if np.linalg.norm(row)<1e-16:continue
                    U=null_space(row[None])
                    # Project the strongest available world differential, preserving the one true area row.
                    D=np.einsum('nkij,ka->naij',Q,U,optimize=True)
                    _,sv,vh=np.linalg.svd(D.transpose(0,2,3,1).reshape(-1,U.shape[1]),full_matrices=False)
                    v=U@vh[0]
                    n,w,f,d,Q,Rp,Rm,xp,xm,row2,gap,err=evaluate(cfg['radial'],cfg['angular'])
                    for amp in cfg['amplitudes']:
                        h=amp*v;shift=np.einsum('nkj,k->nj',d,h);Z=np.einsum('nkij,k->nij',Q,h)
                        P1=Rp+Z;M1=Rm+Z
                        pk=np.linalg.eigvalsh(P1);mk=np.linalg.eigvalsh(M1)
                        if np.min(np.linalg.det(P1))<=0 or np.max(np.linalg.det(M1))>=0:continue
                        rr=min(np.min(abs(pk)),np.min(abs(mk)))
                        gapnew=min(interior(xp+shift,eq).min(),interior(xm+shift,eq).min())
                        if rr<=cfg['required_radius'] or gapnew<=0:continue
                        area=w@(np.linalg.det(P1)-np.linalg.det(M1)-np.linalg.det(Rp)+np.linalg.det(Rm))
                        mean=.5*w@np.trace(P1-M1-Rp+Rm,axis1=1,axis2=2)
                        height=np.max(np.linalg.norm(shift,axis=1))
                        cost=np.max(np.abs(np.linalg.eigvalsh(np.linalg.inv(Rp)@(P1@P1)@np.linalg.inv(Rp))-1))
                        print('TWO REAL INTERIOR SHEETS',t,ang,n0.tolist(),'interior',gap,gapnew,'radius',rr,'area',area,row2@h,'mean',mean,'physical displacement',height,'metric response',cost,'inverse error',err,flush=True)
                        domains.append([t,ang,*n0,*original[i],*original[j],gap,gapnew,rr,area,row2@h,mean,height,cost,err])
                        changes.append(h);saved_source.append(row2)
                        targets.append(n0);break
                    else:continue
                    break
                except (ArithmeticError,np.linalg.LinAlgError):continue
            if len(targets)>=cfg['disks_per_time']:break
        print('TRUE INVERSE SHEET COUNT',t,len(neg),len(good),len(targets),tested,flush=True)
        np.savez_compressed(out/'actual-opposite-unexposed-gauss-sheets-and-the-linear-area-rows.npz',domains=domains,support=changes,independent_area_rows=saved_source)

if __name__=='__main__':
    main()
