"""Full closed-sphere fields, continuously rotated sampled normal partners, and registered material labels."""
import numpy as np
from scipy.spatial import cKDTree
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import rotation,stationary
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import component


def normals(Y):
    W=np.cross(Y[:,1],Y[:,2]);a=np.linalg.norm(W,axis=1)
    if not np.isfinite(a).all() or np.min(a)<=1e-10:raise ValueError('singular angular or spatial chart')
    return W/a[:,None],a


class Closed:
    def __init__(self,R,mesh):
        self.R=R;cfg=R.cfg;nr,k,off=mesh;self.p=(np.arange(k)+off)*2*np.pi/k
        e=cfg['open_fraction']
        self.u=np.unique(np.r_[0.,e/2,e,1-e,1-e/2,1.,(np.arange(nr)+off)/(nr+1)])
        labs=[];faces=[]
        def centre(kind,x,p):
            i=len(labs);labs.append((kind,x,p));return np.array([i])
        def ring(kind,r):
            start=len(labs)
            if kind=='base':labs.extend((kind,r*np.cos(p),r*np.sin(p)) for p in self.p)
            else:labs.extend((kind,r,p) for p in self.p)
            return np.arange(start,start+k)
        def attach(a,b):
            if len(a)==1:
                faces.extend((a[0],b[j],b[(j+1)%k]) for j in range(k));return
            if len(b)==1:
                faces.extend((a[(j+1)%k],a[j],b[0]) for j in range(k));return
            for j in range(k):
                l=(j+1)%k;faces.extend(((a[j],b[j],b[l]),(a[j],b[l],a[l])))
        a=centre('disk',0.,0.)
        for kind,values in [('disk',np.linspace(0,R.a,7)[1:]),('bridge',self.u[1:]),
                            ('shell',np.unique(np.r_[np.linspace(0,1,nr+1)[1:],cfg['side_ramp'],1-cfg['side_ramp']])),
                            ('base',np.linspace(R.b,0,10)[1:-1])]:
            for v in values:
                b=ring(kind,float(v));attach(a,b);a=b
        b=centre('base',0.,0.);attach(a,b);self.mesh_vertices=len(labs);self.faces=np.asarray(faces,int)
        # Extra signed normal and material labels, separate from topology. They resolve each actual mark.
        for x,y,r,amp,alpha in cfg['marks']:
            for f,ks in [(0.,1),(.28,8),(.59,8),(.87,8)]:
                labs.extend(('base',x+f*r*np.cos(t*2*np.pi/ks),y+f*r*np.sin(t*2*np.pi/ks)) for t in range(ks))
        self.kind=np.array([i[0] for i in labs]);self.x=np.array([i[1] for i in labs]);self.a=np.array([i[2] for i in labs])
        self.mobile=np.isin(self.kind,['disk','bridge'])
    def evaluate(self,q,beta=0.,ids=None,der=False):
        if ids is None:ids=np.arange(len(self.x))
        ids=np.asarray(ids,int);S=np.zeros((len(ids),6,3));J=None
        if der:J=np.zeros((*S.shape,len(q)))
        Rz=rotation(beta)
        for name in ('disk','bridge','shell','base'):
            k=np.flatnonzero(self.kind[ids]==name);i=ids[k]
            if not len(i):continue
            x,p=self.x[i],self.a[i]
            if name in ('shell','base'):
                S[k]=stationary(name,x,p,self.R.cfg);continue
            inp=p-beta
            res=self.R.field(name,x,inp,q,der)
            s,d=res if der else (res,None)
            mid=(x==0)&(name=='disk')
            if np.any(mid):
                # At the polar centre use the orthonormal radial/cross-radial Cartesian basis.
                s[mid,2]=s[mid,4];s[mid,3:]=0
                if der:d[mid,2]=d[mid,4];d[mid,3:]=0
            S[k]=s@Rz.T
            if der:J[k]=np.einsum('ab,nibj->niaj',Rz,d,optimize=True)
        return (S,J) if der else S
    def location(self,i):
        return [str(self.kind[i]),float(self.x[i]),float(self.a[i])]


