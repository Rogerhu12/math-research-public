"""A single strictly positive angular clock from the actual saved latitude speeds, with both hard collars fixed."""
import numpy as np
from scipy.interpolate import BSpline
from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import step


def ranges(n,a,b):
    return np.r_[np.repeat(a,4),np.linspace(a,b,n-2)[1:-1],np.repeat(b,4)]


def step_primitive(t):return t**4*(2.5+t*(-3.+t))
def prime(t):return 30*t*t*(1-t)**2


class LatitudeArc:
    def __init__(self,parent,q,fixed,cfg,power):
        self.e=parent.cfg['open_fraction'];self.n=cfg['angular_nodes'];self.d=2*np.pi/self.n
        self.count=cfg['radial_rows'];self.knots=ranges(self.count,self.e,1-self.e)
        self.greville=np.array([np.mean(self.knots[i+1:i+4]) for i in range(self.count)])
        p=np.arange(self.n)*self.d;raw=[]
        for y in self.greville:
            S=parent.field('bridge',np.full(self.n,y),p,q);raw.append(np.linalg.norm(S[:,2],axis=1))
        speed=np.asarray(raw)
        if np.min(speed)<=0 or not np.isfinite(speed).all():raise ValueError('stored parent has a singular sampled latitude')
        co=(speed**2+cfg['speed_floor']**2)**(power/2);co/=np.mean(co,axis=1)[:,None]
        co[:3]=1.;co[-3:]=1.
        self.floor=float(np.min(co));self.raw_speed_range=[float(speed.min()),float(speed.max())]
        self.poly=BSpline(self.knots,co,3,axis=0);self.cache={};self.power=power
        self.twist=BSpline(self.knots,np.zeros(self.count),3);self.blend=1.
        # The additive shift has one value at each radial label for all material angles.
        # Fit its derivative to weighted mean mixed Gram rather than altering the angular speed.
        ys=np.linspace(self.e,1-self.e,cfg['twist_radii']);pp=(np.arange(cfg['twist_angles'])+.447)*2*np.pi/cfg['twist_angles']
        yy,uu=np.meshgrid(ys,pp,indexing='ij');T=parent.field('bridge',yy,uu,q)[:,1:3]
        A=self.forward(yy,uu);ay,ap=A[:,1],A[:,2]
        b0=np.einsum('nd,nd->n',T[:,0],T[:,1])
        g=np.einsum('nd,nd->n',T[:,1],T[:,1])
        # The d(alpha)=a_p dp factor cancels 1/a_p in F. Both finite expectations use the same labels.
        F=np.mean((b0-ay*g/ap).reshape(yy.shape),axis=1)
        G=np.mean((g/ap).reshape(yy.shape),axis=1)
        M=parent.frozen(ys,fixed);ids=np.arange(3,self.count-3)
        eye=np.eye(self.count);basis=BSpline(self.knots,eye,3)
        B=G[:,None]*basis(ys,1)[:,ids];K=basis(ys,2)[:,ids]
        des=np.vstack((B,cfg['twist_ridge']*K,np.eye(len(ids))*cfg['twist_anchor']))
        rhs=np.r_[F-M[:,0,1],np.zeros(len(ys)+len(ids))]
        coef=np.zeros(self.count);coef[ids]=np.linalg.lstsq(des,rhs,rcond=None)[0]
        self.twist=BSpline(self.knots,coef,3);self.twist_coefficients=coef.copy();self.twist_scale=0.

    def radial(self,ys):
        key=(ys.shape,ys.tobytes())
        if key in self.cache:return self.cache[key]
        x=np.clip(ys,self.e,1-self.e);A,B,C=(self.poly(x,j) for j in range(3))
        z=A.mean(axis=1)[:,None];zy=B.mean(axis=1)[:,None];zyy=C.mean(axis=1)[:,None]
        v=A/z;vy=(B-v*zy)/z;vyy=(C-2*vy*zy-v*zyy)/z
        result=[]
        for i,w in enumerate((v,vy,vyy)):
            # Collapse exactly to the identity on the open pieces and their boundaries.
            good=(ys>self.e)&(ys<1-self.e);w=np.where(good[:,None],w,1. if i==0 else 0.)
            ends=(w+np.roll(w,-1,axis=1))*self.d/2.
            prefix=np.column_stack((np.zeros(len(w)),np.cumsum(ends,axis=1)))
            result.append((w,prefix))
        if len(self.cache)>=130:self.cache.clear()
        self.cache[key]=result;return result

    def shift(self,ys):
        x=np.clip(ys,self.e,1-self.e)
        z=np.stack([self.twist(x,j) for j in range(3)],axis=1)
        coef=getattr(self,'twist_scale',0.);z*=self.blend*coef
        z[(ys<=self.e)|(ys>=1-self.e)]=0.
        return z

    def forward(self,y,v):
        y,v=np.broadcast_arrays(y,v);y=y.ravel();v=v.ravel();ys,i=np.unique(y,return_inverse=True)
        tabs=self.radial(ys);turn=np.floor(v/(2*np.pi));phi=v-2*np.pi*turn
        j=np.minimum((phi/self.d).astype(int),self.n-1);t=np.clip(phi/self.d-j,0.,1.);a=step(t);b=step_primitive(t)
        vals=[];der=[];seconds=None
        for n,(co,pref) in enumerate(tabs):
            left=co[i,j];dist=co[i,(j+1)%self.n]-left
            vals.append(pref[i,j]+self.d*(left*t+dist*b))
            der.append(left+dist*a)
            if n==0:seconds=dist*prime(t)/self.d
        C=self.blend;z=self.shift(ys)[i]
        return np.stack((2*np.pi*turn+(1-C)*phi+C*vals[0]+z[:,0],C*vals[1]+z[:,1],1-C+C*der[0],
                         C*vals[2]+z[:,2],C*der[1],C*seconds),axis=1)

    def inverse(self,y,p):
        y,p=np.broadcast_arrays(y,p);y=y.ravel();p=p.ravel();ys,i=np.unique(y,return_inverse=True)
        co,pre=self.radial(ys)[0];C=self.blend;z=self.shift(ys)[:,0]
        source=p-z[i];turn=np.floor(source/(2*np.pi));near=source-2*np.pi*turn
        cut=(1-C)*(self.d*np.arange(self.n+1))[None,:]+C*pre
        cell=np.empty(len(p),int)
        for j in range(len(ys)):
            here=np.flatnonzero(i==j);cell[here]=np.clip(np.searchsorted(cut[j],near[here],side='right')-1,0,self.n-1)
        left=1-C+C*co[i,cell];gap=C*(co[i,(cell+1)%self.n]-co[i,cell]);target=(near-cut[i,cell])/self.d
        if np.min(left)<=0 or np.min(left+gap)<=0:raise ValueError('nonpositive finite angular clock')
        lo=np.zeros(len(p));hi=np.ones(len(p))
        for _ in range(41):
            t=(lo+hi)/2;low=left*t+gap*step_primitive(t)<target
            lo=np.where(low,t,lo);hi=np.where(low,hi,t)
        v=2*np.pi*turn+self.d*(cell+(lo+hi)/2);A=self.forward(y,v)
        vy=-A[:,1]/A[:,2];vp=1/A[:,2]
        vyy=-(A[:,3]+2*A[:,4]*vy+A[:,5]*vy**2)/A[:,2]
        vyp=-(A[:,4]+A[:,5]*vy)*vp/A[:,2];vpp=-A[:,5]*vp**2/A[:,2]
        out=np.stack((v,vy,vp,vyy,vyp,vpp),axis=1)
        hard=(y<=self.e)|(y>=1-self.e)
        out[hard]=np.column_stack((p[hard],np.zeros(hard.sum()),np.ones(hard.sum()),np.zeros((hard.sum(),3))))
        return out

    def controls(self):
        return dict(power=self.power,blend=self.blend,twist_scale=self.twist_scale,radial_knots=self.knots.tolist(),
                    angular_coefficients=self.poly.c.tolist(),twist_coefficients=self.twist_coefficients.tolist(),
                    raw_speed_range=self.raw_speed_range,minimum_normalized_density_coefficient=self.floor)


