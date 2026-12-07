'use strict';
const fs=require('node:fs'),crypto=require('node:crypto');
const file=process.argv[2],bytes=fs.readFileSync(file);
const git=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if(git!=='9e95a844580fab7ba9bb5ed39ac48153977f46f7')throw Error('complete solver identity');
const source=bytes.toString('utf8'),a=source.indexOf('function worldProbe('),b=source.indexOf('function physicalPositive(');
if(a<0||b<=a)throw Error('missing actual-coordinate curvature evaluator');
const probe=new Function(source.slice(a,b)+';return worldProbe;')();
const rows=[];
for(const Q of [32,64,128,256]){
 const h=2*Math.PI/Q;
 const frames=Array.from({length:Q},(_,i)=>{
  const q=i*h;
  return [0,1.2*Math.cos(q),.4*Math.sin(q),1,0,0,0,-Math.sin(q),Math.cos(q),0,-Math.cos(q),-Math.sin(q)];
 });
 const actual=probe(frames,h,Array(Q).fill(0),true);
 rows.push({Q,exactMaxCurvature:7.5,...actual});
}
if(Math.abs(rows.at(-1).C-7.5)>1e-8)throw Error('elliptical-cylinder physical curvature');
console.log(JSON.stringify({sourceGit:git,ellipticalCylinder:rows}));
