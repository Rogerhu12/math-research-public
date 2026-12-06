"""Read the 4131-coordinate fixed/free H.6 path after its measured 80-degree endpoint."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H080_actual_held_path_short_archive_and_H060_high_order_continuation_4f20805d as original


def main(a):
    p=original.signed([str(a.plan),a.plan_sha256])
    config=p['physical']
    require,save=original.require,original.save
    require(original.digest(Path(original.__file__).read_bytes())==p['reader'] and
            original.digest(Path(original.held.__file__).read_bytes())==p['held_reader'] and
            original.digest(Path(original.high.__file__).read_bytes())==p['high_source_reader'],
            'Different reader for the actual high-order source')
    published=original.signed(p['previous_same_control'])['chronological']
    inventory=original.signed(p['previous_inventory'])
    cases=[v for v in inventory['cases'] if
           (v['thickness_mm'],v['waist'],v['lower_pole'])==(.6,'fixed','free_yaw')]
    require(len(cases)==1 and cases[0]['accepted_controls']==17 and
            cases[0]['current_endpoint']==published['endpoint'] and published['index']==16 and
            published['coordinates']['shell']==4131 and published['coordinates']['allowed_shell']==4125,
            'Different published 80 degree predecessor')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        folder=Path(tmp);out=folder/'verified';out.mkdir()
        path=folder/'original.zip'
        original.held.archive.archive_download(config['archive'],path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Duplicate original source member')
            original.h6(z,config,out)
            rec=json.loads((out/'chronological_readback.json').read_bytes())
            actual=[]
            for v in rec['accepted_parts']:
                part=out/v['member'];b=part.read_bytes()
                require(len(b)==v['bytes'] and original.digest(b)==v['sha256'],'Different accepted high-order rows')
                actual.extend(json.loads(b))
            n=len(actual)
            require(n==rec['accepted_count'] and 17==rec['received_input_controls']<=n<=145 and
                    all(actual[16][k]==published[k] for k in
                        ('endpoint','source_predecessor','x','d','operator','source_step_sha256','material_gradient')),
                    'Different signed incoming predecessor or 4131-coordinate source')
            for i in range(17,n):
                require(actual[i]['source_predecessor']==actual[i-1]['endpoint']
                        and actual[i]['index']==i and abs(actual[i]['theta_deg']-original.both_legs(i))<1e-10,
                        'Discontinuous newly received chronological endpoint')
            # Only the newly received rows are published. The previous 17 remain in their signed archive.
            new_parts=[]
            for first in range(17,n,10):
                stop=min(n,first+10)
                name='new_controls_%03d_to_%03d.json'%(first,stop-1)
                dest=a.out/name;save(dest,actual[first:stop]);data=dest.read_bytes()
                new_parts.append(dict(member=name,first=first,stop=stop,bytes=len(data),sha256=original.digest(data)))
            stops={}
            for name,ref in rec['observed_stops'].items():
                item=original.checked(z,ref)
                stops[name]=dict(member=ref,diagnostic={k:item[k] for k in
                    ('type','message','error','reason','stage','index','theta_deg','status') if k in item}) if isinstance(item,dict) else ref
            result=dict(archive=config['archive'],original_pointer=rec['original_pointer'],
                received_archive=rec['incoming_prefix'],received_count=rec['incoming_count'],physical_model=rec['physical_model'],
                coordinates=rec['coordinates'],previously_published_controls=17,previous_endpoint=actual[16]['endpoint'],
                accepted_count=n,added_count=n-17,newly_received_parts=new_parts,last_accepted=actual[-1],
                interval_extrema=rec['interval_extrema'],next_candidates=rec['next_candidates'],
                existing_search=rec['existing_search'],original_stops=stops,
                first_return_reached=rec['first_return_reached'] and n==145 and abs(actual[-1]['theta_deg'])<1e-10,
                new_equilibria=0,new_source_integrations=0)
            if result['first_return_reached']:
                result['original_and_return_endpoints']=[actual[0]['endpoint'],actual[-1]['endpoint']]
            save(a.out/'H060_fixed_free_4131_from_80_actual_prefix_and_stop.json',result)
            print(json.dumps(dict(accepted=n,previous=17,last_degree=actual[-1]['theta_deg'],stops=stops,
                                  return_reached=result['first_return_reached']),ensure_ascii=False))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
