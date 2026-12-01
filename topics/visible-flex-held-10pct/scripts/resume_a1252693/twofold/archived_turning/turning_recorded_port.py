"""Evaluate the archived auxiliary rim packet with its exact binary64 coefficients."""
from pathlib import Path
import json, sys
import numpy as np
import physical_port as ports
import shoulder_rim
import turning_finite

def restore(path):
    data=json.loads(path.read_text())
    meta=json.loads((path.parent/'dirichlet-001/summary.json').read_text())
    file_sha=ports.digest(path)
    assert file_sha==meta['port_file_sha256']=='0005f3fe1a04da71b214737d052c2b84680f6e1f13ff1e77c6fa538a8cbbad47'
    native,original=ports.provider()
    expected={**native['parameters'],'modes':list(range(2,97,2)),
              'original_sha256':ports.digest(original),'regular_disk_sha256':ports.RegularDiskMetric.read(ports.CAP/'regular_cap_config.json',ports.METRIC).sha256}
    for k,v in expected.items():
        if k not in ('D','independent_low_mode_absolute_difference'):assert data[k]==v,k
    assert np.array_equal(data['D'][:24],native['linearSlope']) and len(data['D'])==48 and np.min(data['D'])>0
    packet={**native,'parameters':data,'modes':data['modes'],'linearSlope':data['D']}
    ports.regular_joint.provider=lambda:(packet,path)
    current=ports.audit.source_port
    def read(meta):
        if meta['port_file_sha256']!=file_sha:return current(meta)
        assert meta['config_sha256']==data['full_config_sha256']
        return packet
    ports.audit.source_port=read
shoulder_rim.install=restore
turning_finite.main()
