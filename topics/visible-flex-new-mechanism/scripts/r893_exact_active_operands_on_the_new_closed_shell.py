"""Carry identical active scientific operands from R884 into the new R893 closed shell."""
import json
import os
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid,plain,sha,rebuild
from r858_book_and_completed_donor import Paid,digest_file
from r884_verified_parent_operands_and_true_seam_height import (
    Ledger,JoinedBook,sources,Original,floating_shared,freeze_coefficients,FastCollar,CanonicalWorld,Footprint,
    one_metric,union,Material,certified_reference,shoulder_clock,height,ends,SlopeShoulders,Joined)

# Each name below is a function of the registered active world, original material or immutable source.
# Whole-shell/spectra/contact/candidate decisions never enter this table.
ACTIVE=frozenset("""
R859_numerical_image_of_all_exact_shared_source_jets R859_missing_structural_target_constants
R859_exact_positive_seven_interval_slope_controls R859_shared_exact_axial_parent_and_terminal_rounding
R859_raw_closed_world_at_one_complete_ring
R864_cartesian_metric_source_and_true_spatial_directions R864_common_positive_quadrature_and_basis
R864_one_complete_physical_stiffness_and_three_actual_solutions R864_all_actual_elliptic_shape_direction_solutions
R864_inverted_same_physical_two_coordinate_meridian R864_complete_material_six_and_Gram_on_fixed_original_world_labels
R864_full_rectangle_harmonic_coordinate_degree_estimate
R879_common_positive_clock_and_five_complete_Bernstein_primitive_nets R879_true_material_speed_and_radius_at_fixed_binary_labels
R879_complete_signed_new_metric_in_conformal_radial_coordinate R879_common_quadrature_with_new_radial_lift
R879_only_new_radial_load_for_retained_physical_factor R879_new_radial_shape_and_two_exact_retained_angular_shapes
R884_reflected_right_target_signed_vertical_increment R884_original_cut_frame_focus_and_if_available_full_transfer
R884_independent_angular_representation_cut_six_differences R884_log_source_both_cut_six_material_jets
R884_log_speed_true_turn_and_periodic_primitive_coefficients R884_real_cone_and_one_amplitude_column_on_material_coordinates
R884_input_port_readout_for_actual_warm_world R884_registered_parent_and_cone_all_literal_six_and_requested_columns
""".split())


class ActiveBook(JoinedBook):
    def __init__(self,fresh,originals,older,native,previous):
        super().__init__(fresh,originals,older,native)
        self.previous=previous
        self.active_hits=set()

    def unit(self,kind,key,make):
        if kind in ACTIVE:
            name=kind+'-'+sha(plain([self.previous['identity'],kind,key]).encode())+'.npz'
            info=self.previous['verified_active_sources'].get(name)
            if info is not None:
                file=Path('r893-parent-r884/units')/name
                if name not in self.active_hits and digest_file(file)!=info['sha256']:
                    raise ValueError('different retained R884 native active array '+name)
                with np.load(file,allow_pickle=False) as z:
                    meta=json.loads(z['meta'].tobytes())
                    if (meta['id'],meta['kind'],plain(meta['key']))!=(self.previous['identity'],kind,plain(key)):
                        raise ValueError('different original active operation '+name)
                    result=rebuild(meta['data'],z)
                self.active_hits.add(name)
                return result
        return super().unit(kind,key,make)


