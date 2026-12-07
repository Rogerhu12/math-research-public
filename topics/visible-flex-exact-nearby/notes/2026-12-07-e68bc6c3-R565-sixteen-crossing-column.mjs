/* A new full sixteen-row observer. Its measured dyadics only select a physical trial. */
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const base = new URL('./2026-12-07-e68bc6c3-R562-crossing-turn-column.mjs', import.meta.url);
let source = readFileSync(base, 'utf8');
const blob = createHash('sha1').update('blob '+Buffer.byteLength(source)+'\0').update(source).digest('hex');
if (blob !== '67a1e213a72bdad3a26fbeefe35a6a2fc0863dcb') throw Error('unreviewed input observer');
const change=(from,to,count=1)=>{
 if(source.split(from).length!==count+1) throw Error('changed observer interface '+from);
 source=source.replaceAll(from,to);
};
function makeSelectors(D,S,rows,selected){
 const center=entry=>(upper(entry[0])+upper(entry[1]))/2;
 const mat=D.map((r,i)=>[...r.map(center), -center(rows[4][i])]);
 for(let k=0;k<16;k++){
  let s=k;
  for(let i=k+1;i<16;i++) if(Math.abs(mat[i][k])>Math.abs(mat[s][k]))s=i;
  if(!Number.isFinite(mat[s][k])||Math.abs(mat[s][k])<.02)throw Error('selection pivot');
  [mat[k],mat[s]]=[mat[s],mat[k]];
  const d=mat[k][k];for(let j=k;j<=16;j++)mat[k][j]/=d;
  for(let i=0;i<16;i++)if(i!==k){
    const a=mat[i][k];for(let j=k;j<=16;j++)mat[i][j]-=a*mat[k][j];
  }
 }
 const orig=[...selected.heldCoefficients,...Array(8).fill(0)];
 return [orig,mat.map(r=>r[16])].map(held=>{
  const a=held.map(as);
  const flux=a.map((_,i)=>center(add(dot(S.map(r=>r[i]),a),rows[6][i])));
  const sizes=[0,1,2].map(k=>bound(sum(a.map((v,j)=>scalar(sym(v),k===0?1:(3*j)**k)))));
  if(sizes.some((v,j)=>v>[3,3,50][j]))throw Error('selector beyond real envelope '+JSON.stringify(sizes));
  return {held,flux,sizes,a,q0:flux.map(as),peak:[0n,0n,0n,0n]};
 });
}
change('length:8','length:16',2);
change('(14,bands,','(30,bands,',2);
change("I('0.000008')","I('0.000012')");
change("A0=sym(I('2.32')),A1=sym(I('.789')),A2=sym(I('3.132'))","A0=sym(I(3)),A1=sym(I(3)),A2=sym(I(50))");
change("const a=selected.heldCoefficients.map(as),q0=selected.frozenProjectedFlux.map(as);","let candidates;");
change("const peak=[0n,0n,0n,0n],boxes={};","const boxes={};");
change("  const p1=D.map", "  candidates??=makeSelectors(D,S,rows,selected);\n  for(const {a,q0,peak} of candidates){\n  const p1=D.map");
change("norm(v)[1]));","norm(v)[1]));\n  }");
change(" const [p1,p0,q1,q2]=peak.map", " return candidates.map(({held,flux,sizes,peak})=>{\n const [p1,p0,q1,q2]=peak.map");
change('coefficientInterval:8e-6,','held,flux,sizes,coefficientInterval:1.2e-5,');
change("upper(v[1])]]))};","upper(v[1])]]))};\n });");
change("console.log('CROSSING_E7 '","console.log('CROSSING_E15 '");
source=source.replace(/^import .*from '(\.\/[^']+)';$/gm,line=>line.replace(/'(\.\/[^']+)'/,(_,f)=>"'"+new URL(f,base).href+"'"))
 .replace("new URL('./2026-12-07-e68bc6c3-R487-broad-phase-control-receipt.json',import.meta.url)",JSON.stringify(new URL('./2026-12-07-e68bc6c3-R487-broad-phase-control-receipt.json',base).pathname))
 .replace("if(process.argv[1]===fileURLToPath(import.meta.url)){",'if(true){');
source=source.replace('export function crossingTurn(',makeSelectors.toString()+'\nexport function crossingTurn(');
const tmp=mkdtempSync(join(tmpdir(),'e68-physical-sixteen-'));
try{
 const name=join(tmp,'observe.mjs');writeFileSync(name,source);
 await import(pathToFileURL(name).href);
}finally{rmSync(tmp,{recursive:true,force:true});}
