"""R862. True W and all three Cartesian components on the whole fixed material.

The q-independent inputs have their own exact debit. The root preparation only
chooses coefficients of one shared C2 numerical correction. The reported raw
position and all six derivatives come from that same field at every readout.
"""
from fractions import Fraction as Q
import numpy as np
from r851_native_paid_book import aid
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
from r860_whole_positive_outer_collar import CUT,unpack
from r860_shared_exact_hard_seam import OUT,RIM,SIM
from r860_enclosed_material_metric_and_hard_traces import (Target,material_table,exact_directions,
                                                           midpoint,log_basis)
from r860_full_cartesian_trial_and_material_forms import ORD,radial_table,angular
from r862_single_synchronized_world_tensor import coeff,sync,at


def labels(stage):
    old=stage['old_basis']
    rr=[('cheb',j) for j in range(old[0]+1)]+[(name,j) for j in range(1,old[1]+1)
                                          for name in ('log_cos','log_sin')]
    aa=[(0,'c')]+[(j,s) for j in range(1,stage['angle']+1) for s in ('c','s')]
    return [('bridge',)]+[('old',n,k,j,s,c) for n,k in rr for j,s in aa for c in range(3)]+[
            ('material',k,j,s,c) for k in range(2,stage['true_degree']+1) for j,s in aa for c in range(3)]+[
            ('design',tag,k) for tag in range(2) for k in range(stage['design']+1)]


def lower_degree(q,old,new):
    before=labels(old);after=labels(new)
    if not set(before)<=set(after) or len(before)!=len(q):
        raise ValueError('field prolongation would discard actual spatial controls')
    d=dict(zip(before,q,strict=True))
    return np.array([d.get(k,0.) for k in after])


def soft_order(t,degree):
    # Radial derivative of the very same clamped log-design basis.
    from numpy.polynomial import Chebyshev,Polynomial
    x=Polynomial([0.,1.]);u=x/T0
    poly=.3*64*(x*(1-x))**3*(1-u**3*(10-15*u+6*u*u))
    mode=poly*Chebyshev.basis(degree,domain=[0,1]).convert(kind=Polynomial)
    return np.where(t<T0,mode.deriv()(t),0.)


