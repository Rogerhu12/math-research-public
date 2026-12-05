import {fixed,profileFour,energies} from "./2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const {S,interval:I,rational:R,add,sub,mul,div,square,neg,absMax,rootMetric,requireBound}=fixed;
const args=process.argv.slice(2),isFace=args[0]==="face";
const polynomials=[["2.9944369910720","-0.0073291402461","0.0000394341575","-0.0000001378014"],["3.5137696354885","-0.0081948516837","0.0000397489789","-0.0000001853009"]];
const [tArg,midArg,width,pad,nArg]=isFace?args.slice(1):["0","0",args[0]??".125",args[1]??".000005",args[2]??"3000"];
const coeff=isFace?polynomials[Number(tArg)]:["2.9944369911",args[3]??"-.00732914251",args[4]??".00003943556","0"];
if(!coeff)throw Error("Use face 0|1 MIDPOINT HALFWIDTH AMP-RADIUS STEPS");
const [a0Arg,a1Arg,a2Arg,a3Arg]=coeff,t=I(tArg),mid=I(midArg);
const n=Number(nArg),radius=I(width),delta=I(pad),a0=I(a0Arg),a1=I(a1Arg),a2=I(a2Arg),a3=I(a3Arg);
if(!(Number.isSafeInteger(n)&&n>=1&&radius[0]>0n&&radius[1]<=S&&delta[0]>0n))throw Error("Bad radius/step");
const zero=I(0),one=I(1),T=I(".025"),rate=I("-.005"),eps=[-delta[1],delta[1]],span=add(mid,[-radius[1],radius[1]]);
const fact=[one,rate,div(square(rate),2),div(mul(square(rate),rate),6)];
const h=R(72,100*n),h2=div(square(h),2),h3=div(mul(square(h),h),6),add3=(a,b,c)=>add(add(a,b),c);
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
 const A=ampJet(s),rim=rootMetric(sub(R(2,3),R("993993685275221","10000000000000000000")));
 let a=Array(limit+1).fill(zero),v=a.slice();a[0]=rim[0];v[0]=rim[1];
 const da=mul(h,[-2n*S,2n*S]),dv=mul(h,[-16n*S,16n*S]);
 for(let i=0;i<n;i++){
  const y=R(72*i,100*n),r=R(72*(i+1),100*n),yc=[y[0],r[1]];
  const aw=a.map(z=>add(z,da)),vw=v.map(z=>add(z,dv)),kp=curvature(y,s,A,limit),kw=curvature(yc,s,A,limit);
  const [c,cy]=accelerations(kp,a,v,limit),[cw,dy,ddy]=accelerations(kw,aw,vw,limit);
  for(let j=0;j<=limit;j++)requireBound(absMax(vw[j])<2n*S&&absMax(cw[j])<16n*S,"jet exit "+i+" "+j);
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
const anc=nominal(mid),center=integrate(mid,2),whole=integrate(span,3),term=energies(t,mid,[sub(anc,delta),add(anc,delta)],isFace?3000:12000);
const nums=a=>a.map(j=>Number(j)/1e30);
const error=add3(mul([0n,absMax(center[1])],radius),mul([0n,absMax(center[2])],square(radius)),mul([0n,absMax(whole[3])],mul(square(radius),radius)));
console.log(JSON.stringify({t:tArg,centerParameter:midArg,width,pad,polynomial:coeff,n,centerJet:center.map(nums),third:nums(whole[3]),error:nums(error),end:term.map(nums)}));
requireBound(term[0][1]+error[1]<S&&term[1][0]-error[1]>S,"parameter energy bracket");

