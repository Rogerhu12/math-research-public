// Actual positive body force in the zero-turn mechanical norm.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import {directedR487Metric,MetricSplit} from '../2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,fromHex,fromFloat,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const S=(...a)=>a.map(I).reduce(add,Z),M=(...a)=>a.map(I).reduce(mul,U);
const D=(a,b)=>div(I(a),I(b));
const min=(a,b)=>a[1]<b[1]?a:b,max=(a,b)=>a[1]>b[1]?a:b,top=x=>toFloat(x)[1];
function checked(path,sha){
 const buf=readFileSync(path);if(createHash('sha256').update(buf).digest('hex')!==sha)throw Error(path);
 return buf;
}
const material=JSON.parse(gunzipSync(checked(process.argv[2],'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec')));
const actual=JSON.parse(checked(process.argv[3],'d7c752bb33a6af11198b558fc1993a228d363768e218bac2d058c57633f33f6e'));
const {rows,nodes}=material;
if(nodes.length!==4120||rows.length!==4119||actual.length!==4119||actual.some((r,i)=>r.cell!==i))throw Error('material domain');
const data=JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const receipt=JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json',import.meta.url)));
const strength=[];
const northEnd=fromHex(data.knots.at(-1)[0]);
const sides=[[0,'4.65042','.25'],[3159,'6.25190','.004']];
for(const [s,end,lower] of sides){
 let ct=0,worst=1;
 for(const eta of [receipt.eta-1.337e-10,receipt.eta+1.337e-10]){
  const m=directedR487Metric(data,{eta,lambda:0,order:1});
  for(let i=s;i<(s===0?1217:4119);i++){
   let a=fromFloat(material.nodes[i]),b=fromFloat(material.nodes[i+1]);const limit=I(end);
   if(!s)b=[b[0]<limit[0]?b[0]:limit[0],b[1]<limit[1]?b[1]:limit[1]];
   else a=[a[0]>limit[0]?a[0]:limit[0],a[1]>limit[1]?a[1]:limit[1]];
   if(b[1]<=a[0])continue;
   const w2=mul(I('1.00000000002'),sq(I(material.rows[i].G.w)));
   const cut=[sub(a,m.southJoin)[0],sub(b,m.southJoin)[1]];
   const todo=[cut];
   while(todo.length){
    const d=todo.pop();let interval=null;
    try{let k;
     if(d[0]>northEnd[1]&&d[0]>I('2.125')[1]){
      const e=exp(mul(I(2),sub(d,northEnd))),ee=div(U,e),co=div(add(e,ee),I(2)),si=div(sub(e,ee),I(2));
      const x=div(U,add(I('.4175'),add(mul(I('.5825'),co),mul(I('.75'),si))));
      k=mul(x,sub(I('.835'),mul(I('.795'),x)));
     }else{const v=m.evaluate(d,U,d);k=sub(v.k[0],v.kError);}
     interval=div(k,w2);}catch(e){if(!(e instanceof MetricSplit)&&!e.message.includes('zero')&&!e.message.includes('positive'))throw e;}
    if(interval&&interval[0]>I(lower)[1]){ct++;worst=Math.min(worst,toFloat(interval)[0]);continue;}
    if(d[1]-d[0]<I('1e-11')[0])throw Error('no curvature proof '+JSON.stringify({s,i,l:toFloat(d)[0],r:toFloat(d)[1]}));
    const mid=(d[1]+d[0])/2n;todo.push([mid,d[1]],[d[0],mid]);
   }
  }
 }
 strength.push({limit:end,lower,cells:ct,measuredLower:worst});
}
const near=[[],[]];
const out=Array.from({length:2},()=>({raw:Z,enhanced:Z,k:Z,count:0}));
 const allow=I('1.00000000001'),capRows=[['2.48e-14','5.63e-10','6.82e-10','.00002071','.00001564','.00002018'],['3.25e-14','2.98e-9','2.38e-9','.00025122','.00021058','.00011373']];
 for(let i=0;i<rows.length;++i){const {G,F}=rows[i],dt=sub(I(nodes[i+1]),I(nodes[i])),w2=sq(I(G.w)),wj=M(w2,G.J);
 if(i>1216&&i<3159)continue;
 if(dt[0]<=0n)throw Error('radial order'); const m=actual[i].physical.map(I);
 const side=i<=1?0:(i===4118?1:-1);if(side!==-1&&G.chi)throw Error('a sleeve meets the type cutoff');
 const slots=m.slice(0,6).map((z,k)=>side===-1?z:S(z,capRows[side][k]));
 const [hh,p,y,xx,xy,yy]=slots;
 const dw=S(M(2,hh),M(allow,S(M('3.08',p),M('1.44',y),sq(p),sq(y))),'3e-11');
 const lr=D(G.W,sub(I(G.W),dw)),scale=M(allow,lr,sqrt(lr));
 const [dx,dm,dc]=[xx,xy,yy].map(z=>S(M(allow,z),'8e-9'));
 const lin=S(M(G.Amax,dx),M(G.D0,dc),M(2,G.E,dm));
 const rem=M(G.J,S(M(dx,dc),sq(dm),M(G.K,dw),M('4e-8',S('7.2781',dw))));
 const change=S(M(w2,S(M(sub(scale,U),G.J,F[1]),M(scale,S(lin,rem)))),M(66,'1.21e-14'));
 const orig=M(wj,F[1]);

 const w=i<=1216?0:1,gx=out[w];
 const dtPos=w===0?sub(min(I(nodes[i+1]),I('4.67141821486')),I(nodes[i])):sub(I(nodes[i+1]),max(I(nodes[i]),I('6.230920331054')));
 if(dtPos[0]<=0n)throw Error('positive region');
 const d=sub(I(G.amin),I('.000658'));if(d[0]<=I('.023')[1])throw Error('radial reserve');
 const r=S(sqrt(M(sq(wj),I(F[1]),min(I(F[0]),M(dtPos,F[1])))),M(sqrt(dtPos),change));
 let enhancement=U;
 if(G.chi){
 const x=D(m[7],'.388'),xt=S(D(S(m[5],M(G.u,m[6])),'.388'),D(m[7],M('.005','.242')));
 enhancement=S(U,'1e-8',M('1.00000001',xt),M('10800.031',x));
 }
 const en=M(r,enhancement);
 const root=w===0?I('4.67141821486'):I('6.230920331054');
 const upperT=max(Z,w===0?sub(root,I(nodes[i])):sub(I(nodes[i+1]),root));
 const lowerT=max(Z,w===0?sub(I('4.67141821484'),I(nodes[i+1])):sub(I(nodes[i]),I('6.23092033111')));
 if(lowerT[0]<I('.10')[1])near[w].push({lowerT,upperT,dtPos,d,raw:S(orig,change),en:M(S(orig,change),enhancement)});
 const wt=M('.00028',d);
 gx.raw=S(gx.raw,D(sq(r),wt));gx.enhanced=S(gx.enhanced,D(sq(en),wt));
 gx.k=S(gx.k,D(M(dtPos,sq(I('7.986e-13'))),wt));gx.count++;
 }
 const estimates=out.map((gx,w)=>{
 const W=I(w? '1.124':'.644'),ell=D(sub(I(w?'.004':'.25'),D(I(w?'.001938':'.004680'),W)),M('12.254',sqrt(I('7.29'))));
 const theta=D(U,sqrt(ell)),zeta=I(w?'3.043':'1.276');
 const grad0=D(U,sqrt(I('.023'))),low=I('7.56e-10'),high=I('3.446e-8');
 const edge=I('.021');
 let bestRaw=null,bestEnhanced=null;
 for (const thick of ['.0005','.001','.002','.004','.008','.012','.020','.040']){
 const h=I(thick),end=S(edge,h);
 let inner=Z,innerE=Z,der2=Z;
 for(const q of near[w]){
 if(q.lowerT[0]>=end[1])continue;
 const H=D(M('7.29',exp(M(26,q.upperT))),M(W,q.d));
 const point=sqrt(M(q.upperT,H));
 const rem=min(U,D(sub(end,q.lowerT),h));
 inner=S(inner,M(rem,q.dtPos,point,q.raw));innerE=S(innerE,M(rem,q.dtPos,point,q.en));
 if(q.upperT[1]>=edge[0])der2=S(der2,M(sq(point),D(q.dtPos,sq(h))));
 }
 const deriv=sqrt(der2),rad=S(grad0,deriv,M('3.14',theta)),loHeight=I(400),hiHeight=D(theta,1065);
 const Hflat=x=>sqrt(S(sq(x),sq(theta),sq(S(rad,M(zeta,x)))));
 const highFlat=Hflat(hiHeight),lowFlat=Hflat(loHeight);
 const whole=M('4.001e-8',lowFlat),joint=S(M(low,lowFlat),M(high,highFlat));
 const e=S(innerE,min(whole,joint));
 const r=S(inner,M('1.086e-9',lowFlat),M('3.413e-8',highFlat));
 if(!bestEnhanced||e[1]<bestEnhanced.cost[1])bestEnhanced={cost:e,thick,inner:top(innerE),rad:top(rad),theta:top(theta),low:top(lowFlat),high:top(highFlat)};
 if(!bestRaw||r[1]<bestRaw.cost[1])bestRaw={cost:r,thick,inner:top(inner)};
 }
 const conormal=[];
 for(const width of ['.001','.002','.003','.004','.005','.005999']){
  const l=I(width),gp1=D(U,sqrt(l)),gp2=D(l,sqrt(I(12))),gvalue=sqrt(D(l,3));
  const C0=I(w?'1.41':'2.89'),wLow=I(w?'1.57':'.994'),wMax=I(w?'1.612':'1.013');
  const Q0=D(M(wMax,C0),sqrt(W)),jmax=D(M(Q0,exp(M(18,l)),sqrt(I('7.29'))),M(wLow,'.47'));
  const Amax=min(I(49),D(M(Q0,exp(M(18,l))),M(wLow,W)));
  const Az=min(I(151),D(M(wMax,'7.29',sqrt(I('7.29')),exp(M(18,l))),M(wLow,'.47')));
  const Uz=M(l,exp(M(zeta,l)),sqrt(D(Az,2))),Ut=S(sqrt(Az),M(zeta,Uz));
  const Hu=M(sqrt(M(l,Az)),exp(M(zeta,l)));
  const symmetric=S(sqrt(S(D(Amax,l),M(22,80,sq(gp2)))),M(Amax,zeta,Uz,gp1),M(3000,Uz,gvalue));
  const c1=I('100003000'),cTheta=D(c1,D('.000021',400));
  const kappa=M('3e-14',S(M(335,400,Ut,gvalue),M(c1,Hu,gp2),M(cTheta,Uz,gvalue)));
  let fe=Z,fr=Z;
  for(const q of near[w]){
   if(q.lowerT[0]>=l[1])continue;
   const h=min(q.dtPos,l),weight=M(h,sub(U,D(q.lowerT,l)),sqrt(jmax));
   fe=S(fe,M(weight,q.en));fr=S(fr,M(weight,q.raw));
  }
  conormal.push({width,energyToPort:top(S(symmetric,kappa)),driftJac:top(jmax),directE:top(fe),
   enhanced:top(S(fe,M(S(symmetric,kappa),D(bestEnhanced.cost,'.87')))),
   raw:top(S(fr,M(S(symmetric,kappa),D(bestRaw.cost,'.87'))))});
 }
 return {side:w?'north':'south',cells:gx.count,conormal,rawMassOnly:top(sqrt(gx.raw)),enhancedMassOnly:top(sqrt(gx.enhanced)),cutoff:{...bestEnhanced,cost:top(bestEnhanced.cost)},raw:{...bestRaw,cost:top(bestRaw.cost)},scaleCorrection:top(sqrt(gx.k))};
 });
console.log(JSON.stringify({curvature:strength,positive:estimates}));
