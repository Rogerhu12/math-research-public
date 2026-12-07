import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function controlPrices(A,reference){
 const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('source identity: '+a);return s.replace(a,b);};
 let s=reference.slice(reference.indexOf('function support(){'),reference.indexOf('export function lockedTube'));
 s=once(s,'function support(){','function support(nValue,xiValue){');
 s=once(s,'n=q(72)','n=q(nValue)');s=once(s,"xi=q('1e-6')",'xi=q(xiValue)');
 s=once(s," if(rt(sum(sq(op),sq(et)))>=q('.00000090')||strong>=q('6.5e-9'))throw Error('support failed');",'');
 s=once(s,'return {field:Number(op)/1e42,amplitude:Number(et)/1e42,strong:Number(strong)/1e42};',
  "return Object.fromEntries(Object.entries({dd,ds,dg,dp0,d1,val,dw,op,et,total:rt(sum(sq(op),sq(et))),strong}).map(([k,v])=>[k,String(v)]));");
 const price=Function(s+'\nreturn support;')();
 const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,rat,toFloat}=A,upper=x=>toFloat(x)[1],lower=x=>toFloat(x)[0];
 const ell=div(I(7),I(2048)),ell3=mul(sq(ell),ell),dn=sqrt(scale(ell3,4,3)),hn=sqrt(scale(mul(ell3,sq(ell)),23,15));
 const norm=xs=>sqrt(xs.map(sq).reduce(add,Z));
 const fieldPhase=scale(sq(I('12.080690')),92,14),parameterPhase=sq(div(I('60.322166'),I(16)));
 const C=mul(I('1.010'),sqrt(add(fieldPhase,parameterPhase))),M=I(209199),a=I('.00517906290'),c=I('2.535e-10');
 const rows=[];
 for(const xi of ['1e-7','2e-7','3e-7','4e-7','5e-7','6e-7','7.5e-7','1e-6']){
  const q=price(138,xi),v=Object.fromEntries(Object.entries(q).map(([k,z])=>[k,rat(BigInt(z),10n**42n)]));
  const ap=add(mul(v.dd,I('2.32')),div(v.dw,I('2.46'))),aq=mul(v.ds,I('.789')),
   bp=mul(v.ds,I('2.32')),bq=mul(v.dg,I('.789')),cp=v.d1,cq=add(v.val,mul(v.dp0,I('2.32')));
  const delta=norm([add(mul(dn,ap),mul(hn,aq)),add(mul(dn,bp),mul(hn,bq)),add(mul(dn,cp),mul(hn,cq))]);
  const denominator=sub(U,mul(M,v.total));if(denominator[0]<=0n)throw Error('Neumann gate');
  const imax=div(M,denominator),energy=div(sub(mul(a,I(xi)),c),C);
  rows.push({xi,operatorQ42:q.total,operatorUpper:upper(v.total),sourceQ160:delta.map(String),sourceUpper:upper(delta),strongQ42:q.strong,strongUpper:upper(v.strong),inverseQ160:imax.map(String),inverseUpper:upper(imax),phaseEnergyQ160:energy.map(String),phaseEnergyLower:lower(energy)});
 }
 const faces=[['3e-7','3.8e-11'],['4e-7','5.1e-11'],['6e-7','9e-11']].map(([xi,energy])=>{
  const z=sub(sub(mul(a,I(xi)),c),mul(C,I(energy)));if(z[0]<=0n)throw Error('phase face');
  return {xi,energy,strictExcessQ160:z.map(String),strictExcessLower:lower(z)};
 });
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
  status:'R588 actual 47-mode compact-control prices; phase faces conditional on the stated closed nonlinear tube',
  profileSquaredNorms:{derivative:'(4/3)(7/2048)^3',value:'(23/15)(7/2048)^5'},profileNormUpper:[upper(dn),upper(hn)],phaseConstantQ160:C.map(String),phaseConstantUpper:upper(C),rows,faces};
}

const manifest={
  "2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs": "39eb5eb3f1537deea844c64870e8cd1067f69051",
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md": "013c206b9d1b205ffeeed3622cc04b0b6ed3ba4d",
  "../results/R567-sixteen-nonlinear-material-modes-and-the-prescribed-physical-rotation.md": "6ae9082ca5ce3136baf1c8bd44c1b5a3fbf41f21",
  "../results/R581-forty-seven-complete-material-meridians-at-three-physical-states.md": "dc1c4797884b7068fd697ddad77f08d51f5d5545",
  "r508_physical_material_integral/moderate_profiles.py": "a7a40372e5de3a1c1993fa39761a0d1eedab31c9"
};
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const inputs={};for(const [name,want]of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8');
  const got=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(got!==want)throw Error('different input: '+name);inputs[name]=s;
 }
 const data=controlPrices(A,inputs['2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs']);
 const out=JSON.stringify(data)+'\n';process.stdout.write(out);
 process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
