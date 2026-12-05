import fs from 'node:fs';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';
const original=fs.readFileSync(new URL('../results/R395-positive-cap-budget.mjs',import.meta.url),'utf8');
const sha=crypto.createHash('sha1').update('blob '+Buffer.byteLength(original)+'\0').update(original).digest('hex');
if(sha!=='0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f')throw Error('Unexpected interval arithmetic');
const strip=original.slice(0,original.indexOf('const lead='))+original.slice(original.indexOf('function smooth('),original.indexOf('function profile('));
const names=['S','lower','upper','rational','interval','minimum','maximum','range','add','neg','sub','mul','div','square','absMax','radical','requireBound','rootMetric','expNegative','cutoffJet','sumJet','differenceJet','productJet'];
const lib=Function(strip+';return {'+names.join(',')+'}')();
const {S,rational,interval,minimum,maximum,range,add,neg,sub,mul,div,square,absMax,radical,requireBound,rootMetric,expNegative,cutoffJet,sumJet,differenceJet,productJet}=lib;
function floatingAmplitude(t){
 let c=.325-.041*t,w=.2225+.0055*t,b=6.7+8.3*t,d=90-130*t,n=600,yend=1.06,h=yend/n;
 let f0=[],f1=[];
 let s=x=>{x=Math.max(0,Math.min(1,x));return x*x*x*(10+x*(-15+6*x));};
 for(let i=0;i<=n;i++){let y=i*h,v=s((y-.015)/.16),e=1-s((y-c-2.5*w)/(.8*w));f0.push((1-v)*y*(b+y*(4+d*y))+.025*v);f1.push(v*e*Math.exp(-(((y-c)/w)**2)));}
 function energy(p){let a=1.1498119348148144,v=.5670942281529675;for(let i=0;i<n;i++){let t=v-h*.5*(f0[i]+p*f1[i])*a;a+=h*t;v=t-h*.5*(f0[i+1]+p*f1[i+1])*a;}return v*v+.025*a*a;}
 let l=3,hp=4;for(let i=0;i<30;i++){let m=(l+hp)/2;if(energy(m)<1)l=m;else hp=m;}return (l+hp)/2;
}
function capCell(index,slices,den,padNum){
 const t=range(rational(index,slices),rational(index+1,slices));
 const peak=sub(rational(325,1000),mul(rational(41,1000),t));
 const width=add(rational(2225,10000),mul(rational(55,10000),t));
 const lead=interval('.015'),blend=interval('.16'),floor=interval('.025');
 const b0=add(interval('6.7'),mul(interval('8.3'),t)),b3=sub(90,mul(130,t));
 const end0=add(peak,mul(rational(5,2),width)),tw=mul(interval('.8'),width);
 const h=rational(1,den),h2=div(square(h),2),h3=div(mul(square(h),h),6);
 const s0=interval(0),s1=interval(1);
 function prof(s){
  const W=cutoffJet(s,lead,blend),E=differenceJet([s1,s0,s0],cutoffJet(s,end0,tw)),u=div(sub(s,peak),width);
  const u2=square(u),g=expNegative(u2);
  const G=[g,div(mul(-2,mul(u,g)),width),div(mul(sub(mul(4,u2),2),g),square(width))];
  const P=[mul(s,add(b0,mul(s,add(4,mul(b3,s))))),add(b0,mul(s,add(8,mul(mul(3,b3),s)))),add(8,mul(mul(6,b3),s))];
  const base=W[0][0]===S&&W[0][1]===S?[floor,s0,s0]:sumJet(P,productJet(W,differenceJet([floor,s0,s0],P)));
  return [base,productJet(W,productJet(E,G))];
 }
 const ec=floatingAmplitude((index+.5)/slices);
 const center=Math.round(ec*1e6);
 const lo=rational(center-padNum,1000000),hi=rational(center+padNum,1000000),abr=range(lo,hi);
 const As=[lo,hi,abr],frozen=sub(rational(2,3),rational('993993685275221','10000000000000000000'));
 const [a0,v0]=rootMetric(frozen),states=As.map(()=>[a0,v0]);
 let dA=s0,dV=s0,maxCo=0n,minR=3n*S,omega=0n,qmin=5n*S,upper=s0,lowerG=s0,rot=s0,p=interval('.20'),tau=s0,tauL=s0,intI=s0;
 const count=Math.round(1.06*den),ncollar=Math.round(.21*den);
 requireBound(count*100===106*den&&ncollar*100===21*den,'exact grid');
 for(let i=0;i<count;i++){
  const left=rational(i,den),y=range(left,rational(i+1,den));
  const [f,F]=prof(y),[g,G]=prof(left);
  for(let j=0;j<3;j++){
   const A=As[j],K=sumJet(f,F.map(z=>mul(z,A))),k=sumJet(g,G.map(z=>mul(z,A)));
   const [a,v]=states[j],aw=add(a,mul(h,range(-2,2))),vw=add(v,mul(h,range(-8,8)));
   requireBound(aw[0]>0n&&aw[1]<2n*S&&absMax(vw)<2n*S&&absMax(mul(K[0],aw))<8n*S,'metric cell '+i);
   const a2=neg(mul(K[0],aw)),a3=neg(add(mul(K[1],aw),mul(K[0],vw))),a4=neg(add(add(mul(K[2],aw),mul(2,mul(K[1],vw))),mul(K[0],a2)));
   states[j]=[add(add(a,mul(h,v)),add(neg(mul(h2,mul(k[0],a))),mul(h3,a3))),add(sub(v,mul(h,mul(k[0],a))),add(neg(mul(h2,add(mul(k[1],a),mul(k[0],v)))),mul(h3,a4)))];
   if(j!==2)continue;
   const aw2=square(aw),slope=div(vw,aw);
   minR=minimum(minR,aw[0]);
   const lap=add(K[2],mul(slope,K[1]));
   let cof=mul(4,K[0]);if(lap[0]<0n){requireBound(K[0][0]>0n,'positive curvature '+i);cof=sub(cof,div(lap,K[0]));}
   if(i)requireBound(K[0][0]>0n,'strict interior K');
   maxCo=maximum(maxCo,cof[1]);
   const dw=add(dA,mul(h,range(-8,8))),ew=add(dV,mul(h,range(-20,20)));
   const d2=neg(add(mul(K[0],dw),mul(F[0],aw)));
   requireBound(absMax(ew)<8n*S&&absMax(d2)<20n*S,'amplitude derivative cell');
   const d3=neg(add(add(mul(K[1],dw),mul(K[0],ew)),add(mul(F[1],aw),mul(F[0],vw))));
   const d4=neg(add(add(add(mul(K[2],dw),mul(2,mul(K[1],ew))),mul(K[0],d2)),add(add(mul(F[2],aw),mul(2,mul(F[1],vw))),mul(F[0],a2))));
   const d20=neg(add(mul(k[0],dA),mul(G[0],a)));
   const d30=neg(add(add(mul(k[1],dA),mul(k[0],dV)),add(mul(G[1],a),mul(G[0],v))));
   const dn=add(add(dA,mul(h,dV)),add(mul(h2,d20),mul(h3,d3)));
   dV=add(add(dV,mul(h,d20)),add(mul(h2,d30),mul(h3,d4)));dA=dn;
   const W=add(square(vw),mul(aw2,K[0]));omega=maximum(omega,W[1]);intI=add(intI,div(h,aw2));
   if(i<ncollar){
    requireBound(aw[0]>S&&vw[0]>0n&&vw[1]<S,'collar metric');
    const pw=range(p,add(p,mul(30,h))),tauw=range(tau,add(tau,mul(5,h))),ll=sub(4,mul(2,y));
    const det=sub(1,mul(interval('2.14'),tauw));requireBound(det[0]>0n,'clock');
    const tp=div(1,mul(aw2,pw)),dp=add(interval('.02'),add(div(interval('1.07'),mul(aw2,det)),mul(div(slope,pw),add(mul(aw2,K[0]),div(square(interval('.237')),aw2)))));
    requireBound(tp[1]<5n*S&&dp[0]>0n&&dp[1]<30n*S,'aux cell');
    tau=add(tau,mul(h,tp));p=add(p,mul(h,dp));tauL=add(tauL,div(h,mul(aw2,ll)));
    upper=add(upper,mul(h,div(mul(aw2,K[0]),pw)));lowerG=add(lowerG,mul(h,div(mul(aw2,K[0]),ll)));
    rot=add(rot,mul(h,div(mul(aw2,K[0]),radical(sub(1,square(vw)),2n))));
   }
  }
 }
 const en=states.map(([a,v])=>add(square(v),mul(floor,square(a))));
 const [a,v]=states[2],enA=mul(2,add(mul(v,dV),mul(floor,mul(a,dA))));
 const z=mul(floor,square(a)),len=add(rational(106,100),mul(a,add(1,add(div(z,6),add(div(mul(3,square(z)),40),div(mul(square(z),z),mul(7,sub(1,z))))))));
 const accept=(condition,description)=>requireBound(condition,description+' in parameter cell '+index);
 accept(en[0][1]<S && en[1][0]>S && enA[0]>interval('.7')[1],'amplitude signs and monotonicity');
 accept(v[1]<0n && a[0]>interval('.56')[1] && minR>interval('.55')[1], 'sphere cap and annulus radii');
 accept(maxCo<interval('53.8756')[0] && len[1]<interval('1.690')[0], 'shape below 7.34 and meridian length');
 accept(omega<interval('5.5')[0] && intI[1]<interval('1.25')[0], 'annular Codazzi coefficients');
 accept(tau[1]<interval('.405')[0] && tauL[1]<interval('.044')[0], 'mixed chart clocks');
 accept(sub(upper,rot)[0]>interval('.228')[1] && sub(rot,lowerG)[0]>interval('.26')[1], 'mixed chart gains');
 const interior=sub(interval('1.06'),add(end0,mul(tw,interval('1.000000000001'))));
 accept(interior[0]>0n,'constant curvature zone at common cross-section');
 return {index,center,co:maxCo,L:len[1],eLo:en[0][1],eHi:en[1][0],ea:enA[0],a:a[0],W:omega,I:intI[1],gainU:sub(upper,rot)[0],gainL:sub(rot,lowerG)[0],tau:tau[1],tl:tauL[1]};
}

