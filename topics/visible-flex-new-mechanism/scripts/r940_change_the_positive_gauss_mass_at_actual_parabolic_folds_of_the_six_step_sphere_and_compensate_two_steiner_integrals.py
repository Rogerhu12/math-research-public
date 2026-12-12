"""Vary an actual reciprocal-radius fold while correcting area and mean on two disjoint Gauss sheets."""
from pathlib import Path
import json, sys
import numpy as np
from scipy.spatial import cKDTree, ConvexHull
from scipy.spatial.transform import Rotation
import r940_locate_two_unexposed_physical_gauss_sheets_on_the_sixth_degree_sphere_and_move_them_on_the_same_linear_area_level as pair

base,core,free,joint=pair.base,pair.core,pair.free,pair.joint
def norm(x): return np.linalg.norm(x,axis=-1)
def unit(x): return x/norm(x)[...,None]
def trans(x): return x.swapaxes(-1,-2)
def curvature_jet(axes,sc,n):
    return free.first.last.RawGeometry(axes,n).B@sc.c
def detb(z): return z[3]*z[5]-z[4]**2

def physical(sc,n,z):
    u,p,q,a,b,c=z
    F=base.normal_frame(n);G=np.stack((p,q),axis=1);B=np.stack((a,b,b,c),axis=1).reshape(-1,2,2)
    sq=u*u+p*p+q*q;w=np.sqrt(sq);N=(u[:,None]*n+(F@G[...,None])[...,0])/w[:,None]
    A0=sc.s**2*w/u**3
    m0=.5*sc.s/u**2*(a+c-(a*p*p+2*b*p*q+c*q*q)/sq)
    gd=u*(a*c-b*b)/w**3
    A=A0+2*sc.d*m0+sc.d**2*gd;M=m0+sc.d*gd
    if np.min(u)<=0 or np.min(A)<=0:raise ArithmeticError('nonpositive radial profile or parallel Jacobian')
    X=sc.s*n/u[:,None]+sc.d*N
    k=M/A;root=np.sqrt(np.maximum(0,k*k-gd/A))
    return X,N,np.stack((A,M,np.maximum(gd,0),gd),axis=1),np.maximum(abs(k+root),abs(k-root))

def odd_radial_jet(n,n0,direction,angle):
    # eta times a linear tangent coordinate. Analytic spherical Hessian plus eta I.
    k=1-np.cos(angle);v=np.maximum(0,1+(n@n0-1)/k)
    ell=n@direction/np.sin(angle);F=base.normal_frame(n)
    d=n0/k;e=direction/np.sin(angle)
    f=k*v**6*ell
    D=k*(6*(v**5*ell)[:,None]*d+v[:,None]**6*e)
    p=np.einsum('nxi,nx->ni',F,D)
    h=f-np.sum(n*D,axis=1);a=np.einsum('nxi,x->ni',F,d);b=np.einsum('nxi,x->ni',F,e)
    B=h[:,None,None]*np.eye(2)+k*(30*v**4*ell)[:,None,None]*a[:,:,None]*a[:,None,:]
    B+=k*(6*v**5)[:,None,None]*(a[:,:,None]*b[:,None,:]+b[:,:,None]*a[:,None,:])
    return np.stack((f,p[:,0],p[:,1],B[:,0,0],B[:,0,1],B[:,1,1]))

