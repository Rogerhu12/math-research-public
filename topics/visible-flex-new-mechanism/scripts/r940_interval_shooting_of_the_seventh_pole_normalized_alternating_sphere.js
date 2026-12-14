// Node.js. Interval Taylor solve of the regular alternating mode, reference 7.
const Z=10n**65n,pi=314159265358979323846264338327950288419716939937510582097494459230n
const P=24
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
function conv(a,b,i,start=0){
 let q=zero
 for(let j=start;j<=i;j++)q=add(q,mul(a[j],b[i-j]))
 return q
}
function jet(t,h,p,pad){
 let alpha=t
 const k=Array.from({length:P},(_,j)=>j?zero:one)
 for(let i=0;i<9;i++){
  const m=2*i+2
  let arg=by(t,m)
  while(arg[0]>pi)arg=sub(arg,[2n*pi,2n*pi+2n])
  let [sn,cs]=trig(arg)
  alpha=add(alpha,mul(p[i],sn))
  sn=expand(sn,pad*BigInt(m))
  cs=expand(cs,pad*BigInt(m))
  let g=by(p[i],m),step=by(h,m)
  for(let j=0;j<P;j++){
   k[j]=add(k[j],mul(g,[cs,neg(sn),neg(cs),sn][j%4]))
   g=over(mul(g,step),j+1)
  }
 }
 const [sn,cs]=trig(alpha),s=[expand(sn,4n*pad)],c=[expand(cs,4n*pad)]
 for(let j=0;j<P;j++){
   s.push(over(mul(h,conv(k,c,j)),j+1))
   c.push(neg(over(mul(h,conv(k,s,j)),j+1)))
 }
 return {s,c,k}
}
function step(t,h,p,state,rem){
 const {s,c,k}=jet(t,h,p,rem?h[1]:0n)
 let [r,u,f]=state
 if(rem){
  r=expand(r,h[1])
  check(r[0]>0n&&s[0][0]>0n)
  let a=mul(h,point(abs(s[0])))
  let b=div(mul(by(h,3),point(abs(k[0]))),mul(r,mul(s[0],s[0])))
  let M=div(add(point(abs(u)),mul(a,point(abs(f)))),sub(one,mul(a,b)))
  let N=add(point(abs(f)),mul(b,M))
  u=expand(u,mul(a,N)[1]);f=expand(f,mul(b,M)[1])
 }
 const R=[r],U=[u],F=[f],S=[],B=[],D=[]
 for(let j=0;j<P;j++){
  S.push(conv(s,s,j))
  B.push(conv(R,S,j))
  let v=sub(by(mul(h,conv(k,U,j)),3),conv(B,D,j,1))
  D.push(div(v,B[0]))
  F.push(over(D[j],j+1))
  U.push(over(mul(h,conv(s,F,j)),j+1))
  R.push(over(mul(h,c[j]),j+1))
 }
 return [R,U,F].map(A=>rem?A[P]:A.slice(0,P).reduce(add))
}
function solve(lo,hi){
 const p=[0,454407564,-312326700,29824113,72338215,-62663286,-6385951,-4426797,-11337792].map(v=>point(BigInt(v)*(Z/1000000000n)))
 p[0]=[BigInt(lo)*(Z/1000000000000n),BigInt(hi)*(Z/1000000000000n)]
 const k=p.reduce((a,b,j)=>add(a,by(b,2*j+2)),one)
 check(k[0]>9n*Z/10n&&k[1]<Z)
 let t=point(Z/1000000000n)
 const eps=Z/1000000000000000n
 const t2=mul(t,t),t3=mul(t2,t)
 let state=[mul(t,expand(one,eps)),mul(over(by(mul(t3,k),2),3),expand(one,eps)),mul(by(t,2),expand(one,eps))]
 let count=0
 for(let end of [point(9975n*Z/10000n),over([pi,pi+1n],2)]){
  while(t[1]<end[0]){
   let a=min(t[0]/50n,Z/250n)
   let last=t[0]+a>=end[0]
   let h=last?sub(end,t):point(a)
   const base=step(t,h,p,state,false)
   const remainder=step(t,h,p,state,true)
   state=base.map((v,j)=>add(v,remainder[j]))
   t=last?end:add(t,h);count++
  }
  let [r,u,f]=state
  const {s,c}=jet(t,point(0n),p,0n)
  const w=over(add(mul(r,f),by(div(mul(u,c[0]),s[0]),3)),4)
  if(count===1165){
   check(u[0]>1062182156n*Z/1000000000n&&u[1]<1062182158n*Z/1000000000n)
   check(w[0]>686481852n*Z/1000000000n&&w[1]<686481854n*Z/1000000000n)
  }else{
   check(count===1309)
   if(lo===hi){if(lo===88039969084)check(u[0]>2n*Z/10000000000000n)
    else check(u[1]<-15n*Z/10000000000000n)}
   check(w[0]>-527006964n*Z/1000000000n&&w[1]<-527006954n*Z/1000000000n)
  }
  console.log(JSON.stringify({lo,hi,count,t:show(t),r:show(r),u:show(u),f:show(f),w:show(w)}))
 }
}
solve(88039969084,88039969084)
solve(88039969086,88039969086)
solve(88039969084,88039969086)
