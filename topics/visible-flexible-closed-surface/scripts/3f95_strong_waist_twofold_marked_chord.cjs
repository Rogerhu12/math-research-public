"use strict";
// Upper material marks of the true two-harmonic developed annulus.
// All interval endpoints are signed integers at scale 10^26.
const PARENT_SHA="54e992edb1a4e8e3415cdc33cf9c87ea5ac7e713b1995c720c45f7dfdfba79c5";
function kernel(source){
  const end=source.indexOf("function run(n=4096)");
  if(end<1)throw Error("Unexpected directed arithmetic source");
  return Function(source.slice(0,end)+"\nreturn {S,q,add,sub,times,over,sqrt,unit,sine,atanInv};")();
}
function run(n,K){
  if(!Number.isSafeInteger(n)||n%12||n<1536||n>98304)throw Error("panel count");
  const {S,q,add,sub,times,over,sqrt,sine,atanInv}=K;
  const pi=sub(times(q(16),atanInv(5)),times(q(4),atanInv(239)));
  const p2=times(q(2),pi),one=q(1),zero=q(0),R=q(51,50),r=q(101,100);
  const hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
  const neg=a=>[-a[1],-a[0]];
  const abs=a=>a[0]>=0n?a:a[1]<=0n?neg(a):[0n,(-a[0]>a[1]?-a[0]:a[1])];
  const sq=a=>times(abs(a),abs(a));
  const div=(a,b)=>times(a,over(one,b));
  const wide=(a,v)=>[a[0]-v[1],a[1]+v[1]];
  const scaled=(a,c)=>a.map(x=>times(x,c));
  const plus=(a,b)=>a.map((x,i)=>add(x,b[i]));
  const cross=(a,b)=>[0,1,2].map(i=>sub(times(a[(i+1)%3],b[(i+2)%3]),times(a[(i+2)%3],b[(i+1)%3])));
  const phase=[zero,times(pi,q(2,3)),times(pi,q(5,3)),times(pi,q(1,3))];
  const edge=Array.from({length:n/2+1},(_,j)=>sine(times(pi,q(j,n))));
  function trig(index){
    let j=(index%(2*n)+2*n)%(2*n);const sign=j>=n?-1:1;
    j%=n;if(j>n/2)j=n-j;
    return sign>0?edge[j]:neg(edge[j]);
  }
  const signedSin=x=>x<0n?neg(sine([-x,-x])):sine([x,x]);
  function smallSin(x){return [signedSin(x[0])[0],signedSin(x[1])[1]];}
  const limit=v=>[v[0]<-S?-S:v[0],v[1]>S?S:v[1]];
  function cell(j,m,cos){
    return limit(wide(trig(m*(2*j+1)+(cos?n/2:0)),times(pi,q(m,n))));
  }
  const integrate=times(p2,q(1,n));
  const strip=q(7,20);
  function arctan(x){
    if(abs(x)[1]>strip[1])throw Error("arctangent branch");
    const t=sq(x);let y=q(1,25);
    for(let i=11;i>=0;i--)y=add(q(i%2?-1:1,2*i+1),times(t,y));
    let pow=x;for(let i=0;i<13;i++)pow=times(pow,t);
    return wide(times(x,y),over(abs(pow),q(27)));
  }
  function data(j){
    const sx=cell(j,1,false),cx=cell(j,1,true),s2=cell(j,2,false),c2=cell(j,2,true);
    const s6=cell(j,6,false),c6=cell(j,6,true);
    const l=add(times(q(3,10),s2),times(q(3,400),s6));
    const d=add(times(q(3,5),c2),times(q(9,200),c6));
    const dd=neg(add(times(q(6,5),s2),times(q(27,100),s6)));
    const h=smallSin(l),c=sqrt(sub(one,sq(h))),speed=sqrt(add(sq(c),sq(d)));
    const T=[neg(times(c,sx)),times(c,cx),h];
    return {speed,T,c,h,d,dd,sx,cx};
  }
  // Width stays modest by using the positive quarter's full symmetry in
  // the exact material speed. Values below remain ordinary intervals.
  let sum=zero;
  for(let j=0;j<n/4;j++)sum=add(sum,data(j).speed);
  const k=over(sum,q(n/4)),lambda=sqrt(sub(sq(k),one));
  let a=zero,P=[zero,zero,zero];const points=phase.map(()=>null),counts=phase.map(()=>0);
  for(let j=0;j<n;j++){
    const {speed,T,c,h,d,dd,sx,cx}=data(j);
    const da=div(times(integrate,speed),k),step=scaled(T,times(R,da));
    const ai=hull(a,add(a,da));
    const U=add(times(add(sq(c),times(q(2),sq(d))),h),times(c,dd));
    const beta=neg(div(times(k,U),times(times(sq(speed),speed),lambda)));
    const D=sub(sq(r),sq(R)),v=div(D,add(R,sqrt(add(sq(R),times(add(one,sq(beta)),D)))));
    const polar=add(ai,arctan(div(neg(times(v,beta)),add(R,v))));
    for(let p=0;p<phase.length;p++){
      if(![phase[p],add(phase[p],p2),sub(phase[p],p2)].some(y=>y[0]<=polar[1]&&polar[0]<=y[1]))continue;
      const dh=times(d,h);
      const N=scaled([add(neg(times(c,cx)),times(dh,sx)),sub(neg(times(c,sx)),times(dh,cx)),times(d,c)],over(one,speed));
      const e=scaled(plus(scaled(N,q(-1)),scaled(cross(T,N),lambda)),over(one,k));
      const move=scaled(plus(e,scaled(T,neg(beta))),v);
      const X=plus(P.map((x,i)=>hull(x,add(x,step[i]))),move);
      points[p]=points[p]?points[p].map((x,i)=>hull(x,X[i])):X;counts[p]++;
    }
    a=add(a,da);P=plus(P,step);
  }
  if(points.some(x=>x===null))throw Error("missed true material point");
  function chord(a,b){return sqrt(a.map((x,i)=>sq(sub(x,b[i]))).reduce(add,zero));}
  const d0=chord(points[0],points[1]),d1=chord(points[2],points[3]),gap=sub(d0,d1);
  return {scale:String(S),panels:n,candidates:counts,chords:[d0,d1].map(x=>x.map(String)),
          signed_gap:gap.map(String),strict_lower_ok:gap[0]>0n};
}
if(typeof module!=="undefined")module.exports={run,kernel,PARENT_SHA};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const s=fs.readFileSync(path.join(__dirname,"3f95_strong_waist_twofold_material_orbit.cjs"),"utf8");
  if(crypto.createHash("sha256").update(s).digest("hex")!==PARENT_SHA)throw Error("Changed arithmetic");
  const o=run(Number(process.argv[2]||24576),kernel(s));console.log(JSON.stringify(o));
  if(!o.strict_lower_ok)process.exitCode=1;
}
