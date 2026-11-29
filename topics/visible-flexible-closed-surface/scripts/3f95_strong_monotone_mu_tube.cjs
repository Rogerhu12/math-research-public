/* Directed short-chord and spatial bounds for the exact constant-mu R327 extension.
   Each interval is [integer,integer] in units of 2^-90. All arithmetic below
   encloses the exact rational operation. The square root uses integer division.
*/
"use strict";
function calculate() {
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
  const sq=a=>mul(a,a),one=frac(1);
  const x0=frac(11,100);
  function quartic(x) {
    const z=sq(x),F=add(one,mul(frac(10),sq(z))),p=mul(frac(40),mul(z,x));
    return {F,p,mu:sqrt(div(mul(frac(120),z),F))};
  }
  const v=quartic(x0),mu=v.mu;
  function display(a){const D=10n**12n;return [fd(a[0]*D,S),cd(a[1]*D,S)].map(i=>i.toString());}
  const dec=(s)=>{
    const [a,b=""]=s.split(".");
    return frac(BigInt(a+b),10n**BigInt(b.length));
  };
  const before=(a,b)=>a[1]<b[0];
  const above=(a,b)=>a[0]>b[1];
  function check(ok,why){if(!ok)throw Error(why);}
  function trig(t,odd) {
    const tt=sq(t);let s=odd?t:one,c=s;
    for(let j=1;j<=6;j++){
      c=div(mul(c,tt),frac(odd?(2*j)*(2*j+1):(2*j-1)*(2*j)));
      s=j%2?sub(s,c):add(s,c);
    }
    // First omitted term is negative; t<=1 here, so the alternating
    // remainder has absolute value at most this term.
    const w=div(mul(c,tt),frac(odd?14*15:13*14));
    return [s[0]-w[1],s[1]];
  }
  const cos=t=>trig(t,false),sin=t=>trig(t,true);
  const norm=(x,y)=>sqrt(add(sq(x),sq(y)));
  function localWarp(Y) {
    const t=mul(mu,Y),tt=sq(t);let ch=one,sh=t,c=one,s=t;
    for(let j=1;j<=12;j++){
      c=div(mul(c,tt),frac(2*j*(2*j-1)));ch=add(ch,c);
      s=div(mul(s,tt),frac(2*j*(2*j+1)));sh=add(sh,s);
    }
    check(before(t,dec("0.5")),"hyperbolic argument");
    // The positive remaining cosh and sinh tails for 0<=t<=.5 are
    // less than 2*.5^26/26! < 2^-90.
    ch[1]+=1n;sh[1]+=1n;
    return [add(mul(v.F,ch),mul(div(v.p,mu),sh)),add(mul(v.p,ch),mul(mul(mu,v.F),sh))];
  }
  const kmin=dec("0.61699");
  function heightDef(x){
    const yy=sub(x,x0),[ff,pp]=localWarp(yy),ps=sq(v.p);
    const int=add(div(mul(x0,ps),frac(7)),div(mul(yy,add(add(ps,mul(pp,v.p)),sq(pp))),frac(3)));
    const z=div(int,mul(sq(kmin),add(one,sqrt(sub(one,sq(div(pp,kmin)))))));
    return {z,dr:div(sub(ff,one),kmin),f:ff};
  }
  const maxZ=heightDef(dec("0.42")),near=heightDef(dec("0.235"));
  check(before(maxZ.z,dec("0.05253"))&&before(maxZ.dr,dec("0.14416")),"whole displacement");
  check(before(near.dr,dec("0.032"))&&before(near.z,dec("0.00411"))&&before(near.f,dec("1.020")),"mixed displacement");
  check(above(sub(dec("0.235"),near.z),dec("0.230")),"near threshold");
  const d=dec("0.51832"),kmax=dec("4.592"),Sa=dec("0.60"),a0=dec("0.636"),a1=dec("0.590");
  check(above(mul(dec("1.708"),sin(dec("0.310"))),d),"radial angle");
  check(above(div(sin(dec("0.477")),cos(dec("0.477"))),div(dec("0.440"),dec("0.854"))),"normal-radial angle");
  check(before(div(d,cos(dec("0.787"))),dec("0.75")),"initial bare length");
  function projection(s,a){
    return add(mul(s,cos(a)),div(mul(frac(2),sub(sin(a),mul(a,cos(a)))),kmax));
  }
  const barrier=projection(Sa,a0),ratio=div(projection(Sa,a1),Sa);
  check(above(barrier,d)&&above(ratio,div(one,dec("1.14"))),"sharpened short arc");
  const delta=dec("0.230"),L=mul(dec("1.089"),dec("1.14"));
  const upper=add(mul(L,delta),norm(maxZ.z,mul(L,dec("0.28832"))));
  const mixedD=add(delta,dec("0.05175")),sine=div(mul(kmax,mixedD),frac(2));
  // sin(1.10 t)>t on 0<t<=kmax*.28175/2: invoke sin x >= x-x^3/6.
  check(above(sub(dec("1.10"),div(mul(mul(mul(dec("1.10"),sq(dec("1.10"))),sine),sine),frac(6))),one),"bare near inverse-sine");
  check(before(div(mixedD,sqrt(sub(one,sq(sine)))),div(dec("3.14159"),kmax)),"bare near arclength");
  const mixed=mul(dec("1.095"),add(mul(dec("1.10"),delta),norm(near.z,mul(dec("1.10"),dec("0.05175")))));
  check(before(upper,div(dec("3.14159"),dec("4.703")))&&before(mixed,div(dec("3.14159"),dec("8.65"))),"short geodesics");
  return {decimalScale:"1e-12",wholeDeficit:display(maxZ.z),wholeDr:display(maxZ.dr),
          nearDeficit:display(near.z),nearDr:display(near.dr),barrier:display(barrier),
          minimumArcChordRatio:display(ratio),wholeUpperIntrinsic:display(upper),mixedIntrinsic:display(mixed)};
}

if(typeof module!=="undefined")module.exports={calculate};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("fs"),out=process.argv[2],receipt=JSON.stringify(calculate(),null,2)+"\n";
  if(!out)throw Error("Supply an unused JSON receipt path");
  fs.writeFileSync(out,receipt,{flag:"wx"});process.stdout.write(receipt);
}
