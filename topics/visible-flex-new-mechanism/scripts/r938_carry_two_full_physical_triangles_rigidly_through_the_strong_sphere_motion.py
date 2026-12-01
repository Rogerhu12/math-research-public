"""Rigid physical triangles on complete material cores with transition-collar and endpoint variations."""
import numpy as np
from itertools import product
from scipy.spatial.transform import Rotation
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_physical_triangular_replacement_of_the_two_signed_curvature_patches_on_the_compact_sphere import (
    ConvexPatchMotion, canonical, patches, product_columns, ramp, ray, times_scalar, windows)
from r938_joint_temporal_endpoint_and_interior_curvature_corrections_on_the_four_change_sphere import TimePulses,curvature_product
from r938_two_dimensional_registered_material_charts_and_both_tangent_jets_of_the_actual_strong_sphere import (
    compose, constant, prod, reciprocal)
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SCALE
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import cofactor


def disjoint(plans):
    if len(plans)!=2:return False
    a,b=plans
    x,y=a['label'],b['label']
    if x[:2]!=y[:2]:return False
    return max(abs(x[2]-y[2]),abs(x[3]-y[3]))>a['width']+b['width']+1.e-12


def tip_guard(motion,M):
    # On the whole physical material level this is the squared first component
    # of the re-registered wide unit ray. Both native wide extremal rays give 1.
    X=motion.rechart(M,0.)[0]/SCALE
    denom=sum(prod(z,z) for z in np.moveaxis(X,2,0))
    low=np.maximum(0.,.05**2-denom[:,0])
    denom=denom+compose(denom,low**4,-4*low**3,12*low**2)
    ratio=prod(prod(X[:,:,0],X[:,:,0]),reciprocal(denom))
    return ramp((.99**2*constant(np.ones(len(M)))-ratio)/(.99**2-.9**2))


def plans_on_signed_regions(motion,centers,locked,width,inner,turn):
    """Start at each true extremum; a locked or tapered center may move inside its signed region."""
    if len(centers)!=2:return []
    choices=[]
    for center in centers:
        axis,side,u,v=center
        def signed_K(M):
            return float(curvature_product(TimePulses.field(motion,motion.static(M),1.))[0])
        origin=signed_K(chart([center]))
        if not np.isfinite(origin) or origin==0:return []
        options=[]
        for du,dv in ((0,0),(.25,0),(-.25,0),(0,.25),(0,-.25)):
            lab=canonical(axis,side,(u+width*du,v+width*dv))
            option=patches([lab],locked,width,inner,turn)
            if not option:continue
            try:
                M=chart([lab]);p=windows(M,option[0])
                if p is None or not side*M[0,0,axis]/SCALE[axis]>.1:continue
                X=motion.rechart(M,0.)[0][0,0]/SCALE;den=float(X@X)
                if not den>.05**2 or not float(X[0]**2)<.9**2*den:continue
                K=origin if lab==tuple(center) else signed_K(M)
                if not np.isfinite(K) or K*origin<=0:continue
                option[0].update(signed_region_origin=list(center),received_center_K=K)
                options.append(option[0])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):
                continue
        choices.append(options)
    return next((list(pair) for pair in product(*choices) if disjoint(pair)),[])


