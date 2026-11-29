#!/usr/bin/env node
'use strict';

const fs=require('node:fs');
const crypto=require('node:crypto');
const path=require('node:path');
const model=require('./3f95_strong_smyth_darboux_cap.cjs');

function finiteCoefficients(records,profile,warp,modes) {
  const spans=records.length-1,angles=records[0].length-1;
  if(modes>=angles)throw new RangeError('Retain fewer harmonics than half-sector samples');
  const width=modes+1;
  const data=new Float64Array((spans+1)*9*width);
  function index(i,d,a,m) { return (((i*3+d)*3+a)*width+m); }
  for(let i=0;i<=spans;i++){
    const t=i/spans, a=profile(t).ae, p=warp(t)[1];
    for(let j=0;j<=angles;j++){
      const y=records[i][j],u=j*Math.PI/(3*angles);
      const values=[y.slice(12,15),y.slice(15,18).map(v=>a*v),
        y.slice(21,24).map((n,k)=>a*p*y[15+k]+a*a*y[25]*n)];
      for(let m=0;m<=modes;m++){
        const w=(m?2:1)*((j===0||j===angles)?.5:1)/angles;
        const cs=Math.cos(3*m*u),sn=(j===0||j===angles)?0:Math.sin(3*m*u);
        for(let d=0;d<3;d++)for(let k=0;k<3;k++)
          data[index(i,d,k,m)]+=w*values[d][k]*(k===1?sn:cs);
      }
    }
  }
  // The polar Taylor 2-jet is a Cartesian polynomial. Anchoring it exactly
  // here prevents spurious constant or linear high harmonics at the pole.
  data.fill(0,0,9*width);
  const pole=records[0][0];
  data[index(0,0,2,0)]=pole[14];
  data[index(0,1,0,0)]=1.994;
  data[index(0,2,2,0)]=1.994**2*pole[25];
  return data;
}

function main(argv) {
  function get(name,fallback) {
    const i=argv.indexOf(name);return i<0?fallback:argv[i+1];
  }
  if(!argv[0]||argv[0].startsWith('--'))throw new Error('A temporary output folder is required');
  const out=path.resolve(argv[0]);
  fs.mkdirSync(out,{recursive:true});
  const modes=Number(get('--fourier','40')),spans=Number(get('--spans','128'));
  const native=Number(get('--angles','144')),steps=Number(get('--radial-substeps','6'))*spans;
  const beta=JSON.parse(get('--controls','[0.004]'));
  const M=Number(get('--scalar-modes','11')),J=Number(get('--scalar-bands','12'));
  const shift=Number(get('--shift','0'));if(!Number.isFinite(shift))throw new RangeError('Invalid pole translation');
  if(!Array.isArray(beta)||!beta.length||beta.length>M||!beta.every(Number.isFinite)||
     ![modes,spans,native,steps,M,J].every(Number.isInteger)||spans<32||spans>512||
     (spans&(spans-1))!==0||modes<6||modes>64||native<=modes||steps<spans) {
    throw new RangeError('Invalid finite disk or scalar resolution');
  }
  const state=model.darbouxRun(M,J,beta);
  const data=model.physicalDarboux(state,native,steps,spans,
    (records,profile,warp)=>finiteCoefficients(records,profile,warp,modes));
  if(shift)for(let i=0;i<=spans;i++)data[(i*9+2)*(modes+1)]+=shift;
  const bytes=Buffer.from(data.buffer);
  const little=new Uint8Array(new Uint16Array([1]).buffer)[0]===1;
  if(!little)throw new Error('This raw format requires a little-endian generator');
  const filename='disk-f64.bin';
  fs.writeFileSync(path.join(out,filename),bytes);
  const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
  const receipt={schema:'physical-polar-quintic-disk-v1',filename,shape:[spans+1,3,3,modes+1],
    dtype:'<f8',radialJet:'ordinary t derivatives 0,1,2',radialQuintic:'uniform 0..1',
    channels:'cylindrical rho cosine, theta sine, vertical cosine; k=3m',
    parameters:{eta:-1.86,xi:.0645,R:1.994,h:1.86,C:.65,beta,shift},
    scalarModes:M,scalarBands:J,scalarPeak:state.max,nativeHalfSector:native,radialSteps:steps,
    generationSHA:sha(fs.readFileSync(__filename)),sourceSHA:sha(fs.readFileSync(require.resolve('./3f95_strong_smyth_darboux_cap.cjs'))),
    sha256:sha(bytes)};
  fs.writeFileSync(path.join(out,'disk.json'),JSON.stringify(receipt,null,2)+'\n');
  console.log(JSON.stringify({stage:'finite-Darboux-disk',...receipt}));
}
module.exports={finiteCoefficients};
if(require.main===module)main(process.argv.slice(2));