class Lattice:
    def __init__(self,parent,t,phi):
        self.parent=parent
        self.t=np.asarray(t,float);self.phi=np.asarray(phi,float)
        if self.t.ndim!=1 or self.phi.ndim!=1 or np.any(np.diff(self.t)<=0):
            raise ValueError('true R862 radial and angular material labels required')
        self.key=[parent.key,aid(self.t),aid(self.phi)]
        self.old=parent.donor.read(self.t,self.phi)
        if self.old.shape!=(7,len(t),len(phi),3):
            raise ValueError('the actual R860 physical donor did not supply seven ordered complete jets')
        # The base has the actual spherical cut and immutable flat disk geometry.
        # The two-axis corrected seed is supplied as an independent C2 chart;
        # a simple width interpolation by itself has a known excessive curvature.
        self.base=self.old.copy()
        inside=self.t<=T0
        if inside.any():
            jets=parent.seed.jet(self.t[inside,None],self.phi[None,:],orders=ORD)
            self.base[:,inside]=np.stack([jets[o] for o in ORD])
        outside=~inside
        cap={}
        if outside.any():
            for j in np.flatnonzero(outside):
                tt=self.t[j]
                d=CUT*(1-Q.from_float(float(tt)))/(1-Q.from_float(T0))
                z=parent.raw_collar(d)
                cap[float(tt).hex()]=dict(source_enclosure=z)
                val,dz,ddz=[midpoint(unpack(z[k]))[0] for k in ('z','z_R','z_RR')]
                c=np.cos(self.phi);s=np.sin(self.phi);o=c*0;one=o+1
                r=float(RIM-SIM*d);v=float(OUT)
                self.base[:,j]=np.stack([np.stack(u,-1) for u in (
                    (r*c,r*s,val*one),(v*c,v*s,v*dz*one),(-r*s,r*c,o),(o,o,v*v*ddz*one),
                    (-v*s,v*c,o),(-r*c,-r*s,o),(o,o,o))])
        self.cap=cap
        st=parent.stage
        self.raw_w=parent.weights.observed(self.t)
        self.w=self.raw_w['radial']
        self.werr=self.raw_w['absolute_error']
        self.rad=radial_table(self.t,(st['old_basis'][0],st['angle'],st['old_basis'][1]))
        self.ang={(j,k):angular(self.phi,j,k) for j in range(st['angle']+1)
                           for k in (('c',) if j==0 else ('c','s'))}
        self.tags=labels(st)
        self.dt=exact_directions(self.t,st['design'])
        self.mtable=parent.material(self.t,cap)
        self.m,self.D=self.mtable['m'],self.mtable['D']
        self.md=np.empty(len(self.t))
        for i,x in enumerate(self.t):
            if x<=T0:
                self.md[i]=midpoint(parent.target.central(x)[0][1])[0]
            else:
                item=cap[float(x).hex()]['source_enclosure']
                v=midpoint(unpack(item['z_R']))[0];vv=midpoint(unpack(item['z_RR']))[0]
                self.md[i]=float(OUT)**2*v*vv/np.hypot(1.,v)
        self.dlog=np.stack([soft_order(self.t,k) for k in range(st['design']+1)],axis=1)

    def linear(self,tag):
        if tag[0]=='bridge':return self.old-self.base
        if tag[0]=='design':return None
        if tag[0]=='old':
            _,name,k,j,trig,component=tag;r=self.rad[name,k]
        else:
            _,k,j,trig,component=tag;r=self.w[k-2]
        a=self.ang[j,trig]
        ans=np.zeros_like(self.old)
        ans[...,component]=np.stack([r[i,:,None]*a[d,None,:] for i,d in ORD])
        return ans

    def raw(self,q):
        F=self.base.copy()
        st=self.parent.stage
        for i in np.flatnonzero(q[:-2*(st['design']+1)]):
            F+=q[i]*self.linear(self.tags[i])
        q0,q1=q[-2*(st['design']+1):].reshape(2,-1)
        m0=np.exp(self.dt@q0)
        m=self.m*m0
        return F,m,self.D*np.exp(self.dt@q1),m0*(self.md+self.m*(self.dlog@q0))

    def material_source_error(self,q):
        # First radial, first angular and all second derivative observations
        # for the underlying exact W fields, at the actual physical labels.
        err=np.zeros((7,len(self.t)))
        for tag,qi in zip(self.tags,q,strict=True):
            if not qi or tag[0]!='material':continue
            _,k,j,trig,component=tag
            for h,(d,s) in enumerate(ORD):
                err[h]+=abs(qi)*j**s*self.werr[k-2,d]
        return err


