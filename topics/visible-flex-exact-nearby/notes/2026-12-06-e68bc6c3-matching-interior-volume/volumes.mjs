import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const previous = '../2026-12-05-a95a6ced-';
const pressure=JSON.parse(readFileSync(process.argv[2],'utf8'));
if(pressure.length!==289||pressure.some(x=>!Number.isFinite(x)||Math.abs(x)>4))throw Error('degree-288 root with finite binary64 coefficients required');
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
  let variance=dec('.807')*(mc[0]+em[0]);
  for(let j=0;j<mc.length;j++)variance-=wj(j)*((abs(mc[j])-em[j])**2n-em[j]**2n);
  assert(variance<dec('.247')**2n);
  const pv=pressure.map(z=>dec(z.toFixed(18)));
  const perCoefficient=dec('.000000000000000001');
  const highSquares=pv.slice(17).reduce((s,z)=>s+(abs(z)+perCoefficient)**2n,0n);
  const highNorm=isqrt(up(highSquares,2n))+1n;
  const tailBudget=highNorm+scaled(dec('1.15'),dec('.247'));
  for(let j=0;j<17;j++){
    mc[j]=pv[j]/wj(j)-a*mc[j]/D;
    em[j]=scaled(a,em[j])+dec('.00000000000001');
  }
  const cc=k=>mc.reduce((s,m,j)=>s+wj(j)*abs(m)*BigInt(2*j)**BigInt(k),0n);
  assert(cc(0)<dec('.863')&&cc(1)<dec('.880')&&cc(2)<dec('12.545'));
  const Q=[];for(let i=0;i<=n;i++){
    let u=0n;for(let j=0;j<384;j++)u+=qo[j]*(cosine[i*(j+1)%(2*n)]-D);
    Q.push(u/D);if(i)assert(Q[i]>Q[i-1]);
  }
  const ma=Array(17).fill(0n),mb=Array(17).fill(0n),mcq=Array(17).fill(0n),moment=Array(5).fill(0n);
  let next=0,largest=0n,largestIndex=0,worstTail=0n;
  const boxes=[];
  // x has step .0005. The endpoint .2155 covers the entire true support.
  for(let k=0;k<=431;k++){
    const x=BigInt(k)*D/2000n;
    while(next<=n&&Q[next]<=x){const q=Q[next],w=next===0||next===n?1n:2n;
      let power=1n;for(let j=0;j<=4;j++){moment[j]+=w*power;power*=q;}
      for(let j=0;j<17;j++){const c=w*cosine[j*next%(2*n)];ma[j]+=c;mb[j]+=c*q;mcq[j]+=c*q*q;}
      next++;
    }
    const P=ma.map((a,j)=>(a*x*x-2n*mb[j]*x+mcq[j])/(total*D*D));
    const fourth=moment[0]*x**4n-4n*moment[1]*x**3n+6n*moment[2]*x*x-4n*moment[3]*x+moment[4];
    const third=moment[0]*x**3n-3n*moment[1]*x*x+3n*moment[2]*x-moment[3];
    const meanCubed=third/(total*D*D);
    const energy=up(fourth,total*D*D)-P.reduce((s,p,j)=>s+wj(j)*p*p,0n)+10n**30n;
    assert(energy>=0n);
    let tail=isqrt(energy)+1n;
    const p2=P.reduce((s,p,j)=>s+wj(j)*abs(p)*BigInt((2*j)**2),0n);
    const h2=up((pi+1n)**2n,4n*N*N*D);
    tail+=up((dec('.620')+p2)*h2,8n*D)+10n**6n;
    if(tail>worstTail)worstTail=tail;
    const signed=P.reduce((s,p,j)=>s+wj(j)*p*mc[j],0n)/D;
    const price=P.reduce((s,p,j)=>s+wj(j)*scaled(abs(p),em[j]),0n);
    const meanTest=P[0]+up(h2*dec('.620'),12n*D)+dec('.00000000000001');
    const absQtr=scaled(dec('2.331'),scaled(dec('.432'),dec('.00000001824')));
    const transfer=scaled(dec('.00000010920409'),scaled(dec('58.778'),scaled(x,x))+
      scaled(dec('1.831'),meanTest)+scaled(dec('.459128'),dec('.620')));
    const cost=price+scaled(tailBudget,tail)+up(h2*dec('1.330'),12n*D)+dec('.00000000000003')+
      scaled(dec('.00013'),meanTest)+absQtr+transfer;
    const center=signed/2n,err=up(cost,2n)+dec('.00000000000001');
    if(err>largest){largest=err;largestIndex=k;}
    boxes.push([Number(fl(center-err,10n**12n)),Number(-fl(-center-err,10n**12n))]);
  }
  const gridError=dec('.000000048');
  const allUpper=boxes.reduce((s,b)=>Math.max(s,-b[0],b[1]),0)+scale12(gridError);
  return {xStep:'1/2000',scale:1e12,knots:boxes,twoSidedInterpolationCost:scale12(gridError), allThresholdSupUpper:allUpper,
    highPressureNorm:scale12(highNorm), trueInputOscillation:'.00000010920409', correctedPressureHalfWidth:'.00013',
    maxKnotRadius:scale12(largest),worstRadiusAt:largestIndex,maximumKernelTail:scale12(worstTail)};
}
console.log(JSON.stringify(observe(input,donor)));
