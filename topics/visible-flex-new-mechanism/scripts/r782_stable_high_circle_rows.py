"""Equivalent, scaled physical c and c_phi on the two actual R772 high-order zero circles.

Use unit normals BEFORE the constant cap rotation. The full physical R772
rows/3D curl stay present. Only the additional two normalized circle blocks
are evaluated by this cancellation-free local expression.
"""
import hashlib
import json
import numpy as np
from r758_material_jet_and_angles import J, sine, cosine, root, implicit
from r764_positive_slope_lambert import curve, circle_velocity, tail
from r772_full_development import rows_for
from r772_true_cap_rows import RAY_DEGREES
from r772_cartesian_full_shell import Field as OriginalField


class ExactCircles:
    def __init__(self,book,frame,space):
        # All material evaluations, including the scalar cap normalization, are
        # durable. Angle-dependent n_t/e at a perturbed x belongs to its own
        # direction/column/real-trial unit.
        original_key=frame.cal['r767_receipt']['key']
        ident=dict(material=original_key,labels=space.labels,
                   radial_sha256=hashlib.sha256(frame.r.tobytes()).hexdigest(),
                   angle_sha256=hashlib.sha256(frame.phi.tobytes()).hexdigest())
        token=hashlib.sha256(json.dumps(ident,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        def evaluate():
            result=self.prepare(frame,space)
            result['identity']=ident
            book.counts['new_stable_circle_basis_sets']+=1
            book.counts['new_stable_circle_nonray_labels']+=result['evaluated_radial_labels']
            return result
        saved=book.once('r782_circle_basis_'+token,'circle_basis',evaluate)
        self.index=saved['index']
        self.r=saved['radius']
        self.phi=frame.phi[None,:]
        self.basis=saved['basis']
        self.columns=set(saved['columns'])
        self.unit=saved['unit']

    @staticmethod
    def prepare(frame,space):
        r=frame.r
        index=np.array([int(np.argmin(abs(r-x))) for x in (.085,.21)])
        radius=r[index,None]
        if not np.array_equal(radius[:,0],np.array([.085,.21])):
            raise ValueError('A true R764 circle is missing.')
        mat=frame.original.mat; ids=index
        if any(np.any(mat[k][ids]!=0.) for k in ('w','wp')) or np.any(mat['m'][ids]!=1.):
            raise ValueError('Expected the actual zero slope, zero radial derivative and unit mass.')
        rad=r[:,None];w=J(mat['w'][:,None],mat['wp'][:,None])
        m=J(mat['m'][:,None],mat['mr'][:,None]);mu=w*w/(m*(1+m))
        native=[z for z in space.labels if z[0] not in RAY_DEGREES.values()]
        raw=rows_for(rad,mu,w,frame.cal,native,frame.cal['r767_receipt'])
        by_label={}
        for lab,row in zip(native,raw):
            dv=row[1]
            def pick(a):return np.broadcast_to(a,(len(r),1))[ids].copy()
            by_label[lab]=(pick(dv.value),pick(dv.jet(1,0)))
        shape=(2,1);zz=np.zeros(shape)
        basis=[]
        columns={3}
        for i,label in enumerate(space.labels,4):
            v,vr=by_label.get(label,(zz,zz))
            if np.any(v!=0.) or np.any(vr!=0.):
                basis.append((i,label[1],label[2],v,vr))
                columns.add(i)
        seed=frame.cal['r767_receipt']['seed']['blocks']
        for i,ix in enumerate(ids):
            pieces=[(b,int(k)) for b in seed for k in np.flatnonzero(b['i']==ix)]
            if len(pieces)!=1:raise ValueError('Expected exactly one genuine high-circle seed branch.')
            block,k=pieces[0]
            if (block['center']!=radius[i,0] or block['delta'][k]!=0 or block['chi'][k]!=1 or
                block['comp'][k]!=0 or block['comp_r'][k]!=0 or block['bcomp'][k]!=0):
                raise ArithmeticError('The true local characteristic seed differs from its circle restriction.')
        _,_,_,_,_,unit=tail(radius,J(zz),J(zz),1.,1.)
        return dict(index=index,radius=radius,basis=basis,columns=sorted(columns),unit=unit,
                    evaluated_radial_labels=len(native))

    def read(self,x):
        gain=-x[3]*self.unit
        if not 1.e-5<x[3].real<.01:raise FloatingPointError('Actual R772 circle scale left its domain.')
        shape=(2,self.phi.size)
        target=J(self.phi,dp=1.)
        def native(t,slopes=False):
            val=J(np.zeros((2,1)));dt=J(0.);dr=J(0.)
            for i,j,kind,a,ar in self.basis:
                if kind=='sin':z,zt=sine(j*t),j*cosine(j*t)
                else:z,zt=cosine(j*t),-j*sine(j*t)
                val+=x[i]*a*z;dt+=x[i]*a*zt
                if slopes:dr+=x[i]*ar*z
            return (val,dt,dr) if slopes else (val,dt)
        def real(t):
            z,d=native(J(t))
            return np.broadcast_to(z.value.real,shape),np.broadcast_to(1+d.value.real,shape)
        width=1.+sum(abs(x[i].real)*np.max(abs(a)) for i,j,k,a,ar in self.basis)
        t,_=implicit(target,(shape,real,native),width)
        _,dt,dr=native(t,True)
        v,vp,vs,prim=curve(t);cs,sn=cosine(t),sine(t)
        X=(1-vp)*cs-v*sn;Y=(1-vp)*sn+v*cs
        # v+v'' = vs. d/dt[(1-v')e_t+v e_phi] = -vs e_t + e_phi.
        Xt=-vs*cs-sn;Yt=-vs*sn+cs
        zz=X*X+Y*Y;zz1=X*Xt+Y*Yt
        A=root(1-gain*gain*zz/4)
        nx,ny=gain*A*X,gain*A*Y;nz=1-gain*gain*zz/2
        # n_t/gain: no subtraction of order-one tangents or division of a residual by gain.
        At=-gain*gain*zz1/(4*A)
        tangent=(A*Xt+At*X,A*Yt+At*Y,-gain*zz1)
        north=(nx,ny,1+nz)
        bx=[f-nx*z/(1+nz) for f,z in zip((1,0,0),north)]
        by=[f-ny*z/(1+nz) for f,z in zip((0,1,0),north)]
        spin=target+gain*gain*(-v+prim)/2
        co,si=cosine(spin),sine(spin)
        p=sum(((co*a+si*b)*v for a,b,v in zip(bx,by,tangent)),J(0.))
        u=sum(((-si*a+co*b)*v for a,b,v in zip(bx,by,tangent)),J(0.))
        dr+=circle_velocity(t,gain)[0]/self.r
        val=(-self.r*dr*u-p)/(1+dt)
        return np.stack([np.broadcast_to(z,shape) for z in (val.value,val.jet(0,1))])

    def weighted(self,x,opt):
        return self.read(x).reshape(-1)*opt['high_weight']/np.sqrt(self.phi.size)


class Field(OriginalField):
    def __init__(self,book,source,opt,stage,detail,sp):
        super().__init__(book,source,opt,stage,detail,sp)
        self.circle=ExactCircles(book,self.frame,sp)
        # Cross-check with the original, rotated full-grid Gauss normal and its
        # physical derivatives on every newly perturbed evaluation.
        original_read=self.frame.read
        def read(sp,x):
            data=original_read(sp,x)
            geo=data['canonical'];ids=self.circle.index
            self.world=np.stack([geo[k][ids]/data['signed_scale'] for k in ('scalar','scalar_phi')])
            return data
        self.frame.read=read
        self.world=None

    def replace_high(self,observation,x,opt):
        result=dict(observation)
        start=3*len(self.r);stop=start+4*len(self.phi)
        glob=np.array(observation['global_rows'],copy=True)
        exact=self.circle.read(x)
        prior=glob[start:stop].copy()
        glob[start:stop]=opt['high_weight']*exact.ravel()/np.sqrt(len(self.phi))
        result['R782_old_high_rows']=prior
        result['global_rows']=glob
        result['norm']=float(np.linalg.norm(np.r_[result['rows'].real.ravel(),glob.real]))
        if result['read'] is not None:
            report=dict(result['read'])
            report['R772_original_high_circle_tangent_projection']=report['high_c_over_e']
            report['high_c_over_e']=[float(abs(z).max()) for z in exact]
            report['R782_old_vs_stable_scaled_rows_max']=float(abs(prior-glob[start:stop]).max())
            result['read']=report
        return result

    def evaluate(self,sp,x,opt,physical_read=True):
        seen=super().evaluate(sp,x,opt,physical_read)
        result=self.replace_high(seen,x,opt)
        result['R782_full_frame_stable_high_rows']=opt['high_weight']*self.world.ravel()/np.sqrt(len(self.phi))
        return result
