"use strict";
function verifyArc(){
 const SCALE=10n**40n;
 const floor=(a,b)=>{const z=a/b;return a<0n&&a%b?z-1n:z},ceil=(a,b)=>-floor(-a,b);
 class I{
  constructor(lo,hi=lo){this.lo=lo;this.hi=hi}
  add(y){y=Q(y);return new I(this.lo+y.lo,this.hi+y.hi)}
  neg(){return new I(-this.hi,-this.lo)}
  sub(y){return this.add(Q(y).neg())}
  mul(y){y=Q(y);const z=[this.lo*y.lo,this.lo*y.hi,this.hi*y.lo,this.hi*y.hi];
   return new I(floor(z.reduce((a,b)=>a<b?a:b),SCALE),ceil(z.reduce((a,b)=>a>b?a:b),SCALE))}
  div(y){y=Q(y);if(y.lo<=0n)throw Error("positive divisor required");
   const z=[this.lo*SCALE,this.hi*SCALE],ls=[],hs=[];
   for(const a of z)for(const b of [y.lo,y.hi]){ls.push(floor(a,b));hs.push(ceil(a,b))}
   return new I(ls.reduce((a,b)=>a<b?a:b),hs.reduce((a,b)=>a>b?a:b))}
  pow(n){let a=Q(1),b=this;for(;n;n>>=1,b=b.mul(b))if(n&1)a=a.mul(b);return a}
 }
 function Q(v){if(v instanceof I)return v;let s=String(v),sgn=1n;if(s[0]==="-"){sgn=-1n;s=s.slice(1)}
  const [a,b=""]=s.split(".");if(b.length>40||s.includes("e"))throw Error("literal precision");
  return new I(sgn*BigInt((a||"0")+b.padEnd(40,"0")))}
 function range(a,b){return new I(Q(a).lo,Q(b).hi)}
 function sqrt(x){x=Q(x);if(x.lo<0n)throw Error("negative root");
  function root(a){if(a===0n)return 0n;let z=1n<<BigInt((a.toString(2).length+1)>>1);
   for(;;){const y=(z+a/z)>>1n;if(y>=z)return z;z=y}}
  return new I(root(x.lo*SCALE),root(x.hi*SCALE)+1n)}
 const checked=[];
 function lt(x,y,msg){if(Q(x).hi>=Q(y).lo)throw Error(msg);checked.push(msg)}
 function trig(x,sine){x=Q(x);lt(x.pow(2),4,"trig argument below two");
  const xx=x.mul(x).neg();let term=sine?x:Q(1),sum=term;
  for(let j=1;j<=22;j++){term=term.mul(xx).div(sine?(2*j)*(2*j+1):(2*j-1)*(2*j));sum=sum.add(term)}
  // Lagrange remainder: 2^46/46! < 1e-40 (cos); sine is smaller.
  let fact=1n;for(let j=2n;j<=46n;j++)fact*=j;
  if((2n**46n)*SCALE>=fact)throw Error("trig remainder");
  return new I(sum.lo-1n,sum.hi+1n)
 }
 const sin=x=>trig(x,true),cos=x=>trig(x,false);
 function show(x){x=Q(x);const f=n=>{const sg=n<0n?"-":"";n=n<0n?-n:n;const s=n.toString().padStart(41,"0");return sg+s.slice(0,-40)+"."+s.slice(-40)};
  return [f(x.lo),f(x.hi)]}
 const PI=range("3.1415926535897932384626433832795028841971","3.1415926535897932384626433832795028841972"),
 U=PI.div(3),k=Q(".63"),u0=Q(".89"),A=range(".90295047326479",".90295047327581"),
 W=range(".05523651",".05523652"),N=512;
 function J(t){return t.pow(6).mul(Q(7).mul(t).sub(35).mul(t).add("67.5").mul(t).sub(60).mul(t).add(21))}
 function moment(w,which){
  w=Q(w);const amp=Q(1).sub(k).mul(U).div(U.sub(u0).sub(w.div(2)));
  const b1=w.mul(k.add(amp)),b2=w.mul(amp).mul("2.4609375"),
        b3=w.mul(amp).mul("39.375"),b4=w.mul(amp).mul("551.25");
  const four=b4.add(b1.mul(b3).mul(4)).add(b2.pow(2).mul(3)).add(b1.pow(2).mul(b2).mul(6)).add(b1.pow(4));
  lt(four,100,"transition fourth derivative below 100");
  function alpha(t){return k.mul(u0.add(w.mul(t))).add(amp.mul(w).mul(J(t)))}
  let sum=Q(0);for(let j=0;j<=N;j++){const v=alpha(Q(j).div(N)),z=which?U.sub(v):v;sum=sum.add(cos(z).mul(j===0||j===N?1:j%2?4:2))}
  const err=w.mul(100).div(180*N**4);
  const middle=w.mul(sum).div(3*N),mid=new I(middle.lo-err.hi,middle.hi+err.hi);
  const ph=alpha(Q(1));
  const initial=which?sin(U).sub(sin(U.sub(k.mul(u0)))).div(k):sin(k.mul(u0)).div(k);
  const tail=which?sin(U.sub(ph)).div(k.add(amp)):sin(U).sub(sin(ph)).div(k.add(amp));
  return {value:initial.add(mid).add(tail).div(sin(U)),amp,error:err}
 }
 const lower=moment(".05523651",true),upper=moment(".05523652",true),bb=moment(W,false);
 lt(A,lower.value,"M(wlo) exceeds exact A*");lt(upper.value,A,"M(whi) below exact A*");
 lt(k.add(bb.amp),"3.620163","true material curvature maximum");
 lt(".27623",Q(1).div(k.add(bb.amp)),"true curvature radius minimum");
 lt(".90295",A,"low-axis radius");lt(".90295",bb.value,"high-axis radius");
 const e=Q(".0001"),s=Q(".4"),f=Q(1).add(e.mul(s.pow(4))),p=e.mul(4).mul(s.pow(3)),
       muFactor=sqrt(e.mul(12));
 const T=muFactor.mul(s.pow(2)).div(sqrt(k.pow(2).sub(p.pow(2))).mul(2));
 // arcsin(.189) < .190143692837 through its positive binomial series.
 const xx=Q(".189");let term=xx,asin=xx;
 for(let n=1;n<=14;n++){term=term.mul(xx.pow(2)).mul((2*n-1)**2).div(2*n*(2*n+1));asin=asin.add(term)}
 const next=term.mul(xx.pow(2)).mul(29**2).div(30*31),tail=next.div(Q(1).sub(xx.pow(2)));
 asin=new I(asin.lo,asin.hi+tail.hi);
 const foot=Q(".575").add(asin.div(k)), margin=u0.sub(T).sub(foot);
 lt(foot,".877","whole rigid opening lies in exact gate");lt(".00878",margin,"finite propagation reserve");
 lt(T,".004399","characteristic displacement");
 const q0=Q(".575").add(T),xxAvail=sin(k.mul(u0.sub(q0))).div(k);
 lt(".30762",xxAvail,"R341 entire physical shoulder width");
 const oldMax=U.div(sin(U).mul(cos(PI.div(6))));
 const support=A.mul(cos(PI.div(6)));
 lt(oldMax,"1.397","old full mother size bound");lt(".7819",support,"bare support");
 const centralW=support.sub(Q(".020985").mul(2)).sub(Q("1.397").mul(".25")).div(sqrt(Q(1).add(Q(".404").pow(2))));
 lt(".36",centralW,"complete central formal W support");
 lt(Q("1.41725").pow(2).add(Q(".4").pow(2)),Q("1.8795").pow(2),"complete central radius budget");
 lt(Q("2.194").add("1.41725").pow(2).add(Q(".633").pow(2)),Q("3.759").pow(2),"complete central mixed budget");
 const ratio=(a,b)=>Q(a).div(b);
 lt(".22137",ratio(".83213","3.759"),"conditional strong held ratio");
 lt(".06480",ratio(Q("4.24617").sub("3.759"),Q("3.759").mul(2)),"conditional strong Euclidean ratio");
 lt(".03059",ratio(".115","3.759"),"conditional whole thickness ratio");
 return {scaleDigits:40,simpsonPanels:N,distinctChecks:[...new Set(checked)].filter(s=>s!=="trig argument below two"),
  M_low:show(lower.value),M_high:show(upper.value),A:show(A),w:show(W),amplitude:show(bb.amp),highRadius:show(bb.value),
  charTravel:show(T),wholeFootprint:show(foot),propagationReserve:show(margin),availableShoulder:show(xxAvail),
  bareSupport:show(support),centralW:show(centralW),bareRadiusUpper:show(oldMax),quadratureError:show(lower.error)}
}
if(typeof module!=="undefined")module.exports={verifyArc};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(verifyArc(),null,2));
