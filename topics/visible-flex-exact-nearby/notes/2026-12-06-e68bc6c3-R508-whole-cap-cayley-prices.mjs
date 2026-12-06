const unit = 1n << 128n;
function ceil(n, d) { return (n+d-1n)/d; }
function ratio(n,d) { return ceil(n*unit,d); }
function product(a,b) { return ceil(a*b,unit); }
function integerRoot(n,k) {
  let lo=0n,hi=1n;
  while(hi**k<=n) hi*=2n;
  while(hi-lo>1n) {
    const x=(hi+lo)/2n;
    if(x**k<=n) lo=x;
    else hi=x;
  }
  return lo;
}
function coefficient(N,p,den,U) {
  const s=ratio(p*1000n,den*1000n), sq=integerRoot(product(U,s)*unit,2n)+1n;
  const nz=integerRoot(N*N*unit**3n,3n);
  const add=ceil(64n*unit*unit,100n*nz);
  return s+product(sq+add,sq+add);
}
const rows=[
  [8192,2741,4355,1417,4651,11314,55970],
  [16384,2717,4323,1405,4617,11211,55551],
  [65536,2560,4282,1324,4573,10560,55015],
  [262144,2557,1191,1322,1272,10546,15302],
  [1048576,2499,1190,1292,1271,10306,15288]
];
for(const row of rows){
  const [N,s,n,...quoted]=row.map(BigInt);
  const estimates=[
    coefficient(N,s,1940n,ratio(271n,100000n)),
    coefficient(N,n,939n,ratio(271n,100000n)),
    coefficient(N,s,1940n,7n*unit),
    coefficient(N,n,939n,ratio(11063n,1000n))
  ];
  if(estimates.some((z,i)=>1000n*z>=quoted[i]*unit)) throw Error('upper price at '+N);
  console.log(String(N),...estimates.map(z=>String(ceil(1000n*z,unit))));
}
