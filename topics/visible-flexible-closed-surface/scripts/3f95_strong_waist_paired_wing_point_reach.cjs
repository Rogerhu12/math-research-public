'use strict';
// A directed two-point reach test on the unmarked complete paired position.
const I=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {frac:F,add,sub,mul,div,sqr,sqrt,times,power}=I,S=I.scale,one=F(1),zero=F(0),two=F(2),D=F(9,200);
const h=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]],mag=a=>a[1]>-a[0]?a[1]:-a[0];
const abs=a=>a[0]>=0n?a:a[1]<=0n?[-a[1],-a[0]]:[0n,mag(a)],neg=a=>[-a[1],-a[0]];
const sum=a=>a.reduce(add,zero),dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),vm=(a,s)=>a.map(x=>mul(x,s));
const va=(a,b)=>a.map((x,i)=>add(x,b[i])),vs=(a,b)=>a.map((x,i)=>sub(x,b[i]));
const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
const norm=a=>sqrt(sum(a.map(sqr)));
function exact(x){
 const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,x,false);const l=b.getBigUint64(0),e=Number((l>>52n)&2047n);
 if(e===2047)throw Error('nonfinite input');let m=l&((1n<<52n)-1n);if(e)m|=1n<<52n;if(l>>63n)m=-m;
 const p=e?e-1075:-1074;return p>=0?F(m<<BigInt(p)):F(m,1n<<BigInt(-p));
}
function atan(k){let v=zero;for(let n=0;n<40;n++)v=add(v,F(n%2?-1:1,BigInt(2*n+1)*BigInt(k)**BigInt(2*n+1)));
 return add(v,[0n,F(1,81n*BigInt(k)**81n)[1]]);}
