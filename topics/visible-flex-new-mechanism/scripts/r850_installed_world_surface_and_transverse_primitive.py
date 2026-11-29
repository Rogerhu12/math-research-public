"""Literal complete position of both material halves, transverse correction and all old/new columns."""
import numpy as np
import r750_rigid_annulus as hard
import r811_literal_periodic_displacement as tensor
import r821_periodic_tensor_primitives_and_all_position_jets as integral
import r829_whole_ring_positions_and_all_shifted_controls as parent
import r846_exact_source_fillet_stress_and_material_waves as waves
import r850_conformal_circle_center_and_all_material_columns as disk

FOOT=.605
END=.770


def count(degree):
    if degree not in (3,5):raise ValueError('Unknown annulus degree.')
    return 3


def extend(z,degree):
    if np.shape(z)!=(count(degree),):raise ValueError('Missing installation, axial or transverse control.')
    return np.asarray(z).copy()


def step(v):
    x=np.clip(v,0.,1.)
    return x**3*(10+x*(-15+6*x))


def gates(e):
    install=step((e-FOOT)/(.622-FOOT))*step((END-e)/(END-.752))
    normalize=step((e-.624)/(.630-.624))*step((.750-e)/(.750-.742))
    v=np.clip((e-.630)/(.742-.630),0.,1.)
    return install,normalize,(4*v*(1-v))**3


class Names(parent.Names):
    @staticmethod
    def named(k):return 'r850_'+k[5:] if k.startswith('r821_') else k


