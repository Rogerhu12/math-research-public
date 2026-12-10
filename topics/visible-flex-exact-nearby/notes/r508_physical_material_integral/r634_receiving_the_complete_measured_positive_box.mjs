/* Complete positive ground comparison on the known material response box.
   Usage: node this-file.mjs specified-response-all-eight-slots.json full-material-coefficient-budgets.json.gz */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import * as q from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

function checked(path,hash,git) {
 const b=readFileSync(path),s=createHash(git?'sha1':'sha256');
 if(git)s.update('blob '+b.length+'\0');
 if(s.update(b).digest('hex')!==hash)throw Error('unexpected input '+path);
 return b;
}
const resource=(s,sha)=>checked(new URL('../'+s,import.meta.url),sha,true).toString();
resource('2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs','7f6bc48900087f2fd2fe174210849a15fe3d9ab9');
const template=resource('2026-12-07-e68bc6c3-R568-complete-positive-graphs.mjs','067ee74917316894af5a1611f33aa6c2936761cc');
const mid=JSON.parse(resource('2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json','b26531692607236a487af00c8df8553f5d5b4a28'));
const outer=JSON.parse(resource('2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json','255abcd9df71b13e5ae64396b0f7d1ba1d3413d2'));
const known=JSON.parse(checked(process.argv[2],'d7c752bb33a6af11198b558fc1993a228d363768e218bac2d058c57633f33f6e',false));
const geo=JSON.parse(gunzipSync(checked(process.argv[3],'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec',false)));
const {I,U,Z,add,sub,mul,div,exp,sqrt,toFloat}=q;
const up=x=>toFloat(x)[1],mx=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
if(known.length!==4119||geo.rows.length!==4119||geo.nodes.length!==4120)throw Error('material cover');
function readBox(room) {
const parts=known.map((r,i)=>{
 const [lo,hi]=geo.nodes.slice(i,i+2);
 if(i!==r.cell||!r.passed||!(hi>lo)||r.physical.length!==8)throw Error('physical cell');
 const elasticEnd=lo<geo.nodes[0]+2**-16||hi>geo.nodes[4119]-2**-16;
 const slot=r.physical.slice(0,6).map((x,k)=>{
  let v=add(mul(I('1.00001'),add(I(x),I(geo.rows[i].jets[k]))),add(I('1e-12'),I(room)));
  if(elasticEnd)v=add(v,I(k===3?'.0002':'.000001'));
  return v;
 });
 return {lo,hi,slot:[...slot,i]};
});

let body=template.slice(template.indexOf('const sum='),template.indexOf('export function transferPositiveCaps'));
function one(a,b){if(body.split(a).length!==2)throw Error('R568 anchor');body=body.replace(a,b);}
one("const energy=I('1.681389e-9'),eta=div(energy,I(16));","const eta=I('1.1e-11');");
one("const [h,p,a,hxx,hxy,hyy]=jets.map((x,k)=>add(add(mul(I('1.25'),I(x)),extra[k]),increment?.[k]??Z));","const [h,p,a,hxx,hxy,hyy]=jets;");
one("const F=sum(I('1.885e-9')","const F=sum(I('1.886e-9')");
one("i===56,I('1.235')","false,I('1.235')");
one("return {defect,T,dD,F,dW,dX,dM,dC};","return {defect,T,dD,F,dW,dX,dM,dC,ord:I(jets[6]),H:div(sum(mul(add(u,du),add(X,dX)),div(prod(w,add(P,p),F),sub(W0,dW))),sub(b,dC))};");
one("regions[2*s].push(charge(base,rows.jets[i],s,","for(const cell of parts.filter(a=>a.lo<r&&a.hi>l&&(s?a.hi>6.230920331054:a.lo<4.671418214869)))regions[2*s].push(charge(base,cell.slot,s,");
one("regions[2*s+1].push(charge(base,grid[i],s,end,","const low=i*(s?3.06:2.4)/240,L=s?11.969690529955187-end:low,H=s?11.969690529955187-low:end;for(const cell of parts.filter(a=>a.lo<H+1e-10&&a.hi>L-1e-10))regions[2*s+1].push(charge(base,cell.slot,s,end,");
one("if(south>=.002757131||north>=.002777772||robin[0]>=(transfer?.robin[0]??1.719628)||robin[1]>=(transfer?.robin[1]??1.398467)||summary.some(v=>v.F>=(transfer?.force??.000856)))throw Error('natural cap budget');","");
one("return {summary,robin};","return {summary,robin,regions};");
const names=['I','Z','U','add','sub','mul','div','sq','sqrt','exp','log','toFloat'];
const natural=Function('parts',...names,body+'\nreturn natural;')(parts,...names.map(k=>q[k]));
const {summary,robin,regions}=natural(mid,outer,{jets:[],s:[],n:[]});
if(Math.max(...summary.map(x=>x.dD))>.0008||Math.max(...summary.map(x=>x.F))>.0048||
    Math.max(...summary.map(x=>x.dC))>.00033||Math.max(...summary.map(x=>x.dW))>.000014)throw Error('frame budget');

const out=[];
for (const side of [0,1]){
 const rows=new Map();
 for(const z of regions.slice(2*side,2*side+2).flat()){
  const i=Math.round(up(z.ord)),[d,H]=rows.get(i)??[Z,Z];
  rows.set(i,[mx(d,z.defect),mx(H,z.H)]);
 }
 const order=[...rows.keys()].sort((a,b)=>side?a-b:b-a);
 if(order.length!==(side?960:1217)||order.some((v,i)=>v!==(side?3159+i:1216-i)))throw Error('positive coverage');
 const floors=I(side?'1.124':'.644'),C=I(side?'1.41':'2.89');
 const roots=side?[I('6.2309203310'),I('6.2309203312')]:[I('4.6714182148'),I('4.6714182149')];
 let accumulated=Z,zeroCost=Z,cutCost=Z,mass=Z;const support=[];
 for(const i of order){
  const c=parts[i],len=sub(I(c.hi),I(c.lo)),[d,H]=rows.get(i);
  const loss=mx(Z,sub(add(d,I('.00028')),I(side?'.002777772':'.002757131')));
  const dist=mx(sub(I(c.hi),roots[0]),sub(roots[1],I(c.lo)));
  const rate=add(H,add(I('1.01'),mul(I(2),I(side?'3.043':'1.276'))));
  accumulated=add(accumulated,mul(len,rate));
  if(loss[1]===0n)continue;
  const term=mul(loss,len);support.push(i);mass=add(mass,term);
  const weight=div(mul(term,exp(accumulated)),floors);
  zeroCost=add(zeroCost,mul(weight,mul(I('7.29'),dist)));
  cutCost=add(cutCost,div(mul(weight,C),sqrt(floors)));
 }
 const normal=add(I(robin[side]),mul(I('1.01'),cutCost));
 if(up(zeroCost)>(side?'2.3e-8':'.000023')||up(cutCost)>(side?'.0000035':'.0024')||up(normal)>(side?'1.399':'1.723'))throw Error('ground or port');
 out.push({side:side?'north':'south',cells:order.length,absorptionSupport:support.sort((a,b)=>a-b),defectMass:up(mass),zeroTraceDebit:up(zeroCost),boundaryDebit:up(cutCost),turningLowerMagnitude:up(normal)});
}
return {room,reference:'R497',materialSource:'d7c752bb33a6af11198b558fc1993a228d363768e218bac2d058c57633f33f6e',endJetAddback:[.000001,.0002],normalCoefficientChange:summary.map(x=>x.dD),rawMaximum:summary.map(x=>x.F),positive:out};
}

