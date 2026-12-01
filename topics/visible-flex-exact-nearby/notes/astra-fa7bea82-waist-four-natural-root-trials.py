"""Create four new continuous negative trial centres for the original R258 signed inputs."""
import argparse
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()


def core():
    source=Path(__file__).with_name('astra-fa7bea82-waist-negative-residual.py')
    assert sha(source.read_bytes())=='05de73dfd9108c3c7d1fc5b408201ad80986c02dc2fa5ecfe3e104ba1b125a6a'
    spec=importlib.util.spec_from_file_location('four_signed_core',source)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def direct_context(repo,work):
    import numpy as np
    import flint
    from fractions import Fraction as F
    from importlib.metadata import version
    import os,platform,tempfile
    n=core()
    src=work/'source'
    top=repo/'topics/visible-flex-exact-nearby'
    def load_checked(path,sha0,name):
        assert sha(path.read_bytes())==sha0
        return n.module(path,name)
    restore=n.module(Path(__file__).with_name('astra-fa7bea82-waist-restore-inputs.py'),'four_restore')
    outer=restore.manifest(repo,restore.OWNER,restore.OWNER_SHA)
    roles={x['role']:x for x in outer['files']}
    innerfile=src/'topics/visible-flex-exact-nearby/notes/2026-11-27-true-root-trial-separated-grid-inputs.json'
    innerraw=innerfile.read_bytes()
    assert sha(innerraw)=='c5fd0a7a8cd7c6a1a2207e7b640a213ea8dd2ed8bb967107cff969501ed5d447'
    inner=json.loads(innerraw)
    allspec={a['path']:a for a in inner['files']+inner['historical_inputs']}
    innerroles={k:allspec[v] for k,v in inner['roles'].items()}
    # Every actual restored byte used by the inherited materializer. Large files are never retained together.
    for spec in [*allspec.values(),*roles.values()]:
        file=src/spec['path']
        assert file.stat().st_size==spec['bytes'] and sha(file.read_bytes())==spec['sha256']
    raws={innerroles[k]['path']:(src/innerroles[k]['path']).read_bytes() for k in ('box_math','fft_math','candidate_reader','repair_source')}
    def json_record(path):
        value=path.read_bytes()
        return json.loads(gzip.decompress(value) if value.startswith(b'\x1f\x8b') else value)
    prior={k:json_record(src/innerroles[j]['path']) for k,j in [('centre_repair','old_centre_repair'),('direction_repair','old_direction_repair')]}
    h=innerroles['inputs_math']; helper=load_checked(src/h['path'],h['sha256'],'four_helper')
    idx=(src/'original-row-parts-index.json').read_bytes()
    assert sha(idx)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    bank=[None,None]; rows=[]; oldrow=hashlib.sha256()
    class Row(dict):
        def __init__(self,i,part,r):
            super().__init__(interval=r)
            self.i,self.part=i,part
        def __missing__(self,key):
            part=self.part
            if bank[0]!=part['sha256']:
                raw=(src/part['file']).read_bytes()
                assert sha(raw)==part['sha256']
                bank[:]=[part['sha256'],json.loads(gzip.decompress(raw))['rows']]
            return bank[1][self.i-part['indices'][0]][key]
    for part in json.loads(idx)['parts']:
        raw=(src/part['file']).read_bytes()
        assert len(raw)==part['bytes'] and sha(raw)==part['sha256']
        for row in json.loads(gzip.decompress(raw))['rows']:
            assert row['common_row']==len(rows)
            oldrow.update(restore.canonical(row))
            rows.append(Row(len(rows),part,row['interval']))
    assert len(rows)==7721 and oldrow.hexdigest()==helper.ROW_PAYLOAD
    print('all7721 original rows and both original descriptor sets received',flush=True)
    assert platform.python_version()=='3.12.14' and version('numpy')=='2.3.5' and version('python-flint')=='0.9.0' and version('scipy')=='1.17.0'
    assert os.environ.get('OPENBLAS_CORETYPE')=='Haswell' and all(os.environ.get(k)=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    r210=load_checked(top/'scripts/fourfold_codazzi_complete192_first_root_residual.py','270366cd50e7204853ada2da2d10452b74e465e35d9536a3bfc880e16b84e1ea','four_r210')
    v=load_checked(repo/r210.VOL,'6549bb5ec052619a6954807bb800a49a3800252fccbca5d6aa2104e6b0920d1f','four_volume')
    b=load_checked(repo/v.BASE,'bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a','four_fields')
    dense=load_checked(repo/r210.DENSE,'bc551e035256cc97a109106ab0396dd83b1a0a7c74e9ebea685f06b497a0e224','four_dense')
    orig=load_checked(top/'scripts/fourfold_codazzi_finite_whole_cayley_waist.py','cb8e3e5e30658f45a147db0ff825f3fc81b04bf45507d191607d548d48b4e569','four_nominal')
    flint.ctx.prec=320
    admitted=(inner,innerroles,raws,helper,prior,rows,{'complete_original_rows':7721})
    with tempfile.TemporaryDirectory(prefix='waist-four-fields-') as tmp:
        data=b.make_context(np,flint,src,Path(tmp),outer,roles,admitted)
    c,tc,pos,_,helper,base,direction,offs,rows,read,chosen,_=data
    field=n.module(src/roles['wss_carrier']['path'],'four_partition')
    plan=field.partition(helper,rows,base,direction)
    assert sha(restore.canonical([[i,t,str(l),str(r)] for i,t,l,r in plan]))=='1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f'
    return r210,v,b,dense,orig,np,c,tc,pos,helper,base,direction,offs,rows,read,plan,list(reversed(chosen))


def root_columns(path,np):
    compressed=path.read_bytes()
    assert len(compressed)==38890 and sha(compressed)=='8b81b107e225ca16e689f2bce9649875b9f65650172ecafabbad6a86453ce607'
    raw=gzip.decompress(compressed)
    assert len(raw)==152472 and sha(raw)=='678a76d1649674e3df5d8e915430b46292ace19f363175accde98fc7b2e369b5'
    cols=json.loads(raw)['columns']
    assert set(cols)==set(map(str,range(97,101)))
    center=np.zeros((385,4),dtype='<f8')
    radius=center.copy()
    for c,j in enumerate(range(97,101)):
        col=cols[str(j)]
        assert col['independent_even_mean']==0
        for name,offset in [('odd',0),('even',193)]:
            assert set(map(int,col[name]))==set(range(-96,0))|set(range(1,97))
            for l in range(1,97):
                pos=col[name][str(l)];neg=col[name][str(-l)]
                if name=='odd':
                    lo,hi=pos[2]-neg[3],pos[3]-neg[2]
                else:
                    lo,hi=-pos[1]-neg[1],-pos[0]-neg[0]
                lo,hi=np.nextafter(lo,-np.inf),np.nextafter(hi,np.inf)
                mid=(lo+hi)/2
                center[offset+l-1,c]=mid
                radius[offset+l-1,c]=np.nextafter(max(mid-lo,hi-mid),np.inf)
    assert np.isfinite(center).all() and np.isfinite(radius).all()
    return center,radius


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--columns',type=Path,required=True)
    args=p.parse_args()
    _,_,_,_,orig,np,_,_,_,helper,base,_,offs,rows,read,_,neg=direct_context(args.repo.resolve(),args.work.resolve())
    assert len(neg)==3073 and neg[0][2:]==tuple(helper.ROOT)
    orig.N=192
    class Nominal(orig.Nominal):
        grid=1024
    generator=Nominal(np,rows,base,offs,helper,read)
    initial,radius=root_columns(args.columns,np)
    out=args.work/'four-natural'
    out.mkdir(exist_ok=True)
    (out/'initial.bin').write_bytes(initial.tobytes())
    (out/'root-radius.bin').write_bytes(radius.tobytes())
    trial=np.lib.format.open_memmap(out/'trial.npy',mode='w+',dtype='<f8',shape=(3074,385,4))
    trial[0]=initial
    trial[1]=initial
    for i in range(1,3073):
        trial[i+1]=orig.negative_step(np,generator,neg[i],trial[i])
        if i%256==0: print('complete trial through cell',i,flush=True)
    trial.flush()
    receipt={'source':sha(Path(__file__).read_bytes()),'endpoint_npyschema':[3074,385,4],
         'trial_sha256':sha((out/'trial.npy').read_bytes()),'initial':sha(initial.tobytes()),'radius':sha(radius.tobytes()),
         'waist':sha(trial[-1].tobytes()),'root_bracket_constant':True,'regular_cells':3072}
    (out/'trial-receipt.json').write_bytes(canonical(receipt))
    print(canonical(receipt).decode(),flush=True)


if __name__=='__main__':
    main()
