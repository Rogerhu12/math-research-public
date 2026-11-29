// Exact fixed-gauge variation diagnostics at two physical inputs.
function calculate(r119,actual){
  if(actual.raw.sha256!=="8dfbe697b0efe01112aa8fb0dec80abebb70b61abd389119af34fb0442cae0af"||actual.raw.physical_coefficients.length!==24)
    throw Error("Expected the original 4904-node M24 return");
  const a=actual.raw.physical_coefficients;
  const Q=1n<<1074n,view=new DataView(new ArrayBuffer(8));
  function binary64(z){
    view.setFloat64(0,z,false);
    const bits=view.getBigUint64(0,false),sign=(bits>>63n)?-1n:1n,exp=(bits>>52n)&2047n,m=bits&((1n<<52n)-1n);
    if(exp===2047n)throw Error("Nonfinite physical coefficient");
    return sign*(exp===0n?m:((1n<<52n)|m)<<(exp-1n));
  }
  const abs=z=>z<0n?-z:z;
  const billion=1000000000n,low=(n,d)=>{
    if(n<=0n||d<=0n||n*billion%d===0n)throw Error("Requested strict decimal truncation is unavailable");
    return (n*billion/d).toString();
  };
  const coeff=a.map(binary64);
  let monotone=8n*coeff[0],radius=0n;
  for(let i=0;i<coeff.length;i++){
    const j=BigInt(i+1),v=(9n*j*j-1n)*abs(coeff[i]);
    radius+=v;
    if(i)monotone-=j*j*v;
  }
  if(monotone<=0n)throw Error("Monotonicity is not demonstrated");
  function downhill(input,N){
    const den=BigInt(input.common_denominator),n=BigInt(N),power=n**BigInt(input.modes);
    const a=input.integer_normal_support_numerators.map(BigInt);
    function val(i){
      const x=n-2n*BigInt(i);let t0=1n,t=x,sum=den*power,d=n;
      for(let j=1;j<=a.length;j++){
        sum+=(1n-9n*BigInt(j*j))*a[j-1]*t*(power/d);
        const next=2n*x*t-n*n*t0;t0=t;t=next;d*=n;
      }
      return sum;
    }
    let previous=val(0),variation=0n,max=previous,at=0,single=0n,pair=[];
    for(let i=1;i<=N;i++){
      const value=val(i);
      if(previous>value)variation+=previous-value;
      if(max-value>single){single=max-value;pair=[at,i];}
      if(value>max){max=value;at=i;}
      previous=value;
    }
    return {grid:N,lower_negative_variation_billionths:low(variation,den*power),
        lower_single_drop_billionths:low(single,den*power),pair_indices:pair};
  }
  function ratio(n,d){return [BigInt(n),BigInt(d)];}
  const add=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]],sub=(x,y)=>add(x,[-y[0],y[1]]);
  const mul=(x,y)=>[x[0]*y[0],x[1]*y[1]],div=(x,y)=>[x[0]*y[1],x[1]*y[0]],sq=x=>mul(x,x);
  const A=ratio(124,1000),L=ratio(846,10000),P=ratio(314159,100000);
  function necessary(r,n,a3){
    const d=add(sub(r,L),n),factor=div(mul(ratio(32,15),sq(P)),sq(d));
    const derivative=sub(ratio(1,10),mul(ratio(3,1),mul(factor,sq(A))));
    const bound=sub(add(mul(A,ratio(1,10)),div(n,mul(ratio(30,1),P))),mul(factor,mul(sq(A),A)));
    const gap=sub(a3,bound);
    if(derivative[0]<=0n||gap[0]<=0n)throw Error("Lower variation bound unresolved");
    return {range_upper:Number(r[0])/Number(r[1]),negative_variation_exceeds:Number(n[0])/Number(n[1]),derivative_lower_billionths:low(...derivative),contradiction_gap_lower_billionths:low(...gap)};
  }
  return {actual_nonaccepted_raw:actual.raw.sha256,actual_rho_x_over_sin_x_lower_billionths:low(monotone,Q),
    actual_rho_lower_billionths:low(Q-radius,Q),actual_rho_upper_billionths:((Q+radius)*billion/Q+1n).toString(),
    actual_halfperiod_negative_variation:0,necessary_target_G_01422:[necessary(ratio(6,1),ratio(79,1000),ratio(1212362,100000000)),necessary(ratio(5,1),ratio(388,1000),ratio(1509540,100000000))],
    r119:r119.exact_inputs.map(x=>({name:x.name,levels:[64,256,1024].map(n=>downhill(x,n))}))};
}
import fs from 'node:fs';
const [r119Path,actualPath]=process.argv.slice(2);
if(!actualPath)throw Error("Usage: node geometry_f9f458c8_normal_variation.mjs R119-input.json native-4904-receipt.json");
console.log(JSON.stringify(calculate(...[r119Path,actualPath].map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
