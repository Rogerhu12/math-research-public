// Complete exterior with independently selected true northern and southern cap outputs.
import * as A160 from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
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
let body=original.body;
body=change(body,'if(j!==l)return m.originalEdges','if(j!==l&&j!==sCut&&j!==nCut)return m.originalEdges');
body=change(body,'  const a=[1,4,','  const kk=j===l?k:j===sCut?sK:nK; const a=[1,4,');
body=change(body,'i<k);for(let n=3072;n<k;n+=1024)a.push(n);a.push(k);',
 'i<kk);for(let n=3072;n<kk;n+=1024)a.push(n);a.push(kk);');
body=change(body,'sq(X),6*k','sq(X),6*kk');
body=change(body,'di(X,3*k)','di(X,3*kk)');
body=change(body,'di(pr(gain(k),pair),2*k)','di(pr(gain(kk),pair),2*kk)');
body=change(body,'V=starts.map((a,i)=>su(6000,pr(3,R[i][0])))',
 'sEdge=edges(sCut),nEdge=edges(nCut),wave=(left,right)=>su(6000,pr(3,m.repeat(left,right))),'+
 'vNS=wave(nEdge,sEdge),vN=es.map(q=>wave(nEdge,q)),vS=es.map(q=>wave(q,sEdge))');
const oldCaps=piece(body,'  let e=cap(i,j)','  const coef=');
body=change(body,oldCaps,`  const e=cap(i,j),en=I(i===last?nMixed:nAll),esouth=I(j===last?sMixed:sAll);
  const single=pr('.817',su(di(pr(en,vN[j]),nCut),di(pr(esouth,vS[i]),sCut)));
  const double=pr(en,esouth,su(di(1,Math.max(sCut,nCut)),di(vNS,sCut*nCut)));
  const p=su(single,double);
`);
const run=Function('ALG','m','sCut','nCut','sK','nK','sAll','nAll','sMixed','nMixed',
 original.names+original.bounds+body+'\nreturn evaluate;');
const rows=[
 [49152,49152,5000,5000,71000,10000,[900,145,85]],
 [49152,49152,5000,5000,75000,10500,[1000,150,90]],
 [49152,65536,5000,8000,68000,9000,[800,135,65]],
 [49152,65536,5000,8000,68000,9000,[850,145,85]],
 [65536,65536,8000,8000,68000,9000,[800,135,65]]];
const caps={49152:['17.780','32.569','.111099','.653126'],
 65536:['12.929','23.234','.099147','.562095']};
const out=rows.map(([south,north,sk,nk,l,k,t])=>{
 const a=caps[south],b=caps[north];
 const ev=run(A160,original.middle,south,north,sk,nk,a[0],b[1],a[2],b[3]);
 const result=ev(l,k,[28,34],t,48,A160.I('1.079e13'));
 return {south,north,sk,nk,...result,total:result.finite+south+north+3};
});
console.log('R617_ACTUAL_FINITE_PORT_SYSTEMS '+JSON.stringify(out));
