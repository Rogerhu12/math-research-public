"use strict";
// A single inner surface with the released .005 chord and all 24 noncharacteristic packet shoulders.
function floor(n,d){if(d<=0n)throw Error("positive divisor");return n>=0n?n/d:-((-n+d-1n)/d)}
function sqrtFloor(n){if(n<0n)throw Error("negative");if(n<2n)return n;let z=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let t=(z+n/z)>>1n;if(t>=z)return z;z=t;}}
const S=1n<<80n,lo=(n,d)=>floor(n,d),hi=(n,d)=>-floor(-n,d);
const Q=(a,b=1)=>[lo(BigInt(a)*S,BigInt(b)),hi(BigInt(a)*S,BigInt(b))];
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],neg=x=>[-x[1],-x[0]],sub=(x,y)=>add(x,neg(y));
const mn=x=>x.reduce((a,b)=>a<b?a:b),mx=x=>x.reduce((a,b)=>a>b?a:b);
function mul(x,y){const v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return [lo(mn(v),S),hi(mx(v),S)];}
function div(x,n){return [lo(x[0],BigInt(n)),hi(x[1],BigInt(n))];}
function sq(x){const l=x[0]<=0n&&x[1]>=0n?0n:mn(x.map(z=>z*z));return [lo(l,S),hi(mx(x.map(z=>z*z)),S)]}
function sqrt(x){const a=sqrtFloor(x[0]*S),b=sqrtFloor(x[1]*S);return [a,b*b===x[1]*S?b:b+1n];}
function bounds(){
  // M1=.524 exactly, 1<=f<=1.001. These endpoint bounds imply .4704<k<.4706.
  if(!(3n*250n*10000n<296n*194n*131n&&3n*250n*1000n*10000n>294n*194n*131n*1001n))throw Error("k");
  const K=[Q(4704,10000)[0],Q(4706,10000)[1]],R=Q(673,1000),root3=sqrt(Q(3)),n=1024;
  let amin=S,amax=0n;
  for(let j=-n;j<n;j++){
    const c=[Q(j,n)[0],Q(j+1,n)[1]],cs=sq(c),m=neg(div(mul(K,c),3)),o=sub(Q(1),cs);
    const l=sqrt(div(sub(add(sq(R),o),mul(Q(3),sq(m))),6));
    const a=add(div(o,4),div(sub(Q(1),c),100)),a2=sq(a);
    const sn=[sub(a,div(mul(a,a2),6))[0],a[1]];
    const c2=sub(Q(1),div(a2,2)),co=[c2[0],add(c2,div(sq(a2),24))[1]];
    const p=mul(root3,sn),D=[add(m,mul(l,add(co,p))),add(m,mul(l,sub(co,p))),sub(m,mul(Q(2),mul(l,co)))];
    if(D[0][0]<=0n||D[1][0]<=0n||D[2][1]>=0n)throw Error("three signs");
    amin=mn([amin,D[0][0],D[1][0],-D[2][1]]);amax=mx([amax,D[0][1],D[1][1],-D[2][0]]);
  }
  const change=add(mul(Q(1,200),Q(7,6)),Q(1,2500)),physicalMin=amin-change[1],physicalMax=amax+change[1];
  const dk=mul(Q(203,5000),mul(Q(250,119),mul(Q(200,197),Q(10000,97))));
  const II=mul([physicalMin,physicalMin],dk);
  if(amin<=Q(93,1000)[1]||amax>=Q(983,1000)[0]||physicalMin<=Q(86,1000)[1]||physicalMax>=Q(99,100)[0]||II[0]<=Q(76,100)[1])throw Error("whole closure and Cauchy margins");
  const val=z=>Number(z)/Number(S);
  return {dyadic_cells:2*n,base_amplitudes:[val(amin),val(amax)],physical_amplitudes:[val(physicalMin),val(physicalMax)],abs_IIyy_lower:val(II[0])};
}
function replaceSchedule(text) {
  const old=`const w=A.map((z,j)=>z*e+B[j]*s-mean),angle=(1-e)/100,ca=Math.cos(angle),sa=Math.sin(angle)/Math.sqrt(3);
    const d=w.map((z,j)=>mean+ca*z+sa*(w[(j+2)%3]-w[(j+1)%3]));`;
  const replacement=`const level=Math.sqrt((R*R+s*s-3*mean*mean)/6),angle=s*s/4+(1-e)/100;
    const co=Math.cos(angle),sn=Math.sqrt(3)*Math.sin(angle);
    const d=[mean+level*(co+sn),mean+level*(co-sn),mean-2*level*co];`;
  if(text.split(old).length!==2)throw Error("actual two-moment schedule");
  return text.replace(old,replacement);
}
function run(original,twoMoment){
  const m={};Function("module","require",replaceSchedule(twoMoment))(m,undefined);
  return {same_physical_field_cauchy:bounds(),two_moments:m.exports.main(original)};
}
if(typeof module!=="undefined")module.exports={bounds,replaceSchedule,run};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("fs"),path=require("path"),crypto=require("crypto");
  function read(n,h){const s=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error(n);return s;}
  console.log(JSON.stringify(run(read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),
    read("3f95_r262_unequal_fixed_grip_shell_chord_release.cjs","f14ad646e9dc9016aa7a87e5d32896f37669bbf2739e868cc01480aa9081a41f"))));
}
