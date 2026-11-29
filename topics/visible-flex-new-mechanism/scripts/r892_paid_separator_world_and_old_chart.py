"""Load the actual R891 terminal chart, spatial coefficients, source fields and original costs."""
import io,json,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import aid,sha,raw,unpack
from r891_separator_support_and_whole_radial_target import SUPPORT,derivative_family
from r890_whole_support_tube_certificate import column
from r891_separator_development_and_shared_material_chart import Chart,HardClock,base_field,nodes
from r892_physical_heat_support_and_whole_cap_shape import Shape,SPATIAL,raw_nodes

class Baseline:
    """Whole hard-jet chart when the parent did not complete a usable developed chart."""
    def __init__(self,length):
        self.length=length;self.clock=HardClock(length)
        self.grid=nodes(20)
    def parts(self,u,theta,orders):
        return [base_field(self.length,self.clock,u,theta,i,j) for i,j in orders]
    def lower_bounds(self):
        # B_theta is a convex combination of the two physical angular speeds.
        from r888_displaced_oval_and_true_offset_cap import A,B,D0,ASYM,OFFSET
        a=min(1.,(OFFSET+B*B/A-8*ASYM)/D0)
        return dict(radial=float(self.clock.speed.min()),angular=a,
                    det=float(a*self.clock.speed.min()),conversion_and_roundoff_certified=False)

class Source:
    def __init__(self,root,opt,book):
        folder=Path(root)/'originals'
        self.folder=folder
        self.bounds={}
        self.zip=zipfile.ZipFile(folder/'r891.zip')
        self.receipt=json.loads((folder/'r891-receipt.json').read_bytes())
        self.full=json.loads(self.zip.read(self.receipt['final_member']))
        self.st=self.full['current'];self.identity=self.full['identity']
        self.names={n.split('/')[-1]:n for n in self.zip.namelist() if n.endswith('.npz')}
        self.labs=[tuple(k) for k in self.st.get('labels',[])]
        self.q=np.asarray(self.st.get('q',[]),dtype=float)
        if len(self.q)!=len(self.labs):raise ValueError("parent world coefficients are not named")
        self.actual={k:float(v) for k,v in zip(self.labs,self.q) if k[0] in SUPPORT}
        self.control=[list(map(list,self.labs)),aid(self.q)]
        self.level=None;self.blend=None
        self.target=derivative_family(self.labs,self.q) if self.labs else None
        for level in reversed(opt['parent_charts']):
            rec=self.unit('actual_whole_ODE_development_and_interpolation',[self.control,level])
            mix=self.unit('admissible_global_material_mixture',[self.control,level])
            if rec is not None and mix is not None:
                self.level=level;self.blend=mix['blend'];self.chart=Chart(rec,self.blend)
                self.chart.lower_bounds=lambda:dict(mix['global_finite_control'])
                break
        if self.level is None:
            self.chart=Baseline(self.target.length if self.target is not None else 1.081)
        self.raw_cuts=book.unit('new_heat_actual_cut_radii',[],lambda:raw_nodes(np.empty(0)))
        self.grid=np.unique(np.r_[self.chart.grid,self.raw_cuts])
        self.info=dict(parent_identity=self.identity,original_controls=self.control,
                original_frozen=self.st.get('frozen'),chart=self.level,blend=self.blend,
                fallback_analytic_chart=self.level is None,raw_heat_cuts=self.raw_cuts.tolist(),
                parent_cost=self.receipt)

    def unit(self,kind,key):
        token=sha(raw([self.identity,kind,key]));member=self.names.get(token+'.npz')
        if member is None:return None
        with np.load(io.BytesIO(self.zip.read(member)),allow_pickle=False) as f:
            m=json.loads(f['meta'].tobytes())
            if [m['id'],m['identity'],m['key'],m['kind']]!=[token,self.identity,key,kind]:
                raise ValueError("wrong original paid unit")
            return None if m.get('failure') else unpack(m['value'],f)

    def old_field(self,u,phi):
        if self.level is None:return None
        key=[self.control,self.level,aid(u),aid(phi),self.blend]
        return self.unit('physical_world_six_at_fixed_full_material_grid',key)

    def controls(self,labs,q):
        p=self.actual.copy()
        for k,v in zip(labs,q,strict=True):
            if k[0] in SPATIAL:p[k]=p.get(k,0.)+float(v)
        names=list(p)
        return names,np.asarray([p[k] for k in names])

    def space(self,labs,q):
        L,v=self.controls(labs,q)
        return Shape(L,v)

    def basis(self,book,kind,i):
        key=(kind,i)
        if key not in self.bounds:
            row=self.unit('previously_unpaid_exact_radial_basis',[kind,i])
            if row is None:
                p0=self.receipt['ancestors'][0]['receipt']['identity']
                token=sha(raw([p0,'exact_rational_radial_support_bounds',[kind,i]]))
                file=self.folder/'basis-r890'/(token+'.npz')
                if file.exists():
                    with np.load(file,allow_pickle=False) as f:
                        m=json.loads(f['meta'].tobytes())
                        if [m['id'],m['identity'],m['kind'],m['key']]!=[token,p0,'exact_rational_radial_support_bounds',[kind,i]]:
                            raise ValueError('different actual inherited radial bound')
                        if not m.get('failure'):row=unpack(m['value'],f)
            if row is None:row=book.unit('first_unpaid_radial_support_bound',[kind,i],lambda:column(kind,i))
            self.bounds[key]=row
        return self.bounds[key]
