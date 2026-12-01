"""Resume the four paid C24 fields on an evaluator containing their exact material rings."""
import numpy as np
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940c_physical_space_time_jet_requests_at_curvature_contacts_and_two_moving_endpoints import Active,metric_reference
from r940c_space_time_hermite_corrections_on_the_marked_material_sphere import PeriodicHermite
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import geometry
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def key(row):
    return str(row[0]),float(row[1]),float(row[2])


def union_labels(state):
    labels=list(map(key,state['material_sites']))
    for node in state['active_nodes']:
        labels.extend((key(node['raw']),key(node['material'])))
    return list(dict.fromkeys(labels))


def phase_index(grid,beta):
    j=int(round(float(beta)*grid.angles/(2*np.pi)))%grid.angles
    if abs(np.angle(np.exp(1j*(float(beta)-2*np.pi*j/grid.angles))))>2.e-12:
        raise ValueError(f'the saved physical phase {beta} is absent on the {grid.angles}-angle rule')
    return j


@measured('R940C_restore_four_paid_seed_expansions_and_recover_only_the_unsaved_request_geometry')
def restore_active(grid,training,state,arrays):
    active=object.__new__(Active)
    active.S=arrays['sites']
    active.beta=arrays['times']
    active.D=float(state['training_pooled_initial_diameter'])
    active.public=state['active_nodes']
    active.contacts=[tuple(map(int,z)) for z in state['active_contacts']]
    active.chords=[(np.asarray(a,int),np.asarray(b,int),np.asarray(w,float),np.asarray(u,float))
                   for a,b,w,u in state['active_signed_chords']]
    active.training_parent_grids=training
    active.sources=[]
    active.nodes=[]
    if len(active.S)!=len(active.public) or len(active.beta)!=len(active.public):
        raise ValueError('incomplete paid space-time centres')
    material_ids=[]
    phase_labels=[]
    for desc,S,beta in zip(active.public,active.S,active.beta,strict=True):
        j=phase_index(grid,beta)
        mid=site(grid.names,grid.material,desc['material'])
        raw=int(grid.shift(np.array([mid]),-j)[0])
        name,t,p=key(desc['raw'])
        if (str(grid.names[raw])!=name or abs(grid.material[raw,0]-t)>1.e-10 or
            abs(np.angle(np.exp(1j*(grid.material[raw,1]-p))))>1.e-10):
            raise ValueError(f'the stored phase maps material {desc["material"]} to the wrong spatial label')
        if np.linalg.norm(grid.sphere[mid,0]-S[0])>2.e-9:
            raise ValueError(f'the admitted site is on a different material sphere at {desc["material"]}')
        six=grid.base(np.array([raw]),j)[0]
        g=grid.target(np.array([raw]),j,False)[0]
        ref=metric_reference(grid.names[mid:mid+1],grid.material[mid:mid+1])[0]
        n=np.cross(six[1],six[2]);n/=np.linalg.norm(n)
        active.nodes.append(dict(desc,sphere=S,phase=float(beta),y=six,g=g,ref=ref,normal=n,oriented=n*grid.orientation[raw]))
        material_ids.append(mid)
        phase_labels.append(j)
    # The first job did not serialize its two positive alignment weight vectors.
    # Refit them only on a new, labelled joint design. Material indices at both ends coincide.
    positive=[(len(b),phase_labels[int(b[0])]) for a,b,w,u in active.chords if len(b) and phase_labels[int(b[0])]]
    j=positive[-1][1] if positive else grid.angles//2
    ids=np.unique(np.r_[np.linspace(0,grid.n-1,770,dtype=int),material_ids,grid.hot,grid.oldpair])
    target=grid.shift(ids,-j)
    both=registration(grid.base(ids,0)[:,0],grid.base(target,j)[:,0],22)
    active.seed_mass_designs=[(j,ids[np.asarray(c['indices'],int)],np.asarray(c['weights'],float),int(c['parity']))
                              for c in both['components']]
    rules=[]
    for i,info in enumerate(state['seed_fields']):
        kernel=PeriodicHermite(active.S,active.beta,info['spatial_width'],info['periodic_time_width'],
                               info['exactly_fixed_initial_body'])
        coef=arrays[f'field_{i}']
        if coef.shape!=(len(active.S),6,3) or not np.all(np.isfinite(coef)):
            raise ValueError('the original Hermite expansion is incomplete')
        rules.append((kernel,coef,info))
    recovery=dict(material_sites=len(active.nodes),returned_phase_indices=phase_labels,material_indices=material_ids,
                  finite_two_parity_replacement_design=dict(phase=j,labels=len(ids),components=both['components']),
                  new_weights_on_explicitly_augmented_labels=True,original_four_coefficient_arrays_used_directly=True)
    return active,rules,recovery


@measured('R940C_gather_seven_unsaved_wave_support_slices_of_the_extended_true_training_rule')
def wave_slices(grid,D,steps):
    # The partial archive contains the old per-rule extrema. Wave request construction needs
    # the actual top labels and partners inside seven phase slices, which it did not contain.
    jj=list(range(0,grid.angles,grid.angles//steps))
    ix=np.arange(grid.n)
    phases=[]
    for k in np.unique(np.linspace(0,len(jj)-1,7,dtype=int)):
        j=jj[int(k)]
        z=grid.base(ix,j)
        E,K,*_=spectra(z,grid.target(ix,j,False))
        metric=np.max(abs(E),axis=1)
        curvature=np.max(abs(K),axis=1)
        _,pairs=geometry(grid,z,D)
        sel=np.unique(np.r_[np.argsort(metric)[-20:],np.argsort(curvature)[-24:],grid.hot])
        phases.append(dict(j=j,pairs=pairs,active=sel))
    return dict(phases=phases)