const pi=sub(times(16,atan(5)),times(4,atan(239))),half=div(pi,two);
function trig(a){
 const mid=(a[0]+a[1])>>1n,n=Math.round(Number(mid)/Number(half[0])),z=sub([mid,mid],times(n,half));
 if(mag(z)>S)throw Error('trig reduction');let sn=z,cs=one,si=z,co=one;
 for(let k=1;k<=18;k++){si=div(neg(mul(si,sqr(z))),F(2*k*(2*k+1)));co=div(neg(mul(co,sqr(z))),F((2*k-1)*2*k));
 sn=add(sn,si);cs=add(cs,co);}
 const d=(a[1]-mid>mid-a[0]?a[1]-mid:mid-a[0])+2n;sn=add(sn,[-d,d]);cs=add(cs,[-d,d]);
 return [[cs,sn],[neg(sn),cs],[neg(cs),neg(sn)],[sn,neg(cs)]][(n%4+4)%4];
}
function profile(v,outer,early,beta){
 const t=outer?1:-1,y=times(t,mul(v,sqrt(sub(two,sqr(v))))),yv=times(2*t,div(sub(one,sqr(v)),sqrt(sub(two,sqr(v))))),b=outer?beta:F(1,5);
 const r=add(add(outer?F(28,25):one,mul(F(3,4),y)),mul(b,power(y,6))),rv=mul(add(F(3,4),times(6,mul(b,power(y,5)))),yv);
 let f,fp;
 if(early){const x=div(v,D);f=mul(mul(sqr(D),power(x,5)),add(sub(one,x),mul(F(2,7),sqr(x))));
 fp=mul(mul(D,power(x,4)),add(sub(F(5),times(6,x)),times(2,sqr(x))));}
 else{f=add(sub(sqr(v),mul(D,v)),mul(F(2,7),sqr(D)));fp=sub(times(2,v),D);}
 const height=mul(F(5,4),add(sub(one,D),mul(F(2,7),sqr(D))));
 return {r,rv,z:sub(height,mul(F(5,4),f)),zv:mul(F(-5,4),fp)};
}
function arc(lo,up,beta,outer,early,N){
 let a=zero;for(let i=0;i<N;i++){
 const l=add(lo,mul(sub(up,lo),F(i,N))),r=add(lo,mul(sub(up,lo),F(i+1,N)));
 const p=profile(h(l,r),outer,early,beta);
 a=add(a,mul(sub(r,l),sqrt(add(sqr(p.rv),sqr(p.zv)))));}
 return a;
}
function waves(u,n){
 const w=[[one,zero]];for(let k=1;k<=n;k++){const [c,s]=trig(times(k,u));w.push([c,times(-k,s)],[s,times(k,c)]);}return w;
}
function trace(source,t,u){
 const freq=27,ks=55,panels=32,td=8,stride=(panels+1)*9*ks,ww=waves(u,freq);
 if(source.length!==9*stride||t!==0&&t!==1)throw Error('changed donor tensor');
 return [0,1].map(d=>Array.from({length:3},(_,a)=>sum(ww.map((w,k)=>{
 let coeff=zero;for(let h=0;h<=td;h++){const v=exact(source[h*stride+panels*9*ks+a*ks+k]);coeff=add(coeff,t&&h%2?neg(v):v);}
 return mul(coeff,w[d]);}))));
}
function trigWorld(c,theta,u,td,t){
 const r=waves(theta,4),a=waves(u,7),n=r.length*a.length;
 if(c.length!==(td+1)*n*3)throw Error('changed world basis');return [[0,0],[1,0],[0,1]].map(([dx,du])=>[0,1,2].map(j=>{
 let p=zero;for(let i=0;i<r.length;i++)for(let k=0;k<a.length;k++){let v=zero;
 for(let l=0;l<=td;l++){const z=exact(c[(l*n+i*a.length+k)*3+j]);v=add(v,t&&l%2?neg(z):z);}
 p=add(p,mul(mul(r[i][dx],a[k][du]),v));}return p;}));
}
function test(world,negDonor,posDonor,betaNumber,panels=2048){
 const be=exact(betaNumber),cap=profile(F(16,25),true,false,be),x=F(3319,10000),v=sub(one,x),g=profile(v,false,false,be);
 const mer=outer=>add(arc(zero,D,be,outer,true,panels),arc(D,one,be,outer,false,panels));
 const total=times(2,add(add(mer(true),mer(false)),F(3,25))),part=arc(v,one,be,false,false,panels);
 const theta=add(pi,div(mul(times(2,pi),part),total)),thetax=div(mul(times(2,pi),sqrt(add(sqr(g.rv),sqr(g.zv)))),total);
 const shell=profile(zero,true,true,be),stop=norm([sub(cap.r,shell.r),sub(cap.z,shell.z)]);
 if(stop[0]<=F(14,25)[1])throw Error('arc window could reach the selected inner chart');
 function inner(ang){
  const top=trace(negDonor,1,ang),bottom=trace(posDonor,1,ang),[co,si]=trig(ang);
  const E=[[co,si,zero],[neg(si),co,zero]],Z=[[zero,zero,one],[zero,zero,zero]];
  const A=E.map((er,d)=>vs(vm(va(top[d],bottom[d]),F(1,2)),vm(er,cap.r)));
  const B=Z.map((ez,d)=>vs(vm(vs(top[d],bottom[d]),div(one,times(2,cap.z))),ez));
  const rr=div(g.r,cap.r),alpha=sqrt(power(rr,7)),gx=neg(g.rv),zz=neg(g.z),zx=g.zv;
  const ax=mul(mul(F(7,2),div(alpha,g.r)),gx),b=mul(zz,rr),bx=add(mul(zx,rr),mul(zz,div(gx,cap.r)));
  const coe=trigWorld(world,theta,ang,3,1);
  const sum4=(a,b,c,d,e)=>va(va(va(va(a,b),c),d),e);
  return [sum4(vm(E[0],g.r),vm(Z[0],zz),vm(A[0],alpha),vm(B[0],b),coe[0]),
          sum4(vm(E[0],gx),vm(Z[0],zx),vm(A[0],ax),vm(B[0],bx),vm(coe[1],thetax)),
          sum4(vm(E[1],g.r),vm(Z[1],zz),vm(A[1],alpha),vm(B[1],b),coe[2])];
 }
 const u=mul(times(2,pi),F(5671,23000)),w=mul(times(2,pi),F(22671,23000)),p=inner(u),q=inner(w);
 const d=vs(q[0],p[0]),N=cross(p[1],p[2]),den=times(2,abs(dot(N,d)));
 const reach=div(mul(sum(d.map(sqr)),norm(N)),den);
 const r0=trace(negDonor,0,zero)[0],r1=trace(posDonor,0,pi)[0],controls=[zero,zero,zero];
 for(let k=0;k<135;k++)for(let j=0;j<3;j++)controls[j]=add(controls[j],abs(sum([0,1,2,3].map(l=>exact(world[(l*135+k)*3+j])))));
 const outer=arc(F(16,25),one,be,true,false,panels),u0=div(mul(times(2,pi),outer),total);
 const top=va(r0,trigWorld(world,u0,zero,3,0)[0]),bottom=va(r1,trigWorld(world,sub(times(2,pi),u0),pi,3,0)[0]);
 const coarse=sub(norm(vs(r0,r1)),times(2,norm(controls))),direct=norm(vs(top,bottom));
 const diameter=[coarse[0]>direct[0]?coarse[0]:direct[0],direct[1]];
 if(reach[1]*10n>=diameter[0])throw Error('separation unresolved');
 return {reach_upper:String(reach[1]),diameter_lower:String(diameter[0]),denominator:String(S),
   show:[Number(reach[1])/2**112,Number(diameter[0])/2**112],window_separation_lower:Number(stop[0])/2**112,
   theta:theta.map(z=>Number(z)/2**112),panels};
}
function actual(){
 const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs'),T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
 const R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs'),H=require('node:crypto');
 const temporal=T.spectral(8),field=R.finiteStage(R.firstStage(),temporal),donors=temporal.sourcesForIdentity();
 const sha=a=>H.createHash('sha256').update(Buffer.from(a.buffer,a.byteOffset,a.byteLength)).digest('hex');
 const actual=[sha(field.c),...donors.map(q=>sha(q.coefficients))];
 const expected=['7c4cf7c877c29da71a0ab933a4d1dc876a725878e378c218f234fc9be0bf0f77','fdbe7f3dfdc3b486253ee0dc127f5e5f565a9cc8716a90b9941eaa0aced23d7f','45da82cfa1b36c28a231f6a8e95d334228fe28d108a271f9c0d0a1dd002e0e29'];
 if(actual.some((a,i)=>a!==expected[i]))throw Error('different physical input: '+JSON.stringify(actual));
 return {actual,...test(field.c,donors[0].coefficients,donors[1].coefficients,C.shooting().beta,2048)};
}
module.exports={test,actual};
if(require.main===module)console.log(JSON.stringify(actual()));

