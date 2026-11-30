"use strict";
// These two reductions evaluate the literal R414 controls with their original interval operations.
// The first varies the actual density. The second sets amplitude zero, as in the material shear generator.
function energyBounds()  {
 const minTarget=sub(excess,iv(q(8).times(q(9,10000)).times(q(9,10000)).over(q(2).times(th2))));
 const Lcap=iv(q(7,5)),kcap=mul(iv(theta),Lcap),den=pt(1+Math.sqrt(1-kcap[1]*kcap[1])-1e-12);
 const amin=mul(minTarget,den)[0],sinc2=square(iv(Q.minus(th2.over(q(6)))))[0];
 const delta=1/Math.sqrt(1-kcap[1]*kcap[1])-1+1e-12;
 let globalSlope=Infinity,Dmax=0,worst=null;
 function multi(a,b,tab){let v=zero;for(let n=0;n<10;n++){const [i,j]=pairs[n],prod=i===j?mul(a[i],b[i]):add(mul(a[i],b[j]),mul(a[j],b[i]));v=add(v,mul(tab.gram[n],prod));}return v;}
 function split(a){const v=div(add(a[0],a[1]),pt(2)),w=div(add(a[1],a[2]),pt(2)),m=div(add(v,w),pt(2));return [[a[0],v,m],[m,w,a[2]]];}
 for(let k=0;k<anchors;k++){const p=Array.from({length:3},()=>[zero,zero,zero]);
  for(let j=0;j<2;j++)for(let i=0;i<side[j].n;i++){const tab=side[j].tab[i];
   const vec=(t,b)=>{const z=anchorsData[k+t].LR[b][j];return [pt(z.C[i]),pt(z.C[i+1]-z.C[i]),iv(eps),z.corr];};
   const lo=[vec(0,0),vec(1,0)],dv=[0,1].map(t=>vec(t,1).map((v,h)=>sub(v,lo[t][h])));
   for(const [n,A,B] of [[0,lo,lo],[1,lo,dv],[2,dv,dv]]){
    p[n][0]=add(p[n][0],multi(A[0],B[0],tab));p[n][2]=add(p[n][2],multi(A[1],B[1],tab));
    p[n][1]=add(p[n][1],div(add(multi(A[0],B[1],tab),multi(A[1],B[0],tab)),pt(2)));
   }}
  function charge(qs,depth,j){if(depth){const z=qs.map(split);return [0,1].forEach(a=>charge(z.map(p=>p[a]),depth-1,2*j+a));}
   const [cc,bb,dd]=qs.map(v=>[Math.min(...v.map(z=>z[0])),Math.max(...v.map(z=>z[1]))]);
   const disc=add(square(bb),mul(dd,sub(pt(amin),cc)))[0];
   if(!(disc>0&&dd[0]>0))throw Error("slope discriminant "+[k,j,disc,dd]);
   const normErr=delta*Math.sqrt(2*exUpper*dd[1]/sinc2)+1e-12;
   const lower=sinc2*(Math.sqrt(disc)-1e-12)-normErr-1e-12;Dmax=Math.max(Dmax,dd[1]);
   if(lower<globalSlope){globalSlope=lower;worst=[k,j,cc,bb,dd,disc,normErr];}
  }charge(p,3,0);
 }
 if(!(globalSlope>.2))throw Error("true implicit slope "+globalSlope);
 return {globalSlope,Dmax,worst,controlsSHA,subpanels};
 }