class Rings(parent.Rings):
    def __init__(self,mat):
        super().__init__(mat);self.mat=mat;self.p=Names(mat.p)

    def split(self,d,q):
        q=np.asarray(q,float);n=count(d)
        if q.ndim!=1 or len(q)<=n or not np.isfinite(q).all():raise ValueError('Incomplete R850 material input.')
        self.mat.rings.split(d,q[:-n])
        return q[:-n],q[-n:]

    def grid(self,ref):
        if ref in self.meshes:return self.meshes[ref]
        old=self.mat.rings.grid(ref);half=self.parent.half
        def make():
            marks=[FOOT,.622,.624,.630,.686,.742,.750,.752,END]
            radial=tensor.merge_labels(marks,old['ell'])
            add=[v+center+waves.W*j/(8*ref) for v in (0.,half) for center in waves.CENTRES
                 for j in range(-8*ref,8*ref+1)]
            s=tensor.merge_labels(np.r_[0.,half,2*half,add],old['sigma'])
            fixed=np.broadcast_to(((radial<=FOOT)|(radial>=END))[:,None],(len(radial),len(s))).copy()
            return dict(**{**old,'ell':radial,'sigma':s,'hard_vertices':fixed})
        self.meshes[ref]=self.p.get('r850_true_four_axial_shoulders_and_both_compact_radial_collars',[self.level,ref],make)
        return self.meshes[ref]

    def data(self,ph,ref,e,s):
        key=[ph,self.level,ref,float(e).hex(),self.parent.array_id(s)]
        def make():
            profile=self.build.profile.read(self.build.radius_at(np.asarray([e])))
            x,Q=profile[0][0],profile[1][0]
            Y,T,N,k,_=self.build.ring.jets(s/self.build.ring.length)
            Z=hard.prescribed(self.build,ph,np.column_stack((np.full(len(s),x),Y-Q*N)))
            ch=waves.angular(s,self.build.ring.length)[0]-waves.angular(s-self.parent.half,self.build.ring.length)[0]
            I,C,f=gates(e)
            wave=np.zeros_like(Z);wave[:,0]=waves.SCALE*ph*f*ch
            return dict(Z=Z,I=I,C=C,wave=wave,parallel_speed=1+k*Q)
        return self.p.get('r850_real_rigid_terminal_material_and_antipodal_axial_bumps',key,make)

    def operands(self,ph,d,ref,q,ir,cols=None):
        b,z=self.split(d,q);mu,amp,_=z;g=self.grid(ref)
        s=g['sigma'];e=float(g['ell'][ir])
        n=0 if cols is None else cols[1]-cols[0]
        empty=np.zeros((len(s),3)+(() if cols is None else (n,)))
        if ph==0. or e<=FOOT or e>=END:return empty
        key=self.key(ph,d,ref,b)+[mu.hex(),amp.hex(),e.hex(),self.parent.array_id(s),None if cols is None else list(cols)]
        tag='r850_exact_vertices_of_the_installed_literal_parent_displacement'
        if self.p.filename(tag,key).is_file():return self.p.get(tag,key,None)
        data=self.data(ph,ref,e,s);I=data['I']
        if cols is None:
            if mu==0. and amp==0.:return empty
            old=self.original(ph,d,ref,b,e,s)['jets'][0] if mu!=0. else data['Z']
            return self.p.get(tag,key,lambda:mu*I*(data['Z']-old)+amp*data['wave'])
        lo,hi=cols
        if lo<len(b) and mu!=0.:
            stop=min(hi,len(b))
            old=self.original(ph,d,ref,b,e,s,(lo,stop))['jets'][0]
            empty[...,:stop-lo]=-mu*I*old
        if lo<=len(b)<hi:
            old=self.original(ph,d,ref,b,e,s)['jets'][0]
            empty[...,len(b)-lo]=I*(data['Z']-old)
        if lo<=len(b)+1<hi:empty[...,len(b)+1-lo]=data['wave']
        return self.p.get(tag,key,lambda:empty)

    def ring_center(self,ph,d,ref,q,ir):
        b,z=self.split(d,q);g=self.grid(ref);s=g['sigma'];e=float(g['ell'][ir])
        key=self.key(ph,d,ref,b)+[z[0].hex(),z[1].hex(),e.hex(),self.parent.array_id(s)]
        kind='r850_measured_conformal_barycenter_and_full_actual_disk_iteration'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        original=self.original(ph,d,ref,b,e,s)['jets'][2]
        installed=self.operands(ph,d,ref,q,ir).copy();installed[-1]=installed[0]
        # This is exactly the angular nodal derivative in tensor.table, including on its radial knots.
        ds=tensor.derivative_triplet(installed,s,True)[1]
        fixed=self.fixed(ph,d,ref,ir)['a'];local=self.data(ph,ref,e,s)
        def take():
            try:return dict(available=True,center=disk.solve(s,fixed,original+ds,ref),
                            original_seam=original[-1]-original[0],source_parallel_gap=np.max(abs(fixed-local['parallel_speed'])))
            except disk.ClosureUnavailable as exc:
                return dict(available=False,reason=str(exc),e=e,original_axial_margin=float(np.min(fixed-abs((original+ds)[:,0]))))
        return self.p.get(kind,key,take)

    def coefficient(self,ph,d,ref,q,ir,cols=None):
        b,z=self.split(d,q);tau=z[-1];g=self.grid(ref);s=g['sigma'];e=float(g['ell'][ir])
        C=gates(e)[1]
        out=np.zeros((len(s),3)+(() if cols is None else (cols[1]-cols[0],)))
        if ph==0. or C==0. or (tau==0. and (cols is None or cols[1]<=len(q)-1)):return out
        actual=self.ring_center(ph,d,ref,q,ir)
        if not actual['available']:raise disk.ClosureUnavailable(actual['reason'])
        rec=actual['center']
        if cols is None:
            H=C*tau*rec['H'];out[:,1]=H.real;out[:,2]=H.imag
            return out
        lo,hi=cols
        key=self.key(ph,d,ref,q)+[e.hex(),lo,hi]
        tag='r850_literal_moving_disk_and_installed_profile_directions'
        if self.p.filename(tag,key).is_file():return self.p.get(tag,key,None)['coefficient']
        if tau!=0. and lo<len(q)-1:
            stop=min(hi,len(q)-1)
            D=self.operands(ph,d,ref,q,ir,(lo,stop)).copy();D[-1]=D[0]
            ds=tensor.derivative_triplet(D,s,True)[1]
            if lo<len(b):
                end=min(stop,len(b))
                ds[...,:end-lo]+=self.original(ph,d,ref,b,e,s,(lo,end))['jets'][2]
            H,da=disk.columns(rec,ds);out[:,1,:stop-lo]=C*tau*H.real;out[:,2,:stop-lo]=C*tau*H.imag
        else:da=np.zeros(0,complex)
        if lo<=len(q)-1<hi:
            H=C*rec['H'];out[:,1,len(q)-1-lo]=H.real;out[:,2,len(q)-1-lo]=H.imag
        return self.p.get(tag,key,lambda:dict(coefficient=out,finite_center_columns=da))['coefficient']

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        b,z=self.split(d,q);g=self.grid(ref);lo,hi,sg=integral.stencil(g,e)
        shape=(6 if second else 3,len(e),len(s),3)
        if cols is not None:
            if not 0<=cols[0]<cols[1]<=len(q):raise IndexError('Incomplete material column interval.')
            shape+=(cols[1]-cols[0],)
        if ph==0. or sg['hard_vertices'].all() or (not np.any(z) and (cols is None or cols[1]<=len(b))):
            return np.zeros(shape)
        block=self.key(ph,d,ref,q)+[lo,hi,None if cols is None else list(cols)]
        keys=block+[self.parent.array_id(e),self.parent.array_id(s),second]
        end='r850_single_literal_position_with_unchanged_axial_coordinate'
        if self.p.filename(end,keys).is_file():return self.p.get(end,keys,None)['jets']
        records=[]
        for kind,reader in (('installed',self.operands),('transverse',self.coefficient)):
            tag='r850_'+kind+'_literal_periodic_tensor_with_all_control_indices'
            if self.p.filename(tag,block).is_file():tab=self.p.get(tag,block,None)
            else:
                values=np.stack([reader(ph,d,ref,q,i,cols) for i in range(lo,hi)])
                def assemble():
                    if cols is None:return dict(C=tensor.table(sg,values))
                    active=np.flatnonzero(np.any(values,axis=(0,1,2)))
                    return dict(active=active,C=tensor.table(sg,values[...,active]) if len(active) else None)
                tab=self.p.get(tag,block,assemble)
            records.append(tab)
        def read():
            total=np.zeros(shape);mean=None
            for i,tab in enumerate(records):
                if tab['C'] is None:continue
                if i==0:value=tensor.read(sg,tab['C'],e,s,second)
                else:
                    obj=integral.read(sg,tab['C'],e,s,second);value=obj['jets']
                    mean=obj['angular_velocity_mean_and_radial_derivatives']
                    if np.any(value[:,:,:,0]):raise ArithmeticError('Transverse correction changed the axial coordinate.')
                if cols is None:total+=value
                else:total[...,tab['active']]+=value
            return dict(jets=total,periodic_closure_removed_from_transverse_derivative=mean)
        return self.p.get(end,keys,read)['jets']
