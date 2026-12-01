"""Bound each true cubic repair by its original complete per-coordinate supremum."""
from pathlib import Path
from fractions import Fraction as F
import gzip,hashlib,io,json
import importlib.util

def sha(d):return hashlib.sha256(d).hexdigest()
def load(repo,work):
    path=Path(__file__).with_name('astra-fa7bea82-waist-four-natural-root-trials.py')
    assert sha(path.read_bytes())=='013922d4c8788b3aec8669315381a06b52d8d36e2c7c6efdd0fe6785279d5d2a'
    spec=importlib.util.spec_from_file_location('four_enclosing_restore',path)
    p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
    n=p.core();loader=n.module
    def context(np,flint,src,tmp,outer,roles,admitted):
        inner,original,raws,helper,prior,rows,identity=admitted
        def read(name):return src/original[name]['path']
        def mod(k):return loader(src/roles[k]['path'],'four_enclosing_'+k)
        tc=loader(read('trial_math'),'four_enclosing_tc')
        pos=mod('wss_positive_signed_source');field=mod('wss_carrier')
        backend,br=helper.directed_backend(np,flint,raws[original['box_math']['path']],raws[original['fft_math']['path']])
        old=json.loads((src/roles['wss_actual']['path']).read_bytes())
        assert old['source_restoration']['directed_backend']==br
        c=tc.DirectedContext(np,flint.arb,backend['Box'],backend['CBox'],backend['zeros'],backend['arb_box'],backend['reduce_box'],backend['DirectedFFT']())
        saved={};off={}
        for name,rec,key in [('base','centre_repair','exact_cumulative_coefficient_suprema'),('direction','direction_repair','exact_complete_repair_coefficient_suprema')]:
            path=read(name+'_index');idx=json.loads(path.read_bytes());nodes=[]
            dim=65 if name=='base' else 193;co=np.empty((4,2550,dim))
            for item in idx['parts']:
                raw=(path.parent/item['file']).read_bytes()
                assert sha(raw)==item['sha256'] and len(raw)==item['bytes']
                lo,hi=item['first_interval'],item['last_interval_exclusive']
                with np.load(io.BytesIO(gzip.decompress(raw)),allow_pickle=False) as z:
                    part=z['radial_nodes'];assert not nodes or nodes[-1]==part[0]
                    nodes.extend(part if not nodes else part[1:])
                    if lo<2550:co[:,lo:min(hi,2550),:]=z['piece_coefficients'][:,:min(hi,2550)-lo,:]
            assert len(nodes)==6145 and np.isfinite(co).all()
            saved[name]={'radial_nodes':np.array(nodes),'piece_coefficients':co}
            S=list(map(F,prior[rec][key]))
            assert prior[rec]['complete'] and len(S)==dim and min(S)>=0
            radius=np.nextafter(np.array(list(map(float,S))),np.inf)
            assert all(F(float(r))>=z for r,z in zip(radius,S,strict=True))
            off[name]={'upper':np.broadcast_to(radius,(2550,dim)),'lower':np.broadcast_to(-radius,(2550,dim))}
        plan=field.partition(helper,rows,saved['base'],saved['direction'])
        neg=[v for v in plan if v[2]<helper.ROOT[1]]
        assert len(plan)==7728 and len(neg)==3073 and max(t[1] for t in neg)==2549
        return c,tc,pos,None,helper,saved['base'],saved['direction'],off,rows,lambda r:field.historical_ball(flint,r),neg,identity
    def replace(path,name):
        m=loader(path,name)
        if name=='four_fields':m.make_context=context
        return m
    n.module=replace;p.core=lambda:n
    return p.direct_context(repo,work)