export {capCell,floatingAmplitude};
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
 const residue=Number(process.argv[2]??0),shards=Number(process.argv[3]??1),slices=512,pad=2150;
 if(!Number.isInteger(residue)||!Number.isInteger(shards)||shards<1||shards>512||residue<0||residue>=shards)throw Error('Bad residue class');
 let rows=0,extrema={};
 const upperFields=new Set(['co','L','eLo','W','I','tau','tl']);
 for(let j=residue;j<slices;j+=shards){
  const row=capCell(j,slices,10000,pad);
  if(j){const previous=Math.round(1e6*floatingAmplitude((j-.5)/slices));requireBound(Math.abs(previous-row.center)<2*pad,'neighboring amplitude boxes overlap');}
  else requireBound(row.center-pad<3366704 && row.center+pad>3366705,'known original amplitude lies inside first bracket');
  for(const [key,value] of Object.entries(row)){
   if(typeof value!=='bigint')continue;
   extrema[key]=extrema[key]===undefined?value:upperFields.has(key)?maximum(extrema[key],value):minimum(extrema[key],value);
  }
  rows++;if((rows%8)===0)console.log('verified',rows,'last parameter cell',j);
 }
 console.log(JSON.stringify({residue,shards,rows,slices,radialDenominator:10000,fixedPointScale:String(S),extrema},(_,v)=>typeof v==='bigint'?String(v):v));
}
