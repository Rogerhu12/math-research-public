// Run with Node or any JS runtime supporting BigInt. All integer inequalities.
function actualWave(){
  const scale=10n**12n,N=1024n;
  const floor=(a,b)=>a/b, ceil=(a,b)=>(a+b-1n)/b;
  const hi=(a,b)=>ceil(a*b,scale),lo=(a,b)=>a*b/scale;
  const root=a=>{let left=0n,right=1n;while(right*right<=a)right*=2n;
    while(right-left>1n){let t=(left+right)/2n;if(t*t>a)right=t;else left=t}return left}
  // Outward bounds in units 10^-6. G is J_{uu} in the cubic spline basis,
  // ordered from the waist, u=1-y. All knots are integer in t=17u.
  const G=[0n,49412n,5522684n,3388340n,19596n,15812970n]
  const Llo=2246839n,Lhi=2246841n,Clo=968485n,Chi=968487n
  const k0=287049n*1000000n,k1=287051n*1000000n
  const mm=1000000n
  // Enclose j''(s) using the original spline supports, never differentiating
  // approximate positions. j=J/C and s=L*u.
  const low=G.map((x,i)=>i?(x-2n)*scale*mm*mm/(Lhi*Lhi*Chi):0n)
  const high=G.map((x,i)=>i?ceil((x+2n)*scale*mm*mm,Llo*Llo*Clo):0n)
  const ht=ceil(scale*Lhi,mm*N*17n),lt=scale*Llo/(mm*N*17n)
  const knot=i=>i>3n?(i-3n)*N:0n
  function range(i){
    const n=i/N,first=Number(n)
    let a=low.slice(first,first+4),b=high.slice(first,first+4)
    for(let r=1;r<=3;r++)for(let h=3;h>=r;h--){
      let v=n+BigInt(h),x=knot(v),y=knot(v+BigInt(4-r))
      a[h]=((y-i-1n)*a[h-1]+(i-x)*a[h])/(y-x)
      b[h]=ceil((y-i)*b[h-1]+(i+1n-x)*b[h],y-x)
    }
    return [a[3],b[3]]
  }
  let U=scale,p=0n,q=0n,w=0n,g=0n
  for(let i=0n;i<5n*N/2n;i++){
    const [a,b]=range(i)
    let q2=q+hi(b,ht)
    U+=hi(q2,ht)
    const upper=hi(k1,k1)-lo(p,p),lower=lo(k0,k0)-hi(q2,q2)
    if(lower<=0n)throw Error("vertical slope")
    const f=ceil(b*scale,root(scale*lower))
    if(f>g)g=f
    w+=lo(lt,root(a*scale*scale/hi(upper,U)))
    p+=lo(a,lt);q=q2
  }
  return [w,g,hi(g,295000000000n),q,U].map(String)
}

console.log(actualWave().join(" "));
