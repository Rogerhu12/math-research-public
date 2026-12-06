"""Add four localized scalar shapes at the measured 270-degree shoulder peaks."""
import inspect

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_material_footprint_ritz_4f20805d import Footprints
from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
from contact_parent_stream_rule_4f20805d import StreamedShell


class PeakWindows(Footprints):
    def __init__(self,patches):
        super().__init__(patches)
        self.scalar_count=len(patches)
        self.size=3*self.scalar_count

    def scalar_jets(self,chart,q,u,side):
        # The first of each six original Ritz functions is the compact C3 bump.
        return super().scalar_jets(chart,q,u,side)[...,::6]


class JoinedWindows(Footprints):
    def __init__(self,old,added):
        self.old,self.added=old,added
        self.patches=old.patches+added.patches
        self.scalar_count=old.scalar_count+added.scalar_count
        self.size=old.size+added.size

    def scalar_jets(self,chart,q,u,side):
        return np.concatenate((self.old.scalar_jets(chart,q,u,side),self.added.scalar_jets(chart,q,u,side)),axis=-1)


class PeakStream(PhasePressureStream):
    def __init__(self,bulk,windows,record,*args):
        check(len(bulk.basis.extra)==27 and (bulk.size,windows.old.size,windows.added.size)==(2403,36,12),
              'Different old material and local columns')
        StreamedShell.__init__(self,bulk,*args)
        self.foot=windows
        self.size=bulk.size+windows.size
        self.record=record
        self.calibrated=set()


def windows(bulk,old,face):
    rows=face['coordinates']
    middle,outer,inner=(rows[k] for k in ('middle_max','exterior_min','interior_max'))
    check(all(v['chart']=='shoulder' and v['side']==1 for v in (middle,outer,inner))
          and abs(middle['strain'])==face['envelope']['middle_max_abs_strain']
          and abs(outer['strain'])==face['envelope']['exterior_max_abs_strain']
          and abs(inner['strain'])==face['envelope']['interior_max_abs_strain']
          and outer['u_rad']==inner['u_rad'] and [p['u0'] for p in old.patches]==[outer['u_rad'],middle['u_rad']],
          'Different measured material peaks or physical pad positions')
    # Place a surface-peak and a membrane-peak window at both actual pad azimuths.
    # Pairing trial columns imposes no relation on their independent coefficients.
    qs=(.5*(outer['q']+inner['q']),middle['q'])
    entries=[]
    for p in old.patches:
        equivalent_radius=p['radius_mm']/p['radius_to_equivalent_active_disk']
        for name,q in zip(('faces','membrane'),qs):
            entries.append(dict(label=p['label']+'_'+name,area_mm2=np.pi*equivalent_radius**2,
                pressure_peak_material=dict(chart='shoulder',q=q,u=p['u0'],side=1)))
    added=PeakWindows.from_pressure(bulk,entries,(2.5,))
    hits={}
    for tag,v in (('middle',middle),('exterior',outer),('interior',inner)):
        jets=added.scalar_jets(v['chart'],np.array([v['q']]),np.array([v['u_rad']]),v['side'])
        check(np.any(jets[0]),'An original peak lies outside every added displacement')
        hits[tag]=dict(material=v,shape_values=jets[0,0].tolist())
    return added,hits


def correct_and_read(folder,ctrl,rule,start,seed,origin,contract,guard,make,old_face):
    # Reuse the verified 4096-rule solver through storage of the true stationary field and all five forces.
    import contact_H040_pressure4096_correct_4f20805d as solver
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    body=inspect.getsource(solver.stationary_field)
    end="    if terminal['stage']!='accepted source, independent rules and peaks':"
    check(body.count(end)==1,'Changed original complete-gradient checkpoint')
    body=body.split(end)[0]+'    return terminal\n'
    for old,new in [('(2439,2433,2,.4,24,16,\'free\')','(2451,2445,2,.4,24,16,\'free\')'),
                    ('start[1].shape==(2435,)','start[1].shape==(2447,)'),
                    ('source_axes==[(3,4096,16),(5,8192,32)]','source_axes==[]')]:
        check(body.count(old)==1,'Changed original 4096 source-correction dimensions')
        body=body.replace(old,new)
    scope=dict(vars(solver))
    exec(compile(body,solver.__file__+'::same_4096_source','exec'),scope)
    terminal=scope['stationary_field'](folder,ctrl,rule,start,seed,origin,contract,guard,make,old_face,[])
    if terminal['stage']!='real source field':
        return terminal,None
    with np.load(folder/terminal['endpoint'],allow_pickle=False) as z:
        x,d=z['x'].copy(),z['d'].copy()
    check(raw(x)==terminal['final']['x_sha256'] and raw(d)==terminal['final']['d_sha256'],
          'Different accepted coefficient field for the surface measurements')
    if np.array_equal(x,seed[0]):
        return terminal,dict(grid=old_face['grid'],envelope=old_face['envelope'],coordinates=old_face['coordinates'],
                             same_physical_surface_as_parent=True)
    level=read_level(ctrl.shell,[('loaded',origin['index'],{'fingers':terminal['hand']['fingers']},x,d)],*old_face['grid'])[0]
    return terminal,dict(grid=old_face['grid'],envelope=envelope(level),coordinates=level['extrema'],
                         same_physical_surface_as_parent=False)


def compare(before,after,*,near_zero=False):
    a=float(before);b=float(after);delta=abs(b-a)
    if near_zero and max(abs(a),abs(b))<1e-12:
        return dict(parent=a,current=b,absolute_difference=delta,relative_to_current=None,within_two_percent=None)
    rel=delta/abs(b) if b else None
    return dict(parent=a,current=b,absolute_difference=delta,relative_to_current=rel,
                within_two_percent=rel<=.02 if rel is not None else delta==0)
