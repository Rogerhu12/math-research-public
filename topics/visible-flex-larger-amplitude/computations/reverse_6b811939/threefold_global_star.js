'use strict';
const A=require('./threefold_interval_v2');
const {B,unit,zero,add,sub,mul,div,idiv,neg,frac,sqrt,out,min,max}=A;
const dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(v,b[i])),zero),vadd=(x,y)=>x.map((v,i)=>add(v,y[i])),sm=(a,v)=>v.map(x=>mul(a,x)),mid=a=>{let b=(a[0]+a[1])/2n;return [b,b];},rad=(z,x)=>max([x[0]-z[0],z[1]-x[1]]),sqnorm=v=>v.reduce((s,x)=>add(s,mul(x,x)),zero);
function trig(x){let sin=zero,cos=unit,u=unit;for(let j=1;j<=40;j++){u=idiv(mul(u,x),j);switch(j%4){case 0:cos=add(cos,u);break;case 1:sin=add(sin,u);break;case 2:cos=sub(cos,u);break;case 3:sin=sub(sin,u);break;}}
 const er=idiv(mul(u,x),41)[1];return [add(cos,[-er,er]),add(sin,[-er,er])];}
function build(N){
 const h=frac(1309,1250*N),list=[];for(let i=0;i<=N;i++){const [c,s]=trig(mul(frac(3*i),h)),cc=[c],ss=[s];for(let j=0;j<4;j++){cc[j+1]=idiv(mul(frac(-3),ss[j]),j+1);ss[j+1]=idiv(mul(frac(3),cc[j]),j+1);}list.push([cc,ss]);}
 return {h,list};}
function station(y,tab,N,acc){
 const [r,p,b,ur,uz,rho,z]=y,g=div(unit,sqrt(add(unit,mul(frac(19,50),mul(r,r))))),a=mul(b,r),rA=mul(r,a),rG=mul(r,g),rAg=mul(g,rA),ins=frac(8,5),step=tab.h,ds=frac(21,1000),C=frac(251,100),pMax=frac(11,10),rMax=frac(3,2);
 let F=[rho,zero,z].map(mid),D=[[ur,zero,uz],[zero,unit,zero],[neg(uz),zero,ur]].map(v=>v.map(mid)),eF=max([rad(rho,F[0]),rad(z,F[2])])*2n,eD=max([rad(ur,D[0][0]),rad(uz,D[0][2])])*3n;
 const frameErr=mul(frac(3*250000,120),[1,2,3,4,5].reduce(x=>mul(x,step),unit))[1],
 posErr=mul(frac(2*3*25000,2*120),[1,2,3,4,5].reduce(x=>mul(x,step),unit))[1];
 const L=add(ds,mul(rMax,step)),dN=mul(C,L),dT=add(mul(C,ds),mul(add(pMax,mul(rMax,C)),step)),center=[zero,zero,ins];
 for(let j=0;j<=N;j++){
  const Ft=F.map((v,i)=>sub(v,center[i])),dist=add(sqrt(sqnorm(Ft)),[0n,eF]),hxy=add(sqrt(sqnorm(F.slice(0,2))),[0n,eF]);
  // Unit F derivatives and C-curvature give the material-cell enlargement below.
  const radius=add(dist,L);acc.radius=max([acc.radius,radius[1]]);
  const dotFN=neg(dot(Ft,D[2])),hError=add([0n,eF],mul(dist,[0n,eD])),hMove=mul(radius,dN),support=sub(sub(dotFN,hError),hMove);
  acc.support=min([acc.support,support[0]]);
  const det=sub(mul(F[0],D[1][1]),mul(F[1],D[1][0])),w=sub(sub(det,add([0n,eF],mul(hxy,[0n,eD]))),add(L,mul(add(hxy,L),dT)));
  acc.azimuth=min([acc.azimuth,w[0]]);
  if(j===N)break;
  const [cc,ss]=tab.list[j],rn=cc.map((c,i)=>sub(i?zero:rG,mul(rA,c))),rm=ss.map(s=>neg(mul(rAg,s))),V=[D],X=[F];
  for(let n=0;n<4;n++){const u=[zero,zero,zero],t=[zero,zero,zero],nu=[zero,zero,zero];for(let i=0;i<3;i++){u[i]=mul(p,V[n][1][i]);t[i]=neg(mul(p,V[n][0][i]));for(let k=0;k<=n;k++){u[i]=add(u[i],mul(rm[k],V[n-k][2][i]));t[i]=add(t[i],mul(rn[k],V[n-k][2][i]));nu[i]=sub(nu[i],add(mul(rm[k],V[n-k][0][i]),mul(rn[k],V[n-k][1][i])));}}
   V.push([u,t,nu].map(v=>v.map(x=>idiv(x,n+1))));X.push(V[n][1].map(v=>idiv(mul(r,v),n+1)));}
  function pred(arr){let v=arr[4];for(let k=3;k>=0;k--)v=add(mul(v,step),arr[k]);return v;}
  const Zn=D.map((row,i)=>row.map((_,k)=>pred(V.map(a=>a[i][k])))),Xn=F.map((_,k)=>pred(X.map(a=>a[k]))),fm=Xn.map(mid),dm=Zn.map(row=>row.map(mid)),rd=max(Zn.flatMap((r,i)=>r.map((a,k)=>rad(a,dm[i][k])))),rf=max(Xn.map((a,i)=>rad(a,fm[i])));
  // Exact skew transport preserves Frobenius distances of any two initial frames.
  // Position additionally accumulates r*dq times that initial frame error.
  eF+=mul(mul(r,step),[0n,eD])[1]+2n*rf+posErr;
  eD+=3n*rd+frameErr;F=fm;D=dm;if(eD>frac(1,100)[0])throw Error('angular frame accumulated error');
 }
}
function verify(N=64){
 let last=null,count=0,tab=build(N),acc={radius:frac(69,40)[1],support:frac(1)[0],azimuth:frac(1)[0]};
 const c=A.bounds((s,y)=>{if(s<.10)return;if(last!==null&&s-last<.016&&s<2.959999)return;if(last===null&&s>.125||last!==null&&s-last>.0201)throw Error('radial interval uncovered');last=s;station(y,tab,N,acc);count++;},8,7);
 if(!c.cert||c.curvatureUpper>2.51||last<2.959999||acc.radius>=frac(1751,1000)[0]||acc.support<=frac(676,1000)[1]||acc.azimuth<=frac(35,1000)[1])throw Error('insufficient cap enclosure '+JSON.stringify([acc.radius,acc.support,acc.azimuth].map(v=>Number(v)/Number(B))));
 return {radialStations:count,angularIntervals:N,radiusUpper:Number(acc.radius)/Number(B),supportLower:Number(acc.support)/Number(B),azimuthDetLowerAwayFromPole:Number(acc.azimuth)/Number(B),center:[0,0,1.6],tau:.36};}
module.exports={verify};if(require.main===module)console.log(JSON.stringify(verify(+(process.argv[2]||64))));
