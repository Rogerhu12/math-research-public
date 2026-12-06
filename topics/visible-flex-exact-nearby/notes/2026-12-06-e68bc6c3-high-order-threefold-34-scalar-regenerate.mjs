import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-threefold-volterra-and-radial-scalar-kernel.mjs';
import {unpackSeed} from './2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-replay.mjs';

const prefix='2026-12-06-e68bc6c3-high-order-threefold-34-scalar';
const quantities=['v','vt','vtt'];
const scales=[1e14,1e13,1e12];
const modes=128,na=163,ns=2,ma=289;

function projectRing(jets,weights) {
  const coefficients=new Float64Array(3*(modes+1));
  for(let mode=0;mode<=modes;mode++){
    for(let j=0;j<=na;j++){
      const w=weights[mode][j],id=3*mode,offset=6*j;
      coefficients[id]+=w*jets[offset];
      coefficients[id+1]+=w*jets[offset+1];
      coefficients[id+2]+=w*jets[offset+3];
    }
  }
  return coefficients;
}

function pack(column,start,stop,name,scale) {
  const bytes=[];
  function encode(n){
    do{const low=n%128;n=Math.floor(n/128);bytes.push(n?low+128:low);}while(n);
  }
  for(let j=0;j<=modes;j++){
    let last=0,step=0,zeros=0;
    const flush=()=>{if(zeros){encode(0);encode(zeros-1);zeros=0;}};
    for(let i=start;i<stop;i++){
      const v=column[i][j],next=v-last,d=next-step;
      if(d===0)zeros++;else{flush();encode(d<0?-(2*d+1):2*d);}
      last=v;step=next;
    }
    flush();
  }
  return {quantity:name,first:start,rows:stop-start,harmonics:modes,scale,
    encoding:'harmonic-major second differences; zero run; unsigned LEB128 then base64',
    payload:Buffer.from(bytes).toString('base64')};
}

export async function regenerate(outputDirectory){
  const pieces=await Promise.all([1,2,3,4].map(async k=>JSON.parse(await readFile(
    new URL('./2026-12-06-e68bc6c3-amplitude-high-order-threefold-34-part'+k+'.json',import.meta.url),'utf8'))));
  const decoded=pieces.map(unpackSeed),base=decoded[0],configuration=pieces[0].c;
  const solution={...base,Z:base.Z.map((row,i)=>decoded.flatMap(piece=>piece.Z[i]))};
  const kernel=createFocusedPolarComputation({radialOrder:6,angularOrder:4,warp:.43});
  const material=kernel.mesh(base.gamma,configuration).R,n=material.length,times=[0];
  for(const panel of material){
    let dt=0;
    for(let j=0;j<ns;j++)dt+=(panel.at(j/ns).dt+4*panel.at((j+.5)/ns).dt+panel.at((j+1)/ns).dt)/(6*ns);
    times.push(times.at(-1)+dt);
  }
  const lower=times.findIndex(t=>t>=4.70)-1,upper=times.findIndex(t=>t>=5.18);
  const weights=Array.from({length:modes+1},(_,m)=>Float64Array.from({length:na+1},(_,j)=>
    (m===0?1:2)*(j===0||j===na?.5:1)*Math.cos(Math.PI*m*j/na)/na));
  function runSide(backward){
    const options={na,ns,ma,O:2.1030447759,init:6,jets:true,anchor:backward?n:0,backward,
      z0:backward?4.20644654:0,minRow:lower,maxRow:upper};
    const raw=kernel.radialScalar(configuration,solution,options),result=new Map();
    for(const [k,jets] of raw.jets)if(k%ns===0)result.set(k/ns,projectRing(jets,weights));
    return result;
  }
  const south=runSide(false),north=runSide(true),values=[[],[],[]];
  for(let i=0;i<=n;i++){
    const a=south.get(i)||north.get(i),b=north.get(i)||south.get(i);
    const x=Math.min(1,Math.max(0,(times[i]-4.70)/.48));
    const weight=x**3*(10+x*(-15+6*x)),der=30*x*x*(1-x)**2/.48,dd=60*x*(1-x)*(1-2*x)/(.48*.48);
    const cols=[[],[],[]];
    for(let j=0;j<=modes;j++){
      const k=3*j;
      const v=(1-weight)*a[k]+weight*b[k];
      const vt=(1-weight)*a[k+1]+weight*b[k+1]+der*(b[k]-a[k]);
      const vtt=(1-weight)*a[k+2]+weight*b[k+2]+2*der*(b[k+1]-a[k+1])+dd*(b[k]-a[k]);
      [v,vt,vtt].forEach((value,q)=>cols[q].push(Math.round(scales[q]*value)));
    }
    for(let q=0;q<3;q++)values[q].push(cols[q]);
  }
  await mkdir(outputDirectory,{recursive:true});
  const names=[];
  for(let q=0;q<3;q++){
    const get=(start,stop)=>pack(values[q],start,stop,quantities[q],scales[q]);
    let start=0;
    while(start<=n){
      let stop=n+1;
      if(get(start,stop).payload.length>=94000){
        let low=start+1,high=n+1;
        while(low<high){
          const mid=Math.ceil((low+high)/2);
          if(get(start,mid).payload.length<92000)low=mid;else high=mid-1;
        }
        stop=low;
      }
      const name=prefix+'-'+quantities[q]+'-'+String(start).padStart(3,'0')+'.json';
      await writeFile(join(outputDirectory,name),JSON.stringify(get(start,stop))+'\n');
      names.push(name);start=stop;
    }
  }
  return names;
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  if(!process.argv[2])throw Error('Pass an output directory.');
  console.log(JSON.stringify(await regenerate(process.argv[2])));
}
