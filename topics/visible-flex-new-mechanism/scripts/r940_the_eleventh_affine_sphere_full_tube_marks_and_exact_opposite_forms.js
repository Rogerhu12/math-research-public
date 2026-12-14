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

console.log(JSON.stringify(certify([11,[119545566,490295726,-375171822,-60945177,-66190138,12811262,37033701,-25656526,2712898,-837687,7023323,15258895,-1051320,2197108,-1313145,577146,5193393,-1960491,541795,-1457898,74021,1283683,-533323,716037],218,2046])))
})()

// Node.js. Independent integer intervals for the true positions and normal bounds, reference 11.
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
 const w=seriesScale(seriesProduct(U,c),3)
 const T=seriesQuotient(w,s)
 const RF=seriesProduct(R,F)
 const W=RF.map((v,j)=>over(add(v,T[j]),4))
 const U1=seriesProduct(U,s),W1=seriesProduct(W,c)
 const b=seriesQuotient(U1.map((v,j)=>add(over(by(v,3),2),by(W1[j],2))),R)
 return [k,seriesQuotient(s,R),A,M,N,F,b,seriesProduct(s,F).map(x=>over(x,2))]
}
let iminus=zero,iplus=zero
function mass(h,r,s,c,u,w,f){
 const X=by(mul(c,mul(u,mul(u,u))),5)
 const Y=by(mul(s,mul(w,mul(u,u))),6)
 const U=by(mul(c,mul(u,mul(w,w))),4)
 const V=by(mul(r,mul(w,mul(f,sub(mul(s,w),mul(u,c))))),28)
 iminus=add(iminus,mul(h,sub(X,Y)))
 iplus=add(iplus,mul(h,sub(add(X,Y),over(add(U,V),3))))
}
const samples={},height=[1010253n*Z/1000000n,1010255n*Z/1000000n]
const rows=[]
function radius(r,z,u,w){
 const h=sub(height,z)
 for(let n of [369n,-369n]){
  const x=add(r,over(by(n>0n?u:neg(u),369),1000)),y=add(h,over(by(n>0n?w:neg(w),369),1000))
  if(abs(x)**2n+abs(y)**2n>=(1061n*Z/1000n)**2n)throw Error("rad "+show(z))
 }
}
function save(n,i,v){
 const w=v.map(x=>{
  if(x[1]-x[0]>Z/1000000n||abs(x)>4n*Z)throw Error('center '+show(x))
  return show(x).reduce((u,v)=>(u+v)/2)
 })
 ;(samples[n]??=[])[i]=w
}
function pressure(t,rem,S){
 let inp=S.map((v)=>v.slice(0,3).map(show))
 if(rem)rows[rows.length-1].push(inp)
 else rows.push([show(t),inp])
}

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
  if(dop)mass(h,r,s[0],c[0],u,w,f)
  let gain=abs(u)**2n+abs(w)**2n
  G=max(gain,G)
  if(mode===2){
    let A=div(by(u,3),mul(mul(r,r),s[0]))
    let Mix=div(by(sub(div(mul(u,c[0]),s[0]),mul(r,f)),3),by(mul(r,r),2))
    let X=neg(div(mul(mul(A,r),k[0]),s[0]))
    apeak=max(apeak,abs(A));mpeak=max(mpeak,abs(Mix));npeak=max(npeak,abs(X))
  }
 }
 const R=[r],U=[u],F=[f],Z0=[state[3]],S=[],B=[],D=[]
 for(let j=0;j<P;j++){
  S.push(conv(s,s,j))
  B.push(conv(R,S,j))
  let v=sub(by(mul(h,conv(k,U,j)),J),conv(B,D,j,1))
  D.push(div(v,B[0]))
  F.push(over(D[j],j+1))
  U.push(over(mul(h,conv(s,F,j)),j+1))
  R.push(over(mul(h,c[j]),j+1));Z0.push(over(mul(h,s[j]),j+1))
 }
 if(dop){
  if(!rem)radius(r,state[3],u,over(add(mul(r,f),by(div(mul(u,c[0]),s[0]),3)),4))
  else check(r[1]<105n*Z/100n)
  pressure(t,rem,getShape(R,U,F,s,c,k))
 }
 return [R,U,F,Z0].map(A=>rem?A[P]:A.slice(0,P).reduce(add))
}
let dop=false,G=0n,apeak=0n,mpeak=0n,npeak=0n
function solve(lo,hi,m,den=350){
 mode=m;J=m*m-1;dop=(den>400)
 const p=[119545566,490295726,-375171822,-60945177,-66190138,12811262,37033701,-25656526,2712898,-837687,7023323,15258895,-1051320,2197108,-1313145,577146,5193393,-1960491,541795,-1457898,74021,1283683,-533323,716037].map(v=>point(BigInt(v)*(Z/1000000000n)))
 p[0]=[BigInt(lo)*(Z/1000000000000n),BigInt(hi)*(Z/1000000000000n)]
 const k=p.reduce((a,b,j)=>add(a,by(b,2*j+2)),one)
 check(k[0]>50n*Z/100n&&k[1]<15n*Z/10n)
 let t=point(Z/100000000000n)
 const eps=Z/100000000000000000n
 let tp=t
 for(let j=1;j<mode-1;j++)tp=mul(tp,t)
 let state=[mul(t,expand(one,eps)),mul(over(by(mul(mul(mul(tp,t),t),k),mode),mode+1),expand(one,eps)),mul(by(tp,mode),expand(one,eps))]
 state.push([0n,Z/10000000000000000000000n]);let count=0
 G=0n;apeak=0n;mpeak=0n;npeak=0n
 const view=[]
 let ends=[[point(942n*Z/1000n),0,0],[over([pi,pi+pu],2),0,0]]
 if(dop)for(let n=16;n<=256;n*=2)for(let i=0;i<n;i++)ends.push([over(by([pi,pi+pu],2*i+1),4*n),n,i])
 ends.sort((a,b)=>a[0][0]<b[0][0]?-1:1)
 for(let [end,n,i] of ends){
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
  if(dop&&n){
   const b=div(add(over(by(mul(u,s[0]),3),2),by(mul(w,c[0]),2)),r)
   save(n,i,[r,state[3],u,w,s[0],c[0],f,b,over(mul(s[0],f),2)])
   continue
  }
  if(dop)radius(r,state[3],u,w)
  if(t[1]<Z){
   check(u[0]>7527453n*Z/10000000n&&u[1]<7527455n*Z/10000000n)
   check(w[0]>4260045n*Z/10000000n&&w[1]<4260046n*Z/10000000n)
   check(r[0]>60n*Z/100n&&state[3][1]<58n*Z/100n)
  }else if(lo===hi){
   if(lo===119545566272)check(u[0]>26n*Z/10000000000000n)
   else check(u[1]<-26n*Z/10000000000000n)
  }else{
   check(height[0]<state[3][0]&&state[3][1]<height[1])
   check(G<(88n*Z/100n)**2n)
   check(npeak<17n*Z/10n*10n)
  }
  view.push({lo,hi,m,count,H:show(state[3]),t:show(t),r:show(r),u:show(u),f:show(f),w:show(w),G:Math.sqrt(Number(G))/Number(Z),A:Number(apeak)/Number(Z),M:Number(mpeak)/Number(Z),N:Number(npeak)/Number(Z)})
 }
 return view
}
const lo=119545566272,hi=119545566278;
for(let [a,b,m,d] of [[lo,lo,2,350],[hi,hi,2,350],[lo,hi,2,500]]){for(let row of solve(a,b,m,d))console.log(JSON.stringify(row))}

