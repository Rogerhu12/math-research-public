function checkOriginalRobertNonlinearity(){
 const R=120,scale=10n**12n,pow=(a,n,m)=>{let r=1n;for(a%=m;n;n>>=1n,a=a*a%m)if(n&1n)r=r*a%m;return r;},floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
 const gcd=(a,b)=>{a=a<0n?-a:a;for(;b;){const c=a%b;a=b;b=c;}return a;},rat=(a,b=1n)=>{if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];},mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],lt=(a,b)=>a[0]*b[1]<b[0]*a[1],rp=(a,n)=>{let r=rat(1n);for(let j=0;j<n;j++)r=mul(r,a);return r;};
 const intervals={137:{3:[rat(760n,1000n),rat(870n,1000n)],5:[rat(102706n,100000n),rat(102708n,100000n)]},219:{3:[rat(1148n,1000n),rat(1259n,1000n)],5:[rat(97892n,100000n),rat(97895n,100000n)]}};
 const expected={"137,3":"815316764094","137,5":"1027071828107","219,3":"1203271171015","219,5":"978932326377"}, rows=[];
 for(const [d,fs]of [[137,[137]],[219,[3,73]]])for(const n of[3,5]){
  let sum=0n,count=0;
  for(let a=-R;a<=R;a++)for(let b=-R;b<=R;b++){
   const m=a*a+b*b;if(m>R*R||b%2!==0||((a+b-1)%4+4)%4!==0)continue;
   let w=1n;for(const f of fs){const v=pow(BigInt(m),BigInt((f-1)/2),BigInt(f));w*=v===BigInt(f-1)?-1n:v;}
   let x=1n,y=0n;for(let k=0;k<n;k++){const xx=BigInt(a)*x+BigInt(b)*y;y=BigInt(a)*y-BigInt(b)*x;x=xx;}
   sum+=floor(scale*w*x,BigInt(m)**BigInt(n));count++;
  }
  if(count!==5658||sum.toString()!==expected[d+","+n])throw Error("finite Euler sum mismatch");
  const tail=mul(mul(rat(44n,7n*BigInt(n-2)),rp(rat(12071n,12000n),n)),rp(rat(100n,11929n),n-2));
  const lo=add(rat(sum,scale),neg(tail)),hi=add(rat(sum+BigInt(count),scale),tail),bounds=intervals[d][n];
  if(!lt(bounds[0],lo)||!lt(hi,bounds[1]))throw Error("rational tail interval failed");
  rows.push({d,n,count,floorSum:sum.toString(),rationalTail:tail.map(String),enclosure:bounds.map(a=>a.map(String))});
 }
 let lower=mul(mul(rat(219n**2n,137n**2n),intervals[219][5][0]),intervals[137][3][0]);
 const denom=mul(intervals[219][3][1],intervals[137][5][1]);lower=mul(lower,[denom[1],denom[0]]);
 if(!lt(rat(146n,100n),lower))throw Error("separation failed");
 return{radius:R,scale:scale.toString(),tailConstants:{piUpper:"22/7",sqrt2Over2Upper:"71/100"},rows,ratioLower:lower.map(String),strictlyGreaterThan:"1.46"};
}

console.log(JSON.stringify(checkOriginalRobertNonlinearity(), null, 2));
