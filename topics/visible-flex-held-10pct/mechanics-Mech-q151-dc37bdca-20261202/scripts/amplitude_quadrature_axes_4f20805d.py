"""Separate radial and angular quadrature errors on two unchanged K17 shell states."""
import argparse
import gzip
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_grid_correct_4f20805d import DEFAULT_SOURCE,archive_source,save,sha
from amplitude_paths_4f20805d import PathSolver,provenance
from contact_readback_4f20805d import audit_level
from free_paths_readback_4f20805d import choose_root,control_points,control_residuals,gradients,verified_rows
from free_shell_4f20805d import FreeShell


SELECTIONS=(('amplitude',200,'from-full',90.,1.),('cycle',6,'forward',30.,.4877688356915078))
GRIDS=((48,128),(96,128),(48,256),(96,256))


def norms(v):
    return dict(inf=float(np.max(abs(v))),l2=float(np.linalg.norm(v)))


def load_states(a,tmp):
    chosen=[]
    for kind,ordinal,branch,degree,fraction in SELECTIONS:
        local=SimpleNamespace(base=a.base,archive=a.archive,source=DEFAULT_SOURCE,kind=kind)
        path,rcp,receipt=archive_source(local,tmp)
        d=json.loads(path.read_bytes())
        sig=d['provenance']
        identity=[sig['input_sha256'],sig['script_sha256'],sig['parameter_sha256'],sig['settings'],sig['numpy']]
        if hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()!=d['checkpoint_signature']:
            raise ValueError('Original checkpoint signature differs')
        root=choose_root(path.parent/'states',path,d)
        e=verified_rows(path,root,d,receipt)[ordinal]
        row=e['row']
        if e['group']!=branch or row['degree']!=degree or abs(row['C_over_C0']-fraction)>1e-8:
            raise ValueError('Selected material state does not match the recorded control and history')
        name=path.stem+'-readback.json.gz'
        archive=a.archive or tmp/(str(DEFAULT_SOURCE[2])+'.zip')
        with zipfile.ZipFile(archive) as z:
            packed=z.read(name)
        if hashlib.sha256(packed).hexdigest()!=receipt['outputs'][name]['sha256']:
            raise ValueError('Original fine/coarse readback differs')
        audit=json.loads(gzip.decompress(packed))
        if not audit['complete'] or audit['request']['nr']!=48 or audit['request']['nt']!=128 or audit['request']['native_knots']:
            raise ValueError('Unexpected original independent integration contract')
        parent=next(item for item in audit['records'] if item['ordinal']==ordinal)
        if parent['x_sha256']!=e['x_sha256'] or parent['npz_sha256']!=e['npz_sha256']:
            raise ValueError('Original independent record belongs to another saved state')
        with np.load(e['path'],allow_pickle=False) as z:
            x=z['x']
        source=dict(kind=kind,ordinal=ordinal,branch=branch,degree=degree,C_over_C0=row['C_over_C0'],
                    x_sha256=e['x_sha256'],npz_sha256=e['npz_sha256'],document_sha256=sha(path),
                    receipt_sha256=sha(rcp),stored_readback_sha256=receipt['outputs'][name]['sha256'],
                    signature=d['checkpoint_signature'],source_revision=sig['source_revision'])
        chosen.append((d,e,x,audit['request'],parent,source))
    return chosen


