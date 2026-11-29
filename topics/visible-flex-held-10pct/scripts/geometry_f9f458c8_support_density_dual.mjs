// A directed elementary certificate for a mode-independent support-density dual bound.
function supportDensityDualCertificate() {
 const f64=new Float64Array(1),u64=new BigUint64Array(f64.buffer);
 function next(x,dir){if(!Number.isFinite(x))throw Error("nonfinite");if(x===0)return dir*Number.MIN_VALUE;
  f64[0]=x;u64[0]+=(dir===Math.sign(x)?1n:-1n);return f64[0];}
 const down=x=>next(x,-1),up=x=>next(x,1),C=x=>[x,x];
 const add=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>{const w=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(Math.min(...w)),up(Math.max(...w))];};
 const div=(a,b)=>{if(!(b[0]>0))throw Error("positive denominator");return mul(a,[down(1/b[1]),up(1/b[0])]);};
 const Q=(n,d)=>div(C(n),C(d)),scale=(a,n)=>mul(a,C(n));
 function sqrtI(a){if(a[0]<0)throw Error("negative sqrt");
  let l=Math.sqrt(a[0]),h=Math.sqrt(a[1]);
  while(mul(C(l),C(l))[1]>a[0])l=down(l);
  while(mul(C(h),C(h))[0]<a[1])h=up(h);
  return [l,h];}
 function asinI(a){if(Math.max(Math.abs(a[0]),Math.abs(a[1]))>.5)throw Error("asin range");
  const a2=mul(a,a);let term=a,sum=a;
  for(let n=0;n<31;n++){term=mul(mul(term,a2),Q((2*n+1)**2,(2*n+2)*(2*n+3)));sum=add(sum,term);}
  const nextTerm=mul(mul(term,a2),Q(63*63,64*65));
  const tail=div(C(Math.max(Math.abs(nextTerm[0]),Math.abs(nextTerm[1]))),Q(3,4))[1];
  return add(sum,[-tail,tail]);}
 const PI=[3.141592653589793,3.141592653589794];
 function machinCheck(){
  const W=1n<<110n;
  function atanRec(d){let low=0n,high=0n,p=d;
   for(let j=0n;j<40n;j++){const den=(2n*j+1n)*p,v=W/den;
    if(j%2n){low-=v+1n;high-=v;}else{low+=v;high+=v+1n;}p*=d*d;}
   return [low,high+W/(81n*p)+1n];}
  function dyadic(x){f64[0]=x;const v=u64[0],e=Number((v>>52n)&2047n)-1023-52;
   return ((1n<<52n)+(v&((1n<<52n)-1n)))<<(110n+BigInt(e));}
  const a=atanRec(5n),b=atanRec(239n);
  if(!(dyadic(PI[0])<16n*a[0]-4n*b[1]&&16n*a[1]-4n*b[0]<dyadic(PI[1])))throw Error("pi bracket");}
 machinCheck();
 const A=div(C(2),sqrtI(C(3))),lambda=Q(44631,100000),mu=Q(21977,1000000);
 const low=Q(213,2500),high=Q(24,5),B=sub(A,scale(lambda,3));
 const poly=y=>sub(add(scale(mul(lambda,mul(mul(y,y),y)),4),mul(B,y)),mu);
 function root(left,right,ascending){
  const initialLeft=poly(C(left)),initialRight=poly(C(right));
  if(!(ascending?initialLeft[1]<0&&initialRight[0]>0:initialLeft[0]>0&&initialRight[1]<0))throw Error("root signs");
  for(let k=0;k<48&&right-left>Math.pow(2,-42);k++){
   const mid=(left+right)/2,v=poly(C(mid));
   if(v[0]<=0&&v[1]>=0)break;
   if((v[1]<0)===ascending)left=mid;else right=mid;
  }
  return [left,right];}
 const roots=[root(-.3,-.2,true),root(-.2,0,false),root(0,.5,true)];
 if(!(poly(C(-.5))[1]<0&&poly(C(.5))[0]>0))throw Error("endpoint signs");
 // The three disjoint sign brackets exhaust the roots of this cubic.
 function primitive(y){
  const c=sqrtI(sub(C(1),mul(y,y))),c3=mul(mul(c,c),c);
  return sub(add(scale(mul(add(A,lambda),c),-3),scale(mul(lambda,c3),4)),scale(mul(mu,asinI(y)),3));}
 const integral=add(sub(primitive(roots[1]),primitive(roots[0])),sub(primitive(C(.5)),primitive(roots[2])));
 const rows=[Q(247,2000),Q(619,5000)].map(a1=>{
  const first=mul(div(PI,C(6)),add(mul(sub(C(1),low),mu),scale(mul(lambda,a1),4)));
  const bound=add(first,mul(div(sub(high,low),C(6)),integral));
  return {a1_upper:a1,G_upper_interval:bound};});
 if(!(rows[0].G_upper_interval[1]<.142659&&rows[1].G_upper_interval[1]<.142939))throw Error("claimed directed bounds failed");
 return {scope:"Every reflection-symmetric threefold support with mean one and the stated continuous density bounds; not a full radial BVP obstruction",
  rho_lower:"213/2500",rho_upper:"24/5",lambda:"44631/100000",mu:"21977/1000000",
  verified_pi:PI,root_intervals:roots,positive_part_integral:integral,rows};
}

console.log(JSON.stringify(supportDensityDualCertificate(),null,2));
