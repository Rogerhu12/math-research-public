/* Directed scalar continuation budget for an exact constant-mu R327 extension.
   Each interval is [integer,integer] in units of 2^-90. All arithmetic below
   encloses the exact rational operation. The square root uses integer division.
*/
"use strict";
function calculate(n=4096) {
  const S=1n<<90n;
  const fd=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y);
  const cd=(x,y)=>-fd(-x,y);
  const min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
  const frac=(a,b=1)=>[fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b))];
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
  const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
  function mul(a,b) {
    const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    return [fd(p.reduce(min),S),cd(p.reduce(max),S)];
  }
  function div(a,b) {
    if(b[0]<=0n)throw Error("Positive divisor required");
    return mul(a,[fd(S*S,b[1]),cd(S*S,b[0])]);
  }
  function rootInt(x) {
    if(x<0n)throw Error("Negative square root");
    if(!x)return 0n;
    let r=1n<<BigInt((x.toString(2).length+1)>>1);
    for(;;){const y=(r+x/r)>>1n;if(y>=r)return r;r=y;}
  }
  const sqrt=a=>[rootInt(a[0]*S),rootInt(a[1]*S)+1n];
  const sq=a=>mul(a,a),N=frac(n),one=frac(1),zero=frac(0);
  const x0=frac(11,100),Y=frac(31,100),k=frac(617,1000),k2=sq(k);
  function quartic(x) {
    const z=sq(x),F=add(one,mul(frac(10),sq(z))),p=mul(frac(40),mul(z,x));
    return {F,p,mu:sqrt(div(mul(frac(120),z),F))};
  }
  const v=quartic(x0),mu=v.mu,mu2=sq(mu),dx=div(x0,N),dy=div(Y,N);
  const density=(m,p)=>div(m,sqrt(sub(k2,sq(p))));
  let old=zero,coast=zero;
  for(let i=0;i<n;i++){
    const a=quartic(mul(frac(i),dx)),b=quartic(mul(frac(i+1),dx));
    // mu and p are increasing for this original quartic on [0,.11].
    old=add(old,mul(dx,[density(a.mu,a.p)[0],density(b.mu,b.p)[1]]));
  }
  const t=mul(mu,dy);
  if(t[1]*1000n>S)throw Error("Exponential tail argument too large");
  const t2=sq(t);let ch=one,sh=t,c=one,s=t;
  for(let j=1;j<=5;j++){
    c=div(mul(c,t2),frac((2*j)*(2*j-1))); ch=add(ch,c);
    s=div(mul(s,t2),frac((2*j+1)*(2*j))); sh=add(sh,s);
  }
  // t<=.001. The omitted positive terms total less than
  // 2*.001^12/12! < 2^-90 for cosh, and less for sinh.
  ch=[ch[0],ch[1]+1n];sh=[sh[0],sh[1]+1n];
  let F=v.F,p=v.p;
  for(let i=0;i<n;i++){
    const nextF=add(mul(F,ch),mul(div(p,mu),sh));
    const nextP=add(mul(p,ch),mul(mul(mu,F),sh));
    coast=add(coast,mul(dy,[density(mu,p)[0],density(mu,nextP)[1]]));
    F=nextF; p=nextP;
  }
  const amin=frac(61699,100000);
  const curv=div(mul(mu2,F),sqrt(sub(sq(amin),sq(p))));
  const sum=add(old,coast),M=div(F,sqrt(sub(sq(amin),sq(p))));
  function display(a){const D=10n**12n;return [fd(a[0]*D,S),cd(a[1]*D,S)].map(i=>i.toString());}
  return {decimalScale:"1e-12",cellsEach:n,join:"11/100",coastLength:"31/100",circleCurvature:"617/1000",safeCurvatureMin:"61699/100000",
          mu:display(mu),f:display(F),fPrime:display(p),wUpper:display(M),negativeCurvatureBound:display(curv),
          oldOptical:display(old),newOptical:display(coast),totalOptical:display(sum)};
}
if(typeof module!=="undefined")module.exports={calculate};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("fs"),out=process.argv[2],receipt=JSON.stringify(calculate(),null,2)+"\n";
  if(!out)throw Error("Supply an unused JSON receipt path");
  fs.writeFileSync(out,receipt,{flag:"wx"});process.stdout.write(receipt);
}