class World:
    def __init__(self,book,donor,seed,weights,collar,stage,config,ident):
        self.book,self.donor,self.seed,self.weights,self.collar=book,donor,seed,weights,collar
        self.stage,self.cfg=stage,config
        self.key=[ident,'r862_whole_single_world',stage]
        self.target=Target(collar)
        self._cap_cache={};self._metric={};self._grids={};self._states={}
        self.offset=();self.offset_id=None;self.seam_anchor=None
        tu=1.
        while CUT*Q.from_float(tu)/(1-Q.from_float(T0))>collar.d0/4:tu/=2
        self.tail_u=tu;self.cut=1-tu
        hard=np.asarray([float(z) for z in seed.true_material_breaks])
        if not (len(hard) and min(hard)>=0 and max(hard)<=T0):
            raise ValueError('every arc seam and meridian root breakpoint must have a material abscissa')
        grid=stage['world']
        self.t=np.unique(np.r_[np.linspace(0,T0,grid[0]),np.linspace(T0,1,grid[1]),hard,self.cut,
                            T0/8,7*T0/8,T0,1])
        self.read_t=np.unique(np.r_[self.t,np.linspace(0,T0,grid[2]),np.linspace(T0,1,grid[3])])
        self.phi=np.arange(grid[4])*(2*np.pi/grid[4])
        if len(self.phi)%2!=1:raise ValueError('odd full-angle synchronization controls required')
        self.chart_base=self.grid(self.t,self.phi)
        self.quad_base=self.grid(self.read_t,np.array([0.]))
        self.iout=np.searchsorted(self.read_t,self.t)
        if not np.array_equal(self.read_t[self.iout],self.t):
            raise ArithmeticError('material embedding of the speed quadrature nodes changed')

    def material(self,t,cap):
        k=aid(t)['sha256']
        if k not in self._metric:
            self._metric[k]=self.book.unit('r862_true_positive_material_on_registered_radii',
                    [self.key[0],aid(t)],lambda:material_table(self.collar,t,cap))
        return self._metric[k]

    def raw_collar(self,d):
        if d not in self._cap_cache:
            self._cap_cache[d]=self.donor.collar_point(d)
        return self._cap_cache[d]

    def grid(self,t,phi):
        k=aid(t)['sha256'],aid(phi)['sha256']
        if k not in self._grids:self._grids[k]=Lattice(self,t,phi)
        return self._grids[k]

    def state(self,q):
        q=np.asarray(q,float);h=aid(q)['sha256']
        if h in self._states:return self._states[h]
        self._states.clear()
        def make():
            raw,m,D,md=self.chart_base.raw(q)
            surrogate=coeff(raw[[0,1,3]])
            # The true undeformed central mass is exactly binary64(1.52).
            # Normalize central positive quadrature using its already installed
            # exact undeformed integral. Design exponentials and the true end
            # each retain their own observed change in meridian length.
            m1=self.quad_base.m*np.exp(self.quad_base.dt@q[-2*(self.stage['design']+1):-(self.stage['design']+1)])
            dt=np.diff(self.read_t)
            seg=dt*(m1[:-1]+m1[1:])/2
            old=dt*(self.quad_base.m[:-1]+self.quad_base.m[1:])/2
            inner=self.read_t[1:]<=T0
            seg[inner]*=float(self.target.length)/old[inner].sum()
            ell=np.r_[0.,np.cumsum(seg)]
            z=sync(self.t,surrogate,self.phi,self.read_t,self.t,m,md,ell[self.iout],tail_start=self.cut)
            z['chart_input_exact_W_observation']=self.chart_base.material_source_error(q)
            z['surrogate_radial_and_all_angle_difference_kind']='projected numeric preparation only'
            z['underlying_q']=q
            return z
        v=self.book.unit('r862_full_signed_root_and_one_C2_synchronization_correction',
                         self.key+[aid(q)],make)
        self._states[h]=v
        return v

    def install_offset(self,table,offset_id,anchor=None):
        self.offset=tuple(table);self.offset_id=offset_id
        self.seam_anchor=aid(anchor) if anchor is not None else None

    def exported_controls(self,q):
        st=self.state(q)
        if self.seam_anchor==aid(q):
            # Last negative table is the registered subtraction at this anchor.
            return list(self.offset[:-1])
        return [*self.offset,dict(t=st['control_t'],coeff=st['coeff'],factor=1)]

    def field(self,q,grid):
        chart=self.state(q)
        def make():
            raw,m,D,md=grid.raw(q)
            physical=raw.copy()
            for row in self.exported_controls(q):
                physical+=row['factor']*at(row['t'],row['coeff'],grid.t[:,None],grid.phi[None,:])
            return dict(physical=physical,m=m,D=D,chart=chart['branch'],
                        absolute_source_W_error=grid.material_source_error(q))
        return self.book.unit('r862_actual_single_material_world_and_all_physical_jets',
                               grid.key+[self.offset_id,aid(q)],make)
