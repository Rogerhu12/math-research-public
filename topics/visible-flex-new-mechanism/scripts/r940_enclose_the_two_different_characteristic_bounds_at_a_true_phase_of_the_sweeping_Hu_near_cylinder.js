'use strict';
// Every elementary operation steps outward by one binary64 value.
function certifyMovingHuCurvature(){
 const buf=new ArrayBuffer(8),view=new DataView(buf);
 function adjacent(x,up){
  if(!Number.isFinite(x))throw Error('nonfinite interval endpoint');
  if(x===0)return up?Number.MIN_VALUE:-Number.MIN_VALUE;
  view.setFloat64(0,x,false);let bits=view.getBigUint64(0,false);
  bits+=(x>0)===up?1n:-1n;view.setBigUint64(0,bits,false);return view.getFloat64(0,false);
 }
 const I=(a,b=a)=>[a,b],out=(a,b)=>[adjacent(a,false),adjacent(b,true)];
 const add=(x,y)=>out(x[0]+y[0],x[1]+y[1]),sub=(x,y)=>out(x[0]-y[1],x[1]-y[0]);
 function mul(x,y){const a=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return out(Math.min(...a),Math.max(...a));}
 function div(x,y){if(y[0]<=0)throw Error('nonpositive divisor');return mul(x,out(1/y[1],1/y[0]));}
 function root(x){
  if(x[1]<0)throw Error('negative radicand');let l=Math.max(0,x[0]),h=x[1];
  const a=out(Math.sqrt(l),Math.sqrt(h));a[0]=Math.max(0,a[0]);
  // Confirm directed squares independently of the approximation returned by Math.sqrt.
  if((a[0]>0&&a[0]*a[0]>=l)||a[1]*a[1]<=h){
   for(let i=0;i<8&&a[0]>0&&mul(I(a[0]),I(a[0]))[1]>l;i++)a[0]=Math.max(0,adjacent(a[0],false));
   for(let i=0;i<8&&mul(I(a[1]),I(a[1]))[0]<h;i++)a[1]=adjacent(a[1],true);
  }
  // Protect tiny subnormal endpoints with a harmless uniform enclosure.
  if(a[1]<1.e-100)return I(0,1.e-100);
  while(a[0]>0&&mul(I(a[0]),I(a[0]))[1]>l)a[0]=Math.max(0,adjacent(a[0],false));
  while(mul(I(a[1]),I(a[1]))[0]<h)a[1]=adjacent(a[1],true);return a;
 }
 const Q=(n,d)=>div(I(n),I(d)),one=I(1),k=Q(997,310),R=Q(270259,1000000),a=Q(28,100);
 const pi=I(Q(103993,33102)[0],Q(104348,33215)[1]),W=mul(Q(12,100),pi),h=mul(Q(23,40),k),L=Q(24,100),ell=Q(37,1000);
 function pow(x,n){let r=one;for(let j=0;j<n;j++)r=mul(r,x);return r;}
 function bin(n,k){let c=1;for(let j=1;j<=k;j++)c=c*(n-j+1)/j;return c;}
 function poly(x,n,m,primitive){
  let r=I(0);for(let j=m;j<=n;j++){
   const w=primitive?(j-8)*bin(n,j)/16:bin(n,j);r=add(r,mul(I(w),mul(pow(x,j),pow(sub(one,x),n-j))));}
  return r;
 }
 function trig(x,cosine){
  if(x[1]>.71||x[0]<-1.e-12)throw Error('out of trig range');
  const X=mul(x,x);let term=cosine?one:x,sum=term;
  for(let n=1;n<=8;n++){const m=2*n+(cosine?0:1);term=div(mul(term,X),I(m*(m-1)));sum=n%2?sub(sum,term):add(sum,term);}
  const m=18+(cosine?0:1);const rem=div(mul(term,X),I(m*(m-1)));
  return [sub(sum,rem)[0],sum[1]];
 }
 function expneg(x){
  let term=one,sum=one;
  if(x[1]>=3)throw Error('exp range');
  for(let j=1;j<=26;j++){term=div(mul(term,x),I(j));sum=add(sum,term);}
  const tail=div(div(mul(term,x),I(27)),sub(one,Q(3,28)));
  return div(one,[sum[0],add(sum,tail)[1]]);
 }
 function node(i){
  const x=Q(i,2000),rate=div(poly(x,15,8,false),a),theta=mul(div(W,a),poly(x,16,9,true)),si=trig(theta,false),co=trig(theta,true);
  return {rate,theta,si,co,jp:mul(k,si)};
 }
 const du=div(W,I(2000));let left=node(0),J=one,travel=I(0),u,v;
 for(let i=1;i<=1480;i++){
  const right=node(i),fullJ=add(J,mul(du,[left.jp[0],right.jp[1]])),JJ=[J[0],fullJ[1]];
  const cur=mul(k,mul([left.rate[0],right.rate[1]],[right.co[0],left.co[1]]));
  const c=root(div(cur,JJ)),den=root(sub(mul(h,h),mul([left.jp[0],right.jp[1]],[left.jp[0],right.jp[1]])));
  travel=add(travel,mul(du,div(c,den)));J=fullJ;
  const jj=mul(k,mul(right.rate,right.co)),state={jp:right.jp,J,c:root(div(jj,J)),travel};
  if(i===800)u=state;if(i===1480)v=state;left=right;
 }
 if(u.travel[1]>=ell[0]||v.travel[1]>=L[0])throw Error('characteristic reaches outside the actual seam');
 const highest=x=>div(mul(k,h),add(h,mul(sub(k,h),expneg(mul(I(6),x)))));
 const H=highest(mul(I(2),L)),Hu=highest(add(L,ell));
 const q=(data,n)=>div(data.J,root(sub(mul(n,n),mul(data.jp,data.jp))));
 const P=q(v,H),gain=mul(root(div(u.c,v.c)),sub(q(u,Hu),q(u,H))),Qv=add(P,gain);
 const focal=div(mul(I(2),mul(R,mul(v.c,v.c))),add(div(one,P),div(one,Qv)));
 if(P[0]<=0||gain[0]<=0||focal[0]<=1.015)throw Error('positive focal gap not established');
 return {intermediateTravel:u.travel,fullTravel:v.travel,H,Hu,P,Q:Qv,focal};
}
if(typeof module!=='undefined')module.exports=certifyMovingHuCurvature;
if(typeof require!=='undefined'&&require.main===module)console.log(certifyMovingHuCurvature());
