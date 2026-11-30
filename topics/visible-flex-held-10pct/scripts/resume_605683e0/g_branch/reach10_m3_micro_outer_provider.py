"""Expose the full matched annulus and 1152-span physical tail to the original adaptive prefix."""
import gzip
import json
from pathlib import Path

import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_disk_provider import Q20
from threefold_annular_port import MicroAnnularDN, NativeMicroShooting
from threefold_micro_binding import read_physical_packet


def setup(a,work,events,old_port,initial_H,*,zero32=None,refined_graph=None):
    M=len(initial_H)
    df=dn.unique(a.design,'microtail-linear-design.json')
    design=dn.read(df);connector=dn.hashfile(df)
    if design['r_outer']!=3e-6 or design['r_inner']!=3e-7 or design['vertical_over_h_squared']!=.8:
        raise ValueError('Wrong physical threefold microtail scale')
    if [r['m'] for r in design['rows']]!=list(range(3,73,3)) or M not in (24,32):
        raise ValueError('Unsupported original physical angular expansion')
    D=design['cut_D']
    if M==24:
        if [r['actual_cut_H'] for r in design['rows']]!=initial_H:
            raise ValueError('The macro Dirichlet seed and the actual microtail design must agree')
    else:
        expanded=dn.read(dn.unique(zero32,'micro-32-zero-port.json'))
        if (expanded['same_metric_connector']!=connector or expanded['active_modes']!=32
                or expanded['graph_sha']!=dn.hashfile(dn.unique(refined_graph,'linear-graph.json'))
                or expanded['max_common_relative_change']>1e-8):
            raise ValueError('Different actual zero-state 32-mode microscopic cut')
        D=expanded['all_physical_outer_D']
    cfg=dict(constructor='threefold_annulus_and_scaled_full_native_tail',regular_exterior=old_port['parameters'],
        regular_exterior_radii=[design['r_outer'],.3],micro_outer=design['r_outer'],micro_inner=design['r_inner'],
        h=design['h'],vertical_over_h_squared=design['vertical_over_h_squared'],
        resolved_connector_cells=design['resolved_connector_cells'],native_background=design['source_old_G_config'],
        native_zero_graph=design['source_old_G_port'],native_depth=1152)
    config=work/'whole-tail-config.json';dn.dump(config,cfg)
    cut={k:v for k,v in old_port['cut'].items() if k!='_prefix_bridge'}
    port=dict(parameters=cfg,cut=cut,modes=list(range(3,3*M+1,3)),linearSlope=D,
        source=dict(connector=connector,linear_equation="(wH')'=m²w'H/r",physical_tail=config.name))
    if len(port['linearSlope'])!=M or not np.isfinite(port['linearSlope']).all():
        raise ValueError('Missing complete physical zero-state outer graph')
    lin=work/'micro-port.json';dn.dump(lin,port)
    ann=dn.unique(a.annulus,'annulus-2.npz').parent
    packet=dn.unique(a.native,'packet.json.gz')
    anchor_dn=first_check=anchor_H=None
    if a.matched is not None:
        anchor_dn=dn.unique(a.matched,'full-outer-dn.npz')
        first_check=dn.unique(a.matched,'actual-interface.json')
        with np.load(anchor_dn,allow_pickle=False) as v:anchor_H=v['outer_H'].tolist()
    elif M==24:raise ValueError('The original 24-mode restart requires its accepted physical center')
    native_solver=NativeMicroShooting(a.original,a.prepared,refined_graph=refined_graph)
    def save_and_solve(design_root,annular_root,previous,destination):
        # This full converged annulus precedes the expensive microscopic solve.
        # Retain it immediately, even when a microscopic trial rejects all line steps.
        name=destination.parent.name+'-'+destination.name+'-annulus'
        out=events/name;out.mkdir()
        for f in (annular_root/'annulus-2.npz',annular_root/'annulus-return.json'):
            (out/f.name).hardlink_to(f)
        ar=dn.read(annular_root/'annulus-return.json')
        if dn.hashfile(out/'annulus-2.npz')!=ar['stages'][-1]['field_sha256']:
            raise ValueError('The accepted original annular field changed before native evaluation')
        dn.dump(out/'return.json',dict(whole_annulus=ar['stages'][-1]['field_sha256'],
            actual_outer_H=ar['requested_outer_height'],previous_native=dn.hashfile(previous)))
        dn.publish(out)
        return native_solver(design_root,annular_root,previous,destination)
    backend=MicroAnnularDN(a.design,a.disk,ann,packet,save_and_solve,work/'physical')
    def pack(H,annulus,native,full_DN,interface):
        h=np.array(H);f=annulus/'annulus-2.npz'
        ar=dn.read(annulus/'annulus-return.json');sr=ar['stages'][-1]
        complete=read_physical_packet(native,design,connector)
        dr=dn.read(full_DN.parent/'return.json')
        # The original 1806-node archive stores the complete outer H in the hashed
        # annulus-2.npz; newer returns additionally duplicate that vector in JSON.
        if (ar['connector_sha256']!=connector or ('requested_outer_height' in ar and ar['requested_outer_height']!=H)
                or not sr['accepted']
                or sr['field_sha256']!=dn.hashfile(f) or interface['source_annulus']!=sr['field_sha256']
                or interface['source_fixed_connector']!=connector or interface['source_shooting']!=dn.hashfile(native)
                or not interface['same_requested_height_exact'] or dr['source_annulus']!=sr['field_sha256']
                or dr['connector']!=connector or not dr['source_nonlinear_DN_at_accepted_inner_H']
                or dr['native_packet_sha256']!=interface['source_shooting'] or dr['full_file']!=dn.hashfile(full_DN)
                or dr['local_DN_solve_relative']>2e-8):
            raise ValueError('Incomplete true two-sided 49-state/1152-span join')
        with np.load(f,allow_pickle=False) as v:
            if (v['states'].shape!=(2*M+1,len(v['t'])) or not np.isfinite(v['states']).all()
                    or not np.array_equal(v['inner_H'],complete['request']['height']) or not np.array_equal(v['outer_H'],h)):
                raise ValueError('Different annular or native physical cut')
        with np.load(full_DN,allow_pickle=False) as v:
            if not np.array_equal(v['outer_H'],h):raise ValueError('Different derivative cut')
            S,T,J=[v[k].copy() for k in ('slope','second','physical_DN')]
        if (S.shape!=(M+1,) or T.shape!=(M+1,) or J.shape!=(3*M+2,M) or not np.array_equal(J[-M:],np.eye(M))
                or not all(np.isfinite(v).all() for v in (S,T,J))):
            raise ValueError('Incomplete physical mean, first/second traces or derivative')
        a=sr['audit'];r=complete['response'];checks=[(interface['physical_scale_slope_delta'],1e-12),
            (interface['relative_active_slope_delta'],1e-7),(interface['physical_scale_second_delta'],1e-10),
            (interface['relative_active_second_delta'],1e-6),(a['full_unprojected_physical_Darboux_sample'],2e-9)]
        if not all(0<=v<=bound for v,bound in checks) or min(a['min_angular_denominator'],a['min_D'])<=0:
            raise ValueError('A true internal annular/native physical gate failed')
        jets=dict(E=cut['E'],Ep=cut['Ep'],height=H,slope=S[1:].tolist(),second=T[1:].tolist(),
            meanSlopeCorrection=float(S[0]),meanSecondCorrection=float(T[0]),meanSlope=cut['backgroundSlope']+S[0],
            meanSecond=cut['backgroundSecond']+T[0])
        return dict(converged=True,residual=max(a['full_unprojected_physical_Darboux_sample'],r['residual']),
            jets=jets,heightJetJacobian=J.ravel().tolist(),interface=interface,annulus=a,native_audit=r['audit'],
            native_blocks=r['blocks'],source=dict(annulus=sr['field_sha256'],native=interface['source_shooting'],
                outer_DN=dr['full_file'],connector=connector))
    class FullTail:
        def __init__(self,configuration,source_root,record_prefix,node_heap=None):
            if dn.read(Path(configuration))!=cfg:raise ValueError('Wrong physical configuration')
            self.ready=dict(parameters=cfg);self.cut=cut;self.linearD=np.array(port['linearSlope'])
            self.record_prefix=Path(record_prefix);self.calls=0;self.previous=None;self.response=None
        def solve(self,height,jacobian=True,audit=False):
            H=np.asarray(height,dtype=float).tolist()
            if H==self.previous:return self.response
            self.calls+=1
            if self.calls==1 and H!=initial_H:raise ValueError('Initial physical height changed')
            reuse=self.calls==1 and H==anchor_H
            if reuse:
                A,N,D,I=ann,packet,anchor_dn,dn.read(first_check)
            else:
                out=backend.evaluate(H)
                A,N=backend.annulus,backend.packet;D=A/'full-DN/full-outer-dn.npz';I=out['interface']
            response=pack(H,A,N,D,I)
            if not reuse and response['heightJetJacobian']!=out['heightJetJacobian']:
                raise ValueError('Original whole annulus returned a different implicit matrix')
            record=dict(request=dict(height=H,jacobian=True,audit=True),response=response)
            path=self.record_prefix.with_name(self.record_prefix.name+f'_{self.calls:04d}.json.gz')
            path.write_bytes(gzip.compress((json.dumps(record,separators=(',',':'),allow_nan=False)+'\n').encode(),mtime=0))
            event=events/f'outer-dn-{self.calls:04d}';event.mkdir()
            for src,name in [(path,'packet.json.gz'),(A/'annulus-2.npz','annulus-2.npz'),(A/'annulus-return.json','annulus-return.json'),
                    (N,'native-packet.json.gz'),(D,'full-outer-dn.npz'),(D.parent/'return.json','derivative.json')]:
                (event/name).hardlink_to(src)
            dn.dump(event/'return.json',dict(source=response['source'],packet=dn.hashfile(path),height=H,
                genuine_predecessor_at_same_height=reuse,actual_interface=I))
            dn.publish(event);self.previous=H;self.response=response
            return response
        def close(self):pass
    return config,lin,port,FullTail
