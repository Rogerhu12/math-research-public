"""Whole-shell finite constraints and their Cartesian derivatives at the original material labels."""
import numpy as np
from scipy.spatial import cKDTree

from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import assembly,RATIO
from r935_ordered_ball_and_reference_diameter_convex_cuts import diameter_pair
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import separation
from r935_closed_r937_core_and_two_true_wings import rim_jets


def dot(a,b):return np.sum(a*b,axis=-1)


class Mesh:
    def __init__(self,surface,grid,beta):
        self.grid=grid;self.beta=float(beta);self.basis=surface.basis
        self.full=assembly(surface,grid.y,grid.p,self.beta,max(4,grid.order+3))
        self.Y=self.full['V'];self.faces=self.full['faces'];np0=len(grid.p)
        self.nlow=len(self.full['known']['low']);self.ncore=len(grid.y)
        nr=self.nlow+self.ncore+len(self.full['known']['high'])
        self.nr=nr;self.np=np0
        count=(2*nr-1)*np0
        ids=np.arange(len(self.Y));ring=ids//np0
        lower=(ids>=nr*np0)&(ids<count)
        ring[lower]=ring[lower]-nr+1
        self.ip=ids%np0;self.iy=ring-self.nlow
        self.core=(ids<count)&(self.iy>=0)&(self.iy<self.ncore)
        self.waist=(ids<count)&(ring<self.nlow)
        self.reflect=np.where(lower,-1.,1.)
        self.upper=np.arange(self.nlow*np0,(self.nlow+self.ncore)*np0)
        self.seam=float(np.max(np.abs(rim_jets(surface,grid.p,beta,self.full['core']['six']))))
        self.duplicates=len(self.Y)-len(np.unique(self.Y[:,0],axis=0))
        T=self.Y[:,1:3];w=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(w,axis=1)
        if not np.isfinite(self.Y).all() or not np.all(area>0):raise ValueError('invalid shell immersion')
        self.normal=w/area[:,None];self.area=area;self.g=T@T.swapaxes(1,2)
        self.tree=cKDTree(self.Y[:,0])
    def labels(self,i):
        return dict(grid=self.grid.id,phase=self.beta,vertex=int(i),
                    core=bool(self.core[i]),side=int(self.reflect[i]),
                    y=float(self.grid.y[self.iy[i]]) if self.core[i] else None,
                    phi=float(self.grid.p[self.ip[i]]) if self.core[i] else None)
    def columns(self,ids):
        ids=np.asarray(ids,dtype=int);out=np.zeros((len(ids),self.basis.count,6,3))
        core=self.core[ids];k=ids[core]
        if len(k):
            J=self.basis.jets(self.grid.y[self.iy[k]],self.grid.p[self.ip[k]],self.beta)
            J[...,2]*=self.reflect[k,None,None]
            out[core]=J
        waist=self.waist[ids];c,s=np.cos(self.beta),np.sin(self.beta)
        out[waist,0,0,:]=[c,-s,0];out[waist,1,0,:]=[s,c,0]
        return out
    def normal_jac(self,ids,J):
        T=self.Y[ids,1:3];n=self.normal[ids]
        dW=np.cross(J[:,:,1],T[:,None,1])+np.cross(T[:,None,0],J[:,:,2])
        return (dW-dot(dW,n[:,None])[...,None]*n[:,None])/self.area[ids,None,None]


class Report:
    def __init__(self,cap,derivatives):
        self.cap=cap;self.gradient=derivatives;self.rows=[];self.peak={}
    def add(self,kind,values,indices,gradient,location):
        values=np.asarray(values).ravel()
        if not len(values) or not np.isfinite(values).all():raise ValueError('nonfinite '+kind)
        ids=np.argsort(values)[-min(self.cap,len(values)):][::-1];first=int(ids[0])
        if kind not in self.peak or values[first]>self.peak[kind][0]:
            self.peak[kind]=(float(values[first]),location(indices[first],first))
        if self.gradient:
            jac=np.asarray(gradient(ids))
            if jac.shape[0]!=len(ids) or not np.isfinite(jac).all():raise ValueError('nonfinite derivative '+kind)
            self.rows.extend((kind,float(values[i]),v) for i,v in zip(ids,jac,strict=True))


