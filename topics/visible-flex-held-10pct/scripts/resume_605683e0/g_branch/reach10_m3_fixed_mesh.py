"""Use the real latest frozen-metric Newton field, clustering only roundoff copies of a chart join."""
import gzip
import json
from pathlib import Path
import numpy as np
import reach10_m3_native_dn as dn

J7='e04cd299fff7a0c2e5f7bce325ba76b8476ec39ce92c9e5f1503b17d73f13313'


def repair(directory,chart,frozen,pscale):
    meta=dn.unique(directory,'return.json');rec=dn.read(meta);orig=rec['complete_original_step']
    path=meta.parent/orig['file']
    source=rec['scientific_source']
    if (dn.hashfile(path)!=J7 or orig['sha256']!=J7 or orig['checkpoint_ordinal']!=7
            or source['frozen_profile']!=frozen or source['frozen_chart']!=chart):
        raise ValueError('Different real frozen-metric Newton field')
    with np.load(path) as z:x,y,p,scale=[z[k].copy() for k in ('x','y','p','pscale')]
    if not np.array_equal(scale,pscale) or y.shape!=(97,1479) or p.shape!=(32,) or not np.isfinite(y).all():
        raise ValueError('Different original state, control scales or dimension')
    h=np.diff(x);cuts=np.asarray(chart['chart_breaks']);keep=[];rows=[]
    if np.any(h<0) or np.sum(h==0)!=135 or np.sum(h<1e-11)!=158:
        raise ValueError('Different real grid pathology')
    # Preserve the exact recorded chart join when the parent discretization
    # contains both that value and a rounding-equivalent native node.
    for g in np.split(np.arange(len(x)),np.flatnonzero(h>=1e-11)+1):
        if len(g)==1:
            keep.append(g[0]);continue
        local=x[g];distance=np.abs(local[:,None]-cuts[None,:])
        k,j=np.unravel_index(distance.argmin(),distance.shape)
        if distance[k,j]>1e-11 or local[-1]-local[0]>1e-11:
            raise ValueError('Small span is unrelated to a recorded physical chart join')
        selected=g[k];spread=float(np.max(abs(y[:,g]-y[:,selected,None])))
        rows.append(dict(begin=int(g[0]),end=int(g[-1]),x=float(x[selected]),join=float(cuts[j]),
            width=float(local[-1]-local[0]),discarded=len(g)-1,full_state_spread=spread))
        keep.append(selected)
    keep=np.array(keep);xx=x[keep];yy=y[:,keep]
    if not (len(xx)==1321 and xx[0]==0 and xx[-1]==1 and np.min(np.diff(xx))>1e-11
            and np.isfinite(p).all() and max(q['full_state_spread'] for q in rows)<1e-8):
        raise ValueError('The physical remesh cannot retain this actual branch')
    return xx,yy,p,dict(previous=J7,original_nodes=len(x),original_zero_spans=int(np.sum(h==0)),
        retained_nodes=len(xx),new_min_spacing=float(np.diff(xx).min()),clusters=rows,
        preserved_all_distinct_geometric_joins=True,previous_field_reused=True)


def restored_disk(Live,original,events,req):
    archived=dn.unique(original,'state.npz').parent
    ret=dn.read(archived/'return.json');packet=archived/'packet.json.gz'
    raw=json.loads(gzip.decompress(packet.read_bytes()))
    if (dn.hashfile(archived/'state.npz')!=ret['state_sha256'] or dn.hashfile(packet)!=ret['packet_sha256']
            or raw['request']!={'height':req['height'],'jacobian':True,'audit':True}
            or raw['source']['frozen_profile']!=req['frozen_profile'] or ret['full_height_jet_jacobian_shape']!=[98,32]
            or len(raw['response']['heightJetJacobian'])!=98*32):
        raise ValueError('Different original affine center or incomplete true disk derivative')
    class ArchivedFirst(Live):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.previous=np.load(archived/'state.npz')['b'].copy()
            self.calls=1;self.key=np.array(req['height']);self.value=raw['response']
            path=self.record_prefix.with_name(self.record_prefix.name+'_0001.json.gz')
            path.hardlink_to(packet)
            folder=events/'disk-0001-recovered';folder.mkdir()
            for f in (archived/'state.npz',packet,archived/'return.json'):(folder/f.name).hardlink_to(f)
            dn.publish(folder)
    return ArchivedFirst
