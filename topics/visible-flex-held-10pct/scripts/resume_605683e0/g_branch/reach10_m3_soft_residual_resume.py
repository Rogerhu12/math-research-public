"""Recover the true 65/64 design field and its unchanged dense-disk affine center before the original BVP."""
import argparse
import gzip
import json
from pathlib import Path

import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_soft_shoulder import BASE,G,SCRIPTS,geometry,make_model,options,physical_profile,load_physical
from reach10_m3_disk_continue import sources,provider,execute,CONFIG
from reach10_m3_physical_descent import predict


def main(a):
    work=a.work;work.mkdir();events=work/'events';events.mkdir()
    joint=dn.unique(a.joint,'run.json').parent;parent=dn.unique(a.disk,'state.npz').parent
    acc,prior,dr=sources(joint,parent)
    ir=dn.unique(a.initial,'return.json');initial=dn.read(ir);source=initial['source']
    cp=dn.unique(a.checkpoint,'return.json');cr=dn.read(cp);row=cr['complete_original_step']
    raw=cp.parent/row['file'];cfg=ir.parent/BASE.name
    if (acc['G']!=G or prior['raw_return']['sha256']!='7cc6e08ad0c560ab023264de49885d6be66b64911b46b84408d30de7f172fe3d'
            or source['outward_length_ratio']!='65/64' or source['G']!=G or dn.read(cfg)!=physical_profile(1040)
            or dn.hashfile(cfg)!=source['profile_sha256'] or cr['scientific_source']!=source
            or row['checkpoint_ordinal']!=20 or dn.hashfile(raw)!=row['sha256']
            or source['predecessor_full_raw']!=prior['raw_return']['sha256']):
        raise ValueError('The original full physical high-G shoulder or J20 input differs')
    affine=dn.unique(a.affine,'state.npz').parent;ar=dn.read(affine/'return.json')
    packet=affine/'packet.json.gz';saved=json.loads(gzip.decompress(packet.read_bytes()));center=ar['height']
    if (center!=source['height'] or dn.hashfile(packet)!=ar['packet_sha256'] or
            saved['request']!=dict(height=center,jacobian=True,audit=True) or saved['source']!=source or
            dn.hashfile(affine/'state.npz')!=ar['state_sha256'] or ar['full_height_jet_jacobian_shape']!=[74,24]
            or len(saved['response']['heightJetJacobian'])!=1776 or ar['disk_modes']!=64 or ar['disk_radial']!=44):
        raise ValueError('Different original complete 74 by 24 physical disk affine center')
    req=dict(source,prior_physical_height=center)
    base=provider(affine/'state.npz',req,events,parent_sha=ar['state_sha256'],disk_modes=64,radial=44,parent_shape=(65,44))
    class Disk(base):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.key=np.array(center);self.value=saved['response'];self.calls=1
            self.record_prefix.with_name(self.record_prefix.name+'_0001.json.gz').hardlink_to(packet)
            dst=events/'original-disk-affine';dst.mkdir()
            for f in (packet,affine/'state.npz',affine/'return.json'):(dst/f.name).hardlink_to(f)
            dn.publish(dst)
    original=SCRIPTS/'resume_m3/portable_prefix_continue.py';text=original.read_text()
    text=dn.once(text,'            H = o.bridge.sigma*o.q*y[o.iz:,-1]',
                 '            H = np.asarray('+repr(center)+',dtype=float)')
    here=work/'portable';here.mkdir();staged=here/original.name;staged.write_text(text)
    (here/'round_raw_lib').symlink_to(original.parent/'round_raw_lib',target_is_directory=True)
    with np.load(raw,allow_pickle=False) as data:
        scale=data['pscale'].copy()
        if data['y'].shape!=(73,len(data['x'])) or len(data['p'])!=24 or len(data['x'])!=2800:
            raise ValueError('The original 2576 mesh did not refine to its observed 2800 nodes')
    field=work/'prefix';newprofile=work/BASE.name;newprofile.hardlink_to(cfg)
    files={'source-topic':a.physics/'multistage-source',
        'short-bridge':a.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
        'profile':newprofile,'chart':joint/'resonant-reference-chart.json','port':joint/'regular-port.json',
        'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json',
        'raw-restart':raw,'tail-config':CONFIG,'outdir':field}
    origin=dict(source=source,original_2800=row['sha256'],original_affine=ar['packet_sha256'],method='full physical weighted collocation residual predictor')
    def predictor(args,opts):return predict(args,opts,field,events,scale,origin)
    execute(dict(prior,physical_profile=dn.read(cfg)),files,field,Disk,events,source,affine/'state.npz',files['port'],
            portable=staged,predictor=predictor)
    result=events/'joint-design';report=dn.read(result/'return.json');record=dn.read(result/'run.json')
    if not report['finite_prefix_and_disk_BC_pass'] or record['raw_return']['core_summary']['gauge_current']!=G:
        raise ValueError('The original complete 65/64 BVP and actual dense disk did not pass')
    geom_files={k:v for k,v in files.items() if k not in ('raw-restart','tail-config','outdir')}
    model=make_model(options(geom_files,prior));sol=load_physical(result/'physical.npz');model.initial(sol.p)
    measured=events/'original-geometry';measured.mkdir()
    dn.dump(measured/'return.json',dict(G=G,origin=origin,source=dn.hashfile(result/'return.json'),geometry=geometry(model,sol)))
    dn.publish(measured)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('joint','disk','initial','checkpoint','affine','physics','work'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