def contact(shell,q,Y,normal,tau,count):
    P=Y[:,0];groups=[np.flatnonzero(shell.mobile),np.flatnonzero(~shell.mobile)]
    trees=[cKDTree(P[ids]) for ids in groups]
    tubes=[cKDTree(np.stack((np.hypot(P[ids,0],P[ids,1]),P[ids,2]),axis=1)) for ids in groups]
    selections=[]
    for own,src in enumerate(groups):
        for sign in (-1,1):
            centre=P[src]+sign*tau*normal[src]
            for dest,tar in enumerate(groups):
                if own==dest:
                    dd,near=trees[dest].query(centre,k=2);same=tar[near[:,0]]==src
                    j=tar[near[np.arange(len(src)),same.astype(int)]];angle=np.zeros(len(src))
                else:
                    projection=np.stack((np.hypot(centre[:,0],centre[:,1]),centre[:,2]),axis=1)
                    dd,near=tubes[dest].query(projection);j=tar[near]
                    angle=np.arctan2(centre[:,1],centre[:,0])-np.arctan2(P[j,1],P[j,0])
                co,si=np.cos(angle),np.sin(angle)
                target=np.stack((co*P[j,0]-si*P[j,1],si*P[j,0]+co*P[j,1],P[j,2]),axis=1)
                ds=target-P[src]
                gap=np.einsum('ni,ni->n',ds,ds)-2*sign*tau*np.einsum('ni,ni->n',normal[src],ds)
                for k in np.argsort(gap)[:count]:
                    selections.append((float(gap[k]),int(src[k]),int(j[k]),sign,float(angle[k])))
    return sorted(selections)


def metric_tensor(R,y,p,q,frozen,der):
    yy,pp=np.meshgrid(y,p,indexing='ij');s=R.field('bridge',yy,pp,q,der)
    if der:Y,dY=s
    else:Y=s
    dq=frozen is None and der
    tar=R.frozen(y,q if frozen is None else frozen,dq)
    if dq:M,dM=tar
    else:M=tar;dM=None
    L=np.repeat(np.linalg.inv(np.linalg.cholesky(M)),len(p),axis=0)
    T=L@Y[:,1:3];G=T@T.swapaxes(1,2)
    w,V=np.linalg.eigh(G)
    return w,V,T,L,(dY[:,1:3] if der else None),dM


