/** Directed full-contour second derivative bounds for the R607 scalar Gauss density. */
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';

const Q=1n<<112n;
const ceil=(x,y)=>(x+y-1n)/y;
const mul=(x,y)=>ceil(x*y,Q);
const div=(x,y)=>ceil(x*Q,y);
function count(s){
  const [a,b='']=s.split('.');
  return ceil(BigInt((a||'0')+b)*Q,10n**BigInt(b.length));
}
function lower(s){
  const [a,b='']=s.split('.');
  return BigInt((a||'0')+b)*Q/(10n**BigInt(b.length));
}
function isqrt(n){
  if(n<2n)return n;
  let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}
}
function decimal(a,digits=12,down=false){
  const denom=10n**BigInt(digits);
  const text=(down?(a*denom/Q):ceil(a*denom,Q)).toString().padStart(digits+1,'0');
  return text.slice(0,-digits)+'.'+text.slice(-digits);
}
const jet=(b,x=0n,y=0n,xy=0n)=>[b,x,y,xy];
const add=(a,b)=>a.map((v,i)=>v+b[i]);
const product=([a,x,y,xy],[b,p,q,pq])=>[mul(a,b),mul(x,b)+mul(a,p),mul(y,b)+mul(a,q),mul(xy,b)+mul(x,q)+mul(y,p)+mul(a,pq)];
const scale=(a,b)=>a.map(v=>mul(v,b));
const centered=(a,b)=>[b,...a.slice(1)];
function inverse(w,low,twice){
  const sqrtLow=isqrt(low*Q);
  let head=div(Q,twice===2n?low:sqrtLow);
  if(twice===3n)head=div(head,low);
  const d=ceil(twice*div(head,low),2n),dd=ceil((twice+2n)*div(d,low),2n);
  return jet(head,mul(d,w[1]),mul(d,w[2]),mul(d,w[3])+mul(dd,mul(w[1],w[2])));
}
function material(sh,sk,alg=1n,transfer=1n){
  if(alg!==1n && alg!==14n)throw Error('physical angular algebra');
  const p0=count('1.530'),a0=count('.708'),p=alg*p0,a=alg*a0,x0=alg*count('8.217'),c0=alg*count('12.252'),m0=alg*count('1.476');
  const w=count('1.726'),w2=mul(w,w),kw=count('14.91'),Wbase=count('7.278'),W0=alg*Wbase;
  const v=alg*ceil(Wbase+mul(p0,p0)+mul(a0,a0),2n);
  const r=count('.001'),s=count('.001');
  let term=Q,e=Q;
  for(let j=1n;j<=14n;j++){term=ceil(mul(term,2n*s),j);e+=term;}
  e+=ceil(2n*mul(term,2n*s),15n);
  const change=mul(2n*s,e);
  const dx=mul(change,x0+Q)+mul(e,r+mul(s,p+r));
  const dc=mul(change,c0+Q)+mul(e,r+mul(s,p+r));
  const dm=mul(change,m0)+mul(e,r+mul(s,a+r));
  const dk=mul(change,kw)+mul(e,mul(w2,s));
  const dw0=2n*r+mul(change,mul(p0,p0)+mul(a0,a0))+2n*mul(e,mul(r,p0+a0+r));
  const dw=alg*dw0, initial=lower('.612');
  const relative=div(dw,initial);
  const reserve=alg===1n?initial-dw:initial*(Q-relative)/Q;
  const inv=(f,p)=>scale(inverse(f,reserve,p),alg*Q);
  if(reserve<=0n)throw Error('lost full-strip positive root');
  // This is the original analytic R608 determinant expansion. Only its two-field maximum is used.
  const f0=count('.00000008')+mul(count('12.251'),count('.0103'))+mul(count('8.206'),count('.000043'))+
    2n*mul(count('1.475'),count('.000046'))+mul(count('.0103'),count('.000043'))+
    mul(count('.000046'),count('.000046'))+mul(count('.0000001'),Wbase)+10n*count('.000011');
  const df=mul(w2,mul(c0,dx)+mul(x0,dc)+mul(dx,dc)+2n*mul(m0,dm)+mul(dm,dm))+
    mul(kw,dw)+mul(dk,W0+dw);
  const gh=1n-sh,gk=1n-sk;
  const E=jet(e,2n*e*gh,2n*e*gk,4n*e*gh*gk);
  const H=jet(r,sh*Q,sk*Q),rate=jet(s,gh*Q,gk*Q);
  const V=jet(v+r,sh*Q,sk*Q),P=jet(p+r,sh*Q,sk*Q),A=jet(a+r,sh*Q,sk*Q);
  const field=(old,delta,grad,offset)=>centered(product(E,add(add(jet(old+offset),H),product(rate,grad))),old+delta);
  const X=field(x0,dx,P,Q),C=field(c0,dc,P,Q),M=field(m0,dm,A,0n);
  const k= centered(product(E,add(jet(kw),scale(rate,w2))),kw+dk);
  const W=centered(add(scale(V,2n*Q),product(E,add(product(P,P),product(A,A)))),W0+dw);
  const F=centered(add(scale(add(product(X,C),product(M,M)),w2),product(k,W)),alg*mul(w2,f0)+df);
  const J=inv(W,3n),L=inv(W,2n),N=product(product(E,J),F);
  let t,b,z;
  if(sh){
    t=scale(product(J,add(C,M)),w); b=scale(product(J,add(M,X)),w);
    z=add(scale(product(add(jet(kw),scale(rate,w2)),J),2n*Q),scale(product(N,L),3n*Q));
  }else{
    t=scale(inv(W,1n),w); b=jet(0n);
    const z1=scale(product(J,add(product(P,C),product(A,M))),w2);
    const z2=scale(product(product(E,J),add(scale(add(X,C),w2),scale(product(k,V),2n*Q))),2n*Q);
    z=add(add(z1,z2),product(N,add(jet(Q),scale(product(V,L),6n*Q))));
  }
  return {relativeW:decimal(relative),denominatorParameter:decimal(reserve,12,true),raw:decimal(transfer*N[3]),radial:decimal(transfer*t[2]),angular:decimal(transfer*b[2]),value:decimal(transfer*z[2])};
}
function check(path,blob){
  const bytes=readFileSync(path);
  const h=createHash('sha1').update(Buffer.from('blob '+bytes.length+'\0')).update(bytes).digest('hex');
  if(h!==blob)throw Error(path+' differs from the complete R608 contour certificate');
}
const doc='95daf6e7a2763af2cf5a896cb900fabe754c84e0',code='ee9ea59d90257882a51f16c27baf7d92d3897ab3';
{
  const p=process.argv[2];
  if(!p)throw Error('supply the original notes directory');
  check(p+'/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md',doc);
  check(p+'/r508_physical_material_integral/material_terminal_analytic_parameter_bounds.py',code);
}
// q=exp(-6 delta) <= (1+6 delta)^(-1); 14 exceeds 2/sqrt(1-q).
const step=6n*lower('.00386');
if(14n*14n*step <= 4n*(Q+step))throw Error('angular Parseval transfer');
const result={physicalStrip:'.00114',baselinePhysicalStrip:'.005',radii:['.001','.001'],sourceAnchor:doc,sourceKernel:code,
  prices:{scalarScalar:material(1n,1n),scalarMetric:material(1n,0n),metricMetric:material(0n,0n)},fixedWienerPrices:{scalarScalar:material(1n,1n,1n,14n),scalarMetric:material(1n,0n,1n,14n),metricMetric:material(0n,0n,1n,14n)},directWienerDenominator:material(1n,1n,14n).denominatorParameter};
console.log(JSON.stringify(result));
