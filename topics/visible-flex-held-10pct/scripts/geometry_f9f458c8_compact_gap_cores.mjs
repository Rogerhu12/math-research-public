// Exact Bernstein certification of three physical odd-gap support inputs.
const denominator=1000000000000n;
const targets=[
  {
    "name": "same_G_M48",
    "g": "142959706000",
    "rho_floor_1e4": 935,
    "rho_ceiling_1e4": 48720,
    "numerators": [
      "123920000000",
      "-26653730578",
      "18166470900",
      "-2990537301",
      "1584541822",
      "-2183058088",
      "-605758903",
      "305424524",
      "232220991",
      "622058059",
      "-241396335",
      "-72662147",
      "-263709547",
      "17270387",
      "116506346",
      "61598486",
      "57486802",
      "-89896343",
      "-18164592",
      "-32093510",
      "31726093",
      "25589704",
      "-1010",
      "146344",
      "-22591519",
      "6031340",
      "-1980897",
      "8484973",
      "261676",
      "-3680970",
      "762054",
      "-2849325",
      "4068206",
      "-1413959",
      "650463",
      "-1224436",
      "-517254",
      "1141717",
      "-227935",
      "877524",
      "-834365",
      "-26658",
      "-203261",
      "59082",
      "299585",
      "-82051",
      "96680",
      "-122777"
    ]
  },
  {
    "name": "near_G_M24",
    "g": "142200000000",
    "rho_floor_1e4": 1047,
    "rho_ceiling_1e4": 48820,
    "numerators": [
      "123800000000",
      "-25322404708",
      "17574473590",
      "-3218232460",
      "1270886652",
      "-2023205768",
      "-354402262",
      "363380372",
      "211257494",
      "403896493",
      "-247258918",
      "-55912031",
      "-138210204",
      "52453454",
      "66861074",
      "14452379",
      "6228782",
      "-38622380",
      "2997612",
      "-2182466",
      "9091076",
      "674065",
      "-1924896",
      "-173199"
    ]
  },
  {
    "name": "lower_G_M24",
    "g": "141000000000",
    "rho_floor_1e4": 1197,
    "rho_ceiling_1e4": 46680,
    "numerators": [
      "123500000000",
      "-24655120971",
      "16959894508",
      "-3107644174",
      "1028681483",
      "-1843124074",
      "-383008793",
      "447644745",
      "173343249",
      "381012342",
      "-259312054",
      "-66459145",
      "-108429853",
      "48748231",
      "78201602",
      "-44794",
      "4372996",
      "-39563494",
      "4606315",
      "2999250",
      "6218627",
      "1967586",
      "-4568080",
      "1045639"
    ]
  }
];
const positiveDepth=19;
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

function certificate(input) {
 const d=denominator, coeff=input.numerators.map(BigInt), G=BigInt(input.g);
 if(10000000n*coeff[0]<=d || 250n*coeff[0]>=31n*d)
   throw Error("Original primary coefficient outside its search domain");
 let h=[d],rho=[d],last=[1n],T=[0n,1n],slope=0n;
 for(let j=1;j<=coeff.length;j++){
   const a=coeff[j-1],m=3n*BigInt(j),density=(1n-m*m)*a;
   h=sum(h,scale(T,a));rho=sum(rho,scale(T,density));
   slope+=m*(density<0n?-density:density);
   [last,T]=[T,sum([0n,...scale(T,2n)],scale(last,-1n))];
 }
 const exactG=coeff.reduce((s,v,i)=>s+(i%2===0?v:0n),0n);
 if(exactG!==G)throw Error('Odd support sum changed');
 const hx=h.slice(1).map((v,i)=>v*BigInt(i+1));
 const rad2=sum(mul(h,h),scale(mul([1n,0n,-1n],mul(hx,hx)),9n));
 const lo=BigInt(input.rho_floor_1e4),hi=BigInt(input.rho_ceiling_1e4);
 const bernstein={
   rho_lower:certifyPositive(sum(scale(rho,10000n),[-lo*d])),
   rho_upper:certifyPositive(sum([hi*d],scale(rho,-10000n))),
   support_lower_0_82:certifyPositive(sum(scale(h,100n),[-82n*d])),
   position_squared_upper_1_25:certifyPositive(sum([125n*d*d],scale(rad2,-100n)))
 };
 // Native 8192-angle guard, using pi<355/113.
 const guardNumer=lo*d*113n*8192n-10000n*355n*slope;
 const guardDenom=10000n*d*113n*8192n;
 if(guardNumer*100n<=guardDenom)throw Error('Native guard failed the 0.01 margin');
 return {name:input.name,modes:coeff.length,common_denominator:String(d),
   integer_normal_support_numerators:input.numerators,exact_odd_sum_numerator:String(G),
   exact_support_gap_numerator:String(2n*G),rho_lower_than_true:String(lo)+'/10000',
   rho_upper_than_true:String(hi)+'/10000',native_slope_sum_numerator:String(slope),
   native_positivity_margin_lower:String(guardNumer)+'/'+String(guardDenom),bernstein};
}
const output={scope:'Three rational candidate nuclei and continuous geometry, no radial BVP certification',
 exact_inputs:targets.map(certificate)};
console.log(JSON.stringify(output,null,2));
