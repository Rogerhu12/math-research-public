"""Select actual H.6 force, torque, amplitude, potential and surface peaks from three original held histories."""
import argparse
import gzip
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np

FIXTURES=('h060-fixed-sync','h060-compliant-free','h060-compliant-sync')


def check(condition,message):
    if not condition:raise ValueError(message)


def sha(b):
    return sha256(b).hexdigest()


def raw(v):
    return sha(np.ascontiguousarray(v).tobytes())


def select(cycle,arrays,report):
    rows=cycle['states'];x=arrays['x'];d=arrays['d']
    check(len(rows)==145 and x.shape==(145,627) and d.shape==(145,2)
          and np.array_equal(arrays['theta_deg'],[r['theta_deg'] for r in rows])
          and cycle==json.loads(arrays['metadata'].item()),'Native chronological archive mismatch')
    readers={r['index']:r for r in report['records'] if r['group']=='loaded'}
    check(set(readers)==set(range(145)),'Missing previous independent readings')
    def surface(i):
        ext=readers[i]['fine']['extrema']
        return max(abs(ext[k]['strain']) for k in ('exterior_min','exterior_max','interior_min','interior_max'))
    tests=(('max_one_finger_force_N',max,lambda i:max(f['outward_center_force_N'] for f in rows[i]['fingers'])),
           ('max_abs_total_torque_Nm',max,lambda i:abs(rows[i]['drive_torque_Nm'])),
           ('min_two_component_amplitude',min,lambda i:rows[i]['projected_amplitude_ratio']),
           ('max_total_potential_J',max,lambda i:rows[i]['total_potential_J']),
           ('max_independently_read_surface_absolute_strain',max,surface))
    selected={}
    for name,op,f in tests:
        i=op(range(145),key=f);selected.setdefault(i,{})[name]=f(i)
    out={}
    for i,roles in sorted(selected.items()):
        row=rows[i];fine=readers[i]
        check(row['index']==i and row['stationary'] and row['proper_pose'] and raw(x[i])==fine['coefficient_raw_sha256']
              and np.array_equal(d[i],fine['finger_travel_mm']) and np.array_equal(d[i],[f['center_travel_mm'] for f in row['fingers']]),
              'Different signed held state '+str(i))
        out[str(i)]=dict(index=i,theta_deg=row['theta_deg'],direction=row['direction'],roles=roles,
                        x_sha256=raw(x[i]),d_sha256=raw(d[i]),original_travel_mm=d[i].tolist(),
                        finger_N=[f['outward_center_force_N'] for f in row['fingers']],total_potential_J=row['total_potential_J'],
                        torque_Nm=row['drive_torque_Nm'],upper_Nm=row['upper_drive_torque_Nm'],lower_Nm=row['lower_drive_torque_Nm'],
                        amplitude_ratio=row['projected_amplitude_ratio'],source_fine_surface_abs=surface(i))
    return out


def unpack(z,member):
    cycle=json.loads(member(z,'cycle.json'));audit=json.loads(gzip.decompress(member(z,'readback.json.gz')))
    b=member(z,'states.npz')
    with np.load(BytesIO(b),allow_pickle=False) as a:arrays={k:a[k].copy() for k in a.files}
    check(audit['cycle_sha256']==sha(member(z,'cycle.json')) and audit['state_archive_sha256']==sha(b),
          'Independent native face read has a different source')
    return cycle,arrays,audit


def load_fixture(spec,cache):
    from contact_source_path_inputs_4f20805d import archive,member
    rr,pack=archive(spec['archive'],cache)
    for k,v in spec['original_members'].items():check(rr['outputs'][k]['sha256']==v,'Different original member '+k)
    with pack as z:cycle,arrays,audit=unpack(z,lambda pack,key:member(pack,rr,key))
    check({k+'.npy':raw(v) for k,v in arrays.items()}==rr['outputs']['states.npz']['npy_raw_payload_sha256']
          and select(cycle,arrays,audit)==spec['fields'],'Different recorded coordinates or full-cycle extrema')
    return rr,cycle,arrays


def registration(args):
    src=json.loads(args.inventory.read_bytes());registry={}
    for name in FIXTURES:
        case=src['cases'][name]['source'];p=args.archives/(name+'.zip');b=p.read_bytes()
        check(p.stat().st_size==case['zip_bytes'] and sha(b)==case['zip_sha256'],'Different original ZIP '+name)
        with ZipFile(BytesIO(b)) as z:
            ids={k:sha(z.read(k)) for k in ('states.npz','cycle.json','readback.json.gz')}
            cycle,arrays,audit=unpack(z,lambda arc,k:arc.read(k))
        vals=select(cycle,arrays,audit);parts=name.split('-');params=cycle['parameters']
        check((params['h'],params['gap'],params['end'],params['K'],params['M'],params['nr'],params['nt'],
               params['penalty'],params['contact_radial'],params['contact_angular'])==
              (.6,parts[1],parts[2],12,8,16,128,128.,48,1536),'Different original model')
        registry[name]=dict(archive=case,original_members=ids,fields=vals)
    plan=dict(schema='q151-H060-three-held-fixtures-real-native-extrema-v1',fixtures=registry,
         primary={'h060-fixed-sync':60,'h060-compliant-free':54,'h060-compliant-sync':126},
         source=dict(gauss_order=5,angular_nodes=512),native_inventory_sha256=sha(args.inventory.read_bytes()),
         native_grid=[16,128],contact_grid=[48,1536],pressure_penalty_N_mm3=128.,spring_stiffness_N_mm=1.)
    args.out.write_text(json.dumps(plan,indent=2,ensure_ascii=False)+'\n')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ('inventory','archives','out'):ap.add_argument('--'+arg,type=Path,required=True)
    registration(ap.parse_args())
