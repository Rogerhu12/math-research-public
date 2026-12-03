"use strict";
// First-order denominator expansion for the same signed transport; no new solve.
const path=require("node:path"),fs=require("node:fs");
const src=process.env.HELD10_SOURCE||__dirname;
const P=require(path.join(src,"certified_signed_polynomial.cjs"));
const G=require(path.join(src,"joint_positive_annulus_guard.cjs")),{q,Q,fl,SCALE}=G;
const {hex}=require(path.join(src,"raw100_inward_height.cjs"));
const z=q(0),one=q(1),neg=q(-1),two=q(2),pr=P.rational,piup=q(355,113);
const plus=(...v)=>v.reduce(P.add,P.zero()),times=(...v)=>v.reduce(P.mul,P.integer(1));
const pow=(p,n)=>{let a=P.integer(1);for(let j=0;j<n;j++)a=P.mul(a,p);return a;};
const frac=x=>[BigInt(x[0]),BigInt(x[1])],subFrac=(a,b)=>[a[0]*b[1]-b[0]*a[1],a[1]*b[1]];
const scalar=x=>P.fromRationals(0,0,0,[[x.l+x.h,2n*SCALE]],[(x.h-x.l+1n)/2n]);
const upper=n=>Q.box(n,n),display=x=>Number(x.h)/Number(SCALE);
function fromQ(rows,parity=0){
 const n=rows.length-1,m=(rows[0].length-1)/2,words=[],errors=[];
 for(const row of rows)for(const x of row){words.push([x.l+x.h,2n*SCALE]);errors.push((x.h-x.l+1n)/2n);}
 return P.fromRationals(n,m,parity,words,errors);
}
function heightJets(left,right,h){
 const M=left[0].length-1,aa=Array.from({length:6},()=>Array(M+1).fill(z));
 for(let k=0;k<=M;k++){
  const a=fl(left[0][k]),b=h.mul(fl(left[1][k])),c=h.pow(2).mul(fl(left[2][k])).div(two);
  const D=fl(right[0][k]).sub(a).sub(b).sub(c),V=h.mul(fl(right[1][k])).sub(b).sub(c.mul(two)),A=h.pow(2).mul(fl(right[2][k])).sub(c.mul(two));
  const cc=[a,b,c,D.mul(q(10)).sub(V.mul(q(4))).add(A.div(two)),D.mul(q(-15)).add(V.mul(q(7))).sub(A),D.mul(q(6)).sub(V.mul(q(3))).add(A.div(two))];
  for(let j=0;j<6;j++)aa[j][k]=cc[j];
 }
 function jet(dr,dt){
  const rows=Array.from({length:6-dr},()=>Array(2*M+1).fill(z)),parity=dt%2;
  for(let j=dr;j<6;j++)for(let k=0;k<=M;k++){
   let v=aa[j][k].div(h.pow(dr));for(let d=0;d<dr;d++)v=v.mul(q(j-d));
   v=v.mul(q(2*k).pow(dt)).mul(q(dt===2?-1:1));
   if(k){v=v.div(two);rows[j-dr][M+k]=v;rows[j-dr][M-k]=parity?v.mul(neg):v;}else rows[j-dr][M]=v;
  }
  return fromQ(rows,parity);
 }
 return {s:jet(1,0),a:jet(2,0),zt:jet(0,1),tt:jet(0,2),st:jet(1,1)};
}
const windows=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
function metric(r,l,h,raw,geo){
 const Rq=fl(hex(raw.R_hex)),Wq=fl(hex(raw.W_hex)),u=P.mul(r,scalar(one.div(Rq))),u2=pow(u,2),wb=scalar(q(15,8).mul(Wq).div(Rq));
 const w0=times(wb,r,plus(P.integer(1),times(pr(-2,3),u2),times(pr(1,5),pow(u2,2))));
 const wp0=times(wb,pow(P.sub(P.integer(1),u2),2));let w=w0,wp=wp0;
 const midpoint=Number(l.l+h.h)/(2*Number(SCALE));
 for(let k=0;k<windows.length;k++){
  const [lo,hi]=windows[k],a=q(lo,1000),b=q(hi,1000);
  if(!(midpoint>lo/1000&&midpoint<hi/1000))continue;
  if(l.l<a.l-2n||h.h>b.h+2n)throw Error("Unsplit original window");
  const width=b.sub(a),t=times(P.sub(r,pr(lo,1000)),scalar(one.div(width))),u=P.sub(P.integer(1),t),bell=times(P.integer(64),pow(times(t,u),3));
  const bd=times(P.integer(192),pow(times(t,u),2),P.sub(P.integer(1),times(P.integer(2),t)),scalar(one.div(width))),c=P.numeric(hex(geo.coefficients_hex[k]));
  if(k===1){w=P.sub(w,times(c,w0,bell));wp=P.sub(wp,times(c,plus(times(wp0,bell),times(w0,bd))));}
  else{w=P.add(w,times(c,bell));wp=P.add(wp,times(c,bd));}
 }
 return {E:plus(P.integer(1),pow(w,2)),p:times(r,w,wp)};
}
const weightCache=new Map();
function weights(n){
 if(weightCache.has(n))return weightCache.get(n);
 const C=(a,b)=>{let v=1n;for(let j=1;j<=b;j++)v=v*BigInt(a+1-j)/BigInt(j);return v;},gcd=(a,b)=>{while(b){const t=a%b;a=b;b=t;}return a;};
 const den=Array.from({length:n+1},(_,j)=>C(n,j)).reduce((a,b)=>a/gcd(a,b)*b,1n),rows=[];
 for(let i=0;i<=n;i++)rows.push(Array.from({length:i+1},(_,j)=>C(i,j)*(den/C(n,j))));
 const result={den,rows};weightCache.set(n,result);return result;
}
// Sum angular absolute coefficients per Bernstein row before taking the maximum.
function bound(p){
 const {den,rows}=weights(p.degree),width=2*p.order+1;let result=0n;
 for(const row of rows){let sum=0n;
  for(let k=0;k<width;k++){let v=0n;for(let j=0;j<row.length;j++)v+=row[j]*p.a[j*width+k];sum+=P.abs(v);}
  if(sum>result)result=sum;
 }
 return P.ceil(result,den)+p.error;
}
// All errors here retain the displayed finite angular bandwidth and a uniform
// angular Wiener bound, including the scalar inverse-radius remainder.
function angular(p){
 const width=2*p.order+1,coeff=p.a.map((v,j)=>2n*BigInt((p.parity?-1:1)*(j%width-p.order))*v);
 return new P.Poly(p.degree,p.order,1-p.parity,coeff,p.error*BigInt(2*p.order));
}
function meanFree(p){
 if(p.parity)return p;const width=2*p.order+1;return new P.Poly(p.degree,p.order,0,p.a.map((v,j)=>j%width===p.order?0n:v),2n*p.error);
}
function primitiveAngle(p){
 if(p.parity)throw Error("Expected even reflection parity");
 const width=2*p.order+1,words=p.a.map((v,j)=>{const k=j%width-p.order;return k?[v*(k>0?-1n:1n),SCALE*2n*BigInt(Math.abs(k))]:[0n,1n];});
 return P.fromRationals(p.degree,p.order,1,words,null,P.ceil(p.error*355n,226n));
}
function integrate(p,h){
 const width=2*p.order+1,words=Array.from({length:width},()=>[0n,1n]);
 for(let j=0;j<=p.degree;j++)for(let k=0;k<width;k++)words.push([p.a[j*width+k]*h[0],SCALE*h[1]*BigInt(j+1)]);
 return P.fromRationals(p.degree+1,p.order,p.parity,words,null,P.ceil(p.error*h[0],h[1]));
}
function inverseRadius(left,h,n=12,power=3){
 const alpha=h.div(left),coeff=[];if(alpha.h>=q(1,20).l)throw Error("Large radial ratio");let c=one.div(left.pow(power));
 for(let k=0;k<=n;k++){coeff.push([c]);c=c.mul(alpha).mul(q(-(power+k),k+1));}
 const rem=c.abs().div(one.sub(alpha).pow(power)),f=fromQ(coeff);
 return new P.Poly(f.degree,0,0,f.a,f.error+rem.h);
}
function truncateRadial(p,degree=18){
 if(p.degree<=degree)return p;
 const keep=(degree+1)*(2*p.order+1),tail=p.a.slice(keep).reduce((s,v)=>s+P.abs(v),0n);
 return new P.Poly(degree,p.order,p.parity,p.a.slice(0,keep),p.error+tail);
}
function cell(w,i,raw,geo){
 const l=q(...w.radial[i]),right=q(...w.radial[i+1]),hh=subFrac(frac(w.radial[i+1]),frac(w.radial[i])),h=q(...hh);
 const r=fromQ([[l],[h]]),r2=pow(r,2),r3=pow(r,3),J=heightJets(w.jets[i],w.jets[i+1],h),{s,a,zt,tt,st}=J,{E,p}=metric(r,l,right,raw,geo);
 const N=plus(times(E,r2,a,tt),times(r3,a,s),P.negate(times(p,r,s,tt)),P.negate(times(E,pow(P.sub(times(r,st),zt),2))),P.negate(times(p,r2)),times(p,pow(zt,2)));
 const V=P.sub(times(r2,P.sub(P.sub(E,P.integer(1)),pow(s,2))),times(E,pow(zt,2)));
 const H=upper(bound(V)).div(l.pow(2)),Ht=upper(bound(angular(V))).div(l.pow(2));
 if(H.h>=q(1,20).l)throw Error("Actual ED outside small-denominator domain");
 const factor=one.div(one.sub(H).pow(3).mul(one.sub(H).sqrt())),qError=q(15,8).mul(H.pow(2)).mul(factor),qTheta=q(15,4).mul(H).mul(Ht).mul(factor);
 const Kbase=truncateRadial(P.negate(times(N,inverseRadius(l,h)))),k=upper(bound(Kbase)),kt=upper(bound(angular(Kbase)));
 const K=truncateRadial(plus(Kbase,times(pr(3,2),N,V,inverseRadius(l,h,12,5))));
 const error=k.mul(qError),errorTheta=kt.mul(qError).add(k.mul(qTheta));
 return {index:i,l,right,h,hh,K,error,errorTheta,ED_error:H,Nmax:upper(bound(N)),N,V,kBound:k};
}
function main(wFile,rawFile,geoFile,spinFile,out,limitWord){
 const read=p=>JSON.parse(fs.readFileSync(p)),w=read(wFile),raw=read(rawFile),geo=read(geoFile),spin=read(spinFile)[0],{hash,words}=require(path.join(src,"joint_positive_height.cjs"));
 const boundFiles=[[wFile,"8726381086a2d3ae0562d4516ac80efee455aa80dbc87863305fb779cdd5c003"],[rawFile,"9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"],[geoFile,"acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"],[spinFile,"34d22b112c3f57fe5076e9be062ebb62347e621b6c5283af2e92522b42131599"]];
 for(const [file,expected]of boundFiles)if(hash(fs.readFileSync(file))!==expected)throw Error("Different paid scientific input "+file);
 const jet=hash(words(w.jets.flat(2)));if(jet!=="c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e"||w.canonical!=="5d3ab4ab68defa275c98890705b79f634a501a5220480043f9003f1af3662983")throw Error("Different actual finite input");
 const n=limitWord?Number(limitWord):w.radial.length-1,records=[],sourceHash=hash(fs.readFileSync(__filename)),sigma=Q.box(BigInt(spin.scaled_lower),BigInt(spin.scaled_upper)),origin=q(...w.radial[0]);
 let J=P.zero(),double=P.zero(),err=z,errTheta=z,doubleErr=z,absoluteVIntegral=z,maxV=z,maxX=z,maxPhase=z,maxPhaseTheta=z,maxVtheta=z;
 const worse=(a,b)=>a.h>b.h?a:b;
 const packQ=x=>[x.l.toString(),x.h.toString()],unpackQ=a=>Q.box(...a.map(BigInt));
 const packP=p=>({degree:p.degree,order:p.order,parity:p.parity,a:p.a.map(String),error:p.error.toString()}),unpackP=p=>new P.Poly(p.degree,p.order,p.parity,p.a.map(BigInt),BigInt(p.error));
 let start=0;
 if(fs.existsSync(out+".state.json")){
  const saved=read(out+".state.json");if(saved.source!==sourceHash||saved.jet!==jet)throw Error("Changed signed-integration checkpoint identity");
  start=saved.completed;J=unpackP(saved.J);double=unpackP(saved.double);
  [err,errTheta,doubleErr,absoluteVIntegral,maxV,maxX,maxPhase,maxPhaseTheta,maxVtheta]=saved.scalars.map(unpackQ);
  records.push(...read(out).records);if(records.length!==start)throw Error("Interrupted checkpoint pair");
 }
 for(let i=start;i<n;i++){
  if(globalThis.gc)globalThis.gc();
  const c=cell(w,i,raw,geo),JP=P.add(J,integrate(c.K,c.hh)),DP=P.add(double,integrate(JP,c.hh));
  const radiusMinusOrigin=fromQ([[c.l.sub(origin)],[c.h]]),VP=P.sub(JP,scalar(sigma)),DV=P.sub(DP,times(radiusMinusOrigin,scalar(sigma)));
  const nextErr=err.add(c.error.mul(c.h)),nextTheta=errTheta.add(c.errorTheta.mul(c.h));
  const nextDouble=doubleErr.add(err.mul(c.h)).add(c.error.mul(c.h.pow(2)).div(two));
  const V=upper(bound(VP)).add(nextErr),phase=upper(bound(primitiveAngle(JP))).add(piup.div(two).mul(nextErr));
  const phaseTheta=upper(bound(meanFree(JP))).add(nextErr.mul(two)),vtheta=upper(bound(angular(JP))).add(nextTheta);
  absoluteVIntegral=absoluteVIntegral.add(V.mul(c.h));
  const e=upper(bound(DV)).add(nextDouble).add(q(1,40).mul(absoluteVIntegral)),x=e.div(c.l);
  const rec={index:i,radii:w.radial.slice(i,i+2),ED_error:display(c.ED_error),signed_connection:display(V),phase:display(phase),phase_theta:display(phaseTheta),connection_theta:display(vtheta),tangent_error_normalized:display(x),denominator_error:display(nextErr),signed_connection_primitive:display(upper(bound(JP))),scale:SCALE.toString(),exact:{v:V.h.toString(),phase:phase.h.toString(),phase_theta:phaseTheta.h.toString(),vtheta:vtheta.h.toString(),x:x.h.toString()}};
  records.push(rec);if(i%10===0||i===n-1)console.log(JSON.stringify({...rec,exact:undefined,scale:undefined}));
  J=P.endpoint(JP,1);double=P.endpoint(DP,1);err=nextErr;errTheta=nextTheta;doubleErr=nextDouble;
  maxV=worse(maxV,V);maxX=worse(maxX,x);maxPhase=worse(maxPhase,phase);maxPhaseTheta=worse(maxPhaseTheta,phaseTheta);maxVtheta=worse(maxVtheta,vtheta);
  fs.writeFileSync(out+".state.json",JSON.stringify({source:sourceHash,jet,completed:i+1,J:packP(J),double:packP(double),scalars:[err,errTheta,doubleErr,absoluteVIntegral,maxV,maxX,maxPhase,maxPhaseTheta,maxVtheta].map(packQ)})+"\n");
  fs.writeFileSync(out,JSON.stringify({canonical:w.canonical,jet_sha256:jet,denominator_order:1,radial_center_degree:18,complete:n===w.radial.length-1&&i===n-1,completed_cells:i+1,expected_cells:w.radial.length-1,maximum_connection_error:display(maxV),maximum_phase_error:display(maxPhase),maximum_phase_derivative_error:display(maxPhaseTheta),maximum_connection_angle_derivative:display(maxVtheta),maximum_normalized_tangent_error:display(maxX),maximum_relative_spectral_gram:display(q(3).mul(maxX).add(maxX.pow(2))),records})+"\n");
 }
}
module.exports={heightJets,metric,bound,angular,meanFree,primitiveAngle,integrate,inverseRadius,truncateRadial,cell,main};
if(require.main===module)main(...process.argv.slice(2));
