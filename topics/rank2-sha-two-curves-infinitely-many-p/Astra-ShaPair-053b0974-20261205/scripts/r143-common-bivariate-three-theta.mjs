// Certified signs of the two absolute 73-Weyl averages.
const B=1n<<96n, m=73, M=m*m, period=2*M;
function atanInverse(n) {
  let q=n, sum=0n;
  for(let k=0;k<90;k++,q*=n*n) {
    const t=B/(BigInt(2*k+1)*q);
    sum+=k%2?-t:t;
  }
  return sum;
}
const angle=(16n*atanInverse(5n)-4n*atanInverse(239n))/BigInt(M);
const multiply=([a,b],[c,d])=>[(a*c-b*d)/B,(a*d+b*c)/B];
function taylor(x,y) {
  let tr=B, ti=0n, re=tr, im=ti;
  for(let h=1n;h<=16n;h++) {
    [tr,ti]=[(tr*x-ti*y)/(B*h),(tr*y+ti*x)/(B*h)];
    re+=tr; im+=ti;
  }
  return [re,im];
}
const beta=taylor(-angle,0n)[0], root=taylor(0n,angle);
const decay=[B], roots=[[B,0n]];
for(let k=1;k<=(6*m+36)**2;k++) decay.push(decay[k-1]*beta/B);
for(let k=1;k<period;k++) roots.push(multiply(roots[k-1],root));
const mod=(n,p)=>(n%p+p)%p;
const times=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const add=([a,b],[c,d])=>[a+c,b+d];
function unitaryNumerator([A,C]) {
  const n=Math.floor((A+36)/m), s=Math.floor((C+36)/m);
  const x=A-m*n, y=C-m*s;
  const start=x*y+M*n*s+m*(n*y-s*x);
  let real=0n, imag=0n;
  for(let k=-6;k<=6;k++) {
    const coeff=decay[(m*k+y)**2], phase=roots[mod(start+2*m*k*x,period)];
    real+=coeff*phase[0]/B;
    imag+=coeff*phase[1]/B;
  }
  return [real,imag];
}
for(const sign of [1,-1]) {
  let real=0n, imag=0n;
  for(let j=0;j<m;j++) for(let k=0;k<m;k++) {
    const u=[3*j,-8*j], v=[3*k,8*k];
    const a=add(times([11,-4],u),times([-9,sign],v));
    const b=add(times([9,sign],u),times([11,4],v));
    const [r,i]=multiply(unitaryNumerator(a),unitaryNumerator(b));
    if((j+k)%2) {real-=r; imag-=i;} else {real+=r; imag+=i;}
  }
  if(real*BigInt(-sign)<=80n*B || real*BigInt(-sign)>=90n*B || imag> B/100n || imag< -B/100n)
    throw Error('certified sign window changed');
  console.log(sign, String(real/B), String(imag/B));
}
