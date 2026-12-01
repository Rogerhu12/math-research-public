"""Rebuild the actual post-cylinder B0 trajectories from the saved maps and the saved Cartesian coefficients."""
import numpy as np
from r940b_restore_the_returned_distributed_chord_spatial_positions import read as predecessor
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_osculating_cylinder_maps_and_their_full_spatial_two_jets import OsculatingCylinder,apply_sequence
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class Body:
    def __init__(self,donor,operations,model,coefficients):
        self.donor=donor;self.operations=operations;self.model=model;self.q=np.asarray(coefficients,float)
        if self.q.shape!=(model.count,3):raise ValueError('invalid post-cylinder Cartesian field')
        self.fields={}
    def at(self,g,t):
        yy=apply_sequence(self.donor.at(g,t),t,self.operations)
        if not np.any(self.q):return yy
        if g not in self.fields:self.fields[g]=self.model.field(g.sphere)
        return self.model.apply(yy,self.fields[g],t,self.q)


def read(paths):
    shell,f,lb,old,parents,tags,pairs=predecessor(*paths[:-1])
    path,report=read_report(paths[-1],'fermi-cylinders-and-shared-cartesian-weights.npz')
    if not report.get('complete') or report.get('source_run')!=46629491813 or report.get('new_material')!=0:
        raise ValueError('the completed fixed-initial Fermi return is required')
    values=load_arrays(path);m=report['cartesian_model']
    model=FullWeights(m['axes'],m['sharpness'],m['degree'],m['clock_degree'],m['D'])
    def make(row):
        bi,tag,score=row
        source=report['branches'][bi]
        selection=next(item for item in source['independent'] if item.get('tag')==tag and 'union' in item)
        ops=[OsculatingCylinder(**d) for d in selection['operations']]
        return Body(parents[bi][1],ops,model,values[tag])
    stable=make(report['accepted']) if report.get('accepted') else parents[0][1]
    large=make(report['independent_large']) if report.get('independent_large') else parents[-1][1]
    included={key(p) for p in tags+report['carried_labels']+report['material_pair']+report['new_diameter_pair']}
    contacts={(key(i),key(j),int(k)) for i,j,k in list(pairs)+report['carried_pairs']}
    def observe(x):
        if isinstance(x,list):
            for v in x:observe(v)
        elif isinstance(x,dict):
            if 'metric_label' in x and 'curvature_label' in x:
                included.update((key(x['metric_label']),key(x['curvature_label'])))
                for item in x.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    i,j=key(item['source']),key(item['target'])
                    included.update((i,j))
                    if i!=j:contacts.add((i,j,int(item['sign'])))
            else:
                for v in x.values():observe(v)
    observe(report['selected_observations'])
    for b in report['branches']:observe(b['full_measurements']);observe(b['independent'])
    return shell,f,lb,report,[stable,large],sorted(included),sorted(contacts)
