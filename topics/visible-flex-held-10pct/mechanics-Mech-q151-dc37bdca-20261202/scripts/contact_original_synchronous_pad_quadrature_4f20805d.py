"""Transfer only the registered fingertip quadrature weights at identical material coordinates.

Each receiving fixture reconstructs its own shell, spherical centers, controls and contact derivatives.
"""
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import tempfile


def validate_registration(reg):
    import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles
    check=profiles.require
    check(profiles.digest(Path(__file__))==reg['quadrature_transfer_sha256'],'Different reference quadrature reader')
    check(len(reg['old_weights'])==13 and len(reg['fine_weights'])==25 and
          reg['old_weights'][0]==reg['fine_weights'][0],'Different registered material quadratures')
    for name,value in reg['implementations'].items():
        check(profiles.digest(profiles.BASE/'scripts'/name)==value,'Different registered implementation '+name)
    if 'previous_failure' in reg:
        evidence=reg['previous_failure']
        for name,item in evidence['outputs'].items():
            data=profiles.BASE/evidence['directory']/name
            check(profiles.digest(data)==item,'Different original failed profile attempt')
    # The first two material-band hashes were obtained with the original numerical source.
    previous=reg['source_profile_witness']
    for item in previous:
        path=profiles.BASE/item['path']
        check(profiles.digest(path)==item['sha256'],'Different recorded machine-profile probe')
        data=json.loads(path.read_bytes())
        check(data['source']==reg['physical_geometry'] and len(data['bands'])==2 and
              all(row['expected']==reg[key][1] and row['matches']==item['matches'] for row,key in
                  zip(data['bands'],('old_weights','fine_weights'))),'Different recorded material weight probe')


def original_pads(a,reg,Contact,sh,radius):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import check,raw,save
    from contact_H060_softfree_270_exact_original_pad_runtime_4f20805d import pad_nodes
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from q151_ritz import L
    fine=Contact(sh,96,3072,radius)
    centers=raw(fine.rest_centers)
    check(centers==reg['own_centers_sha256'] and len(fine.bands)==25,'Different receivers or fine material-grid partition')
    source=None;bank=None
    if a.weight_source:
        source=json.loads(a.weight_source.read_bytes())
        rr,bank=branch_archive(source,a.grid_dir/'original_weight_archive')
    try:
        index=None
        if bank is not None:
            name='captured_pad_weights/index.json'
            blob=member(bank,rr,name)
            check(sha256(blob).hexdigest()==source['index_sha256'],'Different archived quadrature registration')
            index=json.loads(blob)
            check(index['source_geometry']==reg['physical_geometry'] and index['complete'] and
                  len(index['rows'])==38 and len({(i['radial'],i['index']) for i in index['rows']})==38,
                  'Different or incomplete archived reference rule')
        report=dict(complete=False,physical_fixture=reg['fixture'],own_centers_sha256=centers,source_geometry=reg['physical_geometry'],
                    source_weight_archive=source,reference_profile=a.profile,rows=[])
        dest=a.out/'captured_pad_weights'
        dest.mkdir(parents=True,exist_ok=True)
        def accept(radial,angular,i,values,qq,uu,side,expected):
            current=raw(values)
            shape=values.shape
            check(np.all(np.isfinite(values)) and np.min(values)>=0.,'Invalid current reference weights')
            qid,uid,sid=raw(qq),raw(uu),raw(side)
            rel=0.
            if index is not None:
                rec=next(row for row in index['rows'] if row['radial']==radial and row['index']==i)
                check(rec['angular']==angular and rec['weight_sha256']==expected and
                      (rec['q_sha256'],rec['u_sha256'],rec['side_sha256'])==(qid,uid,sid) and
                      rec['path']==f'captured_pad_weights/r{radial}_b{i:02d}.npz','Different donor material coordinates')
                payload=member(bank,rr,rec['path'])
                check(sha256(payload).hexdigest()==rec['npz_sha256'],'Different registered weight member')
                with np.load(BytesIO(payload),allow_pickle=False) as source_arrays:
                    new=source_arrays['weights'].copy()
                    check(np.array_equal(source_arrays['q'],qq) and np.array_equal(source_arrays['u'],uu) and
                          np.array_equal(source_arrays['side'],side),'Changed material sampling coordinates')
                check(new.shape==shape and np.array_equal(new>0,values>0),'Changed quadrature support or shape')
                rel=float(np.linalg.norm(new-values)/max(np.linalg.norm(new),np.finfo(float).tiny))
                check(rel<2e-12,'Archived reference represents a different geometric measure')
                values=new
            check(raw(values)==expected,'Reference weight does not have the original raw SHA-256')
            path=dest/f'r{radial}_b{i:02d}.npz'
            with tempfile.NamedTemporaryFile(dir=dest,delete=False) as tmp:
                temp=Path(tmp.name)
                np.savez_compressed(tmp,weights=values,q=qq,u=uu,side=side)
                tmp.flush();os.fsync(tmp.fileno())
            temp.replace(path)
            report['rows'].append(dict(radial=radial,angular=angular,index=i,q_sha256=qid,u_sha256=uid,side_sha256=sid,
                    locally_constructed_weight=current,weight_sha256=expected,relative_to_original_l2=rel,
                    path=str(path.relative_to(a.out)),shape=list(shape),npz_sha256=sha256(path.read_bytes()).hexdigest()))
            return values
        for i,b in enumerate(fine.bands):
            b.weights=accept(96,3072,i,b.weights,b.q,b.u,b.side,reg['fine_weights'][i])
        outer=fine.bands[0]
        accept(48,1536,0,outer.weights,outer.q,outer.u,outer.side,reg['old_weights'][0])
        q,w,u=pad_nodes(48,1536,L)
        i=1
        for sign in (1,-1):
            side=np.full_like(q,sign)
            for j in range(0,len(u),256):
                uu=u[j:j+256]
                y=np.asarray(sh._geom.jets('shoulder',q,uu,side=sign))*(sh.scale*150/sh._geom.height)
                mass=np.linalg.norm(np.cross(y[1],y[2]),axis=-1)*w[:,None]*(2*np.pi/1536)
                accept(48,1536,i,mass,q,uu,side,reg['old_weights'][i])
                i+=1
        check(i==13 and [raw(b.weights) for b in fine.bands]==reg['fine_weights'] and
              raw(fine.rest_centers)==centers,'Actual fine-pad rule changed during capture')
        report['complete']=True
        save(dest/'index.json',report)
        return fine
    finally:
        if bank is not None:bank.close()
