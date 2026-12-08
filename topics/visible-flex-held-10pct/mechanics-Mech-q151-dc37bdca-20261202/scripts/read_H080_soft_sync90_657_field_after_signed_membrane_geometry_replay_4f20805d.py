"""Read an actual 657 continuation that reused its signed three-column membrane geometry."""
import argparse
from pathlib import Path
from unittest.mock import patch

import contact_H080_soft_sync90_657_reuse_the_signed_membrane_geometry_and_measure_new_direction_quality_4f20805d as producer
import read_H080_soft_sync90_657_field_and_signed_direction_model_quality_4f20805d as quality_reader

HERE=Path(__file__).resolve()
ORIGINAL_READER='1cab8c34396fa5be05f6ba5115b1b8da7cd37078e6373597cf966b007ae4d153'
OUT='actual_H080_soft_sync90_657_field_after_signed_membrane_geometry_replay.json'
check=producer.check


def run(a):
    p=quality_reader.producer
    check(producer.digest(Path(quality_reader.__file__).read_bytes())==ORIGINAL_READER and
          p is producer.quality,'Different signed outer reader or radius implementation')
    request=producer.actual(a.plan,a.plan_sha256)
    import json
    q=json.loads(producer.signed(request))
    check(q['radius_reader']==[Path(quality_reader.__file__).resolve().relative_to(producer.BASE).as_posix(),
          ORIGINAL_READER],'Different original radius readback')
    original=quality_reader.write_result

    def receive(args,section,outer,inner,base,physics,parent,native,arc,stage,folder):
        original_numeric=base.receive
        audit={}
        def read_geometry(z,*rest):
            expected,reg=producer.registration(outer)
            if producer.COMPARISON in z.namelist():
                v,member=base.document(z,producer.COMPARISON)
                check(v['schema']=='q151-h080-657-registered-geometry-comparison-v1' and
                      v['source']==outer['geometry_readback'] and v['geometry_member']==reg['geometry_source'] and
                      v['signed_geometry']==reg['geometry'] and v['old_operator']==parent['operator'] and
                      v['parent_point']==parent['current_point'] and v['parent_frame']==parent['frame'] and
                      v['expected_657_operator']==reg['operator'] and v['expected_657_frame']==reg['frame'],
                      'Different observed geometry owner or retained field')
                flags=v['checks']
                check(type(v['complete']) is bool and all(type(val) is bool for val in flags.values()),
                      'Invalid geometry replay record')
                if v['complete']:
                    keys={'parent_x','parent_H0','live_parent_face','frozen_member','retained_members',
                          'original_peak_eigenstrain','peak','site_fields','site_owner','source_radius',
                          'tensor','frozen_principal_equation','principal_direction','linear_direction',
                          'g_sigma_sigma','g_sigma_u','g_u_u','sigma_bound','three_columns','zero_at_peak',
                          'jets_match_registered','derivative_matches_registered','original_unit_derivative',
                          'returned_registered_geometry'}
                    check(keys<=flags.keys() and all(flags.values()),'Incomplete registered geometry checks')
                audit.update(source=member,actual=v)
            data=original_numeric(z,*rest)
            frame=data.get('registered_geometry_and_frame',{})
            if frame.get('embedded_field'):
                check(all(frame[k]==reg[k] for k in ('geometry','geometry_source','embedded_field',
                      'parent_slices','frame','operator','point')),'Changed signed geometry or embedded frame')
                check(all(frame['registration'].get(k)==value for k,value in reg['registration'].items()),
                      'Changed original natural, material or shell proposal arrays')
            return data
        with patch.object(base,'receive',read_geometry):
            out=original(args,section,outer,inner,base,physics,parent,native,arc,stage,folder)
        out['geometry_replay']=audit or None
        out['geometry_readback']=outer['geometry_readback']
        out['radius_reader']=q['radius_reader']
        return out

    with patch.object(quality_reader,'producer',producer), patch.object(quality_reader,'HERE',HERE), \
            patch.object(quality_reader,'OUT',OUT), patch.object(quality_reader,'write_result',receive):
        return quality_reader.run(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
