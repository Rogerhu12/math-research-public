// Geometric certificate from the eight-window program.
;(()=>{
// Node.js, no dependencies. BigInt bounds certify the references only.
// Columns: index, multiples of 1e-9, reach lower and diameter upper in 1e-3.
const B=10n**32n,pi=314159265358979323846264338327950n,N=8192
const step=2n*pi/BigInt(N)
function check(b){if(!b)throw Error('missed bound')}
function abs(x){return x<0n?-x:x}
function trig(t) {
 check(abs(t)<4n*B)
 let a=B,b=t,c=a,s=b
 for(let i=1n;i<=36n;i++){
   a=-a*t*t/(B*B*(2n*i)*(2n*i-1n))
   b=-b*t*t/(B*B*(2n*i)*(2n*i+1n))
   c+=a;s+=b
 }
 return [c,s]
}
const tab=Array.from({length:N},(_,i)=>trig(BigInt(i>N/2?i-N:i)*step))
function certify([id,p,R,D]){
 let coeff=p.map(x=>BigInt(x)*(B/1000000000n))
 let L=0n,K=abs(B+coeff.reduce((s,a,j)=>s+BigInt(2*j+2)*a,0n))
 for(let j=0;j<p.length;j++)L+=BigInt((2*j+2)**2)*abs(coeff[j])
 let a=0n,b=0n,c=B,s=0n
 const X=[a],Z=[b]
 for(let i=1;i<=N/4;i++){
  let t=BigInt(i)*step,k=B
  for(let j=0;j<p.length;j++){
   let m=2*j+2,[u,v]=tab[i*m%N]
   t+=v*coeff[j]/B;k+=BigInt(m)*u*coeff[j]/B
  }
  if(abs(k)>K)K=abs(k)
  let [C,S]=trig(t)
  a+=step*(c+C)/(2n*B); b+=step*(s+S)/(2n*B)
  X.push(a);Z.push(b);c=C;s=S
 }
 K=K+L*step/(2n*B)+10n**27n
 check(K*BigInt(R)<1000n*B)
 check(L+K*K/B<180n*B)
 const H=Z[N/4]
 const max=BigInt(D)*B/2000n-step/2n-5n*B/100000n
 const x=[],z=[]
 for(let i=0;i<N;i++){
  let j=i%(N/2);if(j>N/4)j=N/2-j
  check(X[j]**2n+(H-Z[j])**2n<max*max)
  x.push(Number(X[j]/(B/1000000n))*(i>N/2?-1:1))
  z.push(Number((H-Z[j])/(B/1000000n))*(i>N/4&&i<3*N/4?-1:1))
 }
 const gap=Math.floor(R*N/2000)
 let low=1e15
 for(let i=0;i<=N/4;i++)for(let j=gap;j<=N-gap;j++){
  let k=(i+j)%N,u=x[i]-x[k],v=z[i]-z[k]
  check(Math.abs(u)<5000000&&Math.abs(v)<5000000)
  low=Math.min(low,u*u+v*v)
 }
 check(low>(2000*R+780+104)**2)
 return {id,R,D,K:Number(K)/1.e32,low}
}

console.log(JSON.stringify(certify([10,[99655384,515544633,-308762901,-93899932,-63642447,993353,31260915,-14699957,-10413404,1724798,8528152,14096990,2084588,-4335906,1295006,872143,3706146,-429691,-3242159,-811624,-63219,1204437,581330,-713077,164461,551107,789719,657277],226,2054])))
})()
// Node.js. Independent integer intervals for the joint linear pressure, reference 10.
const Z=10n**118n,pi=314159265358979323846264338327950288419716939937510582097494459230n*10n**53n,pu=10n**53n
const P=22
let mode=2, J=3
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
 for(let i=1n;i<=75n;i++){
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
 for(let i=0;i<p.length;i++){
  const m=2*i+2
  let arg=by(t,m)
  while(arg[0]>pi)arg=sub(arg,[2n*pi,2n*pi+2n*pu])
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
 const [sn,cs]=trig(alpha),s=[expand(sn,5n*pad)],c=[expand(cs,5n*pad)]
 for(let j=0;j<P;j++){
   s.push(over(mul(h,conv(k,c,j)),j+1))
   c.push(neg(over(mul(h,conv(k,s,j)),j+1)))
 }
 return {s,c,k}
}

// Three h-scaled Taylor coefficients, including the interpolation remainder.
function seriesProduct(a,b){return [0,1,2].map(i=>conv(a,b,i))}
function seriesDifference(a,b){return a.slice(0,3).map((v,i)=>sub(v,b[i]))}
function seriesScale(a,n){return a.slice(0,3).map(v=>by(v,n))}
function seriesQuotient(a,b){
 const out=[]
 for(let j=0;j<3;j++)out.push(div(sub(a[j],conv(b,out,j,1)),b[0]))
 return out
}
function getShape(R,U,F,s,c,k){
 const A=seriesQuotient(seriesScale(U,3),seriesProduct(seriesProduct(R,R),s))
 const M=seriesQuotient(seriesScale(seriesDifference(seriesQuotient(seriesProduct(U,c),s),seriesProduct(R,F)),3),seriesScale(seriesProduct(R,R),2))
 const N=seriesQuotient(seriesProduct(seriesProduct(A,R),k).map(neg),s)
 return [k,seriesQuotient(s,R),A,M,N]
}
function good(S,lim){
 const [K,L,A,M,N]=S.map(x=>x[0])
 for(let sign of [-1,1]){
  const sc=x=>sign<0?neg(x):x
  const d=sub(lim,sc(K)),e=sub(lim,sc(L))
  const a=mul(A,amplitude),n=mul(N,amplitude),b=mul(M,amplitude)
  let C0=sub(mul(d,e),mul(b,b))[0]
  let C1=abs(add(mul(a,d),mul(n,e)))
  let C2=add(mul(a,n),mul(b,b))[0]
  if(!(d[0]>abs(n)&&e[0]>abs(a)&&C0>0n&&C0+C2>C1&&(C2*2n<=C1||4n*C2*C0>C1*C1)))return false
 }
 return true
}
let lastshape,penalty,linear=0
function pressure(t,rem,S){
 if(!rem){
  if(!good(S,point(limit-penalty)))throw Error("left/right pressure at "+show(t)+" slack "+Number(penalty)/Number(Z))
  lastshape=S;penalty=0n
  return
 }
 if(good(S,point(limit)))return
 const [K,L,A,M,N]=S.map(x=>abs(x[2]))
 const U=K+mul(amplitude,point(N+M))[1],V=L+mul(amplitude,point(A+M))[1]
 penalty=(max(U,V)+3n)/4n
 if(!good(lastshape,point(limit-penalty)))throw Error("left pressure after interpolation at "+show(t)+" slack "+Number(penalty)/Number(Z))
 linear++
}

const amplitude=point(344000n*Z/1000000n),limit=485500n*Z/100000n
function step(t,h,p,state,rem){
 const {s,c,k}=jet(t,h,p,rem?h[1]:0n)
 let [r,u,f]=state
 if(rem){
  r=expand(r,h[1])
  check(r[0]>0n&&s[0][0]>0n)
  let a=mul(h,point(abs(s[0])))
  let b=div(mul(by(h,J),point(abs(k[0]))),mul(r,mul(s[0],s[0])))
  let M=div(add(point(abs(u)),mul(a,point(abs(f)))),sub(one,mul(a,b)))
  let N=add(point(abs(f)),mul(b,M))
  u=expand(u,mul(a,N)[1]);f=expand(f,mul(b,M)[1])
  const w=over(add(mul(r,f),by(div(mul(u,c[0]),s[0]),J)),mode*mode)
  let gain=abs(u)**2n+abs(w)**2n
  G=max(gain,G)
  if(mode===2){
    let A=div(by(u,3),mul(mul(r,r),s[0]))
    let Mix=div(by(sub(div(mul(u,c[0]),s[0]),mul(r,f)),3),by(mul(r,r),2))
    let X=neg(div(mul(mul(A,r),k[0]),s[0]))
    apeak=max(apeak,abs(A));mpeak=max(mpeak,abs(Mix));npeak=max(npeak,abs(X))
  }
 }
 const R=[r],U=[u],F=[f],S=[],B=[],D=[]
 for(let j=0;j<P;j++){
  S.push(conv(s,s,j))
  B.push(conv(R,S,j))
  let v=sub(by(mul(h,conv(k,U,j)),J),conv(B,D,j,1))
  D.push(div(v,B[0]))
  F.push(over(D[j],j+1))
  U.push(over(mul(h,conv(s,F,j)),j+1))
  R.push(over(mul(h,c[j]),j+1))
 }
 if(dop)pressure(t,rem,getShape(R,U,F,s,c,k))
 return [R,U,F].map(A=>rem?A[P]:A.slice(0,P).reduce(add))
}
let dop=false,G=0n,apeak=0n,mpeak=0n,npeak=0n
function solve(lo,hi,m,den=350){
 mode=m;J=m*m-1;dop=(den>400)
 const p=[99655384,515544633,-308762901,-93899932,-63642447,993353,31260915,-14699957,-10413404,1724798,8528152,14096990,2084588,-4335906,1295006,872143,3706146,-429691,-3242159,-811624,-63219,1204437,581330,-713077,164461,551107,789719,657277].map(v=>point(BigInt(v)*(Z/1000000000n)))
 p[0]=[BigInt(lo)*(Z/1000000000000n),BigInt(hi)*(Z/1000000000000n)]
 const k=p.reduce((a,b,j)=>add(a,by(b,2*j+2)),one)
 check(k[0]>50n*Z/100n&&k[1]<15n*Z/10n)
 let t=point(Z/100000000000n)
 const eps=Z/100000000000000000n
 let tp=t
 for(let j=1;j<mode-1;j++)tp=mul(tp,t)
 let state=[mul(t,expand(one,eps)),mul(over(by(mul(mul(mul(tp,t),t),k),mode),mode+1),expand(one,eps)),mul(by(tp,mode),expand(one,eps))]
 let count=0
 penalty=0n;linear=0;G=0n;apeak=0n;mpeak=0n;npeak=0n
 const view=[]
 for(let end of [point(90000n*Z/100000n),over([pi,pi+pu],2)]){
  while(t[1]<end[0]){
   let a=min(t[0]/80n,Z/BigInt(den))
   let last=t[0]+a>=end[0]
   let h=last?sub(end,t):point(a)
   const base=step(t,h,p,state,false)
   const remainder=step(t,h,p,state,true)
   state=base.map((v,j)=>add(v,remainder[j]))
   t=last?end:add(t,h);count++
  }
  let [r,u,f]=state
  const {s,c}=jet(t,point(0n),p,0n)
  const w=over(add(mul(r,f),by(div(mul(u,c[0]),s[0]),J)),mode*mode)
  if(dop){const {s,c,k}=jet(t,point(0n),p,0n);pressure(t,false,getShape([r,zero,zero],[u,zero,zero],[f,zero,zero],s,c,k))}
  if(t[1]<Z){
   check(u[0]>7744119n*Z/10000000n&&u[1]<7744121n*Z/10000000n)
   check(w[0]>4567626n*Z/10000000n&&w[1]<4567628n*Z/10000000n)
  }else if(lo===hi){
   if(lo===99655384064)check(u[0]>37n*Z/10000000000000n)
   else check(u[1]<-21n*Z/10000000000000n)
  }else{
   check(w[0]>-3673844n*Z/10000000n&&w[1]<-3673842n*Z/10000000n)
   check(apeak<928n*Z/100n&&mpeak<759n*Z/100n&&npeak<1206n*Z/100n)
   check(G<(907n*Z/1000n)**2n)
   check(limit*2054n<10000n*Z)
  }
  view.push({lo,hi,m,count,linear,t:show(t),r:show(r),u:show(u),f:show(f),w:show(w),G:Math.sqrt(Number(G))/Number(Z),A:Number(apeak)/Number(Z),M:Number(mpeak)/Number(Z),N:Number(npeak)/Number(Z)})
 }
 return view
}
const lo=99655384064,hi=99655384072
for(let [a,b,m,d] of [[lo,lo,2,350],[hi,hi,2,350],[lo,hi,2,550]]){for(let row of solve(a,b,m,d))console.log(JSON.stringify(row))}
