"""Measure the certified first-jet and assembly errors in the common meridian weights."""
import argparse
import json
from pathlib import Path

import numpy as np
from material_terminal_joint_source import common_weights, shape_dual
from material_terminal_phase_row import only,digest
from material_two_turn_meridian_center import NODE_SHA

UP=1.0000001
MU=4.79154174e-10
def run(root,out):
    folder=only(root,'quadratic-bounds.npz').parent
    meta=json.loads((folder/'summary.json').read_text())
    if (meta['restrictedSpanHex'] != float(1.715474e-7).hex()
            or meta['bernsteinDegree'] != 4 or meta['files']['nodes.npy'] != NODE_SHA
            or meta['files']['quadratic-bounds.npz'] != 'ebee92735f98927d525ffe5c617dc299f11bfe4361a59b0735bc20ec9911a750'
            or meta['files']['body.npy'] != '9ee88de39ad9302af7fc87d1adb8cc30710ef6df69b107de0690286b5a030d12'):
        raise ValueError('different five-control weak input')
    def get(name):
        p=folder/name
        if digest(p)!=meta['files'][name]:raise ValueError(('changed weak member',name))
        return np.load(p,mmap_mode='r',allow_pickle=False)
    nodes=get('nodes.npy');h=np.diff(nodes);W=common_weights(root,nodes)
    fee=get('coefficient-radius.npy');edge=get('cut-radius.npy')
    ports=get('port-radius.npy');source_ports=get('ports.npy')
    with get('quadratic-bounds.npz') as q:
        if not np.array_equal(q['nodes'],nodes):raise ValueError('mismatched quadratic intervals')
        model=q['model2'];polar=np.array(q['oldCompletePolarRemainder'])
    if (fee.shape!=(4119,7,355,5) or edge.shape!=(2,355,5)
         or ports.shape!=(2,5) or model.shape!=(4119,3,5)
         or min(np.min(fee),np.min(edge),np.min(ports),np.min(model))<0):
        raise ValueError('invalid original measurement axes')
    assembly=[];ordinary=[];zero=np.zeros((4119,7,355))
    for k in range(5):
        r=np.array(fee[:,:,:,k],copy=True)
        r[0,0]+=edge[0,:,k];r[-1,1]+=edge[1,:,k]
        r=r*UP+1e-138
        # The endpoint inverse is entrywise nonnegative. Positive loads at
        # both ends dominate arbitrary signed coefficient and cut errors.
        assembly.append(shape_dual(r,zero,h,W)*UP)
        ordinary.append(shape_dual(r,zero,h,np.ones_like(W))*UP)
    modelWeighted=np.sqrt(np.sum(model/W[:,:,None],axis=(0,1)))*UP
    modelOrdinary=np.sqrt(np.sum(model,axis=(0,1)))*UP
    # The original polar remainder is the cost on the two boundary heights.
    # Their independent complete H^1 -> H^1/2 trace costs are <1.00001.
    polarOrdinary=float(np.sum(abs(polar))*1.00001)
    gamma=np.asarray(assembly)+modelWeighted+polarOrdinary/np.sqrt(MU)
    # The global third-order path terms are continuous F, on the selected
    # physical interval; the old subset cubic ledger is not used.
    cubic=np.hypot(np.hypot(2.333817e-27,4.241264e-28),1.322329e-26)
    cubic+=1.00001*(2.231797e-30+3.896515e-31)
    result=dict(span=meta['restrictedSpanHex'],assemblyWeighted=assembly,assemblyOrdinary=ordinary,
         modelWeighted=modelWeighted.tolist(),modelOrdinary=modelOrdinary.tolist(),
         ordinaryPolar=polarOrdinary,continuumCubic=cubic,
         retainedWithCubic=(gamma+cubic/np.sqrt(MU)).tolist(),
         ordinaryWithCubic=(np.asarray(ordinary)+modelOrdinary+polarOrdinary+cubic).tolist(),
         oldCompleteQuadraticZ=meta['continuousQuadraticDerivativeDual'],
         sourcePorts=source_ports.tolist(),assembledPortRadii=ports.tolist(),
         convention='absolute input errors of the first-jet signed load at the held physical cut; remaining true linear, mixed, and lift errors enter separately')
    out.mkdir(exist_ok=True,parents=True)
    text=json.dumps(result)
    (out/'true-five-first-jet-load-prices.json').write_text(text+'\n')
    print('TRUE_FIVE_FIRST_JET_PRICES',text,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.root,a.out)