def measure(shell,q,frozen,phases,settings,der=False):
    R=shell.R;K=len(q);count=settings['rows'];idx=np.arange(len(shell.x))
    Y=shell.evaluate(q);P=Y[:,0];n,area=normals(Y)
    ds,i,j=farthest(P);D=np.sqrt(ds);tau=.1*D
    if not np.isfinite(D) or D<=0:raise ValueError('invalid initial diameter')
    if der:
        _,J=shell.evaluate(q,ids=[i,j],der=True);dD=(P[i]-P[j])@(J[0,0]-J[1,0])/D
    else:dD=None
    rows=[];y,p=shell.u,shell.p
    raw_angles=np.asarray(p)
    tested=[0.]+[float(x) for x in phases]
    by_phase=[];top=None
    for beta in tested:
        runp=raw_angles-beta
        w,V,T,L,_,_=metric_tensor(R,y,runp,q,frozen,False)
        pi,pe=np.unravel_index(np.argmax(abs(w-1)),w.shape)
        local=float(abs(w[pi,pe]-1))
        by_phase.append([beta,local])
        if top is None or local>top[0]:top=(local,runp.copy(),pi,pe,float(w[pi,pe]),beta)
    peak,pp,wi,ei,eigenvalue,metric_phase=top
    metric_peak=[float(y[wi//len(pp)]),float(pp[wi%len(pp)]+metric_phase),int(ei),eigenvalue,metric_phase]
    if der:
        w,V,T,L,dY,dM=metric_tensor(R,y,pp,q,frozen,True)
        for e in (0,1):
            signs=np.sign(w[:,e]-1)
            selected=np.unique(np.r_[np.argsort(abs(w[:,e]-1))[-count:],
                                      np.arange(e,len(w),max(1,len(w)//(3*count)))])
            for a in selected:
                v=V[a,:,e];v0=v@L[a];sp=v@T[a]
                grad=2*np.einsum('j,b,jbc->c',v0,sp,dY[a])
                if dM is not None:
                    grad-=w[a,e]*np.einsum('j,k,jkc->c',v0,v0,dM[a//len(pp)])
                rows.append(('metric',float(abs(w[a,e]-1)),signs[a]*grad))
    curT=Y[:,1:3];g=curT@curT.swapaxes(1,2);Li=np.linalg.inv(np.linalg.cholesky(g))
    hflat=np.einsum('njz,nz->nj',Y[:,3:],n)
    H=np.stack((hflat[:,0],hflat[:,1],hflat[:,1],hflat[:,2]),axis=1).reshape(-1,2,2)
    k,U=np.linalg.eigh(Li@H@Li.swapaxes(1,2));kpeak=np.unravel_index(np.argmax(abs(k)),k.shape)
    worst=float(abs(k[kpeak])*tau)
    if der:
        items=np.argsort(abs(k).ravel())[-count:];a,b=np.unravel_index(items,k.shape)
        _,C=shell.evaluate(q,ids=a,der=True)
        for row,(l,e) in enumerate(zip(a,b)):
            v=U[l,:,e]@Li[l];u,t=v;cur=k[l,e];N=n[l]
            Z=u*u*Y[l,3]+2*u*t*Y[l,4]+t*t*Y[l,5]
            gamma=np.linalg.solve(g[l],curT[l]@Z)
            J=C[row];dH=u*u*J[3]+2*u*t*J[4]+t*t*J[5]-gamma[0]*J[1]-gamma[1]*J[2]
            grad=N@dH-2*cur*((v@curT[l])@(u*J[1]+t*J[2]))
            rows.append(('curvature',float(tau*abs(cur)-1),tau*np.sign(cur)*grad+.1*abs(cur)*dD))
    pairs=contact(shell,q,Y,n,tau,count);gap,aa,bb,sg,be=pairs[0]
    if der:
        picks=pairs[:count]
        ia=np.array([r[1] for r in picks]);ib=np.array([r[2] for r in picks])
        _,C=shell.evaluate(q,ids=ia,der=True);_,E=shell.evaluate(q,ids=ib,der=True)
        for z,(rr,a,b,sg,angle) in enumerate(picks):
            rot=rotation(angle);dp=rot@P[b]-P[a];J=rot@E[z,0]-C[z,0]
            proj=np.linalg.solve(g[a],curT[a]@dp)
            dn_dot=-n[a]@(proj[0]*C[z,1]+proj[1]*C[z,2])
            dg=2*(dp-sg*tau*n[a])@J-2*sg*(.1*dD*(n[a]@dp)+tau*dn_dot)
            rows.append(('ball',-rr/tau**2,-dg/tau**2+2*rr*.1*dD/tau**3))
    sweep=[];supports=[]
    for beta in phases:
        Z=shell.evaluate(q,beta)[:,0]
        parts=[component(P,Z,par,settings['registration_rounds']) for par in (-1,1)]
        lo=min(np.sqrt(max(0.,v['lower_squared'])) for v in parts)/D
        hi=min(np.sqrt(max(0.,v['upper_squared'])) for v in parts)/D
        sweep.append((float(beta),float(lo),float(hi)));supports.append(parts)
    which=max(range(len(sweep)),key=lambda i:sweep[i][1]);beta,motion,upper=sweep[which]
    if der:
        for v in supports[which]:
            ids=np.asarray(v['indices']);weight=np.asarray(v['weights'])
            X,A=shell.evaluate(q,ids=ids,der=True);Z,B=shell.evaluate(q,beta,ids=ids,der=True)
            rot=v['rotation'];t=v['translation'];res=Z[:,0]-X[:,0]@rot.T-t
            ds=np.einsum('n,ni,nic->c',weight,res,B[:,0]-np.einsum('ij,njc->nic',rot,A[:,0]),optimize=True)
            mo=np.sqrt(max(v['lower_squared'],1e-20));grad=ds/(D*mo)-mo*dD/D**2
            rows.append(('material',1-mo/(.3*D),-grad/.3))
    dist,dup=cKDTree(P).query(P,k=2)
    duplicates=np.flatnonzero(dist[:,1]<1e-11)
    return dict(eta=peak,metric_peak=metric_peak,relative_Gram_by_material_phase=by_phase,k_tau=worst,k_at=shell.location(int(kpeak[0])),
        D=float(D),diameter_labels=[shell.location(i),shell.location(j)],all_angle_squared_ball_min=gap,
        ball_pair=[shell.location(aa),shell.location(bb),pairs[0][3],pairs[0][4]],
        registered_lower_over_sampled_D=motion,rigid_upper_over_sampled_D_at_selected_phase=upper,
        material_sweep=sweep,duplicates=len(duplicates),tilt=float(q[0]),cap_centre=q[1:4].tolist(),
        target_computed_from_current_shape=frozen is None,continuous_qualification=False),rows