function verifyFocal(rows){
 // Affine enclosures in three unit variables for meridian, cosine and height.
 function val(u,v=0,w=0,z=0,e=0){return [u,v,w,z,e]}
 function norm(a){return Math.abs(a[0])+rad(a)}
 function rad(a){return Math.abs(a[1])+Math.abs(a[2])+Math.abs(a[3])+a[4]}
 function plus(a,b){return val(a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3],a[4]+b[4]+1e-11*(1+norm(a)+norm(b)))}
 function neg(a){return [-a[0],-a[1],-a[2],-a[3],a[4]]}
 function minus(a,b){return plus(a,neg(b))}
 function prod(a,b){
  let x=a[0],y=b[0]
  return val(x*y,x*b[1]+y*a[1],x*b[2]+y*a[2],x*b[3]+y*a[3],
    Math.abs(x)*b[4]+Math.abs(y)*a[4]+rad(a)*rad(b)+1e-11*(1+norm(a)*norm(b)))
 }
 function square(a){return prod(a,a)}
 function sqrtD(a){
  let x=Math.sqrt(a[0])
  if(!(x>.5&&Math.abs(x*x-a[0])<1e-12*(1+a[0])))throw Error('root')
  let p=prod(val(.5/x),a)
  p[0]=x
  p[4]+=rad(a)**2/(2*x*(1+x)**2)+1e-10*(1+norm(a)**2)
  return p
 }
 function bound(a){return Math.max(-a[0],a[1])}
 const one=val(1)
 let calls=0,level=0
 for(let i=0;i<rows.length;i++){
   let [t,A,B]=rows[i]
   let U=B.map(b=>bound(b[0]))
   if(!(U[0]<4.69&&U[1]<4.69&&U[4]<19&&U[5]<3.55&&U[6]**2+U[7]**2<3.55**2))throw Error('velocity')
   const fields=A.map((a,j)=>{
    let u=(a[0][0]+a[0][1])/2,v=(a[1][0]+a[1][1])/2,w=(B[j][2][0]+B[j][2][1])/2
    let e=(a[0][1]-a[0][0]+a[1][1]-a[1][0]+B[j][2][1]-B[j][2][0])/2
    return [u,v,w,e]
   })
   function test(c,h,u,v,m,d,j){
    calls++
    let [k,a,A1,M,N,f,b,g]=fields.map(([r,s,z,e])=>val(r+m*(s+m*z),d*(s+2*z*m),0,0,e+Math.abs(z)*d*d+1e-10))
    let x=val(c,0,h,0),p=val(u,0,0,v)
    let X=square(x),Y=prod(minus(val(.369**2),X),p)
    let w=plus(one,prod(square(g),Y)),T=plus(w,prod(square(f),X)),Q=plus(w,prod(square(b),Y))
    let L=plus(Q,prod(square(f),X)),D=prod(w,L)
    let P=plus(prod(val(4.7**2),square(D)),plus(prod(square(L),prod(k,a)),prod(square(w),minus(prod(prod(A1,N),X),prod(square(M),Y)))))
    let H=plus(prod(L,plus(prod(k,Q),prod(a,T))),prod(prod(w,x),minus(plus(prod(N,Q),prod(A1,T)),prod(val(2),prod(prod(M,prod(b,f)),Y)))))
    let R=prod(val(4.7),prod(sqrtD(D),H))
    if(P[0]-Math.abs(R[0])>Math.max(rad(minus(P,R)),rad(plus(P,R)))+1e-7)return
    if(plus(P,R)[0]>rad(plus(P,R))+1e-7&&minus(P,R)[0]>rad(minus(P,R))+1e-7)return
    if(j>=25)throw Error('focal '+JSON.stringify([i,t,c,h,u,v,m,d,j,P,R]))
    level=Math.max(level,j+1)
    if(h>.30*v&&h>.03*d){test(c-h/2,h/2,u,v,m,d,j+1);test(c+h/2,h/2,u,v,m,d,j+1)}
    else if(v>.1*d){test(c,h,u-v/2,v/2,m,d,j+1);test(c,h,u+v/2,v/2,m,d,j+1)}
    else {test(c,h,u,v,m-d/2,d/2,j+1);test(c,h,u,v,m+d/2,d/2,j+1)}
   }
   test(0,.369,.5,.5,.5,.5,0)
 }
 return {calls,level}
}
function verifyContacts(samples){
 const levels={},count={},kids={}
 const root=16
 for(let n=root;n<=256;n*=2){
   let trigtable=[]
   for(let j=0;j<n;j++){
     let angle=over(by([pi,pi+pu],2*j+1),4*n)
     let [sn,cs]=trig(angle)
     trigtable.push([show(cs)[0],show(sn)[0]])
   }
   levels[n]={trigtable,table:new Map()};count[n]=0;kids[n]=0
 }
 function get(n,i,j,k){
   let {trigtable,table}=levels[n],index=(i*n+j)*n+k
   let cached=table.get(index)
   if(cached)return cached
   let [r,H,u,w,s,c,f,b,d]=samples[n][i],q=.369*(k+.5)/(n/4)
   let [ca,sa]=trigtable[j],x=q*(ca*ca-sa*sa),y=q*2*ca*sa
   let radial=r+x*u,az=-.5*y*u,z=1.010254-H+x*w
   let U=c+x*f*s,V=-y*d,W=-s+x*f*c
   let A=y*(d*c-b*s),B=y*(-d*s-b*c)
   let nx=V*B-W,ny=W*A-U*B,nz=U-V*A
   let len=Math.sqrt(nx*nx+ny*ny+nz*nz)
   check(len>.99&&Math.abs(len*len-(nx*nx+ny*ny+nz*nz))<1e-11)
   let out=[radial*ca-az*sa,radial*sa+az*ca,z,(nx*ca-ny*sa)/len,(nx*sa+ny*ca)/len,nz/len]
   table.set(index,out)
   return out
 }
 function pair(n,i,j,a,b,k,sx,sy,l){
   count[n]++
   let p=get(n,i,j,k),q=get(n,a,b,k)
   let dx=p[0]-sx*q[l],dy=p[1]-sy*q[1-l],dz=p[2]-(l?-1:1)*q[2]
   if(dx*dx+dy*dy+dz*dz>(.4253+5.2/n)**2)return
   let x=p[3]+sx*q[3+l],y=p[4]+sy*q[4-l],z=p[5]+(l?-1:1)*q[5]
   if(x*x+y*y+z*z>(.0004+23.6/n)**2)return
   kids[n]++
   if(n===256)throw Error(JSON.stringify([n,i,j,a,b,k,sx,sy,l,p,q]))
   for(let h=0;h<32;h++)pair(n*2,i*2+(h&1),j*2+((h>>1)&1),a*2+((h>>2)&1),b*2+((h>>3)&1),k*2+(h>>4),sx,sy,l)
 }
 for(let i=0;i<root;i++)for(let j=0;j<root;j++)
 for(let a=0;a<root;a++)for(let b=0;b<root;b++)for(let k=0;k<root/4;k++)
 for(let sx of [-1,1])for(let sy of [-1,1])for(let l of [0,1])pair(root,i,j,a,b,k,sx,sy,l)
 return {count,kids,cache:Object.values(levels).map(v=>v.table.size)}
}
console.log(JSON.stringify({focal:verifyFocal(rows),contacts:verifyContacts(samples)}))

console.log(JSON.stringify({iminus:show(iminus),iplus:show(iplus)}))
check(iminus[0]>Z/20n&&iplus[0]>Z/2n)
