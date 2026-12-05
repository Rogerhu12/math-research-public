/** R401 parameter-guarded strong Taylor input in the original R407 binary layout.
 * The four meridian coefficients carry true real scaled jets. The nonanalytic
 * cutoff uses the bounded thirteenth real derivative on each complete time cell.
 * Its center polynomial is also the numerical generator input to the paired audit.
 */
import fs from 'node:fs';
import {data} from './2026-12-05-a95a6ced-negative-jet-interval-input.mjs';
import {radialData,ivTrig,addI,subI,negI,mulI,divI,widen,I} from './2026-12-05-a95a6ced-continuous-negative-zero-residual.mjs';
import {ivMetric} from './2026-12-05-a95a6ced-threecycle-clock-field.mjs';
const abs=Math.abs,min=Math.min,max=Math.max,ep=Number.EPSILON;
const lo=x=>x-abs(x)*6*ep-1e-298,hi=x=>x+abs(x)*6*ep+1e-298;
const Zer=[0,0],One=[1,1];
const guardP=Number(process.env.GUARDED_P),guardRadius=Number(process.env.GUARDED_RADIUS??0);
if(!Number.isFinite(guardP)||!(guardRadius>=0&&guardP-guardRadius>=-.2&&guardP+guardRadius<=0))throw Error('R401 damage bound');
const wp=I(guardP), wpBox=[lo(wp[0]-hi(guardRadius)),hi(wp[1]+hi(guardRadius))],Gscale=I(.006),Gspan=I(.53),jfac=[One];
for(let j=1;j<=16;j++)jfac.push(mulI(jfac[j-1],I(j)));
function hullI(a,b){return [min(a[0],b[0]),max(a[1],b[1])];}
function powerI(a,k){let z=One;for(;k;k>>=1){if(k&1)z=mulI(z,a);a=mulI(a,a);}return z;}
function expIv(a){
 let j=0,h=1;while(max(abs(a[0]),abs(a[1]))*h>.251){h*=.5;j++;}
 const x=mulI(I(h),a);let val=One,term=One;for(let k=1;k<=20;k++){term=divI(mulI(term,x),I(k));val=addI(val,term);}val=widen(val,1e-29);
 for(let k=0;k<j;k++)val=mulI(val,val);return val;}
const polys=[new Map([['0,0',1n]])];
for(let j=1;j<=15;j++){let m=new Map();let add=(p,q,v)=>{let z=p+','+q;m.set(z,(m.get(z)||0n)+v);};
 for(let [k,c] of polys.at(-1)){let [p,q]=k.split(',').map(Number);add(p+2,q+1,c);if(p)add(p+1,q+1,-BigInt(p)*c);if(q)add(p,q-1,-2n*BigInt(q)*c);}polys.push(m);}
