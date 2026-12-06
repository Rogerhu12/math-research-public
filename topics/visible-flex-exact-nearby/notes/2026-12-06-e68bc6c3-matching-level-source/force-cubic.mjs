import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const previous = '../2026-12-05-a95a6ced-';
const input=JSON.parse(readFileSync(new URL(previous+'exact-384-mixed-cap-input.json',import.meta.url)));
const table=readFileSync(new URL(previous+'negative-rim-circular-moments.md',import.meta.url),'utf8');
const donor=table.split('\n').filter(s=>/^\| \d+ \|/.test(s)).map(s=>s.split('|').slice(1,-1).map(x=>x.trim()));
function observe(input,donor){
  const D=10n**24n, n=8192, N=BigInt(n), total=2n*N;
  const abs=x=>x<0n?-x:x;
  const up=(a,b)=>(a+b-1n)/b;
  const fl=(a,b)=>a>=0n?a/b:-up(-a,b);
  const dec=s=>{const [a,b='']=s.split('.');return (a.startsWith('-')?-1n:1n)*BigInt((a.replace('-','')||'0')+b)*10n**BigInt(24-b.length);};
  const scaled=(a,b)=>up(a*b,D), scale12=x=>Number(up(x,10n**12n));
  function isqrt(n){if(n<=0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
  const pi=3141592653589793238462643n,h=pi/N;
  function factorial(k){let f=1n;for(let j=2;j<=k;j++)f*=BigInt(j);return f;}
  function taylor(parity){
    let z=0n;for(let k=parity;k<=9;k+=2){
      const term=h**BigInt(k)*D**BigInt(9-k)*factorial(9)/factorial(k);z+=(k%4<2?term:-term);
    }
    return z/(factorial(9)*D**8n);
  }
  const step=[taylor(0),taylor(1)],cosine=[];
  let y=D,z=0n;for(let i=0;i<2*n;i++){cosine.push(y);[y,z]=[(y*step[0]-z*step[1])/D,(z*step[0]+y*step[1])/D];}
  const a=dec('1.149811934814815'),v=dec('.567094228142415'),br=v*D/a;
  assert.equal(input.denominator,2**52);assert.equal(input.mixedNumerators.length,384);
  const qo=input.mixedNumerators.map((b,j)=>a*a*BigInt(b)/(D*(2n**52n)*BigInt(2*j+2)));
  assert(qo.reduce((s,c)=>s+abs(c),0n)<D/5n);
  assert.equal(donor.length,17);
  const mc=[],em=[];
  for(let j=0;j<17;j++){assert.equal(+donor[j][0],2*j);let lo=dec(donor[j][1]),hi=dec(donor[j][2]);mc.push((lo+hi)/2n);em.push((hi-lo)/2n+1n);}
  const wj=j=>j?2n:1n;
  const cc=k=>mc.reduce((s,m,j)=>s+wj(j)*abs(m)*BigInt(2*j)**BigInt(k),0n);
  assert(cc(0)<dec('.863')&&cc(1)<dec('.880')&&cc(2)<dec('12.545'));
  let variance=dec('.807')*(mc[0]+em[0]);
  for(let j=0;j<mc.length;j++)variance-=wj(j)*((abs(mc[j])-em[j])**2n-em[j]**2n);
  assert(variance<dec('.247')**2n);
  const Q=[];for(let i=0;i<=n;i++){
    let u=0n;for(let j=0;j<384;j++)u+=qo[j]*(cosine[i*(j+1)%(2*n)]-D);
    Q.push(u/D);if(i)assert(Q[i]>Q[i-1]);
  }
  const L=(pi+1n)/2n, width=pi/(2n*N);
  const weighted=Array.from({length:4},()=>Array(17).fill(0n)),energyMoment=Array(7).fill(0n);
  function choose(n,k){let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n+1-i)/BigInt(i);return a;}
  function diff(a,n,i){let s=0n;for(let k=0;k<=n;k++)s+=choose(n,k)*(-i)**BigInt(n-k)*a[k];return s;}
  const h2=up((pi+1n)**2n,4n*N*N*D);
  const boxes=[],observations=[];
  let maxWidth=0n, maxTail=0n, worst=0;
  for(let i=n;i>=0;i--){
    const u=Q[n]-Q[i], jI=BigInt(i), w=i===0||i===n?1n:2n;
    for(let j=0;j<17;j++){
      const cu=w*cosine[j*i%(2*n)]*u;
      let term=cu;for(let k=0;k<=3;k++){weighted[k][j]+=term;term*=jI;}
    }
    let e=w*u*u;
    for(let j=0;j<=6;j++){energyMoment[j]+=e;e*=jI;}
    if(i%8)continue;
    const P=weighted[0].map((f,j)=>diff(weighted.map(a=>a[j]),3,jI)*width**3n/(6n*total*D**4n));
    const sum2=diff(energyMoment,6,jI);
    const residual=up(sum2*width**6n,36n*total*D**6n)-P.reduce((s,p,j)=>s+wj(j)*p*p,0n)+10n**30n;
    assert(residual>=0n);
    const p2=P.reduce((s,p,j)=>s+wj(j)*abs(p)*BigInt((2*j)**2),0n);
    const tail=isqrt(residual)+1n+up((dec('1.670')+p2)*h2,8n*D)+10n**7n;
    if(tail>maxTail)maxTail=tail;
    const signed=P.reduce((s,p,j)=>s+wj(j)*p*mc[j],0n)/D;
    const momentError=P.reduce((s,p,j)=>s+wj(j)*scaled(abs(p),em[j]),0n);
    const rootQ=scaled(dec('.807'),scaled(dec('.647'),dec('.00000001824')));
    const err0=momentError+scaled(dec('.247'),tail)+up(h2*dec('4.00'),12n*D)+rootQ+dec('.00000000000002');
    const factor=a*L/D, mid=factor*signed/D;
    const err=scaled(factor,err0)+dec('.00000000000002');
    if(err>maxWidth){maxWidth=err;worst=i;}
    boxes.push(i===n?[0,0]:[Number(fl(mid-err,10n**12n)),Number(-fl(-mid-err,10n**12n))]);
    if(i===0||i===n/4||i===n/2||i===3*n/4||i===n)observations.push([i,boxes.at(-1)]);
  }
  boxes.reverse();
  // The twice-integrated force is convex, with second derivative bounded by .248.
  const thetaInterp=up(64n*h2*dec('.248'),8n*D);
  return {angleKnots:'i*pi/2048, 0 <= i <= 1024',scale:1e12,knots:boxes,
    maxKnotRadius:scale12(maxWidth),worstAt:worst/8,
    maxAngularTestTail:scale12(maxTail),convexInterpolationLowerCost:scale12(thetaInterp),
    sampledQuarterIndices:observations.reverse()};

}
console.log(JSON.stringify(observe(input,donor)));
