"""Read the actual hard cone and enclose the shared projection on its entire finite field."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from r851_native_paid_book import aid
from r938_complete_registered_shell_steps_with_a_common_Cartesian_direction import (
    ROOT,setup,read,selected,prepare,actual_material,operator,save_json,ID,full_ring_operators,
    identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,driver)
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import Candidate,NCTRL
from r938_postregistered_cartesian_fields_on_both_complete_bridges import SIZE
from r938_certify_the_actual_conic_Fourier_and_radial_Hermite_projected_field import certify


def main():
    p=argparse.ArgumentParser()
    for k in ('request','config','schedule'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args();job=read(a.schedule);req=read(a.request);cfg=read(a.config)
    for path,h in job['source_sha256'].items():
        if sha256(Path(path).read_bytes()).hexdigest()!=h:raise ValueError('different cone certificate source '+path)
    out=Path('r938-cone-projection-cover');out.mkdir(exist_ok=True)
    save_json(Path('selected-actual-ray.json'),selected())
    req['scope']['active_metric_variant']=ID
    req['scope']['active_spatial_input']='R938-conic-band-under-one-height-dependent-radial-projection-v1'
    book={}
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        host=setup(req,cfg,ROOT,book);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0];w,o=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],w,cfg['radius'],o)
        port.set_shape(np.zeros(SIZE),[],np.zeros(NCTRL))
        rec=port.world.physical_cone(float(job['gamma']))
        np.savez_compressed(out/'actual-cone-Fourier-rings-and-binary-knots.npz',real=rec['real'],imag=rec['imag'],radial=rec['radial'])
        identity=[ID,port.world.joined.port_id,float(job['gamma']),aid(rec['real']),aid(rec['imag']),aid(rec['radial']),
                  job['continuation'],job['azimuth_cells'],job['radial_subdivisions'],job['max_splits'],job['max_boxes']]
        data=host.book.unit('R938_whole_actual_cone_transformed_projection_determinants_and_continued_left_foot',identity,
                   lambda:certify(rec,Fraction(job['continuation']),job))
        save_json(out/'exact-entire-finite-cone-projection.json',data)
        print('R938_FINITE_CONE_PROJECTED_CELL_COVER',json.dumps(data),flush=True)
        print('R938_FINITE_CONE_INPUT',json.dumps(identity),flush=True)
        print('R938_FINITE_CONE_NEW_UNITS_AND_SECONDS',book['fresh'].new,book['fresh'].cost,flush=True)


if __name__=='__main__':main()