def nearest_feature(point,tri):
    a=tri[:,0];u=tri[:,1]-a;v=tri[:,2]-a;d=point-a
    n=np.cross(u,v);den=dot(n,n);safe=np.maximum(den,np.finfo(float).tiny)
    x=dot(np.cross(d,v),n)/safe;y=dot(np.cross(u,d),n)/safe
    bary=np.stack((1-x-y,x,y),axis=1);k=np.arange(len(tri))
    near=np.einsum('ni,nij->nj',bary,tri)
    best=np.where((den>0)&(x>=0.)&(y>=0.)&(x+y<=1.),dot(near-point,near-point),np.inf)
    for i,j in ((0,1),(1,2),(2,0)):
        h=tri[:,j]-tri[:,i];t=np.clip(dot(point-tri[:,i],h)/np.maximum(dot(h,h),np.finfo(float).tiny),0.,1.)
        z=tri[:,i]+t[:,None]*h;ds=dot(z-point,z-point);take=ds<best
        bary[take]=0.;bary[k[take],i]=1-t[take];bary[k[take],j]=t[take];best[take]=ds[take]
    f=int(np.argmin(best));return f,bary[f],float(np.sqrt(best[f]))


def geometry(report,C,D,dD):
    tau=RATIO*D;dtau=RATIO*dD;Y=C.Y;T=Y[:,1:3];normal=C.normal
    L=np.linalg.cholesky(C.g);eye=np.broadcast_to(np.eye(2),L.shape)
    inv=np.linalg.solve(L,eye);H=dot(Y[:,3:],normal[:,None])
    H=H[:,[0,1,1,2]].reshape(-1,2,2)
    w,U=np.linalg.eigh(inv@H@inv.swapaxes(1,2))
    V=inv.swapaxes(1,2)@U
    ids=np.arange(len(Y))
    for branch in range(2):
        k=w[:,branch];vals=tau*np.abs(k)-1.
        def derivative(i):
            J=C.columns(i);v=V[i,:,branch];a,b=v[:,0],v[:,1];n=normal[i]
            dN=C.normal_jac(i,J);Jv=a[:,None,None]*J[:,:,1]+b[:,None,None]*J[:,:,2]
            z=a[:,None]*T[i,0]+b[:,None]*T[i,1]
            h=a[:,None]**2*Y[i,3]+(2*a*b)[:,None]*Y[i,4]+b[:,None]**2*Y[i,5]
            dh=a[:,None,None]**2*J[:,:,3]+(2*a*b)[:,None,None]*J[:,:,4]+b[:,None,None]**2*J[:,:,5]
            dk=dot(dh,n[:,None])+dot(dN,h[:,None])-2*k[i,None]*dot(Jv,z[:,None])
            return np.abs(k[i,None])*dtau+tau*np.sign(k[i,None])*dk
        report.add('curvature',vals,ids,derivative,
            lambda i,_:dict(C.labels(i),principal=float(k[i]),radius=tau))
    for sign in (-1,1):
        center=Y[:,0]+sign*tau*normal;dist,neighbors=C.tree.query(center,k=2,workers=1)
        choice=(neighbors[:,0]==ids).astype(int);j=neighbors[ids,choice]
        d=Y[j,0]-Y[:,0];n_dot=dot(normal,d);d2=dot(d,d)
        values=2*sign*n_dot/tau-d2/(tau*tau)
        def derivative(i):
            J=C.columns(i);other=C.columns(j[i]);dd=other[:,:,0]-J[:,:,0];dn=C.normal_jac(i,J)
            return (2*sign*(dot(dn,d[i,None])+dot(normal[i,None],dd))/tau-2*dot(d[i,None],dd)/tau**2
                    +(-2*sign*n_dot[i,None]/tau**2+2*d2[i,None]/tau**3)*dtau)
        report.add('ball',values,ids,derivative,lambda i,_:dict(C.labels(i),target=C.labels(j[i]),
             sign=sign,squared_clearance=float(dist[i,choice[i]]**2-tau*tau),radius=tau))


def gram(report,C,reference):
    ids=C.upper;M=np.broadcast_to(reference[:,None],(C.ncore,C.np,2,2)).reshape(-1,2,2)
    L=np.linalg.cholesky(M);inv=np.linalg.inv(L)
    w,U=np.linalg.eigh(inv@C.g[ids]@inv.swapaxes(1,2))
    V=inv.swapaxes(1,2)@U
    for branch,sign in ((0,-1),(1,1)):
        def derivative(i):
            ix=ids[i];J=C.columns(ix);v=V[i,:,branch]
            t=np.einsum('ni,nia->na',v,C.Y[ix,1:3])
            dt=np.einsum('ni,nkia->nka',v,J[:,:,1:3])
            return 2*sign*dot(t[:,None],dt)
        report.add('metric',sign*(w[:,branch]-1),ids,derivative,
            lambda k,i:dict(C.labels(k),spectrum=w[i].tolist(),actual_G=C.g[k].tolist(),fixed_M=M[i].tolist()))


