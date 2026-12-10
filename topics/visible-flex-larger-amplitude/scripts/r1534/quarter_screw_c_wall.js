// Real, outward-rounded fixed-point intervals. Requires only Node.js BigInt.
function certifyS4TotalCurvature() {
  const Q=1n<<62n;
  function floor(a,b) {const t=a/b;return a<0n && a%b!==0n?t-1n:t;}
  function ceil(a,b) {return -floor(-a,b);}
  function R(i,j=1) {const a=BigInt(i)*Q,b=BigInt(j);return [floor(a,b),ceil(a,b)];}
  function add(a,b) {return [a[0]+b[0],a[1]+b[1]];}
  function neg(a) {return [-a[1],-a[0]];}
  function sub(a,b) {return add(a,neg(b));}
  function mul(a,b) {
    const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    let lo=t[0],hi=t[0];for(const v of t){if(v<lo)lo=v;if(v>hi)hi=v;}
    return [floor(lo,Q),ceil(hi,Q)];
  }
  function div(a,b) {const k=BigInt(b);return [floor(a[0],k),ceil(a[1],k)];}
  function sq(a) {return mul(a,a);}
  function inflate(a,ulps) {return [a[0]-ulps,a[1]+ulps];}
  const one=R(1),zero=R(0),err=128n; // 2^-55 in these units
  function atanReciprocal(b) {
    const z=R(1,b),z2=sq(z);let p=z,v=zero;
    for(let i=0;i<22;i++){const t=div(p,2*i+1);v=i%2?sub(v,t):add(v,t);p=mul(p,z2);}
    return inflate(v,err); // (1/5)^45/45 < 2^-55
  }
  const pi=sub(mul(R(16),atanReciprocal(5)),mul(R(4),atanReciprocal(239)));
  if(pi[0]<R(31415,10000)[0]||pi[1]>R(22,7)[1])throw Error("pi");
  function sinPi(a,b) {
    a=((a%(2*b))+2*b)%(2*b);if(a>b)a-=2*b;
    if(2*a>b)a=b-a;else if(2*a< -b)a=-b-a;
    const x=mul(pi,R(a,b)),x2=sq(x);let z=one;
    for(let j=11;j>=1;j--)z=sub(one,div(mul(x2,z),(2*j)*(2*j+1)));
    // Taylor through degree 23; (8/5)^25 / 25! < 2^-55.
    return inflate(mul(x,z),err);
  }
  const cosPi=(a,b)=>sinPi(2*a+b,2*b);
  const N=512,H=32,dt=div(pi,4*N),table=[];
  function profile(numer,den,shift) {
    let u=zero;
    for(let k=1;k<=3;k++){
      u=add(u,mul(R(4-k,2),cosPi(k*(4*numer-shift*den/4),den)));
    }
    return u;
  }
  for(let i=0;i<N;i++){
    const a=2*i+1,b=4*N;
    const t=add(add(mul(R(8,5),cosPi(2*a,b)),mul(R(11,20),sinPi(2*a,b))),mul(R(-9,20),cosPi(6*a,b)));
    const f=mul(R(97,100),profile(a,b,5)),g=mul(R(31,50),profile(a,b,1));
    table.push([t,f,g]);
  }
  let min=Q*2n;
  for(let j=0;j<=H;j++)for(const cc of [40,41]){
    const h=R(j,H);let w=one,x=zero,y=zero,z=zero;
    for(const [t,f,g] of table) {
      const k=add(add(one,R(cc,40)),add(mul(sub(one,h),f),mul(h,g)));
      const X=mul(dt,t),Z=mul(dt,k),v=add(sq(X),sq(Z));
      if(v[0]<0n||v[1]>R(1,1000)[1])throw Error("exponential range");
      let co=one,si=one;
      for(let l=3;l>=1;l--){
        co=sub(one,div(mul(v,co),(2*l-1)*(2*l)));
        si=sub(one,div(mul(v,si),(2*l)*(2*l+1)));
      }
      // On v in [0,1/1000], v^4/8!<2^-55 and v^4/9!<2^-55.
      co=inflate(co,err);si=inflate(si,err);
      const ib=mul(X,si),kb=mul(Z,si);
      [w,x,y,z]=[sub(sub(mul(w,co),mul(x,ib)),mul(z,kb)),
        add(add(mul(w,ib),mul(x,co)),mul(y,kb)),
        add(sub(mul(y,co),mul(x,kb)),mul(z,ib)),
        add(sub(mul(w,kb),mul(y,ib)),mul(z,co))];
    }
    if(z[0]<min)min=z[0];
    if(z[0]<=R(711,1000)[1])throw Error("z bound");
  }
  // Node lower bound after the analytical ODE step error, both interpolation errors, sqrt(1/2).
  const L=div(pi,2);
  const ode=div(mul(R(14),mul(sq(L),L)),N*N);
  const dh=div(sq(div(mul(L,R(353,100)),2)),8*H*H);
  const dc=div(sq(L),32*40*40);
  const lower=sub(sub(sub(sub([min,min],ode),dh),dc),R(707107,1000000));
  if(lower[0]<=R(3,1000)[1])throw Error("full rectangle");
  return {N,H,nodes:2*(H+1),scale:Q.toString(),minZLower:min.toString(),fullGLower:lower[0].toString()};
}

if (require.main === module) process.stdout.write(JSON.stringify(certifyS4TotalCurvature())+"\n");