function profileDerivatives(x,d){
 const w=divI(subI(x,I(.25)),Gspan);if(w[1]<=0||w[0]>=1)return Array.from({length:d+1},()=>Zer);
 const u=[max(0,w[0]),min(1,w[1])],v=mulI(u,subI(One,u)),dw=subI(One,mulI(I(2),u));
 const yl=max(4,lo(1/v[1])),yh=v[0]<=0?Infinity:hi(1/v[0]);
 function val(k,y){if(y>700)return [0,1e-216];return mulI(powerI(I(y),k),expIv(subI(I(4),I(y))));}
 const hm=[];for(let k=0;k<=2*d;k++){let a=val(k,yl),b=val(k,yh),z=hullI(a,b);if(yl<=k&&k<=yh)z=hullI(z,val(k,k));hm.push(z);}
 let powers=[One],s=One;for(let k=1;k<=d;k++)powers.push(mulI(powers[k-1],dw));const out=[];
 for(let k=0;k<=d;k++){let m=Zer;for(const [key,coef] of polys[k]){let [i,j]=key.split(',').map(Number);const cn=Number(coef);let sc=Number.isSafeInteger(cn)?I(cn):widen(I(cn),abs(cn)*4e-16);m=addI(m,mulI(sc,mulI(hm[i],powers[j])));}
  let z=divI(mulI(Gscale,m),s);if(w[0]<=0||w[1]>=1)z=hullI(z,Zer);out.push(z);s=mulI(s,Gspan);}
 return out;
}
function warpJets(t,h,c,whole,P){
 const Dg=13,st=ivTrig(t-4e-15,t+(whole?h:0)+4e-15),[sn,cs]=st,{X,D}=radialData(c);
 const hbox=widen(I(h),3*ep*h);const sinJ=[],ratio=[One];for(let j=1;j<=Dg;j++)ratio.push(divI(mulI(ratio[j-1],hbox),I(j)));
 for(let j=0;j<=Dg;j++)sinJ.push(mulI(ratio[j],[sn,cs,negI(sn),negI(cs)][j%4]));
 const scalar=v=>[v,...Array(Dg).fill(Zer)],add=(a,b)=>a.map((x,i)=>addI(x,b[i])),sc=(a,k)=>a.map(x=>mulI(x,k));
 const mul=(a,b)=>a.map((_,i)=>{let q=Zer;for(let j=0;j<=i;j++)q=addI(q,mulI(a[j],b[i-j]));return q;});
 const inv=a=>{let v=[divI(One,a[0])];for(let k=1;k<=Dg;k++){let r=Zer;for(let i=1;i<=k;i++)r=addI(r,mulI(a[i],v[k-i]));v.push(negI(divI(r,a[0])));}return v;};
 const x=sc(mul(sinJ,sinJ),X),gs=profileDerivatives(x[0],Dg+1);if(gs[0]===Zer)return [scalar(One),scalar(One)];
 const dx=[Zer,...x.slice(1)],x2=mul(x,x),x3=mul(x2,x),der=(k)=>divI(gs[k],jfac[k]);
 let zg=scalar(der(Dg)),zgp=scalar(divI(gs[Dg+1],jfac[Dg]));
 for(let k=Dg-1;k>=0;k--){zg=add(mul(zg,dx),scalar(der(k)));zgp=add(mul(zgp,dx),scalar(divI(gs[k+1],jfac[k])));}
 let z=scalar(D.at(-1)),d=scalar(mulI(I(D.length-1),D.at(-1)));
 for(let k=D.length-2;k>=0;k--){z=add(mul(z,x3),scalar(D[k]));if(k)d=add(mul(d,x3),scalar(mulI(I(k),D[k])));}
 z=z.map(y=>widen(y,1e-20));d=d.map(y=>widen(y,1e-20));
 const bneg=sc(mul(x2,d),I(-3)),rr=add(scalar(One),sc(mul(zgp,mul(z,inv(bneg))),P)),
   ex=sc(zg,mulI(I(-2),P)),expJ=[expIv(ex[0])];for(let k=1;k<=Dg;k++){let v=Zer;for(let j=1;j<=k;j++)v=addI(v,mulI(I(j),mulI(ex[j],expJ[k-j])));expJ[k]=divI(v,I(k));}
 return [rr,expJ];
}
function mag(v){return Math.max(Math.abs(v[0]),Math.abs(v[1]));}
function guardedCell(a,j){
 const {h,d}=a,t=j*h,c=2/3-.0000993993685275221,base=a.jets(j),left=warpJets(t,h,c,false,wpBox),whole=warpJets(t,h,c,true,wpBox);
 const r=ivMetric(t,t+h,c,wpBox),np=ivMetric(t,t,c,wpBox).n;
 const head=[...r.n,...r.q,r.coef[0][1],r.coef[2][1],np[1]],out=[];
 let rem=0;
 for(let k=0;k<4;k++){
  const start=7+2*k*(d+1),b=Array.from({length:d+1},(_,j)=>base.slice(start+2*j,start+2*j+2)),w=left[k%2],wh=whole[k%2];
  let tailProduct=0,basePoly=0;
  for(let i=0;i<=d;i++)basePoly=hi(basePoly+mag(b[i]));
  for(let l=0;l<=2*d;l++){
   let z=Zer;for(let i=max(0,l-d);i<=min(d,l);i++)z=addI(z,mulI(b[i],w[l-i]));
   if(l<=d)out.push(...z);else tailProduct=hi(tailProduct+mag(z));
  }
  rem=max(rem,hi(tailProduct+hi(a.radialTail*mag(wh[0]))+hi(basePoly*mag(wh[d+1]))));
 }
 return {row:[...head,...out],rem};
}
function main(){
 const [path,...nums]=process.argv.slice(2),[M,J,N,d]=nums.map(Number);
 if(!(M>0&&J>=1024&&N>=8*M+16&&N===2**Math.round(Math.log2(N))&&d===12))throw Error('unexpected grid');
 const a=data(M,J,N,d),file=fs.openSync(path,'w+'),emit=(v,pos)=>{const x=v instanceof Float64Array?v:Float64Array.from(v);fs.writeSync(file,Buffer.from(x.buffer,x.byteOffset,x.byteLength),0,x.byteLength,pos);};
 const header=rt=>[M,J,N,d,a.h,rt,...a.rerr,...a.fe];emit(header(0));emit(a.rho);emit(a.F);emit(a.twc);emit(a.tws);
 let rt=0;for(let j=0;j<J;j++){const p=guardedCell(a,j);rt=max(rt,p.rem);emit(p.row);}
 emit(header(hi(rt)),0);fs.closeSync(file);
 console.log(JSON.stringify({M,J,N,d,guardP,guardRadius,radialTail:hi(rt),initialRho:a.rerr,clock:a.fe}));
}
main();
