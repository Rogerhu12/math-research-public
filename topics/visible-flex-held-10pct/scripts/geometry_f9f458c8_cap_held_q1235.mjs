// Frozen integer inputs, direct standalone Node/JavaScript execution.
// Exact Bernstein bounds on a rational finite support at lambda=0.
const coefficients=[123500000,-27892984,16934251,-3568411,2405368,-2070547,-2320,-220289,226435,212457,-18036,2190,-83514,4957,-3950,17029,2883,-331,-1514,-923,103,20].map(BigInt);
const d=1000000000n;
const positiveDepth=8;
function sum(a,b){
  return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));
}
const scale=(p,v)=>p.map(x=>x*v);
function mul(p,q){
  let r=Array(p.length+q.length-1).fill(0n);
  for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]+=p[i]*q[j];
  return r;
}
const choose=(n,k)=>{
  let v=1n;
  for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);
  return v;
};
function certifyPositive(p){
  // Power basis in x=2t-1, transformed to integer numerators in the
  // Bernstein basis of degree n with a common positive denominator n!.
  const n=p.length-1;
  let factorial=1n;
  for(let i=2;i<=n;i++)factorial*=BigInt(i);
  const power=Array(n+1).fill(0n);
  for(let i=0;i<=n;i++)for(let j=0;j<=i;j++)
    power[j]+=p[i]*choose(i,j)*(1n<<BigInt(j))*((i-j)%2?-1n:1n);
  const b=Array.from({length:n+1},(_,k)=>{
    let s=0n;
    for(let j=0;j<=k;j++)s+=power[j]*choose(k,j)*(factorial/choose(n,j));
    return s;
  });
  let leaf=0,deep=0;
  function check(values,level){
    if(values.every(z=>z>0n)){leaf++;deep=Math.max(deep,level);return;}
    if(level>=positiveDepth)throw Error('positive control hull unresolved');
    const left=[],right=[];
    let row=values.slice();
    for(let j=0;j<=n;j++){
      const factor=1n<<BigInt(n-j);
      left.push(row[0]*factor);right.push(row[row.length-1]*factor);
      if(j<n)row=row.slice(1).map((v,i)=>v+row[i]);
    }
    check(left,level+1);check(right.reverse(),level+1);
  }
  check(b,0);
  return {leaves:leaf,maximum_depth:deep};
}
let h=[d],rho=[d],last=[1n],T=[0n,1n];
for(let i=1;i<=coefficients.length;i++){
  const a=coefficients[i-1];
  h=sum(h,scale(T,a));
  rho=sum(rho,scale(T,(1n-9n*BigInt(i)**2n)*a));
  [last,T]=[T,sum([0n,...scale(T,2n)],scale(last,-1n))];
}
const hx=h.slice(1).map((c,i)=>c*BigInt(i+1));
const abs2=sum(mul(h,h),scale(mul([1n,0n,-1n],mul(hx,hx)),9n));
const evidence={
  rho_above_0_1505:certifyPositive(sum(scale(rho,2000n),[-301n*d])),
  rho_below_5_939:certifyPositive(sum([5939n*d],scale(rho,-1000n))),
  support_above_0_8234:certifyPositive(sum(scale(h,5000n),[-4117n*d])),
  radius_squared_below_1_231:certifyPositive(sum([1231n*d*d],scale(abs2,-1000n)))
};
const odd=coefficients.reduce((s,v,i)=>s+(i%2===0?v:0n),0n);
const gap=2n*odd;
// D* = 71/25, whole column length 143/250, so its half-height is .286.
if(!(gap*250n<143n*d/2n && gap*250n>71n*d))throw Error('diameter margin missing');
const output={scope:'Exact lambda=0 core and cap-held column witness; no prefix or tail BVP accepted.',
  q_num:'123500000',common_denominator:d.toString(),modes:coefficients.length,
  integer_normal_support_numerators:coefficients.map(String),
  pure_rotation_stabilizer:'C3',phase:'pi/3',whole_column_length:'143/250',
  cap_height_or_sphere_global_tests:'on the same complete marked closed surface',
  exact_horizontal_support_gap:gap.toString()+'/'+d.toString(),whole_D_budget:'71/25',
  certificate:evidence};
console.log(JSON.stringify(output,null,2));
