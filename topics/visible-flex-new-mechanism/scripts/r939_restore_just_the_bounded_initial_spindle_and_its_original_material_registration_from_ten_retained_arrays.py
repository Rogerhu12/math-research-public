"""Restore exactly the initial geometry of the five-spindle family from the ten arrays it uses."""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
import r939_restore_the_five_physical_spindles_at_arbitrary_common_material_points_with_the_polar_change_and_the_moving_reference_surface as registered

coupled=registered.coupled
movie=coupled.movie
root=movie.root


def required_files(config):
    return (config['hard_inputs'][0]['name'],'outer-real-meridians-0.npz','outer-positive-field-0.npz',
            'meridian-map-0.npz','new-outer-and-material-0.npz','area-equation-0.npz',
            'positive-polar-body-0.npz','calibrated-cap-height-0.npz','joint-definition-0.npz','bounded-reference-endpoint-0.npz')


def archive_plan(config):
    need=set(required_files(config));out=[];seen=set()
    for row in config['restore']:
        files=[f for f in row['files'] if f.get('destination',f['name']) in need]
        if files:
            out.append(dict(row,files=files));seen.update(f.get('destination',f['name']) for f in files)
    if seen!=need:raise ValueError(f'Initial files outside the archive plan: {sorted(need-seen)}')
    return out


def restore_initial(config,folder):
    folder=Path(folder)
    op=dict(config['outer'],**config['transport'])
    w,body,old_chart,_=root.model.restore(folder,0,config,op)
    with np.load(folder/'meridian-map-0.npz') as m:
        if not np.array_equal(old_chart.c,m['previous']):raise ValueError('The original material chart changed')
        basis=root.model.clock.Basis(np.unique(m['knots'])[1:-1],m['cut'])
        density=root.model.clock.Density(basis,m['coeff'])
        transport=root.model.clock.Transport(density,density,float(m['amplitude']))
    with np.load(folder/'new-outer-and-material-0.npz') as m:
        if not np.array_equal(w.inner.weights,m['parent_weights']):raise ValueError('The original spatial parent changed')
        labels=root.model.blank(config);labels.c[:]=m['labels']
    with np.load(folder/'area-equation-0.npz') as m:
        shape=m['shape'];direction=m['direction'].reshape(shape.shape)
        if abs(m['parent']+m['amplitude']*direction-shape).max()>5e-14:
            raise ValueError('The original area-shaped spatial coefficients changed')
        w.delta=shape
    base=root.parent.Registered(root.mix.Surface(body,old_chart,transport),labels)
    physical=movie.restored.Surface(base,[],0,folder,config)
    world=movie.World(folder,physical,0)
    with np.load(folder/'bounded-reference-endpoint-0.npz') as d:
        knots=d['knots'];lo,hi=knots[5],knots[-6];c=d['coeff']
        field=coupled.core.BallField(lo,hi,(knots[6:-6]-lo)/(hi-lo),int(d['angular']),d['radial'],
                                    float(d['initial_radius']),float(d['initial_cut_width']))
        field.knots=knots;field.rad=BSpline(knots,np.eye(len(knots)-6),5,extrapolate=False)
        if c.shape!=field.shape or field.bound(c)[0]>=1:raise ValueError('The bounded initial physical field changed')
    return registered.Registered(world,None,field,c)
