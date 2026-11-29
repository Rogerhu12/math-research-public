"""Read both original full states and expose a single material-labelled spatial world including the broad collar."""
import io,json,os,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import aid,raw,sha,unpack
from r892_paid_separator_world_and_old_chart import Source
from r892_two_free_material_maps_and_all_traces import actual,Assignment,inverse_triangular
from r892_two_sided_thermal_raw_material_chart import material_jets
from r892_wide_heat_acceleration_with_two_returned_moments import Shape,SPATIAL,raw_nodes,tube,LABEL
from r891_separator_support_and_whole_radial_target import SUPPORT
from r892_complete_cap_material_and_heat_observations import address

class World:
    def __init__(self,book,root,opt):
        self.archive=zipfile.ZipFile(Path(root)/'originals/r892.zip')
        self.receipt=json.loads((Path(root)/'originals/r892-receipt.json').read_bytes())
        self.terminal=json.loads(self.archive.read(self.receipt['final_member']))
        self.ident=self.terminal['identity'];self.st=self.terminal['current']
        self.labels=[tuple(a) for a in self.st.get('labels',[])]
        self.q=np.asarray(self.st.get('q',[]),float)
        if len(self.labels)!=len(self.q):raise ValueError('actual R892 q is not fully named')
        self.names={n.split('/')[-1]:n for n in self.archive.namelist() if n.endswith('.npz')}
        class ParentAware:
            def unit(inner,kind,key,fn):
                old=self.unit(kind,key)
                return old if old is not None else book.unit(kind,key,fn)
        cache=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'r894-inner-original'
        self.old=Source(cache,opt,ParentAware())
        self.Ass=Assignment(self.labels,self.q)
        ls,vs=self.old.controls(self.labels,self.q)
        self.baseline=dict(zip(ls,vs,strict=True))
        self.rawcuts=book.unit('actual_raw_world_cuts_for_all_rational_wide_cells',[],
                               lambda:raw_nodes(self.old.grid))
        # The fixed domain below is the R892 *material* domain. Raw radial cuts
        # are transported pointwise into it, rather than being mistaken for
        # complete new material circles.
        self.cuts=np.asarray(opt['capacity_quadrature_cuts'],float)
        self.parents=dict(R892=self.receipt,parent_id=self.ident,q=aid(self.q),
                          frozen=self.st.get('frozen'),R891=self.old.info)
    def material_cut_coordinates(self,book,v,angle):
        """Recover the literal registered integrand and its area factor on each entire raw heat cut."""
        v,angle=np.broadcast_arrays(v,angle)
        def compute():
            a=self.Ass.thermal
            if a:
                H=material_jets(v,angle,a,inverse=True)
                vr,tr=H[...,0,0],H[...,0,1]
                heat_det=H[...,1,0]*H[...,2,1]-H[...,1,1]*H[...,2,0]
            else:
                vr,tr=v,angle;heat_det=np.ones_like(v)
            old,p,t=self.old.chart.parts(vr,tr,[(0,0),(1,0),(0,1)])
            U,T=inverse_triangular(self.Ass,old[...,0]/self.old.chart.length,old[...,1])
            g=self.Ass.field(U,T)
            ass_det=g[1][0]*g[2][1]-g[1][1]*g[2][0]
            det=heat_det*(p[...,0]*t[...,1]-p[...,1]*t[...,0])/(self.old.chart.length*ass_det)
            if np.min(det)<=0:raise ValueError('true incoming registered quadrature folded')
            return dict(u=U,phi=T,jacobian=det,raw_u=v,raw_angle=angle)
        return book.unit('original_fixed_material_labels_of_true_physical_heat_grid',
                         [self.ident,aid(v),aid(angle)],compute)
    def controls(self,params):
        labs,q=params;v=self.baseline.copy()
        for k,a in zip(labs,q,strict=True):
            if k[0] not in SPATIAL:raise ValueError('unregistered spatial direction')
            v[k]=v.get(k,0.)+float(a)
        return list(v),np.asarray(list(v.values()),float)
    def tag(self,params):return [self.ident,address(*params)]
    def unit(self,kind,key):
        token=sha(raw([self.ident,kind,key]));member=self.names.get(token+'.npz')
        if member is None:return None
        with np.load(io.BytesIO(self.archive.read(member)),allow_pickle=False) as f:
            m=json.loads(f['meta'].tobytes())
            if (m['identity'],m['id'],m['kind'],m['key'])!=(self.ident,token,kind,key):
                raise ValueError('changed R892 unit')
            return None if m.get('failure') else unpack(m['value'],f)
    def new_world(self,params):
        l,q=self.controls(params)
        return Shape(l,q)
    def original_six(self,labs,q,u,phi):
        key=address(labs,q)
        if u.ndim==2 and np.all(u==u[:,:1]) and np.all(phi==phi[:1,:]):
            x=u[:,0];p=phi[0]
            saved=self.unit('complete_current_registered_six',[key,aid(x),aid(p),False])
            if saved is None and not np.any(q):saved=self.old.old_field(x,p)
            if saved is not None:return np.moveaxis(saved['six'],1,-2)
        saved=self.unit('complete_current_registered_six',[key,aid(u),aid(phi),True])
        return None if saved is None else saved['six']
    def read(self,book,params,u,phi):
        u,phi=np.broadcast_arrays(u,phi)
        key=[self.tag(params),aid(u),aid(phi)]
        if not np.any(params[1]):
            data=self.original_six(self.labels,self.q,u,phi)
            if data is not None:return dict(six=data,exact_original_field=True)
        def build():
            got=actual(self.new_world(params),self.Ass,self.old.chart,u,phi,scattered=True)
            return dict(six=got['six'],inverse_error=got['parent_inverse_residual'],
                        original_raw_u=got['raw_u'],original_raw_theta=got['raw_normal_angle'])
        return book.unit('current_full_spatial_six_in_original_fixed_material',key,build)
    def budget(self,book,params):
        ls,vs=self.controls(params);bs={}
        for (k,i,j,t),a in zip(ls,vs,strict=True):
            if k in SUPPORT and a and k+str(i) not in bs:
                saved=self.unit('first_unpaid_radial_support_bound',[k,i])
                bs[k+str(i)]=saved if saved is not None else self.old.basis(book,k,i)
        return book.unit('new_closed_shell_upper_and_absolute_two_sided_budgets',self.tag(params),lambda:tube(ls,vs,bs))
    def original_metric(self,book,u):
        frozen=self.st.get('frozen')
        if frozen is None:return None
        if sha(raw({k:v for k,v in frozen.items() if k!='identity'}))!=frozen['identity']:
            raise ValueError('different immutable original donor')
        labs=list(map(tuple,frozen['labels']));q=np.asarray(frozen['q']);n=frozen['angles']
        phi=2*np.pi*np.arange(n)/n;key=[address(labs,q),aid(u),aid(phi),n]
        old=self.unit('whole_positive_angular_material_tensor',key)
        if old is not None:return old
        def build():
            F=actual(self.old.space(labs,q),Assignment(labs,q),self.old.chart,u,phi)['six']
            from r892_three_component_latitude_metric import gram,average
            return average(gram(F),np.ones(n))
        return book.unit('same_R892_frozen_donor_on_a_previously_unpaid_radius',[frozen['identity'],aid(u)],build)
