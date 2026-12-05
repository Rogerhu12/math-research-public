// Exact integer lower certificates for L'(E_n,1)/2; see the adjacent R57 proof.
function rankOneCertificate(n) {
  const B=32*n, scale=1000000n, outScale=100n;
  const spf=new Uint32Array(B+1), ap=new Int32Array(B+1), a=new Int32Array(B+1);
  for(let p=2;p<=B;p++) if(spf[p]===0){
    spf[p]=p;
    if(p*p<=B)for(let j=p*p;j<=B;j+=p)if(spf[j]===0)spf[j]=p;
  }
  function jacobi(x,p){
    let r=1;x%=p;
    while(x){
      while((x&1)===0){x/=2;const t=p%8;if(t===3||t===5)r=-r;}
      if(x%4===3&&p%4===3)r=-r;
      const z=x;x=p%x;p=z;
    }
    return p===1?r:0;
  }
  for(let p=3;p<=B;p+=2)if(spf[p]===p&&n%p!==0&&p%4===1){
    let u=1,v=0;
    for(;u*u<p;u+=2){const z=p-u*u;v=Math.floor(Math.sqrt(z));if(v*v===z)break;}
    if(u*u+v*v!==p||v%2!==0)throw Error("Gaussian representation failure");
    if((u+v)%4!==1)u=-u;
    ap[p]=2*u*jacobi(n,p);
  }
  a[1]=1;
  for(let k=2;k<=B;k++){
    const p=spf[k],m=k/p;
    const value=(p===2||n%p===0)?0:(m%p===0?ap[p]*a[m]-p*a[m/p]:ap[p]*a[m]);
    if(!Number.isSafeInteger(value)||Math.abs(value)>2*k)throw Error("Coefficient bound failure");
    a[k]=value;
  }
  const floorDiv=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y);
  let J=0n,S=0n;const N=BigInt(n),N2=N*N;
  for(let k=1;k<B;k++){
    const K=BigInt(k);
    J+=floorDiv(scale*BigInt(a[k]),K);
    if(J>=0n){
      const delta=8n*N-9n*(K+1n);
      if(delta>0n)S+=floorDiv(outScale*J*delta,8n*N*(K+1n));
    }else S+=floorDiv(200n*J*N2,K*(2n*N2+2n*N*K+K*K));
  }
  return {n,B,scaled_lower_sum:S.toString(),scale:"100000000",tail_numerator:(2*n).toString(),tail_denominator:"4294967296",prefix_20:Array.from(a.slice(1,21))};
}

const expected = new Map([[42607, "401971201"], [68109, "560402025"]]);
const results = [...expected].map(([n, sum]) => {
  const result = rankOneCertificate(n);
  if (result.scaled_lower_sum !== sum) throw new Error("Certificate mismatch");
  return result;
});
console.log(JSON.stringify(results, null, 2));