def run(a,tmp):
    chosen=load_states(a,tmp)
    doc=chosen[0][0]
    names=('nr','nt','K','M','h_mm','scale','raw_angles_deg','C0_mm')
    for other,*_ in chosen:
        if any(other[k]!=doc[k] for k in names):
            raise ValueError('Original states use different affine coordinates')
    src=provenance(a.cache,(Path(__file__).name,'amplitude_grid_correct_4f20805d.py','amplitude_paths_4f20805d.py',
                           'free_paths_readback_4f20805d.py','contact_readback_4f20805d.py'))
    for d,*_ in chosen:
        if src['input_sha256']!=d['provenance']['input_sha256'] or any(
            d['provenance']['script_sha256'][k]!=src['script_sha256'][k] for k in
            ('free_shell_4f20805d.py','q151_ritz.py','ritz_tangent.py','q151_geometry.py')):
            raise ValueError('Original shell or physical geometry changed')
    shell=FreeShell(a.cache,doc['nr'],doc['nt'],doc['K'],doc['M'],doc['h_mm'],scale=doc['scale'],
                    angles=doc['raw_angles_deg'],grid_dir=a.grid_dir)
    solver=PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=doc['stationarity_gate']))
    entries=[item[1] for item in chosen]
    states=[(e['group'],source['ordinal'],e['row'],x,np.zeros(2)) for _,e,x,_,_,source in chosen]
    order=chosen[0][3]['order']
    polish=chosen[0][3]['hotspot_rounds']
    if any(req['order']!=order or req['hotspot_rounds']!=polish for _,_,_,req,_,_ in chosen):
        raise ValueError('Source independent protocols differ')
    vectors=[{} for _ in states]
    details=[]
    for d,e,x,_,parent,origin in chosen:
        E,g=shell.energy_gradient(x)
        if abs(E/1000-e['row']['total_J'])>max(1e-12,1e-9*abs(e['row']['total_J'])):
            raise ValueError('Reconstructed original field energy mismatch')
        C0,rows=shell.projected_equator(np.deg2rad(e['degree']))
        C,S=C0+rows@x
        if max(abs(C-e['row']['C_mm']),abs(S-e['row']['S_mm']))>1e-8:
            raise ValueError('Original signed material control mismatch')
        details.append(dict(source=origin,native_ring_C_S_mm=[float(C),float(S)],
                            native_frame_residual=float(np.max(abs(shell.gauge@x))),
                            archived_gradient_coarse=parent['projected_gradient_coarse'],
                            archived_gradient_fine=parent['projected_gradient_fine'],grids=[]))
    output=dict(schema='q151-fixed-W-quadrature-decomposition-4f20805d-v1',source=src,
                original_archive=list(DEFAULT_SOURCE),native_model=[doc[k] for k in ('nr','nt','K','M')],
                raw_angles_deg=doc['raw_angles_deg'],h_mm=doc['h_mm'],whitener_shape=list(solver.W.shape),
                source_angular_fft_count=shell.grid.nt*shell.grid.ss,original_material_rings_q=shell.grid.q[shell.rings].tolist(),
                quadratures=[list(v) for v in GRIDS],order=order,hotspot_rounds=polish,
                stationarity_threshold=doc['stationarity_gate'],complete=False,states=details)
    a.out.mkdir(parents=True,exist_ok=True)
    for nr,nt in GRIDS:
        info,physical=audit_level(shell,states,nr,nt,order,False,polish,nr//48)
        force=gradients(shell,states,nr,nt,order,False)
        independent=control_residuals(shell,solver.W,entries,force)
        u=np.arange(nt)*2*np.pi/nt
        eq=shell.sample('shoulder',np.array([0.]),u,1)
        radial=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)
        for j,(_,entry,x,_,parent,_) in enumerate(chosen):
            row=entry['row']
            fixed=row['target_mm'] is not None
            if not fixed and row['C_mm']<=1e-7:
                raise ValueError('This vector decomposition applies to a fixed section or an interior phase ray')
            tangent=solver.control(row['degree'],fixed)[6]
            proj=tangent.T@force[j]
            if abs(norms(proj)['inf']-independent[j]['projected_inf'])>1e-10:
                raise ValueError('Reference tangent chart does not reproduce the signed reader')
            vectors[j][nr,nt]=proj
            q=physical[j]
            value=dict(grid=[nr,nt],area_mm2=info['area_mm2'],projected_norms=norms(proj),
                       passed=bool(independent[j]['projected_inf']<=doc['stationarity_gate']),
                       controls=control_points(shell,x,row,eq,radial),
                       membrane_J=q['membrane_J'],bending_J=q['bending_J'],total_J=q['shell_J'],
                       extrema=q['extrema'])
            if (nr,nt) in (GRIDS[0],GRIDS[-1]):
                key='coarse' if (nr,nt)==GRIDS[0] else 'fine'
                original=parent[key]
                rhs=parent['projected_gradient_'+key]
                eerr=max(abs(q[k]-original[k])/max(1e-12,abs(original[k])) for k in ('membrane_J','bending_J','shell_J'))
                inferr=abs(value['projected_norms']['inf']-rhs['projected_inf'])
                l2err=abs(value['projected_norms']['l2']-rhs['projected_l2'])
                if eerr>1e-7 or max(inferr,l2err)>1e-8:
                    raise ValueError('Existing signed diagonal readback did not reproduce')
                value['signed_diagonal_match']=dict(energy_max_relative=eerr,inf_absolute=inferr,l2_absolute=l2err)
            details[j]['grids'].append(value)
        save(a.out/'separated_quadrature.json',output)
    arrays={}
    for i,fields in enumerate(vectors):
        g00,g10,g01,g11=(fields[g] for g in GRIDS)
        changes=dict(radial_at_nt128=g10-g00,radial_at_nt256=g11-g01,
                     angular_at_nr48=g01-g00,angular_at_nr96=g11-g10,
                     interaction=g11-g10-g01+g00,diagonal=g11-g00)
        details[i]['vector_differences']={k:norms(v) for k,v in changes.items()}
        for n,v in enumerate((g00,g10,g01,g11)):
            arrays[f'state{i}_grid{n}']=v
    jets=a.out/'states'/'original_projected_vectors.npz'
    jets.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(jets,**arrays)
    output['projected_vectors_sha256']=sha(jets)
    output['complete']=True
    output['scope']='Unchanged coefficient vector, original registered material controls and original W at all four quadratures. No new trial space, continuation or equilibrium solve.'
    save(a.out/'separated_quadrature.json',output)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--archive',type=Path)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    with tempfile.TemporaryDirectory(prefix='q151-independent-axes-') as tmp:
        run(a,Path(tmp))


if __name__=='__main__':
    main()
