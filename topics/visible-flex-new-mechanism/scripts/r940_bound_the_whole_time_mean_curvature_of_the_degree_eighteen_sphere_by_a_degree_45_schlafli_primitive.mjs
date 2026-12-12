// Read the three extracted physical quadrature runs as directory arguments. Without arguments, certify both constants of the time kernel.
// Outward arithmetic for the equally spaced physical clocks of the T18 sphere.
function certifyMomentKernel(samples) {
  const scale = 10n ** 28n;
  function decimal(value) {
    const [m, e = "0"] = value.toString().toLowerCase().split("e");
    const [a, b = ""] = m.split(".");
    const k = 28 + Number(e) - b.length;
    if (k < 0) throw Error("decimal has excessive precision");
    return BigInt(a + b) * 10n ** BigInt(k);
  }
  const point = x => [x, x];
  const absolute = x => x < 0n ? -x : x;
  function floorDiv(x, y) {
    if (y <= 0n) throw Error("positive divisor required");
    return x < 0n ? -((-x + y - 1n) / y) : x / y;
  }
  const ceilDiv = (x, y) => -floorDiv(-x, y);
  const plus = (a, b) => [a[0] + b[0], a[1] + b[1]];
  const minus = (a, b) => [a[0] - b[1], a[1] - b[0]];
  const ratio = (a, n, d) => [floorDiv(a[0] * n, d), ceilDiv(a[1] * n, d)];
  function product(a, b) {
    const four = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]];
    const lo = four.reduce((l,v) => l < v ? l : v);
    const hi = four.reduce((l,v) => l > v ? l : v);
    return [floorDiv(lo, scale), ceilDiv(hi, scale)];
  }
  function atanReciprocal(q) {
    let total = point(0n);
    for (let k=0; k<24; k++) {
      const den = BigInt(2*k+1) * q ** BigInt(2*k+1);
      const term = [floorDiv(scale,den),ceilDiv(scale,den)];
      total = k%2 === 0 ? plus(total, term) : minus(total, term);
    }
    return [total[0], total[1]+ceilDiv(scale,49n*q**49n)];
  }
  const pi = minus(ratio(atanReciprocal(5n),16n,1n),ratio(atanReciprocal(239n),4n,1n));
  function cosine(j, n) {
    const neg = 2*j>n;
    const x = ratio(pi,BigInt(neg?n-j:j),BigInt(n));
    const x2 = product(x,x);
    let total=point(scale), term=point(scale);
    for(let k=1;k<=18;k++) {
      term=ratio(product(term,x2),1n,BigInt(2*k*(2*k-1)));
      total=k%2===1?minus(total,term):plus(total,term);
    }
    const omitted=ratio(product(term,x2),1n,38n*37n);
    const out=[total[0]-omitted[1],total[1]];
    return neg?[-out[1],-out[0]]:out;
  }
  function periodicCosine(k, n) {
    const mod = (k % (2*n) + 2*n) % (2*n);
    return cosine(Math.min(mod,2*n-mod),n);
  }
  function trig(k,n) {
    return [periodicCosine(k,n),periodicCosine(n/2-k,n)];
  }
  function divide(a,b) {
    if(b[0]<=0n) throw Error("interval divisor is not positive");
    const pairs=[[a[0],b[0]],[a[0],b[1]],[a[1],b[0]],[a[1],b[1]]];
    const lower=pairs.map(([x,y])=>floorDiv(x*scale,y));
    const upper=pairs.map(([x,y])=>ceilDiv(x*scale,y));
    return [lower.reduce((a,b)=>a<b?a:b),upper.reduce((a,b)=>a>b?a:b)];
  }
  const stations=Array.from({length:108},(_,j)=>
    [1,45,54].map(m=>trig(m*j,54)));
  const steps=4096, denominator=108*steps;
  let maxNorm=0n,maxWeighted=0n,maxPrimitive=0n,maxSparse=0n;
  const absUpper = z => absolute(z[0])>absolute(z[1])?absolute(z[0]):absolute(z[1]);
  for(let i=0;i<=steps;i++) {
    const shift=[1,45,54].map(m=>trig(m*i,denominator));
    let norm=0n,weighted=0n;
    const samplesV=[], classes=Array(6).fill(0n);
    for(let j=0;j<108;j++) {
      const q=Math.abs(i-2*j*steps);
      const distanceUnit=Math.min(q,2*denominator-q);
      let value;
      if(distanceUnit===0) {
        value=point(99n*scale);
      } else {
        const c=shift.map((s,k)=>plus(product(s[0],stations[j][k][0]),
                                       product(s[1],stations[j][k][1])));
        value=divide(minus(c[1],c[2]),ratio(minus(point(scale),c[0]),9n,1n));
      }
      const bound=absUpper(value);
      samplesV.push(value);
      classes[j%6]+=bound;
      norm+=bound;
      weighted+=ceilDiv(bound*pi[1]*BigInt(distanceUnit),scale*BigInt(denominator));
    }
    // The Lipschitz remainder pairs with cumulative signed weights on each side.
    let left=point(0n),right=point(0n),units=0n;
    for(let j=-53;j<=0;j++) {
      left=plus(left,samplesV[(j+108)%108]);
      units+=absUpper(left)*BigInt(j===0?i:2*steps);
    }
    for(let j=54;j>=1;j--) {
      right=plus(right,samplesV[j]);
      units+=absUpper(right)*BigInt(j===1?2*steps-i:2*steps);
    }
    const primitive=ceilDiv(units*pi[1],108n*BigInt(denominator)*scale);
    if(primitive>maxPrimitive)maxPrimitive=primitive;
    const sparse=ceilDiv(classes.reduce((m,v)=>v>m?v:m,0n),108n);
    if(sparse>maxSparse)maxSparse=sparse;
    const a=ceilDiv(norm,108n), b=ceilDiv(weighted,108n);
    if(a>maxNorm) maxNorm=a;
    if(b>maxWeighted) maxWeighted=b;
  }
  // Discrete Parseval is exact because the squared derivative has degree 106.
  // The Fourier weights are min(1,(54-|k|)/9) for |k|<=53.
  let energy=0,derivativeEnergy=0;
  for(let k=-53;k<=53;k++) {
    const q=Math.min(9,54-Math.abs(k));
    energy+=q*q; derivativeEnergy+=k*k*q*q;
  }
  if(energy>=81*100||derivativeEnergy>=81*273*273)throw Error("Parseval bounds");
  const stepRadius=ceilDiv(pi[1],2n*BigInt(denominator));
  const kernelNorm=maxNorm+273n*stepRadius;
  const firstMoment=maxWeighted+869n*stepRadius; // 10+273*pi < 869
  if(kernelNorm>=decimal("2.11")||firstMoment>=decimal(".32"))throw Error("kernel envelope");
  // Translation of the evaluation delta has Lipschitz cost one. The mass of
  // the differentiated kernel vanishes, so its action costs at most pi*273.
  const signedPrimitive=maxPrimitive+859n*stepRadius;
  const sparseNorm=maxSparse+273n*stepRadius;
  if(signedPrimitive>=decimal(".065")||sparseNorm>=decimal("1.002"))throw Error("signed time kernel");
  const output={kernelNorm,firstMoment,signedPrimitive,sparseNorm};

  if(samples) {
    const evenOnly=samples.length===28&&samples.every((s,j)=>s[0]===2*j);
    if(!evenOnly&&(samples.length!==55||samples.some((s,j)=>s[0]!==j)))throw Error("physical clock set");
    function parseBall(x) {
      const m=x.match(/^\[([+\-\d.e]+) \+\/- ([+\-\d.e]+)\]$/i);
      if(!m)throw Error("expected complete directed ball");
      return [decimal(m[1]),decimal(m[2])];
    }
    const grid=8192;
    const cosines=Array.from({length:grid+1},(_,j)=>cosine(j,grid));
    function reconstruct(data,lowDegree,norm,remainder,coarseClass=false) {
      const top=data.length-1;
      const values=data.map(s=>s[0]-data[0][0]);
      const DCT=Array.from({length:top},(_,k)=>{
        let sum=point(values[0]+(k%2?-values[top]:values[top]));
        for(let j=1;j<top;j++)
          sum=plus(sum,ratio(product(point(values[j]),periodicCosine(k*j,top)),2n,1n));
        const weight=Math.min(top-lowDegree,top-k);
        return ratio(sum,BigInt((k?2:1)*weight),BigInt(2*top*(top-lowDegree)));
      });
      const radius=data.reduce((p,z)=>z[1]>p?z[1]:p,0n);
      let nodeError=ceilDiv(radius*norm,scale);
      if(coarseClass) {
        const fine=data.reduce((p,z,j)=>j%6!==0&&z[1]>p?z[1]:p,0n);
        const mixed=ceilDiv(fine*norm+(radius-fine)*sparseNorm,scale);
        if(mixed<nodeError)nodeError=mixed;
      }
      const error=nodeError+remainder+data[0][1];
      let low=0n,high=0n,lip=0n;
      for(let k=1;k<DCT.length;k++) {
        const p=absolute(DCT[k][0])>absolute(DCT[k][1])?absolute(DCT[k][0]):absolute(DCT[k][1]);
        lip+=BigInt(k)*p;
      }
      for(let i=0;i<=grid;i++) {
        let sum=DCT[0];
        for(let k=1;k<DCT.length;k++) {
          const q=k*i%(2*grid);
          sum=plus(sum,product(DCT[k],cosines[Math.min(q,2*grid-q)]));
        }
        if(sum[0]<low)low=sum[0];
        if(sum[1]>high)high=sum[1];
      }
      const round=ceilDiv(lip*pi[1],2n*BigInt(grid)*scale);
      return [low-round-error,high+round+error,radius];
    }
    // Area is a degree-18 trace energy plus a nonpositive remainder of magnitude below 0.00000439.
    // Center this remainder in its allowed interval. For V=(54F54-18F18)/36 the uniform
    // discrete absolute kernel bound is (54+18)/36=2, since both Fejer kernels are positive.
    const area=samples.map(s=>parseBall(s[1]));
    const areaNorm=evenOnly?5n:2n;
    [output.areaChangeLow,output.areaChangeHigh,output.largestAreaInputRadius]=
      reconstruct(area,18,areaNorm*scale,ceilDiv((areaNorm+1n)*decimal(".00000439"),2n));
    output.initialAreaLow=area[0][0]-area[0][1];
    output.initialAreaHigh=area[0][0]+area[0][1];
    const firstMean=parseBall(samples[0][2]);
    output.initialMeanLow=firstMean[0]-firstMean[1];
    output.initialMeanHigh=firstMean[0]+firstMean[1];
    if(!evenOnly) {
      const mean=samples.map(s=>parseBall(s[2]));
      const L=decimal(".000530");
      [output.meanChangeLow,output.meanChangeHigh,output.largestMeanInputRadius]=
        reconstruct(mean,45,kernelNorm,ceilDiv(L*signedPrimitive,scale),true);
    }
  }
  return Object.fromEntries(Object.entries(output).map(([k,v])=>[k,String(v)]));
}


