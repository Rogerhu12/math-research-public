// Node.js. Integer proof of the signed whole-sphere waist data.
const Z=10n**65n,pi=314159265358979323846264338327950288419716939937510582097494459230n
function check(b){if(!b)throw Error('failed')}
function int(i){return [BigInt(i)*Z,BigInt(i)*Z]}
const point=x=>[x,x],one=int(1),zero=int(0)
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]]
const neg=a=>[-a[1],-a[0]]
const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]]
const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b
const abs=a=>max(-a[0],a[1])
const expand=(v,w)=>[v[0]-w,v[1]+w]
const mul=(a,b)=>{
 let l=a[0]*b[0],u=a[1]*b[0],v=a[0]*b[1],w=a[1]*b[1]
 return [min(min(l,u),min(v,w))/Z-1n,max(max(l,u),max(v,w))/Z+1n]
}
function div(a,b){
 check(b[0]>0n)
 return [(a[0]*Z)/(a[0]>=0n?b[1]:b[0])-1n,(a[1]*Z)/(a[1]>=0n?b[0]:b[1])+1n]
}
function by(a,n){let m=BigInt(n);return [a[0]*m,a[1]*m]}
function over(a,n){let m=BigInt(n);return [a[0]/m-1n,a[1]/m+1n]}
const show=a=>a.map(x=>Number(x)/Number(Z))
function trig(a){
 const t=(a[0]+a[1])/2n
 check(-4n*Z<t&&t<4n*Z)
 let c=Z,s=t,x=c,y=s
 for(let i=1n;i<=45n;i++){
  x=-x*t*t/(Z*Z*2n*i*(2n*i-1n))
  y=-y*t*t/(Z*Z*2n*i*(2n*i+1n))
  c+=x;s+=y
 }
 const err=a[1]-a[0]+100000000n
 return [expand(point(s),err),expand(point(c),err)]
}

const c=point(70489425n*(Z/10n**8n))
const v=[1286194120,724720778,250035300,37422756,-1760711,13836,-1126132,-1045207].map(x=>point(BigInt(x)*(Z/10n**9n)))
const N=4096, piI=[pi,pi+1n], h=over(piI,2*N)
const L=v.reduce((z,b,i)=>z+BigInt(2*i+2)*abs(b),0n)
const L2=v.reduce((z,b,i)=>z+BigInt((2*i+2)**2)*abs(b),0n)
const ext=mul(mul(point(L2),h),over(h,8))[1]
const dturn=mul(over(h,2),point(L))[1]
let lo=9n*Z,hi=0n,dx=[],dy=[],x=zero,y=zero
for(let i=0;i<N;i++){
 const q=over(by(h,2*i+1),2)
 let turn=one,a=q
 for(let j=0;j<v.length;j++){
  let b=by(q,2*j+2)
  while(b[0]>pi)b=sub(b,by(piI,2))
  const [s,r]=trig(b)
  a=add(a,over(mul(s,v[j]),2*j+2))
  turn=add(turn,mul(r,v[j]))
 }
 const bound=expand(turn,dturn)
 const k=div(expand(turn,ext),c)
 lo=min(lo,k[0]);hi=max(hi,k[1])
 const [s,r]=trig(a)
 const delta=mul(point(abs(bound)),over(h,2))[1]
 const w=mul(h,c)
 dx.push(mul(w,expand(s,delta)))
 dy.push(mul(w,expand(r,delta)))
 x=add(x,dx[i])
 y=add(y,dy[i])
}
check(lo>32311n*Z/100000n&&hi<467369n*Z/100000n)
check(x[0]>959n*Z/1000n&&x[1]<960n*Z/1000n)
check(y[0]>351n*Z/1000n&&y[1]<352n*Z/1000n)
check(sub(x,y)[0]>607n*Z/1000n)
console.log(JSON.stringify({curvature:show([lo,hi]),x:show(x),y:show(y),gap:show(sub(x,y))}))
let z=zero,rr=0n
for(let i=0;i<N;i++){
 const next=add(z,dy[i])
 // x decreases and y increases on this interval
 rr=max(rr,add(mul(x,x),mul(next,next))[1])
 x=sub(x,dx[i]);z=next
}
check(rr<961n**2n*Z/1000000n)
console.log(JSON.stringify({radiusSquaredUpper:show(point(rr))[1]}))

function residual(m,num,den){
 let a=1n,b=num,s=1n
 for(let j=1;j<m;j++){
  const t=2n*num*b-den*den*a
  s*=den;a=b;b=t
 }
 return [s*den,b]
}
let [u,w]=residual(27,467369n+32311n,467369n-32311n)
check(u*1000000000n < 970n*w)
const E=v.reduce((r,a,i)=>i%2?r+a[0]:r,Z)
const O=v.reduce((r,a,i)=>i%2?r:r+a[0],0n)
for(let m of [6,12,25,26]){
 const [p,q]=residual(m+1,E,O)
 const b=1000000000n*p/q
 if(m===6)check(b>=46093000n)
 if(m===12)check(b>=1822100n)
 if(m===25)check(b>=1660n)
 console.log({degree:m,lowerBillionths:Number(b)})
}
