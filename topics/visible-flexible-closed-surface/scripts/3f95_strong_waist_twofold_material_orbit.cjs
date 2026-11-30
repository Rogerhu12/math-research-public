"use strict";
// Four intrinsic material labels of the actual D2 seam, optimized separately
// over proper and improper rigid motions. Heights and arclength are bounded
// by integer-directed sums on a complete quarter of the generating curve.
const S=10n**26n;
function floor(a,b){return a>=0n?a/b:-((-a+b-1n)/b);}
function ceil(a,b){return -floor(-a,b);}
function q(n,d=1){const a=BigInt(n)*S,b=BigInt(d);return [floor(a,b),ceil(a,b)];}
function add(a,b){return [a[0]+b[0],a[1]+b[1]];}
function sub(a,b){return [a[0]-b[1],a[1]-b[0]];}
function times(a,b){
 const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
 return [floor(z.reduce((x,y)=>x<y?x:y),S),ceil(z.reduce((x,y)=>x>y?x:y),S)];
}
function over(a,b){
 if(a[0]<0n||b[0]<=0n)throw Error("positive quotient");
 return [floor(a[0]*S,b[1]),ceil(a[1]*S,b[0])];
}
function sqrt0(n){
 if(n<0n)throw Error("negative square");
 if(n<2n)return n;
 let a=1n<<BigInt((n.toString(2).length+1)>>1),b=(a+n/a)/2n;
 while(b<a){a=b;b=(a+n/a)/2n;}return a;
}
function sqrt(a){return [sqrt0(a[0]*S),sqrt0(a[1]*S)+1n];}
function atanInv(n){
 const x=q(1,n),x2=times(x,x);
 let t=x,sum=q(0);
 for(let i=0;i<27;i++){
  const a=over(t,q(2*i+1));sum=i%2?sub(sum,a):add(sum,a);t=times(t,x2);
 }
 return [sum[0]-over(t,q(55))[1],sum[1]];
}
function sine(x){
 const x2=times(x,x);
 let term=x,y=x;
 for(let j=1;j<=14;j++){
  term=over(times(term,x2),q(2*j*(2*j+1)));y=j%2?sub(y,term):add(y,term);
 }
 const rem=over(times(term,x2),q(30*31))[1];return [y[0]-rem,y[1]];
}
function unit(a){return [a[0]<0n?0n:a[0],a[1]>S?S:a[1]];}
function show(a){return a.map(v=>v.toString());}
function run(n=4096){
 if(!Number.isSafeInteger(n)||n<16||n>65536)throw Error("invalid panel count");
 const pi=sub(times(q(16),atanInv(5)),times(q(4),atanInv(239)));
 const sn=Array.from({length:n+1},(_,i)=>unit(sine(times(pi,q(i,2*n)))));
 const rows=[];
 for(const ab of [[9,50],[23,100],[13,50],[27,100]]){
  const a=q(...ab),w=[],height=[];
  for(let i=0;i<n;i++){
   const se=[sn[i][0],sn[i+1][1]],ce=[sn[n-i-1][0],sn[n-i][1]];
   const sl=[unit(sine(times(a,[se[0],se[0]])))[0],unit(sine(times(a,[se[1],se[1]])))[1]];
   const cd=times(q(2),times(a,ce));
   const v=sqrt(add(sub(q(1),times(sl,sl)),times(cd,cd)));
   w.push(v);height.push(times(v,sl));
  }
  const total=w.reduce(add,q(0)),half=over(total,q(2));
  let l=0,r=n,so=q(0);
  for(let i=0;i<n;i++){
   so=add(so,w[i]);
   if(so[1]<half[0])l=i+1;
   if(so[0]>=half[1]){r=i+1;break;}
  }
  const hl=height.slice(r).reduce(add,q(0))[0],hh=height.slice(l).reduce(add,q(0))[1];
  // Scale dt=1/n cancels between the two sums; dx/dt=pi/4.
  const mat=times(times(q(51,100),pi),over([hl,hh],total));
  rows.push({amplitude:ab.join("/"),inverse_panels:[l,r],k:show(over(total,q(n))),four_label_witness:show(mat)});
 }
 return {scale:S.toString(),panels:n,pi:show(pi),rows};
}
if(typeof module!=="undefined")module.exports={run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||4096))));