// Three-lines estimates. The common integer scale cancels at degree 300 or 5000.
const S=10n**14n;
function decimal(s){const [w,f='']=s.split('.');return BigInt(w||'0')*S+BigInt((f||'').padEnd(14,'0'));}
function upProduct(x,y){return (x*y+S-1n)/S;}
const positiveCells=known.filter(r=>r.cell<=1216||r.cell>=3159);
const stripBounds=[];
if(up(exp(I('.9558')))>=2.61)throw Error('physical Bernstein');
for(const [slot,m0,b0] of [[0,'.0000000003','.00000000045'],[1,'.0000012','.00000145'],[2,'.00000011','.000000141'],[3,'.001','.001041'],[4,'.001','.001041'],[5,'.001','.001041']]){
 const m=decimal(m0),b=decimal(b0),high=decimal('.000792');
 if(positiveCells.some(r=>I(r.physical[slot])[1]>=I(m0)[0]))throw Error('real positive input');
 const B=upProduct(decimal('2.61'),m+high)+high;
 if(m**293n*B**7n>=b**300n)throw Error('complete material strip');
 stripBounds.push(b0);
}
const wide=decimal('166000');
if(decimal('.000279')**4979n*wide**21n>=decimal('.00031')**5000n)throw Error('Gauss strip');
if((decimal('.00972')**2n*wide)**2n<=decimal('.79')**2n*decimal('7.278')**3n*S)throw Error('outer Gauss bound');
console.log(JSON.stringify({strips:stripBounds,boxes:['0','1e-6'].map(readBox)}));
