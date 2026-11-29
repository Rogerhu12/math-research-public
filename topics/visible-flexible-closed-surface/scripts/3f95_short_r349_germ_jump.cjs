"use strict";
// Decimal fixed-point intervals. The complete native word is interpreted as
// an exact dyadic. No trigonometric library call enters an inequality.
 const SCALE=10n**52n;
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
  const [a,b=""]=s.split(".");if(b.length>52||s.includes("e"))throw Error("literal precision");
  return new I(sgn*BigInt((a||"0")+b.padEnd(52,"0")))}
 function range(a,b){return new I(Q(a).lo,Q(b).hi)}
 function sqrt(x){x=Q(x);if(x.lo<0n)throw Error("negative root");
  function root(a){if(a===0n)return 0n;let z=1n<<BigInt((a.toString(2).length+1)>>1);
   for(;;){const y=(z+a/z)>>1n;if(y>=z)return z;z=y}}
  return new I(root(x.lo*SCALE),root(x.hi*SCALE)+1n)}

 const db=new DataView(new ArrayBuffer(8));
 function dyadic(x){
  if(!Number.isFinite(x))throw Error("finite input");
  db.setFloat64(0,x,true);const bits=db.getBigUint64(0,true),exp=Number((bits>>52n)&2047n),sign=bits>>63n?-1n:1n;
  const sig=sign*((bits&((1n<<52n)-1n))+(exp?1n<<52n:0n)),shift=exp?exp-1075:-1074;
  return shift>=0?new I((sig<<BigInt(shift))*SCALE):new I(floor(sig*SCALE,1n<<BigInt(-shift)),ceil(sig*SCALE,1n<<BigInt(-shift)))
 }
 const hull=(a,b)=>new I(a.lo<b.lo?a.lo:b.lo,a.hi>b.hi?a.hi:b.hi);
 function widen(a,e){return new I(a.lo-e,a.hi+e)}
 const PI=range("3.1415926535897932384626433832795028841971693993751058","3.1415926535897932384626433832795028841971693993751059"),U=PI.div(3);
 const K=Q(".63"),U0=Q(".89");
 function trig(x,sine){
  if(x.lo<-2n*SCALE||x.hi>2n*SCALE)throw Error("reduced trigonometric domain");
  const xx=x.mul(x).neg();let a=sine?x:Q(1),z=a;
  for(let j=1;j<=28;j++){a=a.mul(xx).div(sine?(2*j)*(2*j+1):(2*j-1)*(2*j));z=z.add(a)}
  // 2^57/57! < 10^-52, bounding the neglected Taylor tail.
  return widen(z,1n)
 }
 function sc(x){
  const n=Math.round(Number(x.lo+x.hi)/(2*Number(SCALE))*2/Math.PI);
  const y=x.sub(PI.mul(n).div(2)),s=trig(y,true),c=trig(y,false);
  return [[s,c],[c,s.neg()],[s.neg(),c.neg()],[c.neg(),s]][(n%4+4)%4]
 }
 const cadd=(a,b)=>[a[0].add(b[0]),a[1].add(b[1])];
 const csub=(a,b)=>[a[0].sub(b[0]),a[1].sub(b[1])];
 const cmul=(a,b)=>[a[0].mul(b[0]).sub(a[1].mul(b[1])),a[0].mul(b[1]).add(a[1].mul(b[0]))];
 const cscale=(a,x)=>a.map(v=>v.mul(x));
 const cis=x=>{const [s,c]=sc(x);return [c,s]};
 const coeffs=[0.09999976505231697,0.00017340635052370438,-0.000020726030862500148,2.732239542665825e-9,1.364904959536114e-9,-6.697024595314116e-10,2.5420195020236015e-11,2.7693941053364423e-11,2.279645039764186e-11,7.050341026639808e-10,5.749608505622311e-11,2.4233142751359304e-10];
 function originalMoment(){
  // Include either exact displayed decimal or its binary64 evaluation for
  // the legacy plateau limits and curvature. Legacy c_j are exact dyadics.
  const k=hull(K,dyadic(.63)),a=hull(Q(".536"),dyadic(.536)),b=hull(Q(".548"),dyadic(.548)),h=b.sub(a);
  const Bs=coeffs.map((z,j)=>dyadic(z).mul((1-9*(j+1)**2)*(j%2?1:-1)));
  function arc(m,l,r){
   if(!m)return [r.sub(l),Q(0)];
   if(m<0){const v=arc(-m,l,r);return [v[0],v[1].neg()]}
   const [si,co]=sc(l.mul(m)),[sj,cj]=sc(r.mul(m));return [sj.sub(si).div(m),co.sub(cj).div(m)]
  }
  const memo=new Map();
  function weighted(m){
   if(m<0){const v=weighted(-m);return [v[0],v[1].neg()]}
   if(memo.has(m))return memo.get(m);
   const q=h.mul(m);if(q.hi>SCALE/2n)throw Error("ramp Taylor bound");
   let power=Q(1),z=[Q(0),Q(0)];
   for(let j=0;j<=40;j++){
    const moment=Q(10).div(j+4).sub(Q(15).div(j+5)).add(Q(6).div(j+6));
    const term=power.mul(moment);z[j%2]=z[j%2].add(j%4<2?term:term.neg());
    power=power.mul(q).div(j+1)
   }
   // Integral S5(t) exp(i q t); S5 is between zero and one.
   z=z.map(p=>widen(p,1n));
   z=cadd(cscale(cmul(cis(a.mul(m)),z),h),arc(m,b,U));memo.set(m,z);return z
  }
  let B=weighted(0)[0],weighted1=weighted(1);
  for(let j=0;j<Bs.length;j++){
   const m=3*(j+1);B=B.add(Bs[j].mul(weighted(m)[0]));
   weighted1=cadd(weighted1,cscale(cadd(weighted(1+m),weighted(1-m)),Bs[j].div(2)))
  }
  const inv=Q(1).div(k),lambda=U.sub(U.sub(weighted(0)[0]).mul(inv)).div(B);
  const first=cadd(cscale(csub(arc(1,Q(0),U),weighted(1)),inv),cscale(weighted1,lambda));
  const [s,c]=sc(U);
  return first[1].add(first[0].mul(c).div(s))
 }
 const chooseMemo=new Map();
 function choose(n,k){
  const key=n*256+k;if(chooseMemo.has(key))return chooseMemo.get(key);
  let r=1n;for(let j=1;j<=Math.min(k,n-k);j++)r=r*BigInt(n+1-j)/BigInt(j);
  chooseMemo.set(key,r);return r
 }
 function rat(a,p,q){return new I(floor(a.lo*p,q),ceil(a.hi*p,q))}
 function powerStep(a,b){
  const n=a.length-1,d=b.length-1,D=n+d,out=[];
  for(let k=0;k<=D;k++){
   let z=Q(0);const den=choose(D,k);
   for(let j=Math.max(0,k-d);j<=Math.min(n,k);j++)
    z=z.add(rat(a[j].mul(b[k-j]),choose(n,j)*choose(d,k-j),den));
   out.push(z)
  }return out
 }
 function arcMoment(w){
  const amp=Q(1).sub(K).mul(U).div(U.sub(U0).sub(w.div(2)));
  const beta=Array.from({length:11},(_,i)=>w.mul(K.mul(i).add(amp.mul(Math.max(0,i-5))).div(10)));
  if(beta[10].hi>SCALE*12n/100n)throw Error("arc Taylor bound");
  let pow=[Q(1)],fac=1n,cs=Q(0),sn=Q(0);
  for(let j=0;j<=24;j++){
   const mean=rat(pow.reduce((a,b)=>a.add(b),Q(0)),1n,BigInt(pow.length)*fac);
   if(j%2)sn=sn.add(j%4===1?mean:mean.neg());else cs=cs.add(j%4===0?mean:mean.neg());
   if(j<24)pow=powerStep(pow,beta);fac*=BigInt(j+1)
  }
  // .12^25/25! < 10^-47, sufficient for a 1e-14 material bracket.
  cs=widen(cs,100000n);sn=widen(sn,100000n);
  const base=U.sub(K.mul(U0)),[sb,cb]=sc(base),[su]=sc(U);
  const first=su.sub(sb).div(K),middle=w.mul(cb.mul(cs).add(sb.mul(sn)));
  const tail=sc(base.sub(beta[10]))[0].div(K.add(amp));
  return first.add(middle).add(tail).div(su)
 }
 function show(a){return [a.lo.toString(),a.hi.toString()]}