def transform(Y,clock):
    # Both the position array (n,6,3) and every Cartesian design column (n,6,3,N) use the identical map.
    extra=(None,)*(Y.ndim-2)
    v,vy,vp,vyy,vyp,vpp=(clock[:,j][(slice(None),)+extra] for j in range(6))
    X,Xy,Xp,Xyy,Xyp,Xpp=(Y[:,j] for j in range(6))
    return np.stack((X,Xy+vy*Xp,vp*Xp,Xyy+2*vy*Xyp+vy**2*Xpp+vyy*Xp,
                     vp*Xyp+vy*vp*Xpp+vyp*Xp,vp**2*Xpp+vpp*Xp),axis=1)


def length_reading(R,q,fixed,ys,sets):
    M=R.frozen(ys,fixed);target=2*np.pi*np.sqrt(M[:,1,1]);all_reads=[]
    for count,offset in sets:
        pp=2*np.pi*(np.arange(count)+offset)/count;length=[]
        for y in ys:
            Y=R.field('bridge',np.full(count,y),pp,q)
            length.append(2*np.pi*np.mean(np.linalg.norm(Y[:,2],axis=1)))
        L=np.asarray(length);all_reads.append(dict(nodes=count,offset=offset,length=L.tolist(),
                         ideal_uniform_relative_angular_gram=(L/target)**2-1.))
    last=np.asarray(all_reads[-1]['ideal_uniform_relative_angular_gram'])
    ix=int(np.argmax(abs(last)))
    return dict(radial=ys.tolist(),fixed_circumference=target.tolist(),actual_integrals=all_reads,
        peak=[float(ys[ix]),float(last[ix])],maximum_nested_length_difference=float(np.max(abs(np.array(all_reads[-1]['length'])-
                                                                                                all_reads[0]['length']))),
        integrals_are_directed=False)
