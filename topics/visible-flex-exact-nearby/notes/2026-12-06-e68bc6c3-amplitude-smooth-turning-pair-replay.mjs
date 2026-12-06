#!/usr/bin/env node
import {readFileSync} from 'node:fs';
import {createSmoothKernel} from './2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-kernel.mjs';
export function unpackSeed(seed) {
 const buf=Buffer.from(seed.payload,'base64'),Z=Array.from({length:seed.rows},()=>Array(seed.cols).fill(0));
 let offset=0;
 for(let j=0;j<seed.cols;j++){
  let last=0,delta=0;
  for(let i=0;i<seed.rows;i++){
   let word=0,power=1,b;
   do {if(offset>=buf.length)throw new Error('Truncated seed');b=buf[offset++];word+=(b%128)*power;power*=128;} while(b>=128);
   delta+=word%2?-(word+1)/2:word/2;last+=delta;Z[i][j]=last/seed.scale;
  }
 }
 if(offset!==buf.length)throw new Error('Trailing seed data');
 return {Z,eps:seed.eps,gamma:seed.gamma};
}
function run() {
 const file=process.argv[2]||new URL('./2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-18-seed.json',import.meta.url);
 const seed=JSON.parse(readFileSync(file,'utf8')),mode=seed.mode||2,k=createSmoothKernel(mode),z=unpackSeed(seed);
 const out={mode,panels:z.Z.length-1,harmonics:seed.c.n,gamma:z.gamma,eps:z.eps,finite:k.obs(seed.c,z.Z,z.gamma,z.eps)};
 if(process.argv.includes('--full'))out.unprojected=k.fullDefect4(seed.c,z,179,5);
 if(process.argv.includes('--rays')){
  const {off,...ray}=k.opticalReturn(seed.c,z,223,4);out.ray=ray;
 }
 process.stdout.write(JSON.stringify(out)+'\n');
}
if (process.argv[1]&&new URL(import.meta.url).pathname===process.argv[1])run();

