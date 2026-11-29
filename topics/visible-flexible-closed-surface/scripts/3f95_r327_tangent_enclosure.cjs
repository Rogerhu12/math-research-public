#!/usr/bin/env node
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const crypto=require('node:crypto');
const hash=data=>crypto.createHash('sha256').update(data).digest('hex');
const sourceFile=path.join(__dirname,'2ecf-r327-material-curvature-two-arms.cjs');
const source=fs.readFileSync(sourceFile,'utf8');
const sourceSHA=hash(source);
if(sourceSHA!=='25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd') {
  throw Error('Changed R327 directed curvature source');
}
// Expose the frozen interval arithmetic and the original inverse-radius/tuning functions.
const load=new Function('require','module',source+
  '\nreturn {point,plus,neg,sub,mul,sq,div,one,zero,pi,half,val,union,clamp01,S5,materialPlateau,rise,kappa,sourceCurvature,tune};');
const {point,plus,sub,mul,sq,div,one,zero,pi,half,val,union,clamp01,S5,materialPlateau:L,rise,
  kappa:k,sourceCurvature,tune}=load(undefined,undefined);
const U=div(pi,point(3)), D=sub(U,L), H=mul(rise,D), B=plus(L,H);
const ends=[L,B,U];
const midpoint=a=>(a[0]+a[1])/2;
const cubic=a=>mul(sq(a),a);

function gate(j,s) {
  if(j===1)return [one,zero,zero];
  const t=clamp01(div(sub(s,L),H)),v=sub(one,t);
  // Monotonicity of S5; both endpoint evaluations are directed.
  const g=[S5(point(t[0]))[0],S5(point(t[1]))[1]];
  const dg=div(mul(point(30),mul(sq(t),sq(v))),H);
  const ddg=div(mul(point(60),mul(mul(t,v),sub(one,mul(point(2),t)))),sq(H));
  return [g,dg,ddg];
}

function gatePrimitive(j,s) {
  if(j===1)return plus(half(H),sub(s,B));
  const t=clamp01(div(sub(s,L),H));
  // H*(5 t^4 / 2 - 3 t^5 + t^6) is the exact piecewise primitive.
  return mul(H,mul(sq(sq(t)),plus(point(2.5),mul(t,sub(t,point(3))))));
}

function rawJet(j,s) {
  const a=sourceCurvature(s,U),b=tune(div(sub(s,L),D),D);
  const y=sub(plus(a[0],b[0]),k),dy=plus(a[1],b[1]),ddy=plus(a[2],b[2]);
  const [g,dg,ddg]=gate(j,s);
  return {g,dg,ddg,value:plus(k,mul(g,y)),first:plus(mul(dg,y),mul(g,dy)),
    second:plus(plus(mul(ddg,y),mul(point(2),mul(dg,dy))),mul(g,ddy))};
}

function rawValue(j,s) {
  const a=sourceCurvature(s,U),b=tune(div(sub(s,L),D),D);
  return plus(k,mul(gate(j,s)[0],sub(plus(a[0],b[0]),k)));
}

function integralPanel(j,left,right,width,curvatureSecond) {
  const mid=half(plus(left,right));
  const m=mul(width,rawValue(j,mid));
  const error=div(mul(cubic(width),point(val(curvatureSecond))),point(24))[1];
  return plus(m,[-error,error]);
}

