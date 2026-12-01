'use strict';

// Directed first-form algebra. Every input column is a world-Cartesian
// derivative at the SAME material point. Producers must enclose the actual
// finite field on the whole requested box; this consumer does not prove that.
const I=require('./3f95_r262_binary_interval.cjs');
const Z=I.rat(0),ONE=I.rat(1),TWO=I.rat(2);
const pairs=[[0,0],[0,1],[1,1]];
const add=(a,b)=>a.map((x,k)=>I.add(x,b[k]));
const sub=(a,b)=>a.map((x,k)=>I.sub(x,b[k]));
const times=(a,s)=>a.map(x=>I.mul(x,s));
const plus=(a,b)=>a.map((x,k)=>I.plus(x,b[k]));
const minus=(a,b)=>a.map((x,k)=>I.minus(x,b[k]));
const scale=(a,s)=>a.map(x=>I.scale(x,s));
function intersect(a,b){
  const l=a[0]>b[0]?a[0]:b[0],h=a[1]<b[1]?a[1]:b[1];
  if(l>h)throw Error('inconsistent independent marked Gram enclosures');
  return [l,h];
}
function gram(a){return pairs.map(([i,j])=>i===j?I.norm(a[i]):I.dot(a[i],a[j]));}
// A^T B+B^T A, with the mixed matrix entry included once.
function symmetricProduct(a,b){
  return pairs.map(([i,j])=>I.add(I.dot(a[i],b[j]),I.dot(b[i],a[j])));
}
function largest(a){
  return I.div(I.add(I.add(a[0],a[2]),
    I.sqrt(I.add(I.sq(I.sub(a[0],a[2])),I.mul(I.rat(4),I.sq(a[1]))))),TWO);
}
function congruence(a,columns){
  const bilinear=(v,w)=>I.add(I.mul(a[0],I.mul(v[0],w[0])),
    I.add(I.mul(a[1],I.add(I.mul(v[0],w[1]),I.mul(v[1],w[0]))),
          I.mul(a[2],I.mul(v[1],w[1]))));
  return pairs.map(([i,j])=>bilinear(columns[i],columns[j]));
}
function signed(data){
  const {plane:P,staticMark:M,later:C,reference:R,motion:T,epsilon:e,sign:s}=data;
  if(![1,-1].includes(s)||!e||e[0]<0n)throw Error('signed comparison needs a nonnegative accuracy');
  for(const x of [P,M,C,R,T])
    if(!x||x.length!==2||x.some(v=>v.length!==3))throw Error('expected two world derivative columns');
  // Sharing this exact object means the same derivative FUNCTION on the box,
  // not merely equal midpoints or overlapping numerical enclosures.
  const D=C===R?[[Z,Z,Z],[Z,Z,Z]]:minus(C,R);
  const sigma=I.rat(s),p0=plus(P,R),ph=plus(P,C);
  const B=gram(P),base0=gram(p0),baseh=gram(ph);
  const rawUnmarked=sub(times(sub(baseh,base0),sigma),times(sub(base0,B),e));
  const strain=add(symmetricProduct(p0,D),gram(D));
  const referenceResidual=add(symmetricProduct(P,R),gram(R));
  const differenceUnmarked=sub(times(strain,sigma),times(referenceResidual,e));
  const unmarked=rawUnmarked.map((v,k)=>intersect(v,differenceUnmarked[k]));
  const K=minus(scale(plus(D,T),sigma),scale(p0,e));
  const motionPart=times(add(symmetricProduct(ph,T),gram(T)),sigma);
  const linear=add(symmetricProduct(M,K),motionPart);
  const negative=times(gram(M),e);
  const correlated=add(unmarked,sub(linear,negative));
  const whole0=gram(plus(p0,M)),wholeh=gram(plus(plus(ph,M),T));
  const direct=sub(times(sub(wholeh,whole0),sigma),times(sub(whole0,B),e));
  const exact=direct.map((v,k)=>intersect(v,correlated[k]));
  // This is a Loewner upper matrix, NOT an entrywise upper enclosure.
  // Its omitted term is -epsilon M^T M, which is negative semidefinite.
  const relaxed=add(unmarked,linear);
  return {exact,relaxed,unmarked,correlated,negative,target:whole0,baseline:B};
}
function upper(data,columns){
  const q=signed(data),change=a=>columns?congruence(a,columns):a;
  const x=largest(change(q.exact))[1],y=largest(change(q.relaxed))[1];
  return {upper:x<y?x:y,exactUpper:x,relaxedUpper:y,...q};
}
module.exports={signed,upper,gram,symmetricProduct,largest,congruence};
