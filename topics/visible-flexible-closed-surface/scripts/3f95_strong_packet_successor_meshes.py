"""Render a literal packet XYZ successor on the validated three closed material meshes."""
import argparse,hashlib,json,subprocess,tempfile
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent

JS=r"""
const [meshPath,stripPath,statePath,out]=process.argv.slice(2);
const fs=require('fs'),crypto=require('crypto'),path=require('path');
const sha=v=>crypto.createHash('sha256').update(v).digest('hex');
const original=fs.readFileSync(meshPath,'utf8'),raw=fs.readFileSync(stripPath,'utf8'),state=JSON.parse(fs.readFileSync(statePath));
if(sha(original)!=='77c0b542814c791f0c14621177556ffa56bcc5f8345c80b2296c38d9fd4744df'||sha(raw)!=='823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1')throw Error('base mesh identity');
const {tx,ty,coef,dim}=state;
function basis(t,x){
 if(x<t[0]||x>t[t.length-1])return null;
 const n=t.length-6;
 let k=5;while(k<n-1&&t[k+1]<=x)k++;
 let a=[1];
 for(let j=1;j<=5;j++){
  let p=[],z=0;
  for(let r=0;r<j;r++){
   const lo=t[k+1-j+r],hi=t[k+1+r],tmp=a[r]/(hi-lo);
   p.push(z+(hi-x)*tmp);z=(x-lo)*tmp;
  }p.push(z);a=p;
 }
 return [k-8,a];
}
function delta(x,y,it){
 const X=basis(tx,Math.abs(x)),Y=basis(ty,y),res=[0,0,0];
 if(!X||!Y)return res;
 const t=it*Math.PI/2,phase=[1];for(let k=1;k<=(dim[2]-1)/2;k++)phase.push(Math.cos(k*t),Math.sin(k*t));
 for(let i=0;i<6;i++)for(let j=0;j<6;j++){
   const u=i+X[0],v=j+Y[0];
   if(u<0||v<0||u>=dim[0]||v>=dim[1])continue;
   const weight=X[1][i]*Y[1][j];
   for(let h=0;h<phase.length;h++)for(let l=0;l<3;l++)res[l]+=weight*phase[h]*coef[((u*dim[1]+v)*dim[2]+h)*3+l];
 }
 if(x<0)res[0]*=-1;
 return res;
}
const hook='p=normal(p);';
if(original.split(hook).length!==2)throw Error('unique physical vertex hook');
const src=original.replace(hook,'const correction=delta(x,y,it);p=normal(p.map((z,k)=>z+correction[k]));');
const geom=Function('module','require','delta',src+'\nreturn geometry;')({},undefined,delta);
const report=geom(raw,(i,b)=>{
 fs.writeFileSync(path.join(out,['initial','middle','terminal'][i]+'.stl'),b,{flag:'wx'});return sha(b);
});
console.log(JSON.stringify({...report,field:state.field}));
"""

def main():
    p=argparse.ArgumentParser();p.add_argument('position',type=Path);p.add_argument('out',type=Path)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=False)
    with np.load(o.position,allow_pickle=False) as z:
        c=z['C'];obj=dict(coef=c.ravel().tolist(),tx=z['tx'].tolist(),ty=z['ty'].tolist(),dim=c.shape,
                         field=hashlib.sha256(o.position.read_bytes()).hexdigest())
    with tempfile.TemporaryDirectory() as td:
        d=Path(td);(d/'run.cjs').write_text(JS);(d/'field.json').write_text(json.dumps(obj))
        cmd=['node',str(d/'run.cjs'),str(HERE/'3f95_strong_six_packet_meshes.cjs'),str(HERE/'3f95_strong_packet_strip.cjs'),str(d/'field.json'),str(o.out)]
        subprocess.run(cmd,check=True)

if __name__=='__main__':main()