function solve(nodes,panels) {
  const ranges=[[],[]];
  let acc=mul(k,L);
  let maxFullError=0;
  for(let j=0;j<2;j++){
    const span=sub(ends[j+1],ends[j]),width=div(span,point(panels));
    const at=i=>i===0?ends[j]:i===panels?ends[j+1]:plus(ends[j],mul(span,div(point(i),point(panels))));
    let left=at(0);
    for(let i=0;i<panels;i++){
      const right=at(i+1),jet=rawJet(j,[left[0],right[1]]);
      ranges[j].push({left,right,prefix:acc,jet});
      const bound=div(mul(cubic(width),point(val(jet.second))),point(24))[1];
      maxFullError=Math.max(maxFullError,bound);
      acc=plus(acc,integralPanel(j,left,right,width,jet.second));
      left=right;
    }
  }
  const area=mul(D,sub(one,half(rise)));
  const bias=div(sub(U,acc),area);
  const norm=plus(acc,mul(bias,area));
  if(norm[0]>U[0] || norm[1]<U[1])throw Error('Turn interval failed');
  let kb=k,kp=zero,kpp=zero;
  for(const region of ranges)for(const {jet} of region){
    kb=union(kb,plus(jet.value,mul(jet.g,bias)));
    kp=union(kp,plus(jet.first,mul(jet.dg,bias)));
    kpp=union(kpp,plus(jet.second,mul(jet.ddg,bias)));
  }
  let maxBetaWidth=0,maxCurvatureWidth=0,maxCurvatureFirstWidth=0;
  const rows=[];
  for(let index=1;index<nodes;index+=2){
    const s=mul(U,div(point(index),point(nodes)));
    let beta,q,dq;
    if(s[1]<=L[0]){
      beta=mul(k,s);q=k;dq=zero;
    }else{
      const j=s[0]>=L[1] && s[1]<=B[0]?0:s[0]>=B[1] && s[1]<=U[0]?1:-1;
      if(j<0)throw Error('Ambiguous transition at query '+index);
      const idx=Math.floor((midpoint(s)-midpoint(ends[j]))/(midpoint(ends[j+1])-midpoint(ends[j]))*panels);
      const panel=ranges[j][idx];
      if(!panel || s[0]<panel.left[1] || s[1]>panel.right[0])throw Error('Unverified partial panel at '+index);
      const dx=sub(s,panel.left),jet=rawJet(j,s);
      if(dx[0]<=0)throw Error('Nonpositive width');
      const partial=integralPanel(j,panel.left,s,dx,panel.jet.second);
      beta=plus(plus(panel.prefix,partial),mul(bias,gatePrimitive(j,s)));
      q=plus(jet.value,mul(jet.g,bias));
      dq=plus(jet.first,mul(jet.dg,bias));
    }
    maxBetaWidth=Math.max(maxBetaWidth,beta[1]-beta[0]);
    maxCurvatureWidth=Math.max(maxCurvatureWidth,q[1]-q[0]);
    maxCurvatureFirstWidth=Math.max(maxCurvatureFirstWidth,dq[1]-dq[0]);
    rows.push([index,beta,q,dq]);
  }
  return {schema:'R327-original-directed-material-tangent-v1',sourceSHA256:sourceSHA,
    generatorSHA256:hash(fs.readFileSync(__filename)),nodes,panelsPerTransition:panels,
    queryCoordinates:'s=index*pi/(3*nodes), odd index=1,3,...,nodes-1',
    rowFormat:['index','beta','curvature','curvaturePrime'],bias,rawIntegral:acc,
    exactTotalTurnEnclosure:norm,totalGateIntegral:area,fullSectorCurvature:kb,
    globalAbsCurvatureFirst:val(kp),globalAbsCurvatureSecond:val(kpp),
    positiveHalfCurvaturePrime:kp,positiveHalfCurvatureSecond:kpp,
    maxFullPanelRemainder:maxFullError,maxBetaWidth,maxCurvatureWidth,maxCurvatureFirstWidth,rows};
}

const opts=process.argv.slice(2);
function arg(name,fallback){const i=opts.indexOf(name);return i>=0?opts[i+1]:fallback;}
const out=arg('--out'),nodes=Number(arg('--nodes',16384)),panels=Number(arg('--panels',4096));
if(!out || !Number.isSafeInteger(nodes) || nodes<2 || (nodes&(nodes-1)) || !Number.isSafeInteger(panels) || panels<1) {
  throw Error('Use --out FILE [--nodes POWER_OF_TWO] [--panels N]');
}
const data=solve(nodes,panels),payload=JSON.stringify(data)+'\n';
fs.writeFileSync(out,payload,{flag:'wx'});
const {rows,...summary}=data;
console.log(JSON.stringify({...summary,tableSHA256:hash(payload),rowCount:rows.length}));
