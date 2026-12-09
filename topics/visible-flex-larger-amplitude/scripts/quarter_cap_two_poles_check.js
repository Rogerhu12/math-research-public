'use strict';
const D=1n<<64n;
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b), ce=(a,b)=>-fl(-a,b);
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b,iv=(l,r=l)=>[l,r],rat=(a,b=1)=>iv(fl(BigInt(a)*D,BigInt(b)),ce(BigInt(a)*D,BigInt(b)));
const add=(a,b)=>iv(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>iv(a[0]-b[1],a[1]-b[0]);
function mul(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return iv(fl(v.reduce(mn),D),ce(v.reduce(mx),D));}
function div(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');return mul(a,iv(fl(D*D,b[1]),ce(D*D,b[0])));}
function sqr(a){const v=mul(a,a);if(a[0]<=0n&&a[1]>=0n)v[0]=0n;return v;}
const absUB=a=>mx(-a[0],a[1]),one=rat(1),zero=rat(0);
function rootup(a){if(a<0n)return 0n;const n=a*D;if(!n)return 0n;let s=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const t=(s+n/s)>>1n;if(t>=s)break;s=t;}return s*s===n?s:s+1n;}

function root(x){if(x[0]<0n)throw Error('negative');const y=rootup(x[0]);return iv(y*y<=x[0]*D?y:y-1n,rootup(x[1]));}
function cube(x){return mul(sqr(x),x);}
function check(){const v=root(rat(8,9)),h=rat(1,2),a=root(div(add(v,h),sub(v,h))),b=div(one,a),c=add(a,b),R=rat(401,1000),d=sqr(R),k=sub(one,d);
 function profile(a){const W=sub(one,mul(add(one,sqr(a)),d));return [mul(mul(rat(2),R),sub(sub(one,div(d,rat(3))),mul(rat(2,3),mul(sqr(a),d)))),div(mul(rat(4,3),mul(W,root(W))),c)];}
 const [x,z]=profile(a),[y,w]=profile(b),dr=sub(y,x),dz=sub(w,z),full=root(add(sqr(dr),sqr(dz))),pole=div(rat(4,3),c),H=sub(add(pole,rat(36,100)),rat(92,1000)),dhi=mul(rat(5),full);
 if(mul(x,y)[0]<=div(sqr(dz),rat(2))[1]||H[0]<=mul(root(rat(2)),full)[1]||full[0]<=rat(3904079,10000000)[1]||dhi[0]<=rat(1952039,1000000)[1])throw Error('unpaid six marks');
 const str=a=>a.map(String);return {den:D.toString(),delta:str(full),Dlimit:str(dhi),minPoleHeight:str(H),R1452OldTwoPoleHeight:str(add(pole,rat(31,100))),horizontalProductMinusHalfDz2:str(sub(mul(x,y),div(sqr(dz),rat(2))))};}
module.exports={check};if(require.main===module)console.log(JSON.stringify(check()));