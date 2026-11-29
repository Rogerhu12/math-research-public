"""Read previously receipted R860 world data; charge only observations on genuinely new labels."""
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid, plain, rebuild
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0, MaterialSurface
from r860_enclosed_material_metric_and_hard_traces import midpoint
from r860_full_cartesian_trial_and_material_forms import ORD, angular, labels, radial_table
from r860_shared_exact_hard_seam import OUT, RIM, increment
from r860_whole_positive_outer_collar import CUT, PositiveCollar, SIM, unpack

PARENT='6455c7af60d74b807be6ce1abc6daa95d779a2e7130547a098facac5fe018dd5'
WORLD='r860_literal_full_world_and_complete_target'
RAY='r860_new_physical_meridian_height_and_two_radial_jets'


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Original:
    def __init__(self,root):
        self.root=Path(root)
        rep=json.loads((self.root/'complete-r860-natural-provider.json').read_bytes())
        self.report=rep
        raw=(self.root/'selected-original-units.json').read_bytes()
        if sha(raw)!=rep['selected-original-units.json']['sha256']:
            raise ValueError('different compact native member index')
        selected=json.loads(raw)
        self.rows={};self.kinds={}
        for path,row in selected.items():
            k=row['kind'];key=plain(row['key'])
            if (k,key) in self.rows:raise ValueError('duplicate actual R860 native key')
            self.rows[k,key]=(path,row);self.kinds.setdefault(k,[]).append(row['key'])
        data=(self.root/'final.json').read_bytes()
        if sha(data)!=rep['native_final']['sha256'] or rep['input_fingerprint']!=PARENT:
            raise ValueError('different R860 native source')
        st=json.loads(data);hist=st['actual']['history']
        self.q=np.asarray(st['actual']['q']);self.design=hist[-1]['design_count']//2-1
        self.degree=tuple(self.kinds[WORLD][0][3])
        if aid(self.q)!=rep['actual_q'] or st['material_selected'] is not None or st['actual']['accepted']!=14:
            raise ValueError('different actual R860 terminal material or spatial coefficients')
        self.fee=st['scientific_this_run'];self.fee_33=st['original_fee']
        self.mother=np.asarray([float.fromhex(x) for x in rep['previous_33']['original_cut']['original_float64_hex']])
        self.qkey=rep['actual_q'];self.ident=PARENT

    def row(self,k,key):
        return self.rows.get((k,plain(key)))

    def get(self,k,key):
        row=self.row(k,key)
        if row is None:raise KeyError(k)
        path,spec=row
        return self._read(path,spec['sha256'])

    @lru_cache(maxsize=16)
    def _read(self,path,expected):
        file=self.root/path
        with file.open('rb') as stream:
            if hashlib.file_digest(stream,'sha256').hexdigest()!=expected:
                raise ValueError('changed R860 native array: '+path)
            stream.seek(0)
            with np.load(stream,allow_pickle=False) as z:
                meta=json.loads(z['meta'].tobytes())
                spec=self.rows.get((meta['kind'],plain(meta['key'])))
                if meta['id']!=PARENT or spec is None or spec[0]!=path:
                    raise ValueError('wrong literal R860 native object')
                return rebuild(meta['data'],z)

    def axis_records(self):
        out={}
        for sign,name in [(1,'high'),(-1,'nearest_original_to_low')]:
            p=self.report['axis_donors'][name];key=p['original_key']
            row=self.get(RAY,key)
            if row['record']['root']!=p['root'] or row['record']['sigma']!=p['sigma']:
                raise ValueError('different signed original physical meridian')
            out[sign]=dict(identity=PARENT,run_id=46245214150,angular_count=key[3],ray_index=key[-1],
                           member_sha256=p['member_sha256'],member=p['member'],original_key=key,record=row['record'])
        return out


class SourceBook:
    """Use the parent's physical integral when it exists, including on a resumed child request."""
    def __init__(self,original,child):
        self.original=original;self.child=child
    def unit(self,kind,key,compute):
        if self.original.row(kind,key):return self.original.get(kind,key)
        return self.child.unit('r862_additional_original_material_query',[kind,key],compute)


