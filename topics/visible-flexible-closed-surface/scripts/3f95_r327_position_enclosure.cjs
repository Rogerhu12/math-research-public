#!/usr/bin/env node
'use strict';
// Directed material point, tangent and its derivative in the actual R327 anchor.
const fs=require('node:fs'), path=require('node:path'), crypto=require('node:crypto');
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
const tangent=fs.readFileSync(path.join(__dirname,'3f95_r327_tangent_enclosure.cjs'),'utf8');
const original=fs.readFileSync(path.join(__dirname,'2ecf-r327-material-curvature-two-arms.cjs'),'utf8');
if(hash(tangent)!=='866e16a61f2f5cc34585accf1037f9e8deed7413935bba9010eeb2987caa03df' ||
   hash(original)!=='25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd')throw Error('Unregistered curvature source');
const entry=tangent.indexOf('const opts=process.argv.slice(2);');
if(entry<0)throw Error('Unrecognized tangent program entry');
const {point,plus,sub,mul,sq,div,half,one,zero,k,L,B,U,D,rise,ends,rawJet,gatePrimitive,val,midpoint,cubic}=
  new Function('require','__dirname',tangent.slice(tangent.indexOf("\n")+1,entry)+
    '\nreturn {point,plus,sub,mul,sq,div,half,one,zero,k,L,B,U,D,rise,ends,rawJet,gatePrimitive,val,midpoint,cubic};')(require,__dirname);