class CarriedTriangles(ConvexPatchMotion):
    def configure(self,specs,amount):
        super().configure(specs,amount)
        self._carried_cache={}

    def parts(self,M):
        k=id(M)
        if k not in self._window_cache:
            if len(self._window_cache)>128:self._window_cache.clear()
            parts=[]
            for s in self.specs:
                patch=windows(M,s)
                if patch is not None:
                    ids,w,bary=patch
                    patch=ids,prod(w,tip_guard(self,M[ids])),bary
                parts.append(patch)
            self._window_cache[k]=(M,parts)
        return self._window_cache[k][1]

    def core_witnesses(self):
        """Floating strict-interior witnesses. The open set is where every factor stays one."""
        if not self.specs:return []
        witnesses=[]
        for s,initial in zip(self.specs,self.anchors(1.),strict=True):
            label=s['label'];axis,side,u,v=label
            M=chart([label]);height=float(side*M[0,0,axis]/SCALE[axis])
            X=self.rechart(M,0.)[0][0,0]/SCALE
            den=float(X@X)
            if not den>.05**2:raise ValueError('wide ray denominator in the taper at the proposed core center')
            ratio=float(X[0]**2/den)
            patch=windows(M,s)
            if patch is None:raise ValueError('center is outside its material rectangle')
            ids,w,bary=patch
            total=prod(w,tip_guard(self,M[ids]))
            if not (len(ids)==1 and 0<s['inner']<1 and height>.1 and ratio<.9**2 and
                    np.array_equal(total[0],[1.,0.,0.,0.,0.,0.])):
                raise ValueError('a center is outside the strict common unit window of its actual cutoffs')
            A=initial[0][:,0]
            area=float(np.linalg.norm(np.cross(A[1]-A[0],A[2]-A[0])))
            planar=bary@A
            jac=float(np.linalg.norm(np.cross(planar[0,1],planar[0,2])))
            if not (np.isfinite([area,jac]).all() and area>1.e-12 and jac>1.e-12):
                raise ValueError('degenerate actual triangle or nonimmersed material center')
            witnesses.append(dict(label=list(label),height=height,wide_axial_fraction_squared=ratio,
                actual_window_jet=total[0].tolist(),physical_anchor_double_area=area,center_area_jacobian=jac))
        return witnesses

    def prepare(self,specs,turn_fraction):
        self.configure(specs,1.)
        if not disjoint(self.specs):raise ValueError('two patches need separated entire rectangles')
        for s,c,w in zip(self.specs,self.anchors(1.),self.anchors(0.),strict=True):
            a=c[0][:,0];b=w[0][:,0];a=a-a.mean(axis=0);b=b-b.mean(axis=0)
            cross=np.linalg.norm(np.cross(a[1]-a[0],a[2]-a[0]))
            if cross<=1.e-12:raise ValueError('collapsed initial triangle')
            u,_,vt=np.linalg.svd(a.T@b)
            fix=np.diag([1.,1.,np.linalg.det(vt.T@u.T)])
            R=vt.T@fix@u.T
            s['rotation_vector']=(turn_fraction*Rotation.from_matrix(R).as_rotvec()).tolist()
            s['initial_double_area_float']=float(cross)
        self.configure(self.specs,1.)
        return self.core_witnesses()

    def field(self,setup,t,cached_parent=None,grad=False):
        if grad:raise ValueError('a transported triangle uses independent initial and current columns')
        value=TimePulses.field(self,setup,t,cached_parent,False)
        if not self.specs or not self.amount:return value
        value=value.copy()
        for spec,part,a,b in zip(self.specs,self.parts(setup[0]),self.anchors(1.),self.anchors(t),strict=True):
            if part is None:continue
            ids,w,bary=part
            A=a[0][:,0];B=b[0][:,0]
            R=Rotation.from_rotvec(times_scalar(1.-t)*np.asarray(spec['rotation_vector'])).as_matrix()
            carried=(bary@(A-A.mean(axis=0)))@R.T
            carried[:,0]+=B.mean(axis=0)
            value[ids]+=product_columns(self.amount*w,carried-value[ids])
        return value

    def directional(self,setup,t,cols):
        slot,basis,axis=cols.T
        wt=self.weights(t)[slot];wi=self.weights(1.)[slot]
        eye=np.eye(3)[axis]
        def native(B,weights):
            return B[:,:,basis,None]*(weights[:,None]*eye)[None,None,:,:]
        base=TimePulses.shape_basis(self,setup,t)
        out=native(base,wt)
        for spec,part,a,b in zip(self.specs,self.parts(setup[0]),self.anchors(1.),self.anchors(t),strict=True):
            if part is None:continue
            ids,w,lam=part
            A=native(a[2],wi)[:,0];B=native(b[2],wt)[:,0]
            R=Rotation.from_rotvec(times_scalar(1.-t)*np.asarray(spec['rotation_vector'])).as_matrix()
            v=np.einsum('nja,akd->njkd',lam,A-A.mean(axis=0))@R.T
            v[:,0]+=B.mean(axis=0)
            n=len(ids);k=len(cols)
            out[ids]+=product_columns(self.amount*w,(v-out[ids]).reshape(n,6,3*k)).reshape(n,6,k,3)
        return out

    def pair(self,one,two,t,unused,tau,order=8,derivative=False):
        if derivative:raise ValueError('use independent current and initial contact columns')
        if order!=8:return super().pair(one,two,t,unused,tau,order,False)
        # DesignShell evaluates each ordered near chord. Feed it the worse of the
        # two separately transported quadrature rules; a zero speed in either is kept.
        readings=[]
        for n in (4,8):
            item=super().pair(one,two,t,unused,tau,n,False)
            if item is None:return None
            v=item[1];sq=v['average_tangent_squared']
            if not np.isfinite(sq) or not np.isfinite(v['signed_physical_projection_per_material_length_squared']):
                raise ArithmeticError('nonfinite transported ordered quadrature')
            severity=abs(2*tau*v['signed_physical_projection_per_material_length_squared'])/sq if sq>0 else np.inf
            readings.append((severity,item))
        return max(readings,key=lambda x:x[0])[1]

    def contact_derivative(self,one,two,t,tau,order,cols):
        data=self.setup_pair(tuple(one),tuple(two),order)
        if data is None or data['one_material_point']:return None
        line=self.field(data['line_seeds'],t);source=self.field(data['source_seeds'],t)
        J=source[:,1].T;cof=cofactor(J);nu=data['nu'];c=cof@nu
        w=data['weights'];v=w*(1-data['times'])
        U=w@line[:,1];F=v@line[:,3];sq=U@U;cn=np.linalg.norm(c)
        if not cn>0 or not sq>0:return None
        W=self.directional(data['line_seeds'],t,cols)
        dJ=self.directional(data['source_seeds'],t,cols)[:,1].transpose(1,2,0)
        dc=np.zeros((len(cols),3))
        for ax in range(3):
            j=(ax+1)%3;k=(ax+2)%3
            dc+=nu[ax]*(np.cross(dJ[:,:,j],J[:,k])+np.cross(J[:,j],dJ[:,:,k]))
        ddet=np.einsum('kij,ij->k',dJ,cof)
        dU=np.einsum('i,ikd->kd',w,W[:,1]);dF=np.einsum('i,ikd->kd',v,W[:,3])
        I=c@F+(J[:,0]@cof[:,0])*data['source_flux']
        dI=dc@F+dF@c+ddet*data['source_flux'];den=cn*sq
        dd=(dc@(c/cn))*sq+2*cn*(dU@U)
        return 2*tau*I/den,2*tau*(dI-I/den*dd)/den
