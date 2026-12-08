'use strict';
const F=require('./c3_squared_radius_bvp'),J=require('./c3_fixed_initial_jets'),D=require('./c3_dynamic_shoulder_case');

function scaled(ports,s,n) {
  return ports.map((row,o)=>row.map(([m,k,a],i)=>[m,k,a*(i<3?s:n)**(1+o)]));
}
function gram(vals,idx) {
  const [s,n,b]=vals.map(v=>v.blocks[0].audits[idx].weightedCurvatureRMS**2);
  const cross=(b-s-n)/2;
  const lo=(s+n)/2-Math.hypot((s-n)/2,cross);
  const hi=(s+n)/2+Math.hypot((s-n)/2,cross);
  const dir=Math.abs(cross)>1e-14*Math.max(s,n) ?
    (Math.abs(s-lo)>=Math.abs(n-lo)?[cross,lo-s]:[lo-n,cross]) :
    (s<n?[1,0]:[0,1]);
  const len=Math.hypot(...dir);
  const best=s>0?-cross/s:null;
  return {southSouth:s,southNorth:cross,northNorth:n,lambdaMin:lo,lambdaMax:hi,
    unitDirection:dir.map(x=>x/len),unitMinRMS:Math.sqrt(Math.max(0,lo)),
    equalSpeedRMS:Math.sqrt(b),equalUnitRMS:Math.sqrt(b/2),
    southWhenNorthOne:best,minWhenNorthOne:best===null?null:Math.sqrt(Math.max(0,n-cross*cross/s))};
}
function run(get,read,op={}) {
  const opt={...D.fine,Q:op.Q||D.fine.Q,steps:op.steps||D.fine.steps},o=[0,0,2.4];
  const b=J.initial(get,read,opt),rims=['south','north'].map(side=>J.capRim(side,0,opt.Q,opt.steps).map(x=>J.scalar(x,o)));
  const ports=F.makePorts(rims),cache=new Map();
  const data={...b,at(i,j){const k=i*b.Q+j;if(!cache.has(k))cache.set(k,J.scalar(b.at(i,j),o));return cache.get(k);}};
  const p={nr:5,na:5,ns:45,nq:43,cut:1e-11,...op};
  const fit=(s,n)=>F.testRows(data,scaled(ports,s,n),p);
  const vals=[[1,0],[0,1],[1,1]].map(([s,n])=>fit(s,n));
  const train=gram(vals,0),audit=gram(vals,1);
  // Select with the training matrix, then evaluate against both independent meshes.
  const rates=[train.southWhenNorthOne,1],best=fit(...rates);
  return {parameters:p,ratesOrder:['south','north'],train,audit,trainSelectedRates:rates,
    separate:vals.map(v=>v.blocks.map(t=>({rank:t.rank,rms:t.audits.map(a=>a.weightedCurvatureRMS),max:t.audits.map(a=>a.max)}))),
    selected:{support:best.supportSignedRange,blocks:best.blocks}};
}
module.exports={scaled,gram,run};
if(require.main===module){
  const fs=require('fs'),path=require('path'),d=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(d,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
  console.log(JSON.stringify(run(get,read,process.argv[3]?JSON.parse(process.argv[3]):{})));
}
