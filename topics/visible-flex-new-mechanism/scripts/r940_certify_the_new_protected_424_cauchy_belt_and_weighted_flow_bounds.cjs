'use strict'
// Scale 1e12: every positive quantity here is a rational upper endpoint, except
// the lower hyperbolic denominator and the lower cosine. No floating-point math.
function certified(){
 const F=10n**12n,D=(a,b=1n)=>a*F/b,up=(a,b)=>(a+b-1n)/b
 const m=(x,y)=>up(x*y,F),q=(x,y)=>up(x*F,y)
 const sq=x=>m(x,x)
 const root=x=>{let a=0n,b=100n*F;while(b-a>1n){let c=(a+b)/2n;if(c*c>x*F)b=c;else a=c}return b}
 const d=D(7n,10n),R=D(424n,100n),c=D(322n,1000n),a=D(31n,100n)
 function hyper(z){
    let x=m(d,z),y=sq(x)
    let ch=F+up(y,2n)+m(D(42n,1000n),sq(y))
    let sh=x+up(m(x,y),6n)+m(D(84n,10000n),m(x,sq(y)))
    let den=F-sq(m(m(d,R),sh))
    let p=q(m(R,ch),root(den)-1n)
    return {p,den,ch,sh}
 }
 function trig(x){
    let y=sq(x),cube=m(x,y),y2=sq(y)
    return [x-(cube-5n)/6n+up(m(x,y2),120n),F-up(y,2n)+(y2-6n)/24n-up(m(y,y2),720n)]
 }
 const N=256n,dz=up(a,N)
 let angle=0n,tz=0n,turn=0n,shift=0n,late=0n
 for(let i=1n;i<=N;i++){
    let z=dz*i,p=hyper(z).p,v=q(m(d,p-c),p+c),k=m(sq(d),p)
    angle+=m(dz,root(sq(v)+sq(k)))
    let [sin,cos]=trig(angle)
    tz+=m(dz,m(v,sin))
    turn+=m(dz,q(v+m(k,tz),sq(cos)-1n))
    shift+=m(dz,m(k,a-z+dz))
    let l=up(a-D(56n,1000n),N),p2=hyper(D(56n,1000n)+i*l).p
    late+=m(l,m(m(sq(d),p2),l*(N+1n-i)))
 }
 let end=hyper(a+up(F,8192n))
 return {angle,tz,turn,shift,late,...end,start:hyper(D(56n,1000n)).p}
}
const upper=certified()
const limits={angle:732000000000n,tz:64000000000n,turn:253000000000n,shift:105000000000n,late:72000000000n,p:5708000000000n,ch:1024000000000n,sh:220000000000n,start:4273000000000n}
for(const [k,v] of Object.entries(limits))if(upper[k]>=v)throw Error(k)
if(upper.den<=578000000000n)throw Error('lower denominator')
console.log('OUTWARD_424_BELT',JSON.stringify(upper,(_,v)=>typeof v==='bigint'?String(v):v))
