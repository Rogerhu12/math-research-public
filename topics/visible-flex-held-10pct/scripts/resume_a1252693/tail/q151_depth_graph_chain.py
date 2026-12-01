"""Check same-depth angular graph prefixes and a separate same-order physical depth comparison."""
import base64
import gzip
import json

import numpy as np

from q151_angular_native import read, word_bytes
from q151_annulus import R,W,digest


def graph_rows(path):
    return json.loads(gzip.decompress(path.with_name('graph.json.gz').read_bytes()))


def check_depth_chain(target_path,earlier,target_order,depth,cfg,original_config,original_graph):
    target=read(target_path)
    assert depth>cfg['depth'] and depth<=32 and target_order in (32,40,42,44,48)
    def bound(obj,path,m):
        assert obj['config_sha256']==original_config and obj['original_graph_sha256']==original_graph
        assert obj['depth']==depth and obj['linear_far']==cfg['linearFar'] and obj['steps']==cfg['linearSteps']
        assert obj['stages']==144*depth and obj['modes']==m==len(obj['D']) and np.isfinite(obj['D']).all()
        assert obj['graph_sha256']==digest(path.with_name('graph.json.gz'))
    bound(target,target_path,target_order);full=graph_rows(target_path)
    assert earlier
    last=0;checked=[]
    for i,path in enumerate(earlier):
        prior=read(path);m=prior['modes'];bound(prior,path,m)
        assert (i or m==24) and last<m<target_order
        assert word_bytes(prior['D'])==word_bytes(target['D'][:m])
        assert prior['cut_radius']==target['cut_radius'] and prior['w']==target['w']
        rows=graph_rows(path)
        for name,n in [('graphs',144*depth+1),('gains',144*depth)]:
            assert len(rows[name])==len(full[name])==n
            for old,new in zip(rows[name],full[name],strict=True):
                old=base64.b64decode(old,validate=True);new=base64.b64decode(new,validate=True)
                assert len(old)==8*m and len(new)==8*target_order and old==new[:len(old)]
        checked.append(dict(modes=m,graph_sha256=prior['graph_sha256'],port_sha256=digest(path)));last=m
    assert target_order==32 or any(p['modes']==32 for p in checked)
    return checked


def check_depth_reference(args,ref,ds,port,metric):
    if not args.depth_reference_port or not args.depth_reference_field:
        raise ValueError('Bind the previous same-order port and its actual field with the same prescribed physical rim')
    old=read(args.depth_reference_port);new_depth=port['depth'];old_depth=old['stages']//144;M=port['modes']
    assert 8<=old_depth<new_depth and old['stages']==144*old_depth and old['modes']==M
    assert old['steps']==port['steps'] and old['config_sha256']==port['config_sha256']==ref['template']
    assert old.get('verified_prefix_graph_sha256',old.get('original_graph_sha256'))==port['original_graph_sha256']==ref['graph']
    assert old['graph_sha256']==digest(args.depth_reference_port.with_name('graph.json.gz'))==ref['actual_graph']
    assert old['cut_radius']==port['cut_radius'] and old['w']==port['w']
    if old_depth>8:assert old['linear_far']==port['linear_far'] and old['depth']==old_depth
    assert old_depth==ref.get('physical_depth',8) and digest(args.depth_reference_field)==ref['annulus_sha256']
    with np.load(args.depth_reference_field) as f:
        assert f['geometry'].item()==metric==ref['annulus_geometry']
        assert float(f['R'])==R==float(ds['R']) and float(f['W'])==W==float(ds['W'])
        assert float(f['x'][0])==0 and f['x'][-1]==ds['x'][-1]
        assert word_bytes(f['Hphysical'])==word_bytes(ds['Hphysical'])
        assert len(f['Hphysical'])==M and word_bytes(f['y'][:M,0])==word_bytes(ref['normalized_U'])
    return dict(reference_depth=old_depth,target_depth=new_depth,physical_order=M,
                reference_port=digest(args.depth_reference_port),reference_field=digest(args.depth_reference_field),
                reference_graph=old['graph_sha256'],new_graph=port['graph_sha256'],
                outer_material_rim_identical=True,far_parameter=port['linear_far'])
