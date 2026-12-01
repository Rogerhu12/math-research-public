"""One fixed saddle material, two periodic charts and free three-dimensional corrections at all times."""
import numpy as np
from scipy.optimize import brentq
from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import smooth
from r935_material_stadium_between_two_displaced_parallel_planar_ports import DELTA,MINOR,jet
from r935_eight_free_witnesses_for_opposite_material_spins import Spin,DIR
from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import before_shear,shear,spin,HEIGHT,EXACT
from r935_ruled_bendings_for_the_actual_two_saddle_faces import seed as ruled
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import vec_jets
from r935_regular_transverse_material_charts_on_both_stadium_poles import FullMesh,PoleMesh

from fractions import Fraction

RADIUS=float(Fraction(EXACT['material_circle']))

def labels():
    out=[]
    for c in (1.,-1.):
        for dst in RADIUS*DIR:
            def read(t,angle=False):
                w=smooth(t-1);rad=DELTA*t+(1-DELTA)*smooth(t)
                d=dst-np.array([c*(1-w),0.]);b=np.arctan2(d[1],d[0])
                if rad==0.:return b if angle else np.linalg.norm(d)
                n=np.array([np.cos(b),np.sin(b)]);j=np.array([-n[1],n[0]])
                def vector(p):
                    cp,sp=np.cos(p),np.sin(p);h=np.hypot(cp,MINOR*sp)
                    return rad*np.array([cp,sp])+w*np.array([cp,MINOR**2*sp])/h
                p=brentq(lambda a:vector(a)@j,b-np.pi/2,b+np.pi/2)
                return p if angle else np.linalg.norm(d)-n@vector(p)
            t=brentq(read,0.,2.);out.append((t if c==1 else 5.-t,read(t,True)%(2*np.pi)))
    return np.array(out).T


class World(Spin):
    def __init__(self,cfg):
        if cfg['material_descriptor']['exact_parameters']!=EXACT or cfg['D_upper']!=float(Fraction(EXACT['diameter_upper'])):
            raise ValueError('descriptor differs from the spatial or witness parameters')
        self.cfg=cfg;self.kind='spin';self.par=tuple(cfg['spin_clocks'][0]);self.cache={};self.space={};self.max_error=0.
        self.centers=[(l*np.cos(2*np.pi*(i+.23)/k),l*np.sin(2*np.pi*(i+.23)/k),z,r)
                      for l,r,k in cfg['physical_centers'] for z in cfg['physical_heights'] for i in range(k)]
        self.rank=20+len(self.centers);self.dim=3*self.rank*3
        self.scales=np.full(self.dim,cfg['physical_trust']);self.leading=0;self.Wlabels=labels()
        nodes,weights=np.polynomial.legendre.leggauss(cfg['quadrature_order'])
        self.rule=((nodes+1)*.5,weights*.5)

    def features(self,x,y,z):
        a=x*.5;b=y*.5;c=z*(1/HEIGHT);rows=[a,b,a*b,a*c,b*c,a*a,b*b,c*c]
        for f in ((1+c)*.5,(1-c)*.5):rows.extend((f*a,f*b,f*(a*a-b*b),f*a*b))
        for cx,cy,cz,r in self.centers:
            xx=x-cx;yy=y-cy;zz=z-cz;v=(xx*xx+yy*yy+zz*zz)*(1/r**2);h=np.maximum(1-v.v,0.)
            rows.append(v.chain(h**4,-4*h**3,12*h*h))
        return rows+[jet(np.ones(len(x.v))),c,.3*x*x*x,.3*y*y*y]

    def basis(self,u,p):
        key=(u.tobytes(),p.tobytes())
        if key in self.space:return self.space[key]
        pre=before_shear(u,p);X=shear(pre);flat=pre.copy()
        for sign,mask in ((1,u<=2),(-1,u>=3)):
            flat[mask,:,2]=0.;flat[mask,0,2]=sign*HEIGHT
        B=np.stack([np.stack(z.six(),axis=1) for z in self.features(*vec_jets(flat))],axis=-1)
        if len(self.space)>40:self.space.clear()
        self.space[key]=(pre,X,B);return pre,X,B

    def six(self,u,p,t,q,der=False):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        pre,X,B=self.basis(u,p)
        if t==0.:return (X,np.zeros((*X.shape,self.dim))) if der else X
        key=u.tobytes(),p.tobytes(),t,self.kind,self.par
        if key not in self.cache:
            if self.kind=='spin':
                Y,err=spin(pre,u,t,*self.par);self.max_error=max(self.max_error,err)
            else:Y=ruled(pre,u,t,self.par,self.rule)
            if len(self.cache)>280:self.cache.clear()
            self.cache[key]=Y
        w=np.array([t,4*t*(1-t),t*t*(1-t)])
        Z=self.cache[key]+B@np.tensordot(w,q.reshape(3,self.rank,3),axes=1)
        if not der:return Z
        J=np.zeros((*Z.shape,self.dim))
        for j,ww in enumerate(w):
            for i in range(3):J[:,:,i,j*3*self.rank+i:(j+1)*3*self.rank:3]=ww*B
        return Z,J


class NewMesh(FullMesh):
    def __init__(self,W,q,spec,extra):
        super().__init__(W,q,spec,extra);self.tau=.1*W.cfg['D_upper']

    def measure(self,q,beta,need,limit):
        # The negative curvature crosses the old seam. A single elliptic sign on the old side is inapplicable.
        return PoleMesh.measure(self,q,beta,need,limit)

    def residuals(self,q,ph,need,limit):
        from r935_actual_time_dependent_geometry_on_the_rounded_stadium_sphere import Mesh
        r,rows=Mesh.residuals(self,q,ph,need,limit)
        m=self.W.macro(q)[0]
        r['initial_D_upper']=self.W.cfg['D_upper'];r['material_lower_over_initial_upper_D']=m['exact_equal_weight_O3_rms']/r['initial_D_upper']
        r['signed_side_model_debt']=0.
        return r,rows