const {trig,neg}=new Function('require','module',original+'\nreturn {trig,neg};')(undefined,undefined);
const inflate=(a,e)=>plus(a,[-e,e]);
const width=a=>a[1]-a[0]; // diagnostics only
const integralError=(m,h)=>div(mul(point(m),cubic(h)),point(24))[1];
const rect=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
function initialize(count){
  let raw=mul(k,L);
  const lists=[[],[]];
  for(let j=0;j<2;j++){
    const W=sub(ends[j+1],ends[j]),h=div(W,point(count));
    const edge=i=>i===0?ends[j]:i===count?ends[j+1]:plus(ends[j],mul(W,div(point(i),point(count))));
    for(let i=0;i<count;i++){
      const l=edge(i),r=edge(i+1),m=half(plus(l,r));
      const box=rawJet(j,rect(l,r)),mid=rawJet(j,m);
      const bound=integralError(val(box.second),h);
      lists[j].push({j,i,l,r,h,raw,mid,box});
      raw=plus(raw,inflate(mul(h,mid.value),bound));
    }
  }
  const area=mul(D,sub(one,half(rise)));
  return {lists,bias:div(sub(U,raw),area),raw};
}
function betaAt(p,s,dx,bias){
  // Expand raw curvature about the fixed panel midpoint. For d in [0,h]
  // its linear term integrates to d(d-h)/2. The omitted integral has
  // absolute value <= sup|raw''| * d*h^2/8, including a partial panel.
  const correction=mul(p.mid.first,half(mul(dx,sub(dx,p.h))));
  const rem=div(mul(mul(point(val(p.box.second)),dx),sq(p.h)),point(8))[1];
  return plus(plus(p.raw,inflate(plus(mul(p.mid.value,dx),correction),rem)),
              mul(bias,gatePrimitive(p.j,s)));
}
function cartStep(p,right,dx,bias){
  const m=half(plus(p.l,right)),theta=betaAt(p,m,half(dx),bias);
  const [sn,cs]=trig(theta);
  // (e^(i beta))'' = (i*kappa'-kappa^2)*e^(i beta).
  const e=integralError(p.cartSecond,dx);
  return [inflate(mul(cs,dx),e),inflate(mul(sn,dx),e)];
}
function circle(s){
  const beta=mul(k,s),[sn,cs]=trig(beta);
  return {Z:[div(sn,k),div(sub(one,cs),k)],beta,curvature:k};
}
function build(count){
  const {lists,bias,raw}=initialize(count);
  let Z=circle(L).Z,cartSecondMaximum=0;
  for(const list of lists)for(const p of list){
    const kap=plus(p.box.value,mul(p.box.g,bias));
    const kp=plus(p.box.first,mul(p.box.dg,bias));
    p.cartSecond=plus(point(val(kp)),sq(kap))[1];
    cartSecondMaximum=Math.max(cartSecondMaximum,p.cartSecond);
    p.Z=Z;
    const step=cartStep(p,p.r,p.h,bias);Z=Z.map((a,i)=>plus(a,step[i]));
  }
  const [sinU,cosU]=trig(U);
  const A=plus(Z[1],div(mul(cosU,Z[0]),sinU)),axisB=div(Z[0],sinU);
  function at(n,d){
    if(n===0)return circle(zero);
    if(n===d){
      const p=lists[1].at(-1),q=rawJet(1,U);
      return {Z,beta:U,curvature:plus(q.value,mul(q.g,bias))};
    }
    const s=mul(U,div(point(n),point(d)));
    if(s[1]<=L[0])return circle(s);
    const j=s[0]>=L[1] && s[1]<=B[0]?0:s[0]>=B[1] && s[1]<=U[0]?1:-1;
    if(j<0)throw Error('Query straddles a smooth-piece boundary');
    const id=Math.floor((midpoint(s)-midpoint(ends[j]))/(midpoint(ends[j+1])-midpoint(ends[j]))*count);
    const p=lists[j][id];
    if(!p || s[0]<p.l[1] || s[1]>p.r[0])throw Error('Unverified partial panel '+n+'/'+d);
    const dx=sub(s,p.l), inc=cartStep(p,s,dx,bias);
    const jet=rawJet(j,s);
    return {Z:p.Z.map((v,i)=>plus(v,inc[i])),beta:betaAt(p,s,dx,bias),
      curvature:plus(jet.value,mul(jet.g,bias))};
  }
  return {at,A,axisB,Z,bias,raw,cartSecondMaximum};
}
function anchored(curve,a,d){
  // u=(a/d)*pi/3. Integer arithmetic fixes each sector and sign exactly.
  const sector=Math.floor((a+2*d)/(2*d)),r=a+d-2*sector*d;
  const sign=Math.sign(r),q=curve.at(Math.abs(r),d);
  const rot=mul(point(2*sector-1),U),[sy,cx]=trig(rot);
  const x=sub(curve.A,q.Z[1]), y=mul(point(sign),q.Z[0]);
  const gamma=[sub(mul(cx,x),mul(sy,y)),plus(mul(sy,x),mul(cx,y))];
  const theta=plus(rot,mul(point(sign),q.beta)),[sn,cs]=trig(theta);
  return [gamma,[neg(sn),cs],[neg(mul(q.curvature,cs)),neg(mul(q.curvature,sn))]];
}
function args(){
  const v=process.argv.slice(2),get=(n,f)=>v.includes(n)?v[v.indexOf(n)+1]:f;
  const p=Number(get('--panels',8192)),n=Number(get('--nodes',181)),mode=get('--grid','half'),out=get('--out');
  if(!out||![p,n].every(x=>Number.isSafeInteger(x)&&x>=1&&x<=1000000)||!['half','circle'].includes(mode))
    throw Error('Use --out FILE --grid half|circle --nodes N --panels P');
  return {p,n,mode,out};
}
const {p,n,mode,out}=args(),c=build(p);
const maxima=[0,0,0],rows=[];
for(let i=0;i<n;i++){
  const q=mode==='half'?anchored(c,2*i+1,2*n):anchored(c,3*(2*i+1),n);
  for(let j=0;j<3;j++)maxima[j]=Math.max(maxima[j],...q[j].map(width));
  rows.push([i,...q]);
}
const metadata={schema:'R327-anchored-true-position-and-tangent-v1',originalSHA256:hash(original),
  tangentSourceSHA256:hash(tangent),generatorSHA256:hash(fs.readFileSync(__filename)),panelsPerTransition:p,
  grid:mode,nodes:n,coordinate:mode==='half'?'u=(i+1/2)*pi/(3*nodes)':'u=(i+1/2)*2*pi/nodes',
  anchor:'pi/3',rowFormat:['i','gamma(x,y)','T(x,y)','T_u(x,y)'],bias:c.bias,normalizingRawIntegral:c.raw,
  endZreIm:c.Z,axisA:c.A,axisB:c.axisB,cartesianIntegrandSecondDerivativeUpper:c.cartSecondMaximum,
  maxComponentWidths:maxima};
const payload=JSON.stringify({...metadata,rows})+'\n';
fs.writeFileSync(out,payload,{flag:'wx'});
console.log(JSON.stringify({...metadata,tableSHA256:hash(payload)}));
