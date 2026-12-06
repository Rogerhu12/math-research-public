import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {widePhysicalColumn} from './2026-12-06-e68bc6c3-amplitude-constant-amplitude-physical-branch-solver.mjs';
import {buildR487Bidirectional} from './2026-12-06-e68bc6c3-amplitude-R487-threefold-sixjet-provider.mjs';
const name='2026-12-06-e68bc6c3-amplitude-';
const decode=s=>typeof Uint8Array.fromBase64==='function'?Uint8Array.fromBase64(s):Uint8Array.from(Buffer.from(s,'base64'));
function stream(input){const b=decode(input);let off=0;return {word(){let v=0,m=1,a;do{if(off>=b.length)throw Error('truncated seed');a=b[off++];v+=(a%128)*m;m*=128;}while(a>=128);if(!Number.isSafeInteger(v))throw Error('large seed');return v;},end(){if(off!==b.length)throw Error('extra seed data');}};}
export function decodePositiveMicrophase(base,delta){const p=base[0],Z=Array.from({length:p.rows},()=>Array(p.totalCols).fill(NaN)),seen=new Set();
 for(const row of base){const st=stream(row.payload);for(let j=0;j<row.cols;j++){let v=0,d=0;for(let i=0;i<row.rows;i++){const x=st.word();d+=x%2?-(x+1)/2:x/2;v+=d;Z[i][j+row.colBegin]=v/row.scale;}}st.end();}
 for(const r of delta){const st=stream(r.payload);for(let j=0;j<r.count;j++){const col=r.start+j;if(seen.has(col))throw Error('duplicate delta');seen.add(col);let v=0,d=0,i=0;while(i<r.rows){const x=st.word();let n=1;if(x===0)n=st.word();else d+=x%2?-(x+1)/2:x/2;if(!n||n>r.rows-i)throw Error('delta run');for(let k=0;k<n;k++){v+=d;Z[i++][col]+=v/r.scale;}}}st.end();}
 if(seen.size!==p.totalCols||Z.some(r=>r.some(v=>!Number.isFinite(v))))throw Error('incomplete seed');
 return {c:p.c,z:{Z,gamma:p.gamma,eps:delta[0].eps,eta:delta[0].eta,lambda:delta[0].lambda}};}
export async function readPositiveMicrophase(){
 const {readFile}=await import('node:fs/promises'),read=async n=>JSON.parse(await readFile(new URL('./'+n,import.meta.url),'utf8'));
 const base=await Promise.all(Array.from({length:6},(_,j)=>read(name+'R487-threefold-46-part'+(j+1)+'.json'))),delta=await Promise.all(['000','023','046','069'].map(x=>read(name+'R487-positive-microphase-46-delta-'+x+'.json')));
 return {data:await read(name+'frozen-conformal-metric-data.json'),...decodePositiveMicrophase(base,delta)};}
export function buildPositiveMicrophaseScalar(data,c,z,options={}){const ref=createFrozenMetric(data);
 return buildR487Bidirectional(data,c,z,{na:170,ns:3,ma:319,O:2.1031944,zNorth:4.206439541112405,lo:4.70,hi:5.18,...options,eta:z.eta,lambda:z.lambda,logBump:widePhysicalColumn(ref.southJoin)});}
