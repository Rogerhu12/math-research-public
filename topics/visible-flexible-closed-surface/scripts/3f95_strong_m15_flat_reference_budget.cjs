/* Directed complete M15 right-jet uncertainty for a flat-mouth Hermite reference.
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
  const sq=a=>mul(a,a),one=frac(1),zero=frac(0);
  function display(a){const D=10n**12n;return [fd(a[0]*D,S),cd(a[1]*D,S)].map(i=>i.toString());}
 const dec=(s)=>{const [a,b=""]=s.split(".");return frac(BigInt(a+b),10n**BigInt(b.length));};
 const t=dec("0.0000000176"),r0=dec("0.838"),rz=dec("1.35"),wover=dec("0.854");
 const w=dec("0.000000336"),ratio=dec("0.678"),rf=dec("0.00476"),ru=dec("0.00000000142");
 const rr=dec("0.0000043"),fpp=dec("0.0000000945"),gu=frac(32,9),gf=frac(9,2),eu=frac(5,9);
 const a0=mul(frac(5),mul(sq(t),rz)),h1=mul(frac(20),sq(t)),du=mul(w,t),upp=mul(frac(9),mul(rr,t));
 const halfX=mul(add(mul(gu,ru),mul(gf,rf)),t),halfY=mul(add(mul(gu,t),mul(gf,ratio)),t);
 const ya=mul(dec("8.06"),sq(t)),ah=div(add(halfX,mul(add(frac(2),ya),halfY)),mul(sub(one,ya),sub(frac(2),h1)));
 const g=add(mul(gu,add(sq(t),mul(rz,mul(ru,upp)))),mul(gf,add(mul(t,ratio),mul(rz,mul(rf,fpp)))));
 const h2=div(add(mul(add(frac(2),h1),ah),g),mul(r0,sub(one,mul(frac(5),sq(t)))));
 const ep=add(mul(eu,mul(t,upp)),div(mul(ratio,fpp),frac(2)));
 const wp=div(add(add(rr,ep),mul(add(one,h1),h2)),wover);
 // The R332 all-span Hessian receipt's uu coefficient covers the
 // nonnegative sums of horizontal feedback coefficients, angular-square
 // vertical feedback coefficients, and first radial feedback coefficients.
 const uh=dec("0.00000001"),uz=dec("0.0000001"),rrz=dec("0.00005511");
 const fb0=mul(sq(r0),add(mul(frac(2),uh),div(uz,frac(9))));
 const fb1=mul(r0,add(mul(frac(2),uh),uz)),fb2=add(mul(frac(2),uh),rrz);
 const A0=div(add(add(a0,mul(frac(7,3),mul(rz,t))),fb0),frac(2)); // U,V,F
 const A1=add(add(add(h1,mul(frac(4,3),du)),add(t,mul(dec("1.016"),w))),fb1);
 const A2=mul(frac(2),add(add(add(mul(h2,w),mul(frac(4,3),upp)),add(fpp,wp)),fb2));
 const a=[A0,A1,A2],limits=[dec("0.0000001"),dec("0.0000006"),dec("0.00013")];
 if(a.some((v,i)=>v[1]>=limits[i][0]))throw Error("Port enclosure exceeds stated budgets");
 const b=[[one,frac(2,5),frac(1,20)],[frac(5),frac(2),frac(1,4)],[frac(20),frac(12),frac(2)]],L=frac(94,100);
 function pow(x,n){let v=one;for(let i=0;i<Math.abs(n);i++)v=mul(v,x);return n<0?div(one,v):v;}
 const bounds={};
 for(let r=0;r<=2;r++)for(let u=0;u<=2-r;u++){
    let z=zero;for(let d=0;d<3;d++)z=add(z,mul(b[r][d],mul(pow(L,d-r),limits[d])));
    bounds[r+","+u]=display(mul(z,frac(16**u)));
 }
 return {unit:"1e-12",macroAbsoluteWPrime:display(wp),physicalPVA:a.map(display),L:"0.94",wholeBridgeJetChanges:bounds};
}

if(typeof module!=="undefined")module.exports={calculate};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("fs"),out=process.argv[2],receipt=JSON.stringify(calculate(),null,2)+"\n";
  if(!out)throw Error("Supply an unused JSON receipt path");
  fs.writeFileSync(out,receipt,{flag:"wx"});process.stdout.write(receipt);
}
