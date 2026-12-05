import fs from "node:fs";
import crypto from "node:crypto";
import {fixed,profileFour,energies} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const jets=fs.readFileSync(new URL("../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs",import.meta.url),"utf8");
if(crypto.createHash("sha256").update(jets).digest("hex")!=="a8a43253754581f7a76f4e28aff1f0deab0101b9fc849c86fecf4d9f2e713959")throw Error("R427 kernel changed");
const floorFour=Function("fixed",jets.slice(jets.indexOf("const {S,interval:I"),jets.indexOf("// Evaluate at one midpoint"))+";return floorFour;")(fixed);
function timeFaceShooting(fixed,profileFour,floorFour,energies,sArg,midArg,radArg,padArg,steps=2200,pointSteps=4000){
const {S,interval:I,rational:R,add,sub,mul,div,neg,square,absMax,rootMetric,requireBound}=fixed;
const zero=I(0),one=I(1),s=I(sArg),mid=I(midArg),radius=I(radArg),delta=I(padArg),span=add(mid,[-radius[1],radius[1]]),eps=[-delta[1],delta[1]],coef={"1":["3.25022100046980","0.25908693077158","-0.00382986127702","0.00014602082250","-0.00001034491192","0.00000064488925","-0.00000004670550","0.00000000369833","-0.00000000024268","-0.00000000003124"],"-1":["3.26576790596333","0.25995020254256","-0.00385241920505","0.00014850378709","-0.00001037642400","0.00000064910119","-0.00000004771625","0.00000000364282","-0.00000000025366","0.00000000001397"]}[String(sArg)].map(I);
const n=steps,h=R(72,100*n),h2=div(square(h),2),h3=div(mul(square(h),h),6),T=I(".025"),ad=(a,b,c)=>add(add(a,b),c),add3=ad;
function ampJet(t){const x=sub(mul(2,t),one);let z=[zero,zero,zero,zero];for(let j=coef.length-1;j>=0;j--){const q=z.map((v,k)=>add(mul(x,v),k?mul(2,z[k-1]):coef[j]));z=q;}return z;}
function conv(f,g,k){let v=zero;for(let j=0;j<=k;j++)v=add(v,mul(f[j]||zero,g[k-j]||zero));return v;}
const factorial=[1,1,2,6],omRate=I(".8"),shiftRate=I(".0377");
function curvature(y,t,A,order){
 const om=add(I("5.3"),mul(omRate,t)),cc=ad(I(".0196"),mul(shiftRate,t),mul(I(".005"),s)),rate=div(omRate,om),B0=mul(rate,y),B1=sub(mul(rate,sub(y,cc)),shiftRate),B2=neg(mul(rate,shiftRate)),[base,bump]=profileFour(y,t,s),floor=floorFour(y).map(z=>mul(T,z)),free=base.map((z,i)=>sub(z,floor[i]));
 const powers=(b,e)=>[[one,zero,zero,zero],[zero,b,e,zero],[zero,zero,square(b),mul(2,mul(b,e))],[zero,zero,zero,mul(b,square(b))]],pb=powers(B0,zero),pp=powers(B1,B2),rr=mul(rate,rate),scales=[[one,neg(rate),rr,neg(mul(rate,rr))],[one,zero,zero,zero],[one,rate,zero,zero],[one,mul(2,rate),rr,zero]];
 const out=[];for(let d=0;d<=2;d++){const M=Math.min(order,3-d),ff=[],bb=[];for(let k=0;k<=M;k++){let u=zero,v=zero;for(let j=0;j<=k;j++){u=add(u,div(mul(free[d+j],pb[j][k]),factorial[j]));v=add(v,div(mul(bump[d+j],pp[j][k]),factorial[j]));}ff.push(u);bb.push(v);}
 const mult=bb.map((_,k)=>conv(scales[d+1],A,k));out[d]=ff.map((_,k)=>ad(k===0?floor[d]:zero,conv(scales[d],ff,k),conv(mult,bb,k)));}
 return out;
}
function accelerations(K,a,v,limit){
 const c=Array.from({length:limit+1},(_,k)=>neg(conv(K[0],a,k)));
 const cy=K[1].map((_,k)=>neg(add(conv(K[1],a,k),conv(K[0],v,k))));
 const cyy=K[2].map((_,k)=>neg(add3(conv(K[2],a,k),mul(2,conv(K[1],v,k)),conv(K[0],c,k))));
 return [c,cy,cyy];
}
function integrate(s,limit){
 const A=ampJet(s);A[0]=add(A[0],eps);const rim=rootMetric(sub(R(2,3),R("993993685275221","10000000000000000000")));
 let a=Array(limit+1).fill(zero),v=a.slice();a[0]=rim[0];v[0]=rim[1];
 const vb=[2n,5n,20n,100n],cb=[9n,35n,150n,750n];const da=vb.map(a=>mul(h,[-a*S,a*S])),dv=cb.map(a=>mul(h,[-a*S,a*S]));
 for(let i=0;i<n;i++){
  const y=R(72*i,100*n),r=R(72*(i+1),100*n),yc=[y[0],r[1]];
  const aw=a.map((z,j)=>add(z,da[j])),vw=v.map((z,j)=>add(z,dv[j])),kp=curvature(y,s,A,limit),kw=curvature(yc,s,A,limit);
  const [c,cy]=accelerations(kp,a,v,limit),[cw,dy,ddy]=accelerations(kw,aw,vw,limit);
  for(let j=0;j<=limit;j++)requireBound(absMax(vw[j])<vb[j]*S&&absMax(cw[j])<cb[j]*S,"jet exit "+i+" "+j);
  const aa=[],vv=[];
  for(let k=0;k<=limit;k++){
   aa[k]=add(a[k],mul(h,v[k]));vv[k]=v[k];
   if(k<=2){
    aa[k]=add3(aa[k],mul(h2,c[k]),mul(h3,dy[k]));
    vv[k]=add(vv[k],mul(h,c[k]));
    vv[k]=k<=1?add3(vv[k],mul(h2,cy[k]),mul(h3,ddy[k])):add(vv[k],mul(h2,dy[k]));
   }else{
    aa[k]=add(aa[k],mul(h2,cw[k]));vv[k]=add(vv[k],mul(h,cw[k]));
   }
  }
  a=aa;v=vv;
 }
 return a.map((_,k)=>add(conv(v,v,k),mul(T,conv(a,a,k))));
}

const anc=ampJet(mid)[0],center=integrate(mid,2),whole=integrate(span,3),term=energies(mid,s,[sub(anc,delta),add(anc,delta)],pointSteps),error=ad(mul([0n,absMax(center[1])],radius),mul([0n,absMax(center[2])],square(radius)),mul([0n,absMax(whole[3])],mul(square(radius),radius))),num=x=>x.map(z=>Number(z)/1e30);
return {s:sArg,mid:midArg,radius:radArg,pad:padArg,steps,pointSteps,nominal:num(anc),centerJet:center.map(num),third:num(whole[3]),error:num(error),end:term.map(num),clearance:Number((S-term[0][1]<term[1][0]-S?S-term[0][1]:term[1][0]-S)-error[1])/1e30};
}
const s=Number(process.argv[2]),first=Number(process.argv[3]??0),end=Number(process.argv[4]??64);
if(![-1,1].includes(s)||!Number.isInteger(first)||!Number.isInteger(end)||first<0||end>64||first>=end)throw Error("time-shooting.mjs SIGN [FIRST END]");
for(let i=first;i<end;i++){
 const row=timeFaceShooting(fixed,profileFour,floorFour,energies,s,String((2*i+1)/128),".0078125",".000001",1300,2500);
 if(!(row.clearance>0))throw Error("energy bracket "+s+" "+i);
 console.log(JSON.stringify({cell:i,...row}));
}
