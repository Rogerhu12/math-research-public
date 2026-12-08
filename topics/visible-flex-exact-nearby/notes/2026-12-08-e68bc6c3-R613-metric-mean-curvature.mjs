/* Directed physical-time amplitude jet on the actual common phase intervals. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
const [file,destination]=process.argv.slice(2);
const bytes=readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url));
if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!=='b844742506799542ecd964a445608022326d098d')throw Error('different amplitude coefficient field');
const M=physicalSlopeCurvature(JSON.parse(bytes),4.061398403453756e-6,6.581255954053919e-7);
const knots=JSON.parse(readFileSync(file));
const scale=2**128;
function out(q){const l=Number(q[0])/scale,h=Number(q[1])/scale;return [l-1e-14*(1+Math.abs(l)),h+1e-14*(1+Math.abs(h))];}
const box=(l,r)=>[BigInt(l*scale)-M.southJoin[1],BigInt(r*scale)-M.southJoin[0]];
let last=null,rows=[];
for(let j=1;j<knots.length;j++){
  const [l,r]=knots.slice(j-1,j+1);
  if(!(l<r&&l>4.67&&r<6.24))throw Error('different material intervals');
  const a=last??M.at(box(l,l)).c,b=M.at(box(r,r)).c,full=M.at(box(l,r));last=b;
  rows.push([l,r,...out(full.c),...out(full.dc),...out([b[0]-a[1],b[1]-a[0]])]);
}
writeFileSync(destination,JSON.stringify(rows)+'\n');
