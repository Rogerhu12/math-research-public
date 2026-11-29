"""One actual source and one complete fixed-material Dirichlet trial for R836.

Parent is a genuine R825 field at its fixed target, with its real position
reader, pose, cap normalizations and immutable source records recovered.
All candidate coordinates are real: two cap-mode pairs at each end, one
vertical center and every scalar C2 spline/trigonometric height coefficient.
The two horizontal centers and both full horizontal coefficient vectors come
from the same material Dirichlet solve. No material angle is relabelled.
"""
import numpy as np
from scipy.interpolate import BSpline
from r825_complete_cartesian_material_surface import ORDERS,masked,smooth,trig
from r825_paid_cap_and_material_carrier import BASE_LENGTH,RATIOS,REFERENCE,anchored
from r836_actual_design_curvature_and_material_harmonic_rows import actual_rows,design
from r825_native_cartesian_caps_and_full_tail import frame,trigs
from r825_paid_cap_and_material_carrier import center,token
from r785_actual_matched_pose_search import arrays
from math import comb
from r836_horizontal_dirichlet_full_qr import Material


class TrialSpace:
    def __init__(self,breakpoints,seams,degree):
        b=np.asarray(breakpoints,float)
        if len(b)<3 or b.ndim!=1 or np.any(np.diff(b)<=0) or degree<1:
            raise ValueError("invalid full physical material knots or harmonics")
        interior=sorted(set(b[1:-1]).union(seams))
        if interior[0]<=b[0] or interior[-1]>=b[-1]:
            raise ValueError("an ordinary internal C2 seam lies outside the selected positive caps")
        knots=[b[0]]*6
        for v in interior:
            knots.extend([v]*(3 if v in seams else 1))
        knots.extend([b[-1]]*6)
        size=len(knots)-6
        self.spline=BSpline(knots,np.eye(size),5,extrapolate=False)
        self.edge=(b[0],b[-1]);self.degree=degree;self.nr=size-6;self.na=2*degree+1
        self.nc=self.nr*self.na+1
        self.dimension=8+self.nc
        self.knots=np.asarray(knots)
        self.cap_scales=None

    def atlas(self,r,phi):
        r=np.asarray(r,float);phi=np.asarray(phi,float)
        if r.ndim!=1 or phi.ndim!=1 or np.any(r<self.edge[0]) or np.any(r>self.edge[1]):
            raise ValueError("outside the active material block")
        a,b=self.edge
        weight=smooth(r,a+.18*(b-a),b-.18*(b-a),True)
        # A single Cartesian center lift has zero angular derivatives.
        center=np.stack((weight[0],weight[1],np.zeros_like(r),weight[2],np.zeros_like(r),np.zeros_like(r)))
        radial=np.stack([self.spline(r,nu=i)[:,3:-3] for i in range(3)])
        return Atlas(self,r,phi,center,radial,trig(phi,self.degree))

    def unpack(self,x):
        x=np.asarray(x,float)
        if x.shape!=(self.dimension,) or not np.isfinite(x).all():
            raise ValueError("requires every actual positive cap and height coordinate")
        if self.cap_scales is None:raise ValueError("missing actual cap amplitude scales")
        return (x[:8]*self.cap_scales).reshape(2,2,2),x[8:]


class Atlas:
    def __init__(self,space,r,phi,center,radial,angular):
        self.space,self.r,self.phi=space,r,phi
        self.center,self.radial,self.angular=center,radial,angular

    def block(self,indices,orders):
        """Fields requested on one physical radial block; prioritize true compact support."""
        rid=np.flatnonzero(np.any(self.radial[:,indices,:]!=0.,axis=(0,1)))
        aid=np.arange(self.space.na)
        ids=np.r_[0,1+(rid[:,None]*self.space.na+aid).ravel()]
        vals=[]
        for i in orders:
            a,b=ORDERS[i]
            basis=self.radial[a][indices][:,rid][:,None,:,None]*self.angular[b][None,:,None,:]
            arr=basis.reshape((len(indices),len(self.phi),len(rid)*len(aid)))
            first=np.broadcast_to(self.center[i,indices,None,None],(len(indices),len(self.phi),1))
            vals.append(np.concatenate((first,arr),axis=-1))
        return ids,vals

    def apply(self,x):
        x=np.asarray(x,float)
        if x.ndim!=2 or len(x)!=self.space.nc:
            raise ValueError("the complete marked C2 field coefficient vector is required")
        u=x[1:].reshape(self.space.nr,self.space.na,x.shape[-1])
        result=[]
        for j,(a,b) in enumerate(ORDERS):
            field=np.einsum("ri,pk,ikc->rpc",self.radial[a],self.angular[b],u,optimize=True)
            result.append(self.center[j,:,None,None]*x[0]+field)
        return np.stack(result)


