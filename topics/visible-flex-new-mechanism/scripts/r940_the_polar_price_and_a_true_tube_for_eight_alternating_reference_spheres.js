// Node.js, no dependencies. BigInt bounds certify the references only.
// Columns: index, multiples of 1e-9, reach lower and diameter upper in 1e-3.
const seeds=[
[1,[85176241,471167933,-302285593,-31568479,67113319,-23831492,-5226514,-34339333,-28411453],285,2070],
[2,[46396785,506034582,-155318971,-112430460,53721480,-1669727,-329692,9154871,-5262072],345,2097],
[3,[63579421,450208802,-253290579,-110013725,87797613,678975,2453740,22211,-19474860],318,2066],
[4,[319870470,421539145,-299416555,-14746222,66754286,-25400786,1218146,-9614125,-9864297],335,2334],
[5,[48871177,497899178,-142489925,-100297504,44873680,18960722,-55802028,-54382046,-3033440],274,2100],
[6,[51146648,452507289,-230131107,-118685330,88669158,-2106448,961574,13075423,-1589019],321,2076],
[7,[88039969,454407564,-312326700,29824113,72338215,-62663286,-6385951,-4426797,-11337792],272,2076],
[8,[77549578,473835753,-289475476,-18766685,94651700,5421387,-3054617,-18951907,-10640103],282,2083]
]
const B=10n**32n,pi=314159265358979323846264338327950n,N=2048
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
 for(let j=0;j<9;j++)L+=BigInt((2*j+2)**2)*abs(coeff[j])
 let a=0n,b=0n,c=B,s=0n
 const X=[a],Z=[b]
 for(let i=1;i<=N/4;i++){
  let t=BigInt(i)*step,k=B
  for(let j=0;j<9;j++){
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
 check(L+K*K/B<70n*B)
 const H=Z[N/4]
 const max=BigInt(D)*B/2000n-step/2n-100n*B/100000n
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
 check(low>(2000*R+3100+2004)**2)
 return {id,R,D,K:Number(K)/1.e32,low}
}
function mode(p,N) {
 const dt=Math.PI/(2*N),h=1.e-5,k=p.reduce((a,b,i)=>a+(2*i+2)*b,1)
 function jet(t){let a=t;for(let i=0;i<p.length;i++)a+=p[i]*Math.sin((2*i+2)*t);return [Math.cos(a),Math.sin(a)]}
 function rhs(t,y){let [c,s]=jet(t),[r,z,u,w]=y,f=(4*w-3*c*u/s)/r;return [c,s,s*f,c*f]}
 function add(y,v,h){return y.map((x,i)=>x+h*v[i])}
 let y=[h-k*k*h**3/6,k*h*h/2,2*k*h**3/3,h*h]
 let g=0,max
 for(let t=h;t<Math.PI/2;){
   let h=Math.min(dt,.02*t,Math.PI/2-t),a=rhs(t,y),b=rhs(t+h/2,add(y,a,h/2)),c=rhs(t+h/2,add(y,b,h/2)),d=rhs(t+h,add(y,c,h))
   y=y.map((x,j)=>x+h*(a[j]+2*b[j]+2*c[j]+d[j])/6)
   let amp=Math.hypot(y[2],y[3])
   if(amp>g){g=amp;max={t:t+h,...{r:y[0],drop:y[1],u:y[2],w:y[3]}}}
   t+=h
 }
 return {k,g,max,r:y[0],H:y[1],u:y[2],w:y[3]}
}
function solve(p,N) {
 p=p.slice()
 for(let i=0;i<4;i++){
   let v=mode(p,N).u
   p[0]+=1.e-6
   let w=mode(p,N).u
   p[0]-=1.e-6*(1+v/(w-v))
 }
 return {p,...mode(p,N)}
}
for(let x of seeds){
 const geometry=certify(x)
 const p=x[1].map(u=>u/1.e9)
 const a=solve(p,1024),b=solve(p,4096)
 console.log(JSON.stringify({geometry,coarse:[a.p[0],a.g],mode:b}))
}