function tightWidth(){
 const A=originalMoment(),lo=Q(".05523651221783"),hi=Q(".05523651221786");
 const ml=arcMoment(lo),mh=arcMoment(hi);
 if(ml.lo<=A.hi||mh.hi>=A.lo)throw Error("R351 monotone moment bracket");
 return {A,w:hull(lo,hi),ml,mh}
}
function alpha(w,u,given){
 const amp=given||Q(1).sub(K).mul(U).div(U.sub(U0).sub(w.div(2)));
 const x=u.sub(U0);
 if(x.hi<=0n)return K.mul(u);
 if(x.lo>=w.hi)return K.mul(u).add(amp.mul(x.sub(w.div(2))));
 const t=x.div(w);
 if(t.lo<0n||t.hi>SCALE)throw Error("angular sample straddles curvature transition");
 const J=t.pow(6).mul(Q(7).mul(t).sub(35).mul(t).add("67.5").mul(t).sub(60).mul(t).add(21));
 return K.mul(u).add(amp.mul(w).mul(J))
}
function warp(c,e){
 const a=Q(".4"),h=Q(".018"),eps=Q(".0001"),f0=Q(1).add(eps.mul(a.pow(4))),p0=eps.mul(4).mul(a.pow(3)),
    c0=eps.mul(12).mul(a.pow(2)),j=c.sub(c0).div(h),f1=f0.add(p0.mul(h)).add(c0.mul(h.pow(2)).div(2)).add(j.mul(h.pow(3)).div(6)),
    p1=p0.add(c0.mul(h)).add(j.mul(h.pow(2)).div(2)),mu2=c.div(f1),x=e.sub(a).sub(h),v=mu2.mul(x.pow(2));
 if(v.lo<0n||v.hi>SCALE)throw Error("hyperbolic series range");
 let cc=Q(1),ss=Q(1),y=Q(1),z=Q(1);
 for(let n=1;n<=32;n++){
  y=y.mul(v).div((2*n)*(2*n-1));z=z.mul(v).div((2*n)*(2*n+1));cc=cc.add(y);ss=ss.add(z)
 }
 cc=widen(cc,1n);ss=widen(ss,1n).mul(x);
 const f=f1.mul(cc).add(p1.mul(ss)),p=f1.mul(mu2).mul(ss).add(p1.mul(cc));
 return [f,p,f.mul(mu2)]
}
function signedJump(h,M,c,end,seed=null,extra=0n){
 const moment=tightWidth(),w=moment.w,roots=Array.from({length:724},(_,j)=>sc(PI.mul(j).div(362)));
 const data=h.map(dyadic),zero=()=>[Q(0),Q(0),Q(0)];let sum=Q(0);
 // Both intended exact midpoint quadrature and the literal binary64 mean nodes
 // are enclosed. The endpoint F'' jump does not involve any bridge free vector.
 for(let j=0;j<181;j++){
  const exact=PI.mul(2*j+1).div(1086),binary=dyadic((j+.5)*Math.PI/543);
  const u=hull(exact,binary),err=u.hi-u.lo+extra;
  // Alpha is increasing in u and nonincreasing in the moment width w (R351).
  let ar=hull(alpha(new I(w.hi),new I(u.lo)),alpha(new I(w.lo),new I(u.hi)));
  if(seed)ar=hull(ar,alpha(dyadic(seed[0]),u,dyadic(seed[1])));
  const sc0=sc(ar.sub(u)),Z=Array.from({length:3},zero);
  for(let m=0;m<=M;m++){
   const n=3*m,gap=BigInt(n)*err,[s0,c0]=roots[((2*j+1)*m)%724];
   const sn=widen(s0,gap),co=widen(c0,gap);
   for(let a=0;a<3;a++){
    const q=3*a*(M+1)+m,x=data[q],b=data[q+M+1],z=data[q+2*(M+1)];
    Z[a][0]=Z[a][0].sub(sn.mul(x.mul(n).add(b)));
    Z[a][1]=Z[a][1].add(co.mul(b.mul(n).add(x)));
    Z[a][2]=Z[a][2].sub(sn.mul(z.mul(n)))
   }
  }
  Z[0][0]=Z[0][0].sub(sc0[0]);Z[0][1]=Z[0][1].add(sc0[1]);
  for(let k=0;k<3;k++)sum=sum.add(Z[1][k].pow(2).add(Z[0][k].mul(Z[2][k])))
 }
 const averaged=sum.mul(2).div(181),[f,p,q]=warp(c,end);
 const intended=p.pow(2).add(f.mul(q)).mul(2),jump=averaged.sub(intended),Kjump=jump.neg().div(f.pow(2).mul(2));
 const own=v=>{const pretty=n=>{let sign=n<0n?"-":"";n=n<0n?-n:n;const src=n.toString().padStart(53,"0");return sign+src.slice(0,-52)+"."+src.slice(-52)};
   return [pretty(v.lo),pretty(v.hi)]};
 return {legacyA:own(moment.A),materialW:own(w),averagedGss:own(averaged),adjoiningGss:own(intended),
  oldGssJump:own(jump),oldGaussianJump:own(Kjump),strictlySeparated:jump.lo>0n||jump.hi<0n,precision:52,angles:181}
}
function nativeInput(file){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const rec=JSON.parse(fs.readFileSync(file,"utf8")),p=path.join(path.dirname(file),rec.payload_file);
 const [n,a,b,cols]=rec.shape,M=cols-1;
 if(a!==3||b!==3||cols<2||cols>4097||rec.s.length!==n||fs.statSync(p).size!==n*9*cols*8)throw Error("whole physical PVA shape");
 const hash=crypto.createHash("sha256"),handle=fs.openSync(p,"r"),block=Buffer.alloc(1024*1024);
 let bytes;while((bytes=fs.readSync(handle,block,0,block.length,null))>0)hash.update(block.subarray(0,bytes));
 const field=hash.digest("hex");if(field!==rec.payload_sha256)throw Error("physical PVA SHA");
 const coeff=Buffer.alloc(9*cols*8);if(fs.readSync(handle,coeff,0,coeff.length,(n-1)*coeff.length)!==coeff.length)throw Error("last PVA row");
 fs.closeSync(handle);
 const row=Array.from({length:9*cols},(_,i)=>coeff.readDoubleLE(8*i));
 let c,es;
 if(rec.version==="arc-material-R317-finite-donor-v1"){c=Q("1.44");es=".781"}
 else if(rec.version==="arc-material-R351-gentle-finite-donor-v1"){
  if(rec.case==="gentle08"&&rec.exact_ramp_fpp==="16/25"){c=Q(".64");es=".968"}
  else if(rec.case==="gentle07"&&rec.exact_ramp_fpp==="49/100"){c=Q(".49");es="1.046"}
  else throw Error("unknown slower meridian")
 }else throw Error("unknown actual complete arc donor");
 if(rec.s[n-1]!==Number(es)||rec.physical_start!==.89)throw Error("wrong material port");
 return {field,manifest:crypto.createHash("sha256").update(fs.readFileSync(file)).digest("hex"),
  seed_material_width:rec.ramp,seed_amplitude:rec.amplitude,
  consumer:crypto.createHash("sha256").update(fs.readFileSync(__filename)).digest("hex"),
  ...signedJump(row,M,c,hull(Q(es),dyadic(Number(es))),[rec.ramp,rec.amplitude])}
}
if(typeof module!=="undefined")module.exports={signedJump,tightWidth,nativeInput};
if(typeof require!=="undefined"&&require.main===module)for(const file of process.argv.slice(2))console.log(JSON.stringify(nativeInput(file)));
