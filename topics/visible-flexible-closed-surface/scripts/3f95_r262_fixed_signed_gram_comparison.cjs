'use strict';
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a;}
function Q(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
function add(a,b){return Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function neg(a){return [-a[0],a[1]];}
function sub(a,b){return add(a,neg(b));}
function mul(a,b){return Q(a[0]*b[0],a[1]*b[1]);}
function div(a,b){return Q(a[0]*b[1],a[1]*b[0]);}
function cmp(a,b){return a[0]*b[1]-b[0]*a[1];}
function sqrtCeil(a){if(a<0n)throw Error('negative integer square root');if(a<=1n)return a;let l=0n,h=1n<<BigInt(Math.ceil(a.toString(2).length/2));while(h-l>1n){const t=(l+h)/2n;if(t*t<a)l=t;else h=t;}return h;}
function maxeig(m){
  const d=m[0][1]*m[1][1]*m[2][1], [x,y,z]=m.map(v=>v[0]*(d/v[1]));
  return Q(x+z+sqrtCeil((x-z)**2n+4n*y*y),2n*d);
}
function run(r,s,eta,A,epsilon){
  const R=[r,s,neg(r)],basis=[add(Q(1),r),s,sub(Q(1),r)];
  let upper;
  for(const sig of [-1,1]){
    const x=maxeig(A.map((v,i)=>sub(mul(Q(sig),v),mul(epsilon,R[i]))));
    if(!upper||cmp(x,upper)>0n)upper=x;
  }
  const excess=sub(upper,epsilon),scale=excess[0]>=0n?sub(Q(1),eta):add(Q(1),eta);
  const E=add(epsilon,div(excess,scale));
  for(const sig of [-1,1]){
    const [a,b,c]=basis.map((v,i)=>add(mul(E,v),mul(Q(sig),A[i])));
    if(a[0]<0n||c[0]<0n||cmp(mul(a,c),mul(b,b))<0n)throw Error('generalized signed bound failed');
  }
  return {bound:E,excess};
}
function fixture(){
  let positive=0,negative=0,total=0;
  for(let n=1;n<=4;n++)for(let m=0;m<=3;m++)
    for(let h=-5;h<=5;h++)for(let k=-3;k<=3;k++)for(let j=-3;j<=3;j++){
      const {excess}=run(Q(n*n-m*m,100),Q(2*n*m,100),Q(n*n+m*m,100),[Q(h,1000),Q(k,1000),Q(j,1000)],Q(9,2000));
      if(excess[0]>=0n)positive++;else negative++;total++;
    }
  const x=run(Q(1,5),Q(0),Q(1,5),[Q(3,625),Q(0),Q(0)],Q(9,2000));
  if(cmp(x.bound,Q(1,250))!==0n)throw Error('the anisotropic diagonal case should be exact');
  return {exact_positive_semidefinite_comparisons:2*total,positive,negative,diagonal_case:String(x.bound[0])+'/'+String(x.bound[1]),former_rank_bound:'3/500'};
}
module.exports={fixture};
if(require.main===module)process.stdout.write(JSON.stringify(fixture())+'\n');