def setup(req,opt,root,opening):
    native=Ledger('r884-original-r879')
    previous=json.loads(Path('r893-parent-r884/verified-input-884.json').read_bytes())
    if previous['official_whole']!=req['scope']['actual_r884'] or previous['ancestral_879_signature']!=native.fp:
        raise ValueError('different R884/R879 scientific ancestors')
    net,q0,ancestor,source,old=sources(opt,req['scope'])
    donors=[Original(Path('r879-completed-r'+i),i) for i in ('861','864')]
    mr=Path('r879-completed-r877')
    transfer=json.loads((mr/'complete-transfer.json').read_bytes())
    bits=json.loads((mr/'selected-original-material-primitives.json').read_bytes())
    candidate=opt.get('cone_input','log_transverse_speed')
    if candidate not in ('log_transverse_speed','small_oval'):
        raise ValueError('unknown complete cone input')
    order=opt.get('cone_half_order',64)
    if type(order) is not int or order<8 or order%2:
        raise ValueError('a positive even angular half-order is required')
    fp=dict(source=req['scope']['scientific_bindings'],cone_input=candidate,cone_half_order=order,
            original879=native.fp,native879=native.pin['official_whole'],
            R877=transfer['native'],R861=donors[0].identity,R864=donors[1].identity)
    fp.update(R884=previous['identity'],R884_whole=previous['official_whole'],stationary_offset=.125,
              fixed_test_radius=opt['radius'],active_whitelist=sorted(ACTIVE))
    fresh=Paid(root,fp,opt['science_seconds']);opening.update(fresh=fresh,native=native)
    book=ActiveBook(fresh,donors,old,native,previous)
    modes=source.all_modes(book)
    knots,c,_=book.unit('R859_numerical_image_of_all_exact_shared_source_jets',source.fp,lambda:floating_shared(net,modes))
    coef=source.get('R858_missing_structural_constants_of_original_frozen_g',source.fp)
    if coef is None:
        coef=book.unit('R859_missing_structural_target_constants',source.fp,
             lambda:freeze_coefficients(SimpleNamespace(tail=SimpleNamespace(kind='R851'))))
    tail=FastCollar(book,old.id,opt['slope_order'],opt['slope_depth'],source)
    book.unit('R859_shared_exact_axial_parent_and_terminal_rounding',[old.id,opt['slope_depth']],tail.seam_debits)
    world=CanonicalWorld(knots,c,tail,opt['degree'],opt['design_degree']);world.initial_q=q0
    valley=Path(opt['completed_r857_valley'])
    if digest_file(valley)!=req['source_sha256'][str(valley)]:raise ValueError('changed retained R857 valley')
    world.footprint=Footprint(world,json.loads(valley.read_bytes()),source)
    world.footprint.tighten_bottom(book,opt['stationary_mass_quadrature'])
    w=SimpleNamespace(q=q0,design_degree=4,tail=SimpleNamespace(kind='R851'))
    def original_outer(a,b):
        kind='R861_fixed_material_point_speed_and_radius' if a==b else 'R861_positive_true_arc_increment_and_radius_range'
        key=[aid(q0[-10:]),float(a)] if a==b else [aid(q0[-10:]),float(a),float(b)]
        for donor in reversed(donors):
            if Q.from_float(float(a))==a and Q.from_float(float(b))==b:
                got=donor.fetch(kind,key)
                if got is not None:return [union(Q.from_float(float(x)),Q.from_float(float(y))) for x,y in got]
        m,d=one_metric(w,coef,a,b,'binary_source_lift')
        return [union(Q(np.asarray(v.lo).item()),Q(np.asarray(v.hi).item())) for v in (m,d)]
    law=Material(bits['design'],[(Q(a),Q(b),z) for a,b,z in bits['first']],bits['right'],original_outer)
    ref=certified_reference(book,law,np.r_[world.knots,world.cut,.63,.74,.78,opt['original_peak_radii']],opt['reference_cells'])
    clock=shoulder_clock(law,Q(1,20))
    z=height(book,bits['design'],bits['right'])
    h0,h1=ends(z);zcut=float((h0+h1)/2)
    joined=(SlopeShoulders(book,clock,zcut,order) if candidate=='log_transverse_speed' else Joined(clock,zcut))
    seeds=[(d.case,d.q) for d in donors]
    if native.state.get('q') is not None:
        q=np.asarray(native.state['q'],dtype='<f8')
        if aid(q)!=native.state['q_identity']:raise ValueError('unrecognized exact R879 current field')
        if all(not np.array_equal(q,v) for _,v in seeds):seeds.append(('879',q))
    cp=previous.get('retained_state') or {}
    amplitudes={}
    if cp.get('q') is not None:
        q=np.asarray(cp['q'],dtype='<f8')
        if q.shape!=(346,) or aid(q)!=cp['q_id']:raise ValueError('different R884 accepted or last retained shape')
        seeds.append(('884',q));amplitudes['884']=(float(cp['a']),float(cp['b']))
    return SimpleNamespace(seed_amplitudes=amplitudes,book=book,native=native,donors=donors,q0=q0,world=world,coef=coef,law=law,
              ref=ref,joined=joined,zcut=[str(h0),str(h1)],seeds=seeds)
