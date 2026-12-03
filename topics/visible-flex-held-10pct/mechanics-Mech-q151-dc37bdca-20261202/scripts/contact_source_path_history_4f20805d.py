"""Content-addressed small path states and atomic continuation pointers for the held source predictor."""
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw


def encoded(o):
    return (json.dumps(o,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()


def put(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as tmp:
        tmp.write(data);tmp.flush();os.fsync(tmp.fileno());p=Path(tmp.name)
    p.replace(path)


class History:
    def __init__(self,out,model,request):
        self.out=out;self.dir=out/'path_objects';self.dir.mkdir(parents=True,exist_ok=True)
        self.pointer=out/'source_path_progress.json';self.model=model
        self.doc=dict(schema='q151-held-source-path-progress-v1',physical_model=model,request_sha256=request,
                      candidates={},nodes={})
        if self.pointer.exists():
            prior=json.loads(self.pointer.read_bytes())
            check(prior['physical_model']==model and prior['request_sha256']==request,'Different earlier source path')
            self.doc=prior
        self.flush()

    def flush(self):
        put(self.pointer,encoded(self.doc))

    def obj(self,data,suffix):
        name=sha256(data).hexdigest()+suffix;path=self.dir/name
        if not path.exists():put(path,data)
        else:check(digest(path)==name.split('.')[0],'Changed live path object')
        return name

    def bytes(self,name):
        check(name.split('.')[0].isalnum() and len(name.split('.')[0])==64 and Path(name).name==name,'Invalid path object')
        p=self.dir/name;check(digest(p)==name.split('.')[0],'Saved path object bytes differ')
        return p.read_bytes()

    def record(self,i,name,sx,sd,x,d,obs,*,entry=None):
        key=str(i)+'/'+name
        old=self.doc['candidates'].get(key,{})
        sig=dict(index=i,name=name,seed_x=sx,seed_d=sd,operator_identity=obs['operator_identity'],
                 x_sha256=raw(x),d_sha256=raw(d),rule=obs['source_rule'],completed=entry is not None)
        if old and old['completed'] and entry is None:
            raise ValueError('A completed source candidate cannot be replaced by an iterate')
        buf=BytesIO();np.savez_compressed(buf,x=x,d=d)
        sig['state']=self.obj(buf.getvalue(),'.npz')
        if entry is not None:sig['entry']=self.obj(encoded(entry),'.json')
        self.doc['candidates'][key]=sig;self.flush()
        if old.get('state') and old['state']!=sig['state']:
            keep={v['state'] for v in self.doc['candidates'].values()}
            if old['state'] not in keep:(self.dir/old['state']).unlink(missing_ok=True)

    def candidates(self,i):
        found={}
        for name in ('source_predecessor','same_control_native'):
            item=self.doc['candidates'].get(str(i)+'/'+name)
            if not item:continue
            meta=dict(item)
            with np.load(BytesIO(self.bytes(item['state'])),allow_pickle=False) as f:x,d=f['x'].copy(),f['d'].copy()
            check(raw(x)==meta['x_sha256'] and raw(d)==meta['d_sha256'],'Wrong saved source iterate')
            if item['completed']:meta['entry']=json.loads(self.bytes(item['entry']))
            found[name]=(x,d,meta)
        return found

    def finish(self,i,name,x,d,entry):
        actual=entry['actual']
        finished=actual['proper_pose'] and actual['constraint_residual']<1.e-7 and actual['projected_inf']<=2.e-5
        self.record(i,name,entry['seed_x'],entry['seed_d'],x,d,actual,entry=entry if finished else None)

    def node(self,row):
        i=row['index'];ch=row['selected_seed']
        item=self.doc['candidates'][str(i)+'/'+ch]
        check(item['completed'] and item['x_sha256']==row['actual']['x_sha256'] and
              item['d_sha256']==row['actual']['d_sha256'],'Wrong chosen actual source candidate')
        row['endpoint']='path_objects/'+item['state']
        detail=self.obj(encoded(row),'.json')
        tiny={k:row[k] for k in ('index','theta_deg','endpoint','operator_identity','source_predecessor','native_origin',
              'dual_seed_reasons','work_check','selected_work','actual_same_control_comparison','selected_seed','continuity','actual',
              'same_index_archive_anchor','repeat_native_phase_index','reused_exact_original_transition','selected_spectrum_classification','stationary_on_fine_rule','stable_on_fine_rule',
              'sampled_stationary_chain_from_declared_anchor','sampled_positive_chain_from_declared_anchor') if k in row}
        tiny['candidate_states']={name:{k:e.get(k) for k in ('seed_x','seed_d','status','resumed_iterate','identical_seed_and_operator')}
                                  for name,e in row['candidates'].items()}
        tiny['detailed_sha256']=detail.split('.')[0]
        put(self.out/('source_step_'+str(i).zfill(3)+'.json'),encoded(tiny))
        self.doc['nodes'][str(i)]=dict(summary=self.obj(encoded(tiny),'.json'),detail=detail,selected=ch)
        self.flush()
        return tiny

    def restore(self,i):
        node=self.doc['nodes'][str(i)]
        x,d,_=self.candidates(i)[node['selected']]
        return x,d,json.loads(self.bytes(node['summary']))


def recover(out,grid,artifact,zipsha,pointer_sha):
    folder=grid/'source-path-restart';folder.mkdir(parents=True,exist_ok=True);pack=folder/(str(artifact)+'.zip')
    if not pack.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),'--out',str(folder),str(artifact)],check=True)
    check(digest(pack)==zipsha,'Wrong signed partial path archive')
    with ZipFile(pack) as z:
        ptr=z.read('source_path_progress.json');check(sha256(ptr).hexdigest()==pointer_sha,'Wrong source path pointer')
        p=json.loads(ptr);names=set()
        for c in p['candidates'].values():
            names.add(c['state'])
            if c.get('entry'):names.add(c['entry'])
        for node in p['nodes'].values():names.update([node['summary'],node['detail']])
        names.update(p.get('physical_field_reads',{}).values())
        if p.get('cycle_excursions'):names.add(p['cycle_excursions'])
        for n in names:
            check(Path(n).name==n and len(n.split('.')[0])==64,'Unsafe partial path object')
            data=z.read('path_objects/'+n);check(sha256(data).hexdigest()==n.split('.')[0],'Different partial path object')
            put(out/'path_objects'/n,data)
        for i,node in p['nodes'].items():
            put(out/('source_step_'+str(int(i)).zfill(3)+'.json'),(out/'path_objects'/node['summary']).read_bytes())
        for n in p.get('physical_field_reads',{}).values():
            b=(out/'path_objects'/n).read_bytes();f=json.loads(b)
            put(out/('source_faces_'+str(f['index']).zfill(3)+'_'+f['candidate']+'.json'),b)
        # Only replay release checkpoints from the just-verified complete ZIP. The live physics rechecks
        # source, saved parent state, operator, NPZ fields, and each column before using them.
        import re
        for entry in z.infolist():
            name=entry.filename
            if not name.startswith('release_source/'):continue
            valid=re.fullmatch(r'release_source/[0-9]{3}-(waist|polar)/(progress\.json|[0-9a-f]{64}\.npz|matrix_columns/[0-9a-f]{64}-(?:0x[0-9a-f]+\.[0-9a-f]+p[+-][0-9]+)-[0-9]+\.npz)',name)
            if not valid or entry.is_dir():continue
            data=z.read(name);stem=Path(name).stem
            if len(stem)==64:check(sha256(data).hexdigest()==stem,'Restored release object digest differs')
            put(out/name,data)
        put(out/'source_path_progress.json',ptr)
