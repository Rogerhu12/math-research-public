"""Finish the new four-column proposal with only nominal fields resident in memory."""
import gzip,hashlib,importlib.util,io,json,os,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np

def sha(x):return hashlib.sha256(x).hexdigest()
def module(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def canon(r):return (json.dumps(r,sort_keys=True,separators=(',',':'))+'\n').encode()

def main():
    repo,work,cols=map(Path,sys.argv[1:]);out=work/'four-natural';t=repo/'topics/visible-flex-exact-nearby'
    orig=module(t/'scripts/fourfold_codazzi_finite_whole_cayley_waist.py','nominal4')
    proposal=module(Path(__file__).with_name('astra-fa7bea82-waist-four-natural-root-trials.py'),'in4')
    src=work/'source';notes='topics/visible-flex-exact-nearby/notes/'
    inner=json.loads((src/(notes+'2026-11-27-true-root-trial-separated-grid-inputs.json')).read_bytes())['roles']
    helper=module(src/inner['inputs_math'],'raw4')
    basepath=src/inner['base_index'];idx=json.loads(basepath.read_bytes());nodes=[];pieces=[]
    for item in idx['parts']:
        buf=(basepath.parent/item['file']).read_bytes();assert sha(buf)==item['sha256']
        with np.load(io.BytesIO(gzip.decompress(buf)),allow_pickle=False) as z:
            nodes.extend(z['radial_nodes'] if not nodes else z['radial_nodes'][1:]);pieces.append(z['piece_coefficients'])
    base={'radial_nodes':np.array(nodes),'piece_coefficients':np.concatenate(pieces,axis=1)};del pieces
    planmod=module(t/'scripts/fourfold_codazzi_whole_selected_signed_source_carrier.py','plan4')
    idx=json.loads((src/'original-row-parts-index.json').read_bytes());rows=[];nrow=0
    class FloatMid(float):
        def mid(self):return float(self)
    for item in idx['parts']:
        buf=(src/item['file']).read_bytes();assert sha(buf)==item['sha256']
        data=json.loads(gzip.decompress(buf))['rows']
        for x in data:
            r={'interval':x['interval']};rows.append(r)
            if F(x['interval'][0])<helper.ROOT[1]:
                nrow+=1
                r['intrinsic_midpoint_jets']={k+suffix:FloatMid(x['intrinsic_midpoint_jets'][k+suffix]['mid_float']) for k in ('beta','K','gamma','s') for suffix in ('','1','2')}
        del data
    plan=planmod.partition(helper,rows,base,base)
    assert sha(canon([[i,j,str(a),str(b)] for i,j,a,b in plan]))=='1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f'
    neg=list(reversed([v for v in plan if v[2]<helper.ROOT[1]]));assert len(neg)==3073
    buf=gzip.decompress((out/'proposal-base-offset.gz').read_bytes());assert sha(buf)=='7d4684de25eb2496c2baadd4470655e9fcdfe73c0cf5c6a46573b0129b807825'
    offsets=np.frombuffer(buf,dtype='<f8').reshape(6144,65)
    orig.N=192
    class Nominal(orig.Nominal):grid=1024
    nom=Nominal(np,rows[:nrow],base,{'base':{'lower':offsets,'upper':offsets}},helper,lambda x:x)
    initial,radius=proposal.root_columns(cols,np);trial=np.load(out/'trial.npy',mmap_mode='r+')
    assert sha(trial[:514].tobytes())=='8db1bee9e697e5858188cc6a4ade178360bf0173de824a8729b3d110b3a4a13f'
    assert np.array_equal(trial[0],initial) and np.array_equal(trial[1],initial)
    for i in range(513,3073):
        trial[i+1]=orig.negative_step(np,nom,neg[i],trial[i])
        if i%128==0:trial.flush();print('completed new cell',i,flush=True)
    trial.flush();h=hashlib.sha256()
    with (out/'trial.npy').open('rb') as f:
        while data:=f.read(65536):h.update(data)
    rec=canon({'source':sha(Path(proposal.__file__).read_bytes()),'resume':sha(Path(__file__).read_bytes()),'endpoint_npyschema':[3074,385,4],'trial_sha256':h.hexdigest(),'initial':sha(initial.tobytes()),'radius':sha(radius.tobytes()),'waist':sha(trial[-1].tobytes()),'root_bracket_constant':True,'regular_cells':3072})
    ready=out/'trial-receipt.ready';ready.write_bytes(rec)
    path=out/'trial-receipt.json'
    if path.is_fifo():
        with path.open('wb') as f:f.write(rec)
    os.replace(ready,path);print(rec.decode(),flush=True)

if __name__=='__main__':main()
