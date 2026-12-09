// Complete physical cap-to-cap Schur reduction at the R607 lock.
import * as A160 from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {capRectangle} from './2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
function pinned(name,sha) {
 const bytes=readFileSync(new URL('./'+name,import.meta.url));
 const digest=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
 if(digest!==sha)throw Error('pinned source: '+name);
 return bytes.toString();
}
function piece(src,a,b) {
 const i=src.indexOf(a),j=src.indexOf(b,i);
 if(i<0||j<0)throw Error('missing source section '+a);
 return src.slice(i,j);
}
function change(src,from,to) {
 const i=src.indexOf(from);
 if(i<0||src.indexOf(from,i+from.length)>=0)throw Error('nonunique fragment '+from);
 return src.slice(0,i)+to+src.slice(i+from.length);
}
const legacy=pinned('2026-12-08-e68bc6c3-R617-effective-matching.mjs','19c676188f7743f6af2081649c4eaf2f2fde7847');
const layers=pinned('2026-12-08-e68bc6c3-R617-jost-layer-bounds.mjs','487b1f78fdf73eef47bd6a1c819f3d714f3b4dac');
const wide=pinned('2026-12-09-e68bc6c3-R617-wide-physical-jost-rectangles.mjs','c69afff9b03e95e8cb9ffb40584d99045f3ecf23');
pinned('2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs','7f6bc48900087f2fd2fe174210849a15fe3d9ab9');
const original=Function('A160','legacy','layers','piece',
 piece(wide,'const names=','const evaluate=')+
 'return {names,bounds,middle,body:equal.replace(old,repl)};')(A160,legacy,layers,piece);
pinned('2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs','ca5c4c2b996323b58297f34c8d477d7fb35e70d9');
let body=original.body;
body=change(body,'if(j!==l)return m.originalEdges','if(j!==l&&j>=2**28)return m.originalEdges');
body=change(body,'  const a=[1,4,','  const kk=j===l?k:Math.max(1,Math.floor(j/10)); const a=[1,4,');
body=change(body,'i<k);for(let n=3072;n<k;n+=1024)a.push(n);a.push(k);',
 'i<kk);for(let n=3072;n<kk;n+=1024)a.push(n);a.push(kk);');
body=change(body,'sq(X),6*k','sq(X),6*kk');
body=change(body,'di(X,3*k)','di(X,3*kk)');
body=change(body,'di(pr(gain(k),pair),2*k)','di(pr(gain(kk),pair),2*kk)');
const interfaces=`allEdge=[di(sq(X),2),X,di(pr('96.086',sq(Y)),2)],
  startsCap=Array.from({length:49152/step+1},(_,k)=>k*step),
  floors=startsCap.map(a=>Math.max(a,1)),
  endpointFees=startsCap.map(a=>a<1024?100:1),
  capEdges=startsCap.map(a=>a===0?allEdge:edges(a).map((v,k)=>mn(v,allEdge[k]))),
  wave=(u,v)=>su(6000,pr(3,m.repeat(u,v))),
  outerWave=es.map(e=>capEdges.map((f,b)=>pr(endpointFees[b],wave(e,f)))),
  innerWave=capEdges.map((e,a)=>capEdges.map((f,b)=>pr(endpointFees[a],endpointFees[b],wave(e,f)))),
  capBound=(side,i,b)=>{
   if(b===startsCap.length-1){
    const cap=side===0?['17.780','.111099']:['32.569','.653126'];
    return I(cap[i===last?1:0]);
   }
   const J=Math.min(starts[i],l+100000);
   return rectangle(side,J,startsCap[b],startsCap[b+1]-1);
  },
  caps=Array.from({length:2},(_,side)=>
   starts.map((_,i)=>startsCap.map((_,b)=>capBound(side,i,b))))`;
body=change(body,'V=starts.map((a,i)=>su(6000,pr(3,R[i][0])))',interfaces);
const originalCaps=piece(body,'  let e=cap(i,j)','  const coef=');
const products=`  const e=cap(i,j),north=caps[1][i],south=caps[0][j];
  let northWave=Z,southWave=Z,bothFree=Z,bothWave=Z;
  for(let a=0;a<startsCap.length;a++){
   northWave=su(northWave,di(pr(north[a],outerWave[j][a]),floors[a]));
   southWave=su(southWave,di(pr(south[a],outerWave[i][a]),floors[a]));
   bothFree=su(bothFree,di(pr(north[a],south[a],endpointFees[a]**2),floors[a]));
   for(let b=0;b<startsCap.length;b++){
    const term=di(pr(north[a],innerWave[a][b],south[b]),floors[a]*floors[b]);
    bothWave=su(bothWave,term);
   }
  }
  const p=su(pr('.817',su(northWave,southWave)),bothFree,bothWave);
  if(i===0&&j===0)save([northWave,southWave,bothFree,bothWave].map(m.up));
`;
body=change(body,originalCaps,products);
const make=Function('ALG','m','rectangle','step','save',original.names+original.bounds+body+'\nreturn evaluate;');
const cached=new Map();
function rectangle(side,J,m,M){
 const key=[side,J,m,M].join('/');
 if(!cached.has(key))cached.set(key,capRectangle(side,J,m,M).normalized);
 return cached.get(key);
}
const inputs=[
 [75000,10500,[850,135,65],1024,91313,.0271997,39.321250],
 [75500,10500,[850,135,75],1024,92007,.04752950,22.333681],
 [75000,10500,[1150,155,90],512,96855,.09610192,10.836720]
];
// The first n positions of the finite input are precisely these magnitudes.
// The last three are 16 delta eta, delta kappa, delta xi.
function emitFinite(selection,write){
 if(!Number.isInteger(selection)||selection<0||selection>=inputs.length)throw Error('mask index');
 const [L,,thresholds,,expected]=inputs[selection];
 let emitted=0;
 const emit=j=>{write(j.toString()+'\n');emitted++;};
 for(let j=0;j<L;j++)emit(j);
 const ends=[BigInt(L),1n<<28n,1n<<34n,1n<<48n];
 for(let i=0;i<3;i++){
  let from=ends[i],to=1n;
  while(to<=from)to*=2n;
  while(from<ends[i+1]){
   const segment=[];
   original.middle.enumerateDyadic(from,to,thresholds[i],j=>segment.push(j));
   segment.sort((a,b)=>a<b?-1:a>b?1:0);
   for(const j of segment)emit(j);
   from=to;
   to*=2n;
  }
 }
 if(emitted!==expected)throw Error('emitted finite cardinality');
}
if(process.argv[2]==='--emit-finite'){
 emitFinite(Number(process.argv[3]),s=>process.stdout.write(s));
}else{
const rows=inputs.map(([L,k,thresholds,step,n,margin,norm])=>{
 let corner;
 const evaluate=make(A160,original.middle,rectangle,step,charges=>{corner=charges;});
 const row=evaluate(L,k,[28,34],thresholds,48,A160.I('1.079e13'));
 if(row.finite!==n||!(row.margin>margin)||!(row.inverse<norm))throw Error('physical Schur gate');
 return {...row,finiteSystem:n+3,step,firstCorner:corner};
});
console.log('R617_WHOLE_PHYSICAL_SCHUR '+JSON.stringify(rows));
}
