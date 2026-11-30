"""Evaluate the original nonlinear momentum cut on three actual newly constructed full linear far graphs."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

ap=argparse.ArgumentParser(description=__doc__)
for key in ('topic-scripts','native-root','archive','base-config','ports','out'):
    ap.add_argument('--'+key,type=Path,required=True)
arg=ap.parse_args()
sys.path.insert(0,str(arg.topic_scripts.resolve()/'geometry_605683e0_cone'))
import spatial_bootstrap as sp
p=arg.out.resolve();p.mkdir(exist_ok=False,parents=True)
q=arg.native_root.resolve()/'bundle/topics/visible-flexible-closed-surface';s=q/'scripts'
sp.verified(arg.archive.resolve())
sp.materialize(s,arg.base_config.resolve(),p,[.24,.22,.21])
native=s/'78718-prefix-tail-tangent-fourier-worker.mjs'
if sp.digest(native)!=sp.WORKER_HASH:raise ValueError('Different original nonlinear worker')
code=sp.once(native.read_text(),'./closing_weighted_tail.mjs','./'+sp.PREFIX+'weighted.mjs')
code=code[:code.index('let last=null,call=0,')]+"""
const H=JSON.parse(fs.readFileSync(process.argv[3])),scales=[.01,.1,.25,.5,.75,1],obs=[];
for(const scale of scales){
 const y=new Float64Array(2*M),target=H.map(h=>h*scale/zero.radius**4);
 for(let j=0;j<M;j++){y[j]=target[j];y[M+j]=target[j]*dn.tail.graphs[0][j]}
 try{const z=dn.cutJets(y);obs.push({scale,minA:z.minLeading,minD:z.minD,mean:z.meanSlope,slope:z.slope,second:z.second,curvature:z.formalCurvature});}
 catch(error){obs.push({scale,failed:String(error)});}
}
console.log(JSON.stringify({raw_radius:zero.radius,backgroundSlope:zero.backgroundSlope,backgroundSecond:zero.backgroundSecond,obs}));
"""
worker=s/'held10-605683e0-cone-linear-graph-port.mjs';worker.write_text(code)
old=sp.read(arg.archive.resolve()/sp.TERMINAL)
env=dict(os.environ,PATH=sp.matching_node_path(p,old['response']['checkpoint']['parameters']),
         VISIBLE_FLEX_SOURCE_ROOT=str(q/'repro/source-root'),CLOSING_TAIL_CACHE=str(q/'repro/source-root/topics/large-amplitude-twist-flex/scripts'),
         VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='linear')
for r in ['0p24','0p22','0p21']:
    result=subprocess.run(['node',worker,p/('config-'+r+'.json'),arg.ports.resolve()/('H-'+r+'.json')],env=env,text=True,stdout=subprocess.PIPE,check=True)
    data=json.loads(result.stdout);sp.write(p/('return-'+r+'.json'),data)
    print(r,[(t['scale'],t.get('minA'),t.get('failed')) for t in data['obs']],flush=True)
