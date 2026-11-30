"""Start the true compact M3 shooting problem with a bounded radial initial field."""
import argparse
from pathlib import Path
import subprocess

import reach10_m3_native_dn as original

OWNER=original.hashfile(Path(original.__file__))
TARGET_ARTIFACT='15370539386'
RAW='8f0bf9e0d17e858c438f83c9f59ab27c4a518479d6973af9fa1a5336518ca70c'


def install(scripts):
    stock(scripts)
    worker=scripts/'950f-tail-stage-port-v3.mjs'
    before=worker.read_text()
    marker='  const sol=dn.solve(req.height,'
    patch="""  if(!initial){
    const r4=zero.radius**4,target=Float64Array.from(req.height,v=>v/r4);
    const linear=dn.tail.initial(target),states=linear.map(row=>new Float64Array(row.length));
    if(states.length!==1153||linear.some(row=>row.length!==2*M||row.some(v=>!Number.isFinite(v))))throw Error('Incomplete finite linear warm map');
    states[0].set(linear[0]);
    const selected=[0,32,64,96,128,160,192,203,204,205,206,256,512,768,1024,1152];
    const profile=rows=>rows.map(n=>({n,height:Array.from(linear[n].slice(0,M)),momentum:Array.from(linear[n].slice(M))}));
    const folder=process.env.M3_FULL_EVENTS+'/cut-seed-'+String(call).padStart(3,'0');fs.mkdirSync(folder);
    const checkpoint={parameters:dn.tail.parameters,states:states.map(row=>Array.from(row)),cutHeight:req.height,rawNode:dn.tail.rawNode,rawStates:dn.tail.rawNode.map(n=>Array.from(states[n]))};
    fs.writeFileSync(folder+'/initializer.json.gz',zlib.gzipSync(JSON.stringify({request:req,checkpoint,role:'bounded initial guess before original F/J'})));
    fs.writeFileSync(folder+'/linear-growth.json',JSON.stringify({request:req,selected:profile(selected)}));
    fs.writeFileSync(folder+'/source.json',fs.readFileSync(process.env.M3_FULL_SOURCE));
    console.log(JSON.stringify({event:'saved_original_iteration',folder}));
    initial=states;
  }
"""
    worker.write_text(original.once(before,marker,patch+marker))
    subprocess.run(['node','--check',worker],check=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('archive','terminal','work'):
        parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    inputs=original.branch_inputs(args.archive,args.terminal)
    if (inputs['source']['archive_id']!=TARGET_ARTIFACT or inputs['source']['raw_sha256']!=RAW
            or inputs['G']!=.0023908762500000004):
        raise ValueError('This new initializer is for the actual recorded stage-five endpoint')
    stock=original.instrument
    original.instrument=install
    original.solve(args,inputs)