class Donor:
    def __init__(self,original,book,collar_config):
        self.original=original;self.book=book;self.q=original.q;self.degree=original.degree;self.design=original.design
        source=SourceBook(original,book)
        class Collar(PositiveCollar):
            @lru_cache(maxsize=8192)
            def cell(self,n,hi):return super().cell(n,hi)
        self.collar=Collar(source,original.mother,PARENT,**collar_config)
        kind='r860_one_material_C2_world_tensor_with_two_hard_spectral_caps'
        self.world=original.get(kind,original.kinds[kind][0])
        self.patch=original.get('r860_true_hard_two_circle_spectral_endpoint_correction',[PARENT,'main'])
        self.base=MaterialSurface(self.world)
        self.material_keys=original.kinds[WORLD]
        self.true_shape=tuple(zip(labels(self.degree,self.design),self.q,strict=True))

    @lru_cache(maxsize=8192)
    def collar_point(self,d):
        key=[PARENT,hex(d.numerator),hex(d.denominator)]
        kind='r860_true_positive_raw_point_and_integral'
        if self.original.row(kind,key):return self.original.get(kind,key)
        c=self.collar
        if 0<d<2*c.d0:c.integral_raw(d)
        return self.book.unit('r862_new_material_radius_positive_original_point',[PARENT,key],lambda:c.field(d))

    def read(self,t,phi):
        t=np.asarray(t,float);phi=np.asarray(phi,float)
        if t.ndim!=1 or phi.ndim!=1:raise ValueError('two real material label vectors required')
        known=np.zeros((len(t),len(phi)),bool);out=np.empty((7,len(t),len(phi),3))
        for key in self.material_keys:
            if key[-1]!=self.original.qkey:continue
            old_t,old_p=np.asarray(key[1]),np.asarray(key[2])
            _,ti,oi=np.intersect1d(t,old_t,return_indices=True)
            _,pi,op=np.intersect1d(phi,old_p,return_indices=True)
            if not len(ti) or not len(pi):continue
            F=self.original.get(WORLD,key)[0]
            out[:,ti[:,None],pi[None,:],:]=F[:,oi[:,None],op[None,:],:]
            known[ti[:,None],pi[None,:]]=True
        if known.all():return out
        def extra():
            # Group by the still missing angle labels; overlapping registered
            # physical points come only from their preserved paid world bytes.
            result=[]
            for mask in np.unique(~known,axis=0):
                ids=np.flatnonzero(np.all(~known==mask[None,:],axis=1));jj=np.flatnonzero(mask)
                if not len(jj):continue
                ta=t[ids];pa=phi[jj];V=np.empty((7,len(ta),len(pa),3))
                on=ta<=T0
                if on.any():V[:,on]=self.base.evaluate(ta[on],pa)+increment(self.patch,ta[on],pa)
                co=np.cos(pa);si=np.sin(pa);o=co*0;one=o+1
                for i in np.flatnonzero(~on):
                    d=CUT*(1-Q.from_float(float(ta[i])))/(1-Q.from_float(T0))
                    a=self.collar_point(d)
                    z,zz,zzz=(midpoint(unpack(a[k]))[0] for k in ('z','z_R','z_RR'))
                    r=float(RIM-SIM*d);v=float(OUT)
                    V[:,i]=np.stack([np.stack(vec,-1) for vec in (
                        (r*co,r*si,z*one),(v*co,v*si,v*zz*one),(-r*si,r*co,o),(o,o,v*v*zzz*one),
                        (-v*si,v*co,o),(-r*co,-r*si,o),(o,o,o))])
                rad=radial_table(ta,self.degree);ang={}
                for tag,qi in self.true_shape:
                    if not qi or tag[0]!='world':continue
                    _,name,k,j,cs,c=tag
                    if (j,cs) not in ang:ang[j,cs]=angular(pa,j,cs)
                    Z=rad[name,k];A=ang[j,cs]
                    V[...,c]+=qi*np.stack([Z[a,:,None]*A[b,None,:] for a,b in ORD])
                result.append((ids,jj,V))
            return result
        for x in t[t>T0]:
            i=np.searchsorted(t,x)
            if not known[i].all():self.collar_point(CUT*(1-Q.from_float(float(x)))/(1-Q.from_float(T0)))
        source=self.book.unit('r862_new_seven_physical_jets_of_the_actual_R860_world',
                              [self.original.qkey,aid(t),aid(phi)],extra)
        for ids,jj,V in source:out[:,ids[:,None],jj[None,:],:]=V
        return out
