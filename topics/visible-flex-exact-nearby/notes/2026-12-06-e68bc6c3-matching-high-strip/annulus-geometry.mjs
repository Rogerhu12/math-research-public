import fs from "node:fs";
import {shiftedCurvatureBounds} from "./shifted-curvature.mjs";
import {fixed,profileFour,energies} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {library} from "./metric-library.mjs";
const [mArg,hArg,out,coordinate="translated",reuse]=process.argv.slice(2);
if(mArg!=="-.03125"||hArg!==".03125"||coordinate!=="translated"||reuse)throw Error("narrow shooting strip");
if(!out)throw Error("annulus-geometry.mjs CENTER HALFWIDTH OUT");
const m=Number(mArg),h=Number(hArg),knots=[m-h,m,m+h];
if(knots[0]<-.125||knots[2]>.125||!(h>0))throw Error("root family range");
if(!["fixed","translated"].includes(coordinate))throw Error("coordinate");
const cached=reuse?JSON.parse(fs.readFileSync(reuse)):null;
if(cached&&String(cached.knots)!==String(knots))throw Error("metric table anchors");
const tables=cached?cached.tables:knots.map(s=>library(s,30000).buildTable());
function err(){
const {S,interval:I,rational:R,add,sub,mul,div,square,neg,absMax,rootMetric,requireBound}=fixed;
const args=["face","1",mArg,hArg,".0000000015","5000"],isFace=args[0]==="face";
const polynomials=[["2.9944369910720","-0.0073291402461","0.0000394341575","-0.0000001378014"],["3.5137696354885","-0.0081948516837","0.0000397489789","-0.0000001853009"]];
const [tArg,midArg,width,pad,nArg]=isFace?args.slice(1):["0","0",args[0]??".125",args[1]??".000005",args[2]??"3000"];
const coeff=isFace?polynomials[Number(tArg)]:["2.9944369911",args[3]??"-.00732914251",args[4]??".00003943556","0"];
if(!coeff)throw Error("Use face 0|1 MIDPOINT HALFWIDTH AMP-RADIUS STEPS");
const [a0Arg,a1Arg,a2Arg,a3Arg]=coeff,t=I(tArg),mid=I(midArg);
const n=Number(nArg),radius=I(width),delta=I(pad),a0=I(a0Arg),a1=I(a1Arg),a2=I(a2Arg),a3=I(a3Arg);
if(!(Number.isSafeInteger(n)&&n>=1&&radius[0]>0n&&radius[1]<=S&&delta[0]>0n))throw Error("Bad radius/step");
const zero=I(0),one=I(1),T=I(".025"),rate=I("-.005"),eps=[-delta[1],delta[1]],span=add(mid,[-radius[1],radius[1]]);
const fact=[one,rate,div(square(rate),2),div(mul(square(rate),rate),6)];
const h=R(1,n),h2=div(square(h),2),h3=div(mul(square(h),h),6),add3=(a,b,c)=>add(add(a,b),c);
function nominal(s){return add(a0,mul(s,add(a1,mul(s,add(a2,mul(s,a3))))));}
function ampJet(s){return [add(nominal(s),eps),add(a1,mul(s,add(mul(2,a2),mul(3,mul(s,a3))))),add(a2,mul(3,mul(s,a3))),a3];}
function curvature(y,s,A,order){
 const [base,bump]=profileFour(y,t,s),jets=[];
 for(let d=0;d<=2;d++){
  jets[d]=[];for(let k=0;k<=Math.min(order,3-d);k++){
   let out=k===0?base[d]:zero;
   for(let j=0;j<=k;j++)out=add(out,mul(A[k-j],mul(fact[j],bump[j+d])));
   jets[d][k]=out;
  }
 }
 return jets;
}
function conv(f,g,k){let v=zero;for(let j=0;j<=k;j++)v=add(v,mul(f[j],g[k-j]));return v;}
function accelerations(K,a,v,limit){
 const c=Array.from({length:limit+1},(_,k)=>neg(conv(K[0],a,k)));
 const cy=K[1].map((_,k)=>neg(add(conv(K[1],a,k),conv(K[0],v,k))));
 const cyy=K[2].map((_,k)=>neg(add3(conv(K[2],a,k),mul(2,conv(K[1],v,k)),conv(K[0],c,k))));
 return [c,cy,cyy];
}
function integrate(s,limit){
 const errors=[];
 const A=ampJet(s),rim=rootMetric(sub(R(2,3),R("993993685275221","10000000000000000000")));
 let a=Array(limit+1).fill(zero),v=a.slice();a[0]=rim[0];v[0]=rim[1];
 const da=mul(h,[-2n*S,2n*S]),dv=mul(h,[-16n*S,16n*S]);
 for(let i=0;i<Math.ceil(n*1.50);i++){
  const y=R(i,n),r=R(i+1,n),yc=[y[0],r[1]];
  const vw=v.map(z=>add(z,dv)),aw=a.map((z,k)=>add(z,mul([0n,h[1]],vw[k]))),kp=curvature(y,s,A,limit),kw=curvature(yc,s,A,limit);
  const [c,cy]=accelerations(kp,a,v,limit),[cw,dy,ddy]=accelerations(kw,aw,vw,limit);
  for(let j=0;j<=limit;j++)requireBound(absMax(vw[j])<2n*S&&absMax(cw[j])<16n*S,"jet exit "+i+" "+j);
  if(limit===3){
   const om=I("6.1"),c=add(I(".0573"),mul(I(".005"),s)),z=mul(om,sub(yc,c)),jet=profileFour(yc,t,s)[1];
   let cap=63733;if(z[1]<I("-.051")[0]||z[0]>I("3.193")[1])cap=0;
   else if(z[0]>I(".051")[1]&&z[1]<I("3.09")[0])cap=1;
   const g4=mul(cap,square(square(om)))[1],
    kp3=add(add(mul(A[3],jet[1]),mul(A[2],mul(fact[1],jet[2]))),add(mul(A[1],mul(fact[2],jet[3])),mul(A[0],mul(fact[3],[-g4,g4]))));
   let bounds=[absMax(aw[3]),absMax(vw[3]),absMax(kw[0][3]),absMax(kp3)];
   if(coordinate==="translated"){
    const sh=I(".005"),half=div(square(sh),2),sixth=div(mul(square(sh),sh),6);
    const sa=add(add(aw[3],mul(sh,vw[2])),add(mul(half,cw[1]),mul(sixth,dy[0])));
    const sv=add(add(vw[3],mul(sh,cw[2])),add(mul(half,dy[1]),mul(sixth,ddy[0])));
    // K,K_y entries are used only beyond the leading pulse by the translated checker.
    const curvatureBounds=shiftedCurvatureBounds(fixed,profileFour,yc,s,A,radius);
    bounds=[absMax(sa),absMax(sv),...curvatureBounds];
   }
   errors.push(bounds.map(v=>Number(v)/1e30*(1+1e-12)+1e-15));}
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
 return errors;
}

return integrate(span,3);
}
const errors=err();
fs.writeFileSync(out,JSON.stringify({knots,coordinate,grid:5000,errors,tables},(_k,v)=>typeof v==="bigint"?v.toString():v));
console.log("annulus geometry",knots,errors.length,errors.reduce((a,b)=>a.map((z,i)=>Math.max(z,b[i])),[0,0,0,0]));