def select_folds(axes,sc,rays,eq,excluded,cfg):
    vals=detb(curvature_jet(axes,sc,rays));nn=cKDTree(rays).query(rays,k=7)[1]
    l,r=np.where((vals[:,None]>0)&(vals[nn]<0));a=rays[l].copy();b=rays[nn[l,r]].copy()
    if len(a)==0:return []
    for _ in range(29):
        mid=unit(a+b);v=detb(curvature_jet(axes,sc,mid));m=v>0
        a[m]=mid[m];b[~m]=mid[~m]
    c=unit(a+b);J=curvature_jet(axes,sc,c);x,N,_,_=physical(sc,c,J);cl=pair.interior(x,eq)
    fr=base.normal_frame(c);step=1e-5
    grad=np.stack([(detb(curvature_jet(axes,sc,unit(c+step*fr[:,:,j])))-
                    detb(curvature_jet(axes,sc,unit(c-step*fr[:,:,j]))))/(2*step) for j in range(2)],axis=1)
    B=np.stack((J[3],J[4],J[4],J[5]),axis=1).reshape(-1,2,2);ev,vs=np.linalg.eigh(B)
    ii=np.argmin(abs(ev),axis=1);ker=vs[np.arange(len(ev)),:,ii];transverse=abs(np.sum(ker*grad,axis=1))
    priority=transverse*np.maximum(cl,0)**.55
    # Physically disjoint normal-parameter donors; compare also raw radial positions.
    if len(excluded): priority[np.max(c@excluded.T,axis=1)>np.cos(.30)]=0
    ids=[]
    for j in np.argsort(-priority):
        if priority[j]<1e-8:break
        if cl[j]<cfg['minimum_hull']:continue
        if any(c[j]@c[i]>np.cos(.21) for i in ids):continue
        ids.append(j)
        if len(ids)>=cfg['folds']:break
    return [(c[j],(fr[j]@ker[j]),float(transverse[j]),float(cl[j]),float(detb(J)[j])) for j in ids]

def donors(sc,axes,rec,cfg,rr,aa):
    if len(rec)<2:return None
    parts=[]
    for record in rec[:2]:
        n0=record[2:5];ang=cfg['donor_fraction']*record[1]
        ns,w=pair.disk(n0,ang,rr,aa);f,D,Q=pair.bump(ns,n0,ang);f=f[:,0];D=D[:,0];Q=Q[:,0]
        arms=[pair.invert(sc,axes,n0,record[s:s+3],ns) for s in (5,8)]
        Rs=[z[2] for z in arms];sg=[np.linalg.det(z) for z in Rs]
        if max(sg[0])>=0 or min(sg[1])<=0:return None
        W=w@(np.trace(Rs[1]-Rs[0],axis1=1,axis2=2)*f);V=w@(np.trace(Rs[1]+Rs[0],axis1=1,axis2=2)*f)
        parts.append(dict(mean=2*(w@f),w=W,v=V,R=Rs,Q=Q,D=D,X=[z[1] for z in arms],N=ns,
                          geomrays=np.vstack([z[0] for z in arms])))
    return parts

def correct(dA,dM,parts):
    p,q=parts
    return -dM/p['mean'],(-dA+dM*p['v']/p['mean'])/q['w']

