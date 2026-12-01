"""One unposed full saddle position, simultaneous two-face velocities and increasing material loads."""
import numpy as np
from r935_global_saddle_face_spins_and_spatial_fields import World,NewMesh
from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import HEIGHT
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import vec_jets
from r935_material_stadium_between_two_displaced_parallel_planar_ports import s5
from r935_two_saddle_integrals_and_full_spatial_polynomial_lifts import free,polarized_metric,lift
from r935_quadratic_saddle_bendings_and_global_spatial_corrections import pack,dmon,mul,smooth_value


class Family:
    def __init__(self,cfg):
        self.src=World(cfg);self.cfg={**cfg,'D_upper':cfg['certified_initial_diameter_upper']}
        self.Wlabels=self.src.Wlabels;self.leading=0;self.centers=[]
        for rho,z,count,width in cfg['supplemental_rings']:
            for i in range(count):
                ang=2*np.pi*(i+.37)/count;self.centers.append(([rho*np.cos(ang),rho*np.sin(ang),z],width))
        f=free(cfg['null_degrees']);zero=np.zeros((1,1))
        self.nv=len(f)
        self.pairs=[(i,j) for i in range(self.nv) for j in range(i,self.nv)]
        self.polys=f+[lift(*polarized_metric(f[i],f[j]),zero,zero) for i,j in self.pairs]
        self.pack=pack(self.polys);self.np=len(self.polys)
        self.scalars=self.src.rank+len(self.centers);self.s0=3*self.scalars;self.s1=self.s0+6
        self.dim=self.s1+2*self.np;self.t=[0.];self.co=[np.zeros(self.dim)];self.trial=1.
        size=np.maximum(.25,np.sum(abs(self.pack),axis=(0,1,2)))
        self.scales=np.r_[np.full(self.s0,cfg['space_scale']),np.ones(6),cfg['saddle_scale']/size,cfg['saddle_scale']/size]
        self.mcache={}

    def blocks(self,u,p):
        key=u.tobytes(),p.tobytes()
        if key in self.mcache:return self.mcache[key]
        pre,X,old=self.src.basis(u,p)
        flat=pre.copy()
        for mask,sg in ((u<=2.,1.),(u>=3.,-1.)):
            flat[mask,:,2]=0.;flat[mask,0,2]=sg*HEIGHT
        a,b,c=vec_jets(flat);local=[]
        for C,r in self.centers:
            d=((a-C[0])*(a-C[0])+(b-C[1])*(b-C[1])+(c-C[2])*(c-C[2]))*(1/r**2)
            z=np.maximum(0.,1-d.v);v=d.chain(z**4,-4*z**3,12*z**2)
            local.append(np.stack(v.six(),axis=1))
        sc=np.concatenate((old,np.stack(local,axis=2)),axis=2) if local else old
        z0=vec_jets(pre)[2];lo=np.stack(s5((HEIGHT-z0)*(1/(2*HEIGHT))).six(),axis=1)
        hi=-lo.copy();hi[:,0]+=1.
        nx,ny=self.pack.shape[:2];a=dmon(pre[:,:,0],nx-1)[:,:,:,None];b=dmon(pre[:,:,1],ny-1)[:,:,None,:]
        m=mul(a,b).reshape(len(u)*6,-1)
        if len(self.mcache)>=14:self.mcache.clear()
        value=(X,sc,hi,lo,m);self.mcache[key]=value;return value

    def spatial(self,u,p,q,der=False):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        X,B,w0,w1,m=self.blocks(u,p)
        Z=X+B@q[:self.s0].reshape(self.scalars,3)+np.cross(q[self.s0+3:self.s1],X)
        Z[:,0]+=q[self.s0:self.s0+3]
        if der:
            J=np.zeros((*Z.shape,self.dim))
            for j in range(3):
                J[:,:,j,j:self.s0:3]=B;J[:,0,j,self.s0+j]=1.
                axis=np.eye(3)[j];J[:,:,:,self.s0+3+j]=np.cross(axis,X)
        nx,ny=self.pack.shape[:2]
        for i,w in enumerate((w0,w1)):
            a=self.s1+i*self.np;b=a+self.np
            if der:
                v=(m@self.pack.reshape(nx*ny,-1)).reshape(len(u),6,3,self.np)
                I=mul(w[:,:,None,None],v);J[:,:,:,a:b]=I;Z+=I@q[a:b]
            elif np.any(q[a:b]):
                v=(m@(self.pack@q[a:b]).reshape(nx*ny,3)).reshape(len(u),6,3)
                Z+=mul(w[:,:,None],v)
        return (Z,J) if der else Z

    def coefficient(self,t,q):
        if t<=0.:return self.co[0],0.
        j=np.searchsorted(self.t,t,side='left')
        if j<len(self.t):
            if j==0:return self.co[0],0.
            r=smooth_value((t-self.t[j-1])/(self.t[j]-self.t[j-1]))
            return (1-r)*self.co[j-1]+r*self.co[j],0.
        if self.trial<=self.t[-1]:return self.co[-1],0.
        s=smooth_value((t-self.t[-1])/(self.trial-self.t[-1]))
        return (1-s)*self.co[-1]+s*q,s

    def six(self,u,p,t,q,der=False):
        c,w=self.coefficient(t,q)
        if not der:return self.spatial(u,p,c)
        Y,J=self.spatial(u,p,c,True);return Y,w*J

    def quotient(self,q,der=False):
        u,p=self.Wlabels;Z=self.spatial(u,p,np.zeros(self.dim))[:,0];X=Z-Z.mean(axis=0)
        if der:Y,J=self.spatial(u,p,q,True)
        else:Y=self.spatial(u,p,q)
        y=Y[:,0];y=y-y.mean(axis=0)
        C=y.T@X/len(X);l,s,r=np.linalg.svd(C);O=l@r
        res=y-X@O.T;d2=np.mean(np.sum(res*res,axis=1))
        N=np.array([[1,-1,1,-1,0,0,0,0],[0,0,0,0,1,-1,1,-1],
                    [1,0,-1,0,-1,0,1,0],[0,1,0,-1,0,-1,0,1.]])
        a=float(np.linalg.norm(N@y)/np.sqrt(32));delta=float(np.sqrt(max(0.,d2)))
        rec=dict(exact_equal_weight_O3_rms=delta,affine_annihilator_rms=a,
                 lower_over_proved_D=delta/self.cfg['D_upper'],singular_values=s.tolist(),
                 active_chirality=float(np.linalg.det(O)),current_positions=Y[:,0].tolist())
        if not der:return rec,None
        J=J[:,0];J=J-J.mean(axis=0)
        return rec,2*np.einsum('nd,ndq->q',res,J)/len(y)

    def macro(self,q,der=False):
        m,j=self.quotient(q,der);m['affine_debt']=(.3*self.cfg['D_upper'])**2-m['exact_equal_weight_O3_rms']**2
        return m,([('macro',m['affine_debt'],-j)] if der else [])


def round_force(u,Y,J=None):
    from r940c_the_actual_fixed_metric_laplacian_and_quadratic_hopf_rows_on_the_whole_sphere import curvature_force
    a=np.pi/5;s=np.sin(a*u);c=np.cos(a*u)
    n=len(u);row=np.zeros((n,6));row[:,1]=c/(a*s);row[:,3]=1/a**2;row[:,5]=1/s**2
    L=np.zeros((n,2,2));L[:,0,0]=1/a;L[:,1,1]=1/s
    return curvature_force(Y,row,L,J)
