// The full 91316-coordinate R607 Schur operator, restricted to a physical block.
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {capRectangle} from './2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

function pinned(name,sha){
 const bytes=readFileSync(new URL('./'+name,import.meta.url));
 if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!==sha)
  throw Error('changed dependency: '+name);
 return bytes.toString();
}
const full=pinned('2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.mjs','99a49203f6ebc9a0bc460a2394529041ace85dcc');
const core=full.slice(full.indexOf('function piece('),full.indexOf('const inputs='));
if(!core.startsWith('function piece(')||!core.includes('function rectangle('))throw Error('cap implementation');
const readPrices=Function('A160','capRectangle','pinned',core+`
 function get(start,report){
  const cut=report?' const inverse=su(o,':' const frac=starts.map';
  const at=body.indexOf(cut);
  if(at<0||body.indexOf(cut,at+cut.length)>=0)throw Error('diagnostic cut');
  const get=Function('ALG','m','rectangle','step','save',original.names+original.bounds+
    body.slice(0,at)+(report?'return {C,w,left,right,margin};}':'return c[0][0];}')+'return evaluate;');
  return get(A160,original.middle,rectangle,1024,()=>{})(start,10500,[28,34],[850,135,65],48,A160.I('1.079e13'));
 }
 return {original:get(75000,true), raw:get(72000,false)};`);