import { readdirSync, readFileSync, statSync } from 'node:fs';
import { basename, dirname, join } from 'node:path';

function readPhysicalMoments(paths) {
  const rows = new Map();
  function visit(path) {
    if (statSync(path).isDirectory()) {
      for (const name of readdirSync(path)) visit(join(path,name));
      return;
    }
    if (basename(path)!=='directed-area-and-integrated-mean-curvature-of-the-true-calibrated-sphere.json') return;
    const folder=basename(dirname(path));
    const label=folder.match(/^(lobatto|physical-chebyshev-angle)-(\d+)$/);
    if(!label) return;
    const j=Number(label[2])*(label[1]==='lobatto'?6:1);
    const d=JSON.parse(readFileSync(path,'utf8'));
    if(![0,1].includes(Number(d.fraction))||d.chord+Number(d.fraction)!==j ||
       d.angular_range[0]!==0||d.angular_range[1]!==d.total_angular_panels||
       !Number.isInteger(d.leaves)||d.leaves<1||rows.has(j))throw Error('incomplete or duplicate physical clock '+j);
    rows.set(j,[j,d.area,d.integrated_mean_curvature]);
  }
  for(const path of paths)visit(path);
  return [...rows.values()].sort((a,b)=>a[0]-b[0]);
}

const sources=process.argv.slice(2);
console.log(JSON.stringify(certifyMomentKernel(sources.length?readPhysicalMoments(sources):null),null,2));