class ParentBand:
    """Base.native_basis provides authenticated old rows and original R734 modes on new strips."""

    def __init__(self,base,depth):
        self.base=base;self.depth=int(depth)
        if self.base.previous is None or self.base.previous.level!=1.:
            raise ValueError("a real R825 fixed-target parent and its complete cap system are required")
        self.C=self.base.C;self.theta=self.base.theta
        self.amplitude=self.base.base_amp.copy()
        self._saved={}

    def _build(self,r,phi):
        # Keep the actual values of each immutable parent block keyed by both physical grids.
        z=self.base.native_basis(r,phi)
        source=z["original"].copy()
        done=z["in_original_domain"].copy()
        lifts=np.zeros((8,*source.shape))
        for i,s in enumerate((-1,1)):
            ids=z[f"indices{i}"];raw=z[f"basis{i}"]
            if not len(ids):continue
            perturb=np.zeros_like(raw[1:])
            for ir,rv in enumerate(r[ids]):
                true=self.base.native.at(s,rv)
                W,Wp=center(true["slope"]),center(true["slope_prime"])
                for zidx,j in enumerate((2,3)):
                    f,fp,fpp=map(center,true["modes"][str(j)]);jj=j*j
                    ar=((rv*W*fp-jj*W*f)/(jj-1),-W*fp,-Wp*fp-W*fpp)
                    for branch,(ac,bs) in enumerate(((1.,0.),(0.,1.))):
                        branch_rows=perturb[2*zidx+branch]
                        for ordinal,(rd,q) in enumerate(ORDERS):
                            for k in range(q+1):
                                branch_rows[ordinal,ir]+=comb(q,k)*ar[rd]*(
                                    trigs(j,ac,bs,phi,q-k)[:,None]*frame(phi,k)
                                    +trigs(j,ac,bs,phi,q-k+1)[:,None]*frame(phi,k+1)/jj)
                            branch_rows[ordinal,ir,:,2]+=(f,fp,fpp)[rd]*trigs(j,ac,bs,phi,q)
            if i==0:perturb=perturb@self.base.axis.T
            missing=~done[ids]
            if np.any(missing):
                # Carry the true total cap at newly exposed radii, including a nonzero predecessor.
                installed=np.stack([self.base.native.cap(s,rv,phi,self.amplitude[i]) for rv in r[ids[missing]]],axis=1)
                if i==0:installed=anchored(installed,self.base.axis,self.C)
                source[:,ids[missing]]=installed
            done[ids]=True
            dist=np.array([float(s*(REFERENCE-self.base.native.exact(v)/RATIOS[s])) for v in r[ids]])
            edge=float(BASE_LENGTH)/(2**self.depth)
            stop=min(.76*float(BASE_LENGTH),1.9*edge)
            cutoff=smooth(dist,edge,stop,True)
            cutoff[1]*=-s/float(RATIOS[s]);cutoff[2]/=float(RATIOS[s])**2
            for j in range(4):
                lifts[4*i+j][:,ids]=masked(perturb[j],cutoff)
        if not np.all(done):
            raise ValueError("a newly exposed material radius has no actual physical source")
        return dict(parent=source,lifts=lifts,E=z["E"],Er=z["Ep"],r=r,phi=phi)

    def prepare(self,r,phi):
        key=token(r,phi)
        if key not in self._saved:
            record=arrays(self.base.b,"r836_one_original_field_and_true_increment_"+str(self.depth)+"_"+self.base.parentsig+"_"+key,
                          lambda:self._build(r,phi))
            self._saved[key]=tuple(record[k] for k in ("parent","lifts","E","Er"))
        return self._saved[key]

    def calibrate(self,space,radius,angles,length):
        def calc():
            peaks=np.zeros((len(radius),8))
            for g,(r,phi) in enumerate(zip(radius,angles,strict=True)):
                modes=self.prepare(r,phi)[1]
                rr=r[:,None]
                for k,unit in enumerate((1/length,1.,1/rr,length,length/rr,length/rr**2)):
                    values=np.linalg.norm(modes[:,k],axis=-1)*unit
                    peaks[g]=np.maximum(peaks[g],np.max(values,axis=(1,2)))
            top=peaks.max(axis=0)
            if np.any(top<=0) or not np.isfinite(1/top).all():
                raise FloatingPointError("a real cap mode lost every resolved C2 component")
            return dict(peaks=peaks,scales=1/top)
        ident=token(*radius,*angles,[length])
        record=arrays(self.base.b,"r836_all_eight_true_cap_column_scales_"+self.base.parentsig+"_"+ident,calc)
        space.cap_scales=record["scales"]

    def independent(self,cuts,phi,delta,amp):
        actual=[]
        for i,side in enumerate((-1,1)):
            point=self.base.native.cap(side,float(cuts[i]),phi,self.amplitude[i]+amp[i])
            actual.append(anchored(point,self.base.axis,self.C+delta) if i==0 else point)
        return np.stack(actual,axis=1)


