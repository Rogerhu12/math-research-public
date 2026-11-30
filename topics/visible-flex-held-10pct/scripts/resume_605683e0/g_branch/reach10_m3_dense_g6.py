"""Recompute the full frozen Dirichlet response at the genuine G006 height with more cap modes."""
import argparse
import json
from pathlib import Path
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_disk_provider import CONFIG,METRIC_SHA,provider


def main(a):
    joint=dn.unique(a.joint,'run.json').parent;record=dn.read(joint/'run.json')
    info=dn.read(joint/'return.json');base=dn.unique(a.disk,'state.npz').parent
    receipt=dn.read(base/'return.json')
    if (not info['finite_prefix_and_disk_BC_pass'] or info['G']!=.018971326718606855
            or receipt['height']!=info['height'] or receipt['metric_sha256']!=METRIC_SHA
            or receipt['state_sha256']!='6854bfbafdb857afbf3497abbf195cb44d14b5f5678938901a6fe8d59e9dc052'
            or dn.hashfile(base/'state.npz')!=receipt['state_sha256']
            or dn.hashfile(joint/record['tail_seam']['tail_record'])!=receipt['packet_sha256']
            or any(dn.hashfile(joint/k)!=v for k,v in info['sha256'].items())):
        raise ValueError('Expected original matched complete G006 fields')
    original=base
    if a.previous:
        base=dn.unique(a.previous,'state.npz').parent
        receipt=dn.read(base/'return.json')
        if (receipt['height']!=info['height'] or receipt['metric_sha256']!=METRIC_SHA
                or dn.hashfile(base/'state.npz')!=receipt['state_sha256']
                or dn.hashfile(base/'packet.json.gz')!=receipt['packet_sha256']):
            raise ValueError('Refined predecessor differs')
    shape=(receipt['disk_modes']+1,receipt['disk_radial'])
    work=a.out;work.mkdir();events=work/'events';events.mkdir()
    info2=dict(G=info['G'],prior_prefix_raw_sha256=record['raw_return']['sha256'],
        frozen_profile=info['frozen_profile'],height=info['height'],prior_physical_height=info['height'],
        fixed_complete_dirichlet=True,source_disk_bound='Same true complete 24 heights and identical polar metric')
    Disk=provider(base/'state.npz',info2,events,disk_modes=a.modes,radial=a.radial,
                  parent_sha=receipt['state_sha256'],parent_shape=shape)
    result=Disk(CONFIG,None,work/'disk').solve(info['height'],jacobian=True,audit=True)
    folder=events/'disk-0001';ret=dn.read(folder/'return.json')
    import gzip
    def source(p):
        return json.loads(gzip.decompress((p/'packet.json.gz').read_bytes()))['response']
    prior=source(base);old=source(original)
    def change(x,y):
        return dict(slope=float(np.max(abs(np.array(x['jets']['slope'])-y['jets']['slope']))),
                    second=float(np.max(abs(np.array(x['jets']['second'])-y['jets']['second']))),
                    full_DN=float(np.max(abs(np.array(x['heightJetJacobian'])-y['heightJetJacobian']))))
    report=dict(G=info['G'],delta=info['frozen_profile']['delta'],H=info['height'][:6],
        true_refined_state=ret['state_sha256'],true_refined_packet=ret['packet_sha256'],
        from_modes=shape[0]-1,from_radial=shape[1],modes=a.modes,radial=a.radial,
        prior_raw=record['raw_return']['sha256'],audit=result['audit'],prior_audit=prior['audit'],
        difference_from_previous=change(result,prior),difference_from_original=change(result,old),
        same_g=True,same_complete_height=True,new_joint_prefix_accepted=False)
    dn.dump(folder/'comparison.json',report);print(json.dumps(report),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('joint','disk','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--previous',type=Path)
    for key in ('modes','radial'):p.add_argument('--'+key,type=int,required=True)
    main(p.parse_args())
