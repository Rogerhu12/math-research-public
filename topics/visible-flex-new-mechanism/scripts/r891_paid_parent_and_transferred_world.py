"""Read the paid R890 control vector and unchanged original directional bounds."""
import io,json,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import sha,raw,unpack
from r891_separator_support_and_whole_radial_target import SUPPORT,derivative_family
from r890_complete_support_world_and_target import derivative_family as old_target
from r890_whole_support_tube_certificate import column

class Parent:
    def __init__(self,root):
        folder=Path(root)/'originals'
        self.archive=zipfile.ZipFile(folder/'r890.zip')
        self.receipt=json.loads((folder/'r890-receipt.json').read_bytes())
        self.full=json.loads(self.archive.read(self.receipt['final_member']))
        self.state=self.full['current']
        self.radial_bounds={}
        self.catalog={m.split('/')[-1]:m for m in self.archive.namelist() if m.endswith('.npz')}
    def raw_unit(self,kind,key):
        fid=self.full['identity'];token=sha(raw([fid,kind,key]))
        member=self.catalog.get(token+'.npz')
        if member is None:return None
        with np.load(io.BytesIO(self.archive.read(member)),allow_pickle=False) as z:
            meta=json.loads(z['meta'].tobytes())
            if [meta['id'],meta['identity'],meta['kind'],meta['key']]!=[token,fid,kind,key]:
                raise ValueError('parent operand identity differs')
            if 'failure' in meta:raise ValueError('completed original unit failed: '+meta['failure'])
            return dict(token=token,value=unpack(meta['value'],z))
    def basis(self,book,kind,i):
        key=(kind,i)
        if key not in self.radial_bounds:
            src=self.raw_unit('exact_rational_radial_support_bounds',[kind,i])
            if src is None:
                value=book.unit('previously_unpaid_exact_radial_basis',[kind,i],lambda:column(kind,i))
            else:
                value=src['value']
            self.radial_bounds[key]=value
        return self.radial_bounds[key]
    def warm(self,labs):
        source=self.state.get('labels',[])
        q0=np.asarray(self.state.get('q',[]),dtype=float)
        if len(source)!=len(q0):raise ValueError('parent shape labels and q length differ')
        old=dict(zip(map(tuple,source),q0,strict=True))
        q=np.array([old.get(k,0.) for k in labs])
        ell=None
        if source and any(k[0]=='length' for k in source):
            ell=float(old_target(source,q0).length)
            if ell>.811:
                q[-1]=np.clip(np.log((ell-.811)/.27)/.70,-2.,2.)
            else:q[-1]=0.
        return dict(q=q,source_controls=q0,source_labels=source,source_length=ell,
                    inherited_fixed_g=self.state.get('frozen'),source_fees=self.receipt,
                    new_warm_length=derivative_family(labs,q).length,
                    original_terminal_next=self.full.get('exact_next_operand'),same_target=False)
