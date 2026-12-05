"""Evaluate the saved spindle bridge at new material points, including both Cartesian derivative orders.

restore() builds five callable surfaces. Each exposes eval(x,u,second), with
the two frame rows in original normalized radial and radian angular coordinates.
"""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
import r939_translate_each_true_spindle_cap_to_match_the_area_and_modulus_of_the_initial_bridge_and_recheck_the_whole_registered_surface as prior

root = prior.root


class Surface:
    def __init__(self, body, registrar, frame, folder, config):
        polar = prior.polar
        self.body = body
        self.layers = registrar
        self.frame = frame
        w = body.s.w
        with np.load(folder / f'positive-polar-body-{frame}.npz') as data:
            self.definition = {k: data[k] for k in data.files}
        data = self.definition
        height = config['physical_yaw']
        self.height = prior.phys.Height(height['lo'], height['hi'], height['knots'])
        self.post, self.phase = data['post'], float(data['phase'])
        self.controls = data['controls']
        released = polar.fix.Released(w, config['source_repair'])
        released.weights = data['original_stop_weights'].copy()
        w.support = released.support
        knots = data['knots']
        degree = int(data['degree'])
        basis = BSpline(knots, np.eye(len(knots)-degree-1), degree, extrapolate=False)
        self.space = prior.section.Space(basis, data['active_indices'], data['target_coeff'], data['frequencies'])
        with np.load(folder / f'calibrated-cap-height-{frame}.npz') as cap:
            self.cap = {k: cap[k] for k in ('controls','profile_window','budget','gauge_width','degree','indices')}
        self.profile = prior.pose.Profile(*self.cap['profile_window'],int(self.cap['degree']),self.cap['indices'])
        with np.load(folder / config['hard_inputs'][frame]['name']) as packed:
            hard = root.model.parent.hard_cloud(w.p, (packed['hardX'],packed['hardN']))
        moved = prior.phys.hard_transform(hard.hardX,hard.hardN,self.height,self.post,self.phase)
        self.hard = prior.hard_change(moved,self.profile,self.cap['controls'])

    def finish(self, F):
        G,_ = prior.size.capped(F,float(self.cap['budget']),float(self.cap['gauge_width']))
        return prior.pose.vertical_state(G,self.profile.table(G['X'][:,2]),self.cap['controls'])

    def eval(self,x,u,second=True):
        x,u = np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(u,dtype=float))
        if x.ndim!=1 or len(x)==0:
            raise ValueError('Supply a nonempty vector of registered material points')
        rows = []
        for start in range(0,len(x),768):
            sl = slice(start,start+768)
            old = root.compose(self.body,self.layers,x[sl],u[sl],True)
            live = prior.full.make_work(old,self.space,self.height,self.post,self.phase)
            physical = live.geometry(self.controls)
            A = prior.polar.material_hessian(physical,old,live.J)
            F = dict(X=physical['X'],T=physical['Tmat'],N=physical['N'],acc=A)
            rows.append(self.finish(F))
        out = {key:np.concatenate([part[key] for part in rows]) for key in rows[0]}
        out['frame'] = out['T']
        if not second:
            del out['acc']
        return out

    def quadrature(self, archive):
        """Return the same geometric world in the parent FEM chart, with its retained chart differential."""
        physical,J = prior.fine_geometry(archive,self.definition,self.height)
        F = self.finish(physical)
        return F,J


def restore(config,folder,emit=lambda *args: None):
    folder = Path(folder)
    bodies,_ = root.restore(config,folder,emit)
    with np.load(folder/'five-frame-material-family.npz') as archive:
        knots,angular = archive['knots'],int(archive['angular'])
        coefficients,bound = archive['coeff'],float(archive['entry_bound'])
    result=[]
    for i,body in enumerate(bodies):
        layers=[]
        if i:
            for co in coefficients[i]:
                obj=root.Layer(knots,angular,bound)
                obj.c[:]=co
                layers.append(obj)
        result.append(Surface(body,layers,i,folder,config))
    return result