function referencePrimitiveBounds() {
 const mats=(a,b,t)=>{let z=zero;for(let n=0;n<10;n++){const [i,j]=pairs[n];z=add(z,mul(t.gram[n],i===j?mul(a[i],b[i]):add(mul(a[i],b[j]),mul(a[j],b[i]))));}return z;};
 const Z0=q(8).times(S2).times(m2).over(q(2)),E=iv(Z0),uS=iv(q(438,1000000).over(q(5387,1000).times(th2))),w=iv(q(97,10000)),beta=iv(S2.times(m2).over(q(2).times(B)));
 let maxP=0,maxSq=0,maxZ=0,maxDD=0,maxFull=0,maxMoment=0;
 const all=side[0].tab.map((t,i)=>[0,i,t]).reverse().concat(side[1].tab.map((t,i)=>[1,i,t]));
 function vec(k,r,j,i){const t=anchorsData[k].LR[r][j];return [pt(t.C[i]),pt(t.C[i+1]-t.C[i]),iv(eps),t.corr];}
 const interp=(a,b,s)=>add(a,mul(s,sub(b,a)));
 const aff=(a,v)=>v.reduce((b,z,i)=>add(b,mul(a[i],z)),zero);
 function betacell(y){const r=div(add(y,pt(4)),pt(8)),x=mul(pt(20),r),v=mul(pt(20),sub(one,r));
 const H=s=>{const f=Math.max(0,Math.min(1,s));return 20/19*f**3*(10+f*(-15+6*f));};
 return [Math.max(0,H(Math.min(x[0],v[0]))-1e-12),Math.min(20/19+1e-12,H(Math.min(x[1],v[1]))+1e-12)];}
 for(let k=0;k<anchors;k++){
 const coef=all.map(([j,i,t])=>{const ll=[vec(k,0,j,i),vec(k+1,0,j,i)],dd=[0,1].map(n=>vec(k+n,1,j,i).map((v,h)=>sub(v,ll[n][h])));return {ll,dd,t,j};});
 const p=Array.from({length:3},()=>[zero,zero,zero]);for(const {ll,dd,t} of coef){for(const [n,A,B] of [[0,ll,ll],[1,ll,dd],[2,dd,dd]]){
 p[n][0]=add(p[n][0],mats(A[0],B[0],t));p[n][2]=add(p[n][2],mats(A[1],B[1],t));p[n][1]=add(p[n][1],div(add(mats(A[0],B[1],t),mats(A[1],B[0],t)),pt(2)));
 }}
 const split=(a)=>{const v=div(add(a[0],a[1]),pt(2)),w=div(add(a[1],a[2]),pt(2)),m=div(add(v,w),pt(2));return [[a[0],v,m],[m,w,a[2]]];};
 function visit(qs,depth,j){if(depth){const s=qs.map(split);for(let a=0;a<2;a++)visit(s.map(t=>t[a]),depth-1,j*2+a);return;}
 const divs=32,tim=[j/divs,(j+1)/divs];
 const [cc,bb,dd]=qs.map(q=>[Math.min(...q.map(x=>x[0])),Math.max(...q.map(x=>x[1]))]),ec=sub(mul(pt(2),E),cc),disc=add(square(bb),mul(dd,ec));
 const rt=[Math.sqrt(disc[0])-1e-12,Math.sqrt(disc[1])+1e-12],raw=div(ec,add(bb,rt)),tau=[Math.max(0,raw[0]),Math.min(1,raw[1])];
 if(!(tau[0]<=tau[1]&&tau[0]>=0&&tau[1]<=1))throw Error("amplitude-zero moment root");
 let Y=zero,Z=zero,avg=zero,s2=zero,max=0,y=pt(-4),zc=0;const spans=[];
 for(const {ll,dd,t,j:k} of coef){const co=ll[0].map((v,n)=>add(interp(v,ll[1][n],tim),mul(tau,interp(dd[0][n],dd[1][n],tim))));
 for(let h=0;h<t.micro.length;h++){const m=t.micro[k?h:t.micro.length-h-1],val=aff(co,m.v),dZ=mul(w,mul(m.h,val)),dY=mul(mul(w,m.h),sub(mul(beta,m.qp),mul(pt(.5),square(val)))),
 zh=add(Z,[Math.min(0,dZ[0]),Math.max(0,dZ[1])]),yh=add(Y,[Math.min(0,dY[0]),Math.max(0,dY[1])]),M=add(mul(pt(2),yh),mul(zh,val));
 const err=absolute(M)*(absolute(M)/uS[0])**8/8+1e-12,S=add(M,[-err,err]),yy=add(y,[0,m.h[1]]);
 maxMoment=Math.max(maxMoment,absolute(sub(zh,mul(w,mul(yy,val)))));spans.push([S,betacell(yy),m.h]);avg=add(avg,div(mul(m.h,S),pt(8)));zc=Math.max(zc,absolute(zh));
 Z=add(Z,dZ);Y=add(Y,dY);y=add(y,m.h);}}
 let P=zero;for(const [sp,bt,h] of spans){const v=sub(sp,mul(avg,bt)),inc=mul(mul(w,h),v);s2=add(s2,mul(h,square(v)));max=Math.max(max,absolute(v));maxFull=Math.max(maxFull,absolute(add(P,[Math.min(inc[0],0),Math.max(inc[1],0)])));P=add(P,inc);}
 maxP=Math.max(maxP,max);maxSq=Math.max(maxSq,s2[1]);maxZ=Math.max(maxZ,zc);
 maxDD=Math.max(maxDD,2*beta[1]+zc*2.16/.0097+absolute(avg)*20*20/19*1.875/(8*.0097)+1e-10);
 }visit(p,5,0);
 }
 return {maxP,maxSq,maxZ,maxDD,maxMoment,maxPrimitive:maxFull,controlsSHA,subpanels};
}

function replaceOne(text,from,to){
 if(text.split(from).length!==2)throw Error("upstream R414 basis changed: "+from);
 return text.replace(from,to);
}
function energySource(base,whole){
 const source=whole.build(base);
 return replaceOne(source," const thetaHi=",energyBounds.toString().slice(energyBounds.toString().indexOf("{"))+"\n const thetaHi=");
}
function referenceSource(base){
 let f=base;
 for(const [a,b] of [
 ["let maxB=0;let bumpSlope","let maxB=0;const micro=[];let bumpSlope"],
 ["lam=add(one,mul(allB,qp))","lam=one"],
 ["mass=mul(hi,lam);maxB=","mass=mul(hi,lam);micro.push({v,h:hi,qp});maxB="],
 ["tab.push({length:iv(len)","tab.push({micro,length:iv(len)"],
 ["const bmass=[iv(q(8,15))[0],iv(q(8,15).times(Q.plus(bHi)))[1]]","const bmass=iv(q(8,15))"]
 ])f=replaceOne(f,a,b);
 return replaceOne(f," const sincLower=",referencePrimitiveBounds.toString().slice(referencePrimitiveBounds.toString().indexOf("{"))+"\n const sincLower=");
}
function run(which){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(name,sha)=>{
 const s=fs.readFileSync(path.join(__dirname,name),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==sha)throw Error("R414 source "+name);return s;};
 const base=read("3f95_r262_unequal_cooriented_marked_strip.cjs","f1e54bce173d9ff8dab56cef066aa64be8e0d9075c2f459bc2bf40549eaac710"),
 whole=read("3f95_r262_unequal_whole_taper_exact_transverse.cjs","d91d41e9ca38e64547ef75a694c483a3d32be0c9f4ace6b1ee9996d5820db923");
 if(which!=="energy"&&which!=="reference")throw Error("expected energy or reference");
 const f=which==="energy"?energySource(base,Function("module","require",whole+"\nreturn {build};")({},undefined)):referenceSource(base);
 return Function("module","require","__dirname",f+"\nreturn run;")({},require,__dirname)(which==="energy"?96:24);
}
if(typeof module!=="undefined")module.exports={energySource,referenceSource,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(process.argv[2])));