def inner_ball_diameter(R,C,D0,dD0,phase0_pair):
    # Upper annulus cross(y,p) points toward the bounded body, opposite on its mirror.
    # The static disks use Cartesian x,y with upward cross product on both components.
    exterior_start=(2*C.nr-1)*C.np;ntop=len(C.full['caps'][0]['six'])
    inward=np.ones(len(C.Y));inward[C.nr*C.np:exterior_start]=-1.
    inward[exterior_start:exterior_start+ntop]=-1.
    n=C.normal*inward[:,None];tau=RATIO*D0;center=C.Y[:,0]+tau*n
    width,ends=diameter_pair(center);i,j=ends
    if not width>0:raise ValueError('coincident sampled inward centers')
    if C.beta==0.:
        D=D0;outer=phase0_pair;dD=dD0
    else:
        D,outer=diameter_pair(C.Y[:,0]);dD=np.zeros(C.basis.count)
        if R.gradient:
            J=C.columns(outer);a,b=outer
            dD=(J[0,:,0]-J[1,:,0])@((C.Y[a,0]-C.Y[b,0])/D)
    def grad(_):
        indices=np.asarray(ends);J=C.columns(indices)
        dn=C.normal_jac(indices,J)*inward[indices,None,None]
        dc=J[:,:,0]+tau*dn+n[indices,None]*(RATIO*dD0[None,:,None])
        dw=(dc[0]-dc[1])@((center[i]-center[j])/width)
        return ((dw+2*RATIO*dD0)/D-(width+2*tau)*dD/D**2)[None]
    R.add('inner_diameter',[(width+2*tau)/D-1.],[i],grad,
          lambda *_:dict(phase=C.beta,reference_diameter=D0,phase_diameter=D,source=C.labels(i),target=C.labels(j),
             inward_center_diameter=width,endpoint_normals=[n[i].tolist(),n[j].tolist()],
             outer_extrema=[C.labels(outer[0]),C.labels(outer[1])],necessary_span=width+2*tau))


def evaluate(S,grid,phases,screen,*,derivatives):
    clouds=[Mesh(S,grid,b) for b in phases];C0=clouds[0]
    if phases[0]!=0 or phases[-1]!=np.pi:raise ValueError('both genuine endpoint phases required')
    D,pair=diameter_pair(C0.Y[:,0]);i,j=pair
    dD=np.zeros(C0.basis.count)
    if derivatives:
        J=C0.columns(pair)
        dD=(J[0,:,0]-J[1,:,0])@((C0.Y[i,0]-C0.Y[j,0])/D)
    R=Report(screen['active_per_group'],derivatives);M=S.base.reference(grid.y)['M']
    for C in clouds:
        gram(R,C,M);geometry(R,C,D,dD)
        if screen.get('inner_center_diameter',False):inner_ball_diameter(R,C,D,dD,pair)
    # True vertex-to-whole-triangulation distance in both orders at phase pi.
    Cpi=clouds[-1];q=separation(C0.full,Cpi.full,.30*D)
    source=q['witness']
    if source is None:raise ValueError('no separated antipodal vertex')
    A,B=(C0,Cpi) if source['direction']==0 else (Cpi,C0)
    i=int(source['index']);face,bary,dist=nearest_feature(A.Y[i,0],B.Y[B.faces,0])
    if dist<=0. or abs(dist-q['lower'])>2e-9:raise ValueError('nearest whole triangle distance mismatch')
    k=B.faces[face];P=A.Y[i,0]-bary@B.Y[k,0]
    def macro_grad(_):
        change=A.columns([i])[0,:,0]-np.einsum('i,ika->ka',bary,B.columns(k)[:,:,0])
        return (-change@(P/dist)/(.30*D)+dist*dD/(.30*D**2))[None]
    R.add('macro',[1-dist/(.30*D)],[i],macro_grad,
          lambda i,_:dict(A.labels(i),direction=source['direction'],target_face=int(face),
                          barycentric=bary.tolist(),distance=dist,required=.30*D))
    # The exact-curvature diameter bound is an auxiliary restoration target. It does not certify finite curvature.
    upper=screen['diameter_upper']
    R.add('diameter',[D/upper-1.],[0],lambda _:dD[None]/upper,
          lambda *_:dict(diameter=D,vertices=list(map(int,pair)),soft_upper=upper))
    out=dict(peak=R.peak,D=D,seam=max(x.seam for x in clouds),duplicates=max(x.duplicates for x in clouds),
             topology=[x.full['chi'] for x in clouds],grid=grid.id,phases=list(phases))
    return out,R.rows
