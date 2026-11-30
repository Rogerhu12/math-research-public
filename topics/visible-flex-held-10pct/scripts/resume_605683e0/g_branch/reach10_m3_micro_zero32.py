"""Transport the actual 32-mode zero-state microscopic graph through the identical three-piece connector and regular outer ring."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'q20'))
from threefold_micro_connector import Connector,f,R,TEMPLATE_CONFIG,TEMPLATE_PORT
from regular_cap_darboux import digest,write


def only(root,name):
    p,=Path(root).rglob(name)
    return p


def main(a):
    ready_path=only(a.inner,'ready.json');source_path=only(a.inner,'source.json')
    ready=json.loads(ready_path.read_bytes());source=json.loads(source_path.read_bytes())
    designfile=only(a.design,'microtail-linear-design.json');design=json.loads(designfile.read_bytes())
    graph=only(a.graph,'linear-graph.json');ref=json.loads(only(a.graph,'refined-graph.json').read_bytes())
    graph_sha='79e40df16a89d984ab29383f1e6efd64cbc172f83fc86ef62279c0400589a6a2'
    if (digest(designfile)!='efd1eb8c266fbd4756d1a0a64df97e1d93623c831adccd8c7b305c682d0eb88f'
            or digest(graph)!=graph_sha or ref['sha256']!=graph_sha or source['active_physical_graph']!=graph_sha
            or (source['template_config'],source['template_port'])!=(TEMPLATE_CONFIG,TEMPLATE_PORT)
            or source['physical_modes']!=32 or source['physical_cell_count']!=8
            or ready['parameters']['modes']!=32 or ready['parameters']['depth']!=1152
            or ready['parameters']['constructor']!='threefold_microtail_scaled_physical_v1'):
        raise ValueError('Wrong original physical zero-state graph')
    c=Connector(ro=f(design['r_outer']));h=float(c.h)
    exact_cells=[dict(radial_over_ro=[str(x),str(y)],value_control=[str(v) for v in k],
        slope_control=[str(v) for v in p]) for x,y,k,p in c.cells]
    if (h!=design['h'] or float(c.vertical_factor)!=design['vertical_over_h_squared']
            or exact_cells!=design['resolved_connector_cells'] or len(ready['linearSlope'])!=32
            or abs(ready['cut']['radius']/design['r_inner']-1)>5e-13):
        raise ValueError('Changed physical connector')
    table=[]
    for j,inner in enumerate(ready['linearSlope']):
        m=3*(j+1);template=inner*h
        sign,log_gain,outer=c.ray(m,template,float(R))
        if not all(np.isfinite(v) for v in (log_gain,outer,inner)) or sign not in (-1.,1.):
            raise ValueError('Physical zero-state transfer failed')
        table.append(dict(m=m,physical_inner_D=inner,unscaled_template_D=template,
            physical_outer_D=outer,sign=sign,log_abs_gain=log_gain))
    common=np.array([v['physical_outer_D'] for v in table[:24]])-design['cut_D']
    drift=float(max(abs(common)/np.maximum(1,abs(np.asarray(design['cut_D'])))))
    if drift>1e-8:raise ValueError(f'Lower-mode transfer differs from the same physical 24-grid: {drift}')
    result=dict(same_metric_connector=digest(designfile),true_native_ready=digest(ready_path),
        graph_sha=graph_sha,raw_physical_cells=8,physical_stages=1152,active_modes=32,
        all_physical_outer_D=[v['physical_outer_D'] for v in table],full_transfer=table,
        common_physical_delta=common.tolist(),max_common_relative_change=drift,
        expression="(w H')'=m^2 w' H/r with nondividing (H,rH') transfer across its zeros")
    a.out.mkdir();write(a.out/'micro-32-zero-port.json',result)
    print(json.dumps(dict(common_relative=drift,D=result['all_physical_outer_D'],file_sha=digest(a.out/'micro-32-zero-port.json'))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('inner','design','graph','out'):p.add_argument('--'+n,type=Path,required=True)
    main(p.parse_args())
