export function capCrossRows(x) {
  const U=1n<<180n;
  const ceil=(n,d)=>n>=0n?(n+d-1n)/d:n/d;
  function dyad(v) {
    const b=new ArrayBuffer(8),d=new DataView(b);d.setFloat64(0,v);
    const f=d.getBigUint64(0),e=Number(f>>52n&2047n),m=(f&((1n<<52n)-1n))+(e?1n<<52n:0n);
    if(e===2047)throw Error('nonfinite');
    const shift=(e?e-1023:-1022)-52+180;
    const t=shift<0?1n<<BigInt(-shift):1n;
    if(m%t)throw Error('unrepresentable dyad');
    const n=shift<0?m/t:m<<BigInt(shift);return f>>63n?-n:n;
  }
  const mul=(a,b)=>ceil(a*b,U),div=(a,b)=>ceil(a*U,b);
  function sqrt(a) {if(a<0n)throw Error('negative radicand');const n=a*U;if(!n)return 0n;
    let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
    for(;;){const z=(x+n/x)/2n;if(z>=x)return x*x===n?x:x+1n;x=z;}}
  const up=x=>Number(ceil(x*1000000000n,U))/1e9,low=x=>-up(-x);
  const side=x.own.side,k=ceil(172n*U,100n),delta=ceil(BigInt(side?36196:47797)*U,1000000n);
  const ids=[10,13];
  if(x.endpoint.side!==side||x.whole.side!==side||x.whole.closedCells[0]!==0||
     x.whole.closedCells[1]!==x.whole.totalCells||x.whole.orders.join()!=[10,13,110,113].join()||
     x.own.actualState!==x.whole.actualState||x.own.files.metric!==x.whole.fileSHA256.metric)throw Error('inconsistent proof inputs');
  function terms(s,trace,en) {
    let [h,eg,el]=[trace.lowHeightL2,trace.wholePortEnergy,trace.L2].map(dyad);
    let residual=sqrt(dyad(s[0][0])+dyad(s[0][1]))+dyad(s[1][0])+dyad(s[1][1]);
    return {h,eg,el,residual,G:sqrt(dyad(en[0])+dyad(en[1])+mul(k,mul(h,h)))};
  }
  const A=ids.map((o,i)=>{const a=x.own.columns.find(row=>row[0]===o);
    return terms([a.slice(1,3),a.slice(3,5)],x.endpoint.ownExactCompactFee[i],x.own.energyCenterRadius[i*2]);});
  const B=ids.map((o,j)=>terms(x.whole.integrals[j+2],x.other[j],x.whole.bilinear[j?9:7]));
  let output=[];
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){
    const a=A[side?j:i],b=B[side?i:j];
    const idx=(side?j:i)*2+(side?i:j);
    const [E,rad]=x.whole.bilinear[[2,3,5,6][idx]].map(dyad);
    const [p,q]=x.endpoint.signedOwnMomentumTest[2*i+j].map(dyad);
    const fee=div(mul(a.residual,b.residual),U-delta)+mul(a.eg,b.G)+mul(b.eg,a.G)+mul(a.eg,b.eg)+mul(k,mul(a.el,b.h)+mul(b.el,a.h)+mul(a.el,b.el));
    output.push([low(E-rad+p-fee),up(E+rad+q+fee)]);
  }
  return output;
}
export function firstCross(S,N) {
  const s=capCrossRows(S),n=capCrossRows(N);
  // Published entries are integral nanounits; convert signed decimal centers to that grid.
  const D=1000000000n,scaled=(v)=>BigInt(Math.round(v*1e9));
  const down=(v)=>BigInt(Math.floor(v*1e9))-1n,up=(v)=>BigInt(Math.ceil(v*1e9))+1n;
  const a=N.endpoint.minusTrialW.map(([lo,hi],i)=>[down(lo)+scaled(s[i][0])+scaled(n[i][0]),up(hi)+scaled(s[i][1])+scaled(n[i][1])]);
  const ends=(x,y)=>x.flatMap(i=>y.map(j=>i*j)),max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
  const diag=ends(a[0],a[3]),off=ends(a[1],a[2]);
  const ce=(v)=>v>=0n?(v+D-1n)/D:v/D;
  const real=(v)=>Number(v)/1e9;
  const det=[-ce(-diag.reduce(min)+off.reduce(max)),ce(diag.reduce(max)-off.reduce(min))];
  return {south:s,north:n,pairedButNotYetPropagated:a.map(r=>r.map(real)),determinant:det.map(real)};
}
if (import.meta.url===new URL(process.argv[1],'file:').href) {
  const {readFileSync}=await import('node:fs');
  const r=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R547-opposite-wave-pairs-receipt.json',import.meta.url)));
  const result=firstCross(...r.caps);
  if (JSON.stringify(result)!==JSON.stringify(r.result))throw Error('unexpected paired output');
  console.log(result);
}