// BEGIN CERTIFICATE
const {I,U,Z,ONE,fd,rat,add,sub,mul,div,scale,sq,sqrt,toFloat}=A;
const gates={};
function less(name,x,y){
 if(!(I(x)[1]<I(y)[0]))throw Error(name);
 const upper=toFloat(I(x))[1];
 gates[name]=Number.isFinite(upper)?upper:((I(x)[1]+ONE-1n)/ONE).toString();
}
function more(name,x,y){
 if(!(I(x)[0]>I(y)[1]))throw Error(name);
 gates[name]=toFloat(I(x))[0];
}
function dot(a,b){return a.reduce((s,x,k)=>add(s,mul(x,b[k])),Z);}
function solve(F,v,name){
 const m=F.map(row=>row.slice()), b=v.slice();
 for(let i=0;i<3;i++){
  more(name+' pivot '+i,m[i][i],0);
  for(let j=i+1;j<3;j++){
   const f=div(m[j][i],m[i][i]);
   b[j]=sub(b[j],mul(f,b[i]));
   for(let k=i+1;k<3;k++)m[j][k]=sub(m[j][k],mul(f,m[i][k]));
  }
 }
 for(let i=2;i>=0;i--){
  for(let k=i+1;k<3;k++)b[i]=sub(b[i],mul(m[i][k],b[k]));
  b[i]=div(b[i],m[i][i]);more(name+' positive '+i,b[i],0);
 }
 return b;
}
function compare({original:p,raw}){
 const eps=I('1e-8');
 less('raw rectangle beyond displayed single symbols',raw,4910);
 const b=add(raw,I(100));less('complete raw high rectangle',b,5010);
 const gamma=div(add(I('17.1'),I('2.23')),sub(I(75000),I('17.1')));
 less('left fractional difference',gamma,'.000260');
 const u=mul(gamma,add(b,U));
 const {C,w,left,right,margin}=p;
 more('original exceptional Schur margin',margin,'.0271997');
 const F=w.map((wi,i)=>w.map((wj,j)=>{
  const cij=C[i][j][1]>=C[j][i][1]?C[i][j]:C[j][i];
  return sub(i===j?U:Z,mul(mul(wi,wj),add(cij,I(27))));
 }));
 const a=w.map((v,i)=>mul(v,i===0?b:eps));
 const at=w.map((v,i)=>mul(v,add(i===0?b:eps,u)));
 const solveLaunch=solve(F,at,'launch'), solveEdge=solve(F,right,'edge');
 const ordinary=dot(a,solveLaunch);
 const outward=add(eps,dot(a,solveEdge));
 const inward=add(add(eps,u),dot(left,solveLaunch));
 const exceptional=div(mul(outward,inward),I('.0271997'));
 const total=add(b,add(ordinary,exceptional));
 const far=2**28, K=75000;
 const pref=scale(div(mul(mul(I('1.408e39'),I(1+far)),mul(sq(I(1+K)),sqrt(I(2*K+1)))),I(170001)),256);
 less('off-cone prefactor including outside phases',pref,1n<<256n);
 more('off-cone exponent at first far tier',sub(mul(I('.000060'),I(far)),mul(I('.000795'),I(K))),1000);
 less('off-cone logarithmic slope',div(U,I(1+far)),'.000060');
 less('far tier radius',rat(1n,1n<<744n),eps);
 const oldMargin=I('.0271997');
 const xe=div(inward,oldMargin), ye=div(outward,oldMargin);
 const xo=solve(F,at.map((x,i)=>add(x,mul(xe,right[i]))),'full launch')
  .map((x,i)=>mul(x,w[i]));
 const yo=solve(F,a.map((x,i)=>add(x,mul(ye,left[i]))),'full return')
  .map((x,i)=>mul(x,w[i]));
 const xnorm=sqrt(add(sq(xe),dot(xo,xo)));
 const ynorm=sqrt(add(sq(ye),dot(yo,yo)));
 const enlarged=add(I('39.321250'),div(mul(sqrt(add(U,sq(xnorm))),sqrt(add(U,sq(ynorm)))),sub(I(100000),total)));
 less('full exterior launch',xnorm,'1471.741068');
 less('full exterior transpose return',ynorm,'1550.719257');
 less('enlarged compensated exterior inverse',enlarged,'191.630562');
 const weightedTail=mul(I('51.091534'),add(rat(1n,1n<<240n),mul(rat(1n,1n<<36n),mul(I('39.34'),add(b,U)))));
 less('launch additional weighted component',weightedTail,'.000147');
 const strong=add(I('51.105'),div(mul(sqrt(add(sq(I('1.000001')),add(sq(xnorm),sq(weightedTail)))),sqrt(add(U,sq(ynorm)))),sub(I(100000),total)));
 less('complete enlarged graph inverse',strong,'203.415');
 less('complete enlarged single shifted weight',scale(strong,16),3255);
 const dRatio=add(U,rat(1n<<230n,72000n));
 less('complete enlarged ordinary D4',mul(I(3255),sq(sq(dRatio))),'1.074e261');
 return {b,u,ordinary,outward,inward,exceptional,total};
}
function phaseSigns(){
 const alpha=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693));
 // Machin's identity, with alternating remainder bounded by the next term.
 function atanInv(n){
  const x=rat(1n,BigInt(n)), x2=sq(x);let sum=Z, pow=x;
  for(let k=0;k<64;k++){
   const term=div(pow,I(2*k+1));sum=k%2?sub(sum,term):add(sum,term);
   pow=mul(pow,x2);
  }
  const tail=div(pow,I(129));return [sum[0],sum[1]+tail[1]];
 }
 const pi=sub(scale(atanInv(5),16),scale(atanInv(239),4));
 const pos=[],neg=[];let clearance=I(1e6);
 for(let j=72000;j<75000;j++){
  const y=scale(alpha,j), half=fd(y[0]+y[1]+ONE/2n,ONE);
  const t=mul(pi,sub(y,rat(half,2n))), t2=sq(t);
  if(t[0]<-ONE||t[1]>ONE)throw Error('quadrant');
  let c=U,s=t,ct=U,st=t;
  for(let k=1;k<=18;k++){
   ct=div(mul(ct,t2),I((2*k-1)*(2*k)));
   st=div(mul(st,t2),I((2*k)*(2*k+1)));
   c=k%2?sub(c,ct):add(c,ct);
   s=k%2?sub(s,st):add(s,st);
  }
  // |t|<1 and 38! > 10^44, including the next terms in either series.
  const q=Number(((half%4n)+4n)%4n), v=[c,A.neg(s),A.neg(c),s][q], tail=I('1e-44');
  const d=scale([v[0]-tail[1],v[1]+tail[1]],2*j);
  const abs=d[0]>0n?d:d[1]<0n?A.neg(d):[0n,A.abs(d)];
  const gap=sub(abs,I(100000));
  const clear=gap[0]>0n?gap:gap[1]<0n?A.neg(gap):null;
  if(!clear)throw Error('undecided index '+j);
  if(clear[0]<clearance[0])clearance=clear;
  if(d[0]>I(100000)[1])pos.push(j);
  if(d[1]<I(-100000)[0])neg.push(j);
 }
 more('minimum threshold clearance',clearance,45);
 if(pos.length!==786||neg.length!==789)throw Error('signed counts');
 return {pos,neg};
}
const bounds=compare(readPrices(A,capRectangle,pinned));
const rows=phaseSigns();
less('ordinary return',bounds.ordinary,17972);
less('exceptional outward',bounds.outward,'42.167125');
less('exceptional inward',bounds.inward,'40.014515');
less('exceptional return',bounds.exceptional,'62033.663');
less('full finite correction',bounds.total,'85015.635618');
const blockMargin=sub(I(100000),bounds.total);
more('physical signed real part',blockMargin,'14984.36438');
less('physical block inverse',div(U,blockMargin),'.000066737');
if(91316-rows.pos.length-rows.neg.length!==89741)throw Error('reduced dimension');
if(process.argv[2]==='--emit'){
 const positives=new Set(rows.pos), negatives=new Set(rows.neg);
 for(let j=72000;j<75000;j++){
  if(positives.has(j)||negatives.has(j))process.stdout.write(j+' '+(positives.has(j)?'+':'-')+'\n');
 }
}else{
 console.log('R634_PHYSICAL_FINITE_BLOCK '+JSON.stringify({
  gates,lower:72000,upperExclusive:75000,positive:rows.pos.length,
  negative:rows.neg.length,originalDimension:91316,reducedDimension:89741
 }));
}
