/** Directed full-output norm of the two material conormal maps and their products. */
function priceConormals(rows) {
  const unit=1n<<220n, ceil=(n,d)=>(n+d-1n)/d;
  function dyad(x){
    if (!Number.isFinite(x)||x<0) throw Error('invalid magnitude');
    const mem=new DataView(new ArrayBuffer(8));mem.setFloat64(0,x);
    const bits=mem.getBigUint64(0),e=Number((bits>>52n)&2047n);
    const m=(bits&((1n<<52n)-1n))+(e?1n<<52n:0n);
    const j=(e?e-1023:-1022)-52+220;
    return j>=0?m<<BigInt(j):ceil(m,1n<<BigInt(-j));
  }
  function sqrtBound(square){
    if(!square)return 0n;
    let v=1n<<BigInt(Math.ceil(square.toString(2).length/2));
    for(;;){const n=(v+square/v)/2n;if(n>=v)return v*v===square?v:v+1n;v=n}
  }
  const decimal=(n,d)=>ceil(n*unit,d);
  const cap=[decimal(8044794n,1000000n),decimal(14759315n,1000000n)];
  const T=decimal(85826n,1000n);
  const out=v=>Number(ceil(v*100000000n,unit));
  const val=rows.map((r,side)=>{
    if(r.length!==17||r.some((c,i)=>c.length!==6||c[0]!==i+8))throw Error('incomplete ordered material columns');
    return r.map(q=>{const [a,b,c,d,e]=q.slice(1).map(dyad);return a+b+ceil(cap[side]*(c+d+e),unit);});
  });
  const blocks=val.map(row=>[true,false].map(P=>sqrtBound(row.reduce((s,x,k)=>((k===2||k===5)===P)?s+x*x:s,0n))));
  const double=blocks[0].map(x=>blocks[1].map(y=>out(ceil(T*x*y,unit*unit))));
  return {unit:100000000,columns:val.map(a=>a.map(out)),blockNorms:blocks.map(a=>a.map(out)),double};
}
export {priceConormals};