class MaterialGrid:
    def __init__(self,space,band,r,phi,level):
        self.space=space;self.band=band;self.level=float(level)
        self.atlas=space.atlas(r,phi);self.r=self.atlas.r;self.phi=self.atlas.phi
        self.parent,self.cap,self.E,self.Er=band.prepare(self.r,self.phi)
        self.G,self.Ginv,self.lower,self.K=design(self.parent,self.r,self.E,self.Er,self.level)

    def position(self,x,horizontal):
        amp,z=self.space.unpack(x)
        shape=np.column_stack((horizontal,z))
        return self.parent+self.atlas.apply(shape)+np.einsum("a,adrpc->drpc",amp.ravel(),self.cap,optimize=True)

    def seed(self,x):
        amp,z=self.space.unpack(x)
        base=self.parent+np.einsum("a,adrpc->drpc",amp.ravel(),self.cap,optimize=True)
        base[...,2]+=self.atlas.apply(z[:,None])[...,0]
        return base

    def diagnostic(self,x,horizontal):
        actual=self.position(x,horizontal)
        d=actual_rows(actual,self.G,self.Ginv,self.lower,self.K)
        d.update(unscaled=actual,reference=self.parent,E=self.E,Ep=self.Er)
        return d

    def columns(self,which):
        """Each genuine parameter variation at fixed physical labels; output full 6-vector change before elimination."""
        if which<0 or which>=self.space.dimension:raise IndexError(which)
        if which<8:return self.space.cap_scales[which]*self.cap[which]
        co=np.zeros((self.space.nc,1));co[which-8]=1.
        val=self.atlas.apply(co)[...,0]
        out=np.zeros_like(self.parent);out[...,2]=val
        return out


def prepare_leaf(grid,seed,indices,radial_weights):
    p=np.asarray(grid.phi,float)
    if len(p)<3 or not np.allclose(p,p[0]+2*np.pi*np.arange(len(p))/len(p),rtol=0.,atol=32*np.finfo(float).eps):
        raise ValueError("horizontal energy requires a full uniformly spaced half-open angular period")
    ids,(br,bp)=grid.atlas.block(indices,(1,2))
    n=len(indices)*len(grid.phi)
    wr=np.broadcast_to(radial_weights[indices,None]*(2*np.pi/len(grid.phi)),(len(indices),len(grid.phi))).ravel()
    q=grid.G[indices]
    u,v=seed[1,indices,:,2],seed[2,indices,:,2]
    mat=Material.from_metric(*(a.ravel() for a in (q[...,0,0],q[...,0,1],q[...,1,1],u,v)))
    br=br.reshape((n,len(ids)));bp=bp.reshape((n,len(ids)))
    ar=seed[1,indices,:,:2].reshape(n,2);ap=seed[2,indices,:,:2].reshape(n,2)
    M=mat.energy_rows(br,bp,wr);b=mat.energy_rows(ar,ap,wr)
    return ids,M,b,(mat,br,bp,ar,ap,wr)


def derivative_leaf(geometry,indices,ids,dseed):
    mat,br,bp,ar,ap,wr=geometry
    dhr=dseed[1,indices,:,2].ravel();dhp=dseed[2,indices,:,2].ravel()
    dlogw,dbeta=mat.derivative(0.,0.,0.,dhr,dhp)
    dM=mat.row_derivative(br,bp,0.,0.,wr,0.,dlogw,dbeta)
    db=mat.row_derivative(ar,ap,dseed[1,indices,:,:2].reshape(-1,2),
                          dseed[2,indices,:,:2].reshape(-1,2),wr,0.,dlogw,dbeta)
    return ids,dM,db