def price_donors(parts,lam):
    radius=np.inf;room=np.inf;support=np.inf;movement=0.
    for j,(p,v) in enumerate(zip(parts,lam)):
        for arm in (0,1):
            k=-v if j==0 and arm==0 else v
            R=p['R'][arm]+k*p['Q'];ev=np.linalg.eigvalsh(R)
            if np.any((np.linalg.det(R)>0)!=(arm==1)):return -1.,-1.,-1.,np.inf
            rr=np.min(abs(ev));X=p['X'][arm]+k*p['D']
            radius=min(radius,rr);room=min(room,p['room'][arm]-abs(k)*max(norm(p['D'])))
            support=min(support,np.min(np.sum(X*p['N'],axis=1)))
            movement=max(movement,abs(k)*max(norm(p['D'])))
    return radius,room,support,movement

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    def get(f):return np.load(next(root.rglob(f)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    prev=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    rec=get('actual-opposite-unexposed-gauss-sheets-and-the-linear-area-rows.npz')['domains']
    axes=seed['axes'];P=seed['physical'];model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    q,w=joint.quad(cfg['original_quad']);tab=model.tab(q);raw=free.first.last.RawGeometry(axes,q);don=old['donor'];ref=raw.B@old['coeff'][0]
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,w,0.,0.,True)
    off=float(bal['offset'])+float(prev['offset']);rays=joint.sphere(4)[0]@Rotation.from_rotvec([-.051,.073,.021]).as_matrix()
    sections={};masses=[];results=[]
    for t in cfg['times']:
        sc=free.prev.Section(model,base.clock(t)@P,off,tab,w,don,[M0,M0*M0-4*np.pi*A0]);sections[t]=sc
        mm=[]
        for order in cfg['mass_orders']:
            ns,ww=joint.quad(order);total=np.zeros(4)
            for cut in np.array_split(np.arange(len(ns)),max(1,(len(ns)+767)//768)):
                jets=curvature_jet(axes,sc,ns[cut]);total+=ww[cut]@physical(sc,ns[cut],jets)[2]
            mm.append(total.tolist())
        print('ACTUAL AREAL MEAN POSITIVE AND SIGNED GAUSS MASSES',t,mm,flush=True);masses.append(mm)
    target=.5*(max(z[-1][2] for z in masses)+min(z[-1][2] for z in masses))
    for t,mm in zip(cfg['times'],masses):
        sc=sections[t];eq=ConvexHull(pair.jets(sc,axes,rays)[0]).equations;rr=rec[rec[:,0]==t]
        if len(rr)<2:continue
        try:
            d1=donors(sc,axes,rr,cfg,8,28);d2=donors(sc,axes,rr,cfg,14,44)
            if d1 is None or d2 is None:continue
        except ArithmeticError:continue
        for pp in d2:pp['room']=[min(pair.interior(original,eq)) for original in pp['X']]
        excl=np.vstack([z['geomrays'] for z in d2])[::5]
        folds=select_folds(axes,sc,rays,eq,excl,cfg);best=None
        for center,direction,tr,clear,detzero in folds:
            for angle in cfg['angles']:
                grids=[]
                for nr,na in ((12,40),(22,74)):
                    ns,ww=pair.disk(center,angle,nr,na);j=curvature_jet(axes,sc,ns);f=odd_radial_jet(ns,center,direction,angle)
                    xyz,no,dens,ks=physical(sc,ns,j);grids.append((ns,ww,j,f,xyz,dens,min(pair.interior(xyz,eq))))
                for am in cfg['amplitudes']:
                    for amp in (am,-am):
                        costs=[];safety=None
                        for ix,(ns,ww,j,f,xyz,dens0,oldroom) in enumerate(grids):
                            X,N,dens,kap=physical(sc,ns,j+amp*f);ch=ww@(dens-dens0);dd=d1 if ix==0 else d2;coeff=correct(*ch[:2],dd)
                            costs.append((ch,coeff))
                            if ix==1:safety=(1/max(kap),oldroom-max(norm(X-xyz)),min(np.sum(X*N,axis=1)),max(norm(X-xyz)))
                        ch,coeff=costs[1];chlo,colo=costs[0]
                        if (target-mm[-1][2])*ch[2]<=0:continue
                        rad,clear0,sup,debit=price_donors(d2,coeff)
                        radius=min(rad,safety[0]);room=min(safety[1],clear0);support=min(sup,safety[2])
                        if min(radius,support)<=cfg['radius'] or room<=.001:continue
                        delta=abs(mm[-1][2]-target)-abs(mm[-1][2]+ch[2]-target)
                        if best is not None and delta<=best['mass_distance_gain']:continue
                        check=chlo[:2]+[coeff[0]*d1[0]['v']+coeff[1]*d1[1]['w'],coeff[0]*d1[0]['mean']]
                        best=dict(t=t,target=target,source_positive_mass=mm[-1][2],mass_distance_gain=delta,mass_delta=ch[2],
                                  lesser_grid_mass_delta=chlo[2],signed_delta=ch[3],center=center.tolist(),direction=direction.tolist(),
                                  transversality=tr,det_at_zero=detzero,angle=angle,amplitude=amp,pre_clearance=clear,area_mean_raw=ch[:2].tolist(),
                                  donor_coefficients=list(coeff),independent_area_and_mean=check.tolist(),support=support,
                                  min_radius=radius,hull_room=room,world_movement=max(safety[3],debit))
        results.append(best);print('ACTUAL FOLD AND TWO INTEGRAL CORRECTIONS',t,json.dumps(best),flush=True)
        (out/'actual-six-step-spherical-gauss-masses-and-corrected-fold-positions.json').write_text(json.dumps(dict(times=cfg['times'],masses=masses,results=results)))
if __name__=='__main__':main()
