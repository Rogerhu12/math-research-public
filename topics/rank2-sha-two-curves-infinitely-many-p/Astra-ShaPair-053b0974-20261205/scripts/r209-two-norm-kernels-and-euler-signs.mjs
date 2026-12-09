// Double-column sector comparison with the genuine q and r input lines.
const assert=(yes,label)=>{if(!yes)throw Error(label)}
const mod=(x,p)=>((x%p)+p)%p
const power=(x,n,p)=>{let a=1;while(n){if(n%2)a=a*x%p;x=x*x%p;n=Math.floor(n/2)}return a}
const primeDivisors=n=>{const out=[];for(let p=2;p*p<=n;++p)if(n%p===0){out.push(p);while(n%p===0)n/=p}if(n>1)out.push(n);return out}
function prime(v,m) {
  let gen=2,s=0,t=0,k=0,I=1
  const factors=primeDivisors(v-1)
  while(factors.some(p=>power(gen,(v-1)/p,v)===1))++gen
  let x=1;const J=Array(v)
  for(let a=0;a<v-1;++a){J[x]=a%m;x=x*gen%v}
  while(I*I%v!==v-1)++I
  for(let b=1;b*b<=4*v/3&&!k;++b)for(let a=0;a<=2*Math.sqrt(v);++a)
    if(a*a-a*b+b*b===v){t=a;k=b;break}
  assert(k,'F-prime')
  s=mod((2*t-k)*power(k,v-2,v),v)
  function info(a,b,c,d,sign) {
    const w=sign*s, X=2*(a+I*b)-c-I*d, Xbar=2*(a-I*b)-c+I*d
    const A=mod(w*X-3*(c+I*d),v), B=mod(Xbar+w*(c-I*d),v)
    if(!A&&!B)return -2
    if(!A||!B)return -1
    return mod(J[A]-J[B],m)
  }
  function checkEuler() {
    let real=0
    for(let a=1;a*a<v;a+=2) {
      const b=Math.sqrt(v-a*a)
      if(Number.isInteger(b)){real=mod(a+b,4)===1?a:-a;break}
    }
    const leg=x=>mod(x,v)===0?0:power(mod(x,v),(v-1)/2,v)===1?1:-1
    const trace=coef=>{let t0=0;for(let x=0;x<v;++x)t0-=leg(x*x*x+coef*x);return t0}
    const av=trace(3),theta=av/(2*real)
    assert(Math.abs(theta)===1,'actual quartic sign')
    const values=[]
    for(const [d,b]of[[137,411],[219,73]]) {
      const delta=leg(b), n=v+1-trace(-d*d)
      assert(n===v+1-trace(-b*b),'donor total')
      assert(av-2*theta*delta===theta*delta*(v-1-n),'horizontal scalar')
      values.push([n,av-2*theta*delta])
    }
    return values
  }
  return {v,m,info,J,s,checkEuler}
}
function shell(n,visit) {
  const table=Array.from({length:n+1},()=>[])
  const bnd=Math.ceil(Math.sqrt(4*n/3))
  for(let a=-bnd;a<=bnd;++a)for(let c=-bnd;c<=bnd;++c){
    const k=a*a-a*c+c*c
    if(k<=n)table[k].push([a,c])
  }
  for(let h=0;h<=n;++h)for(const[a,c]of table[h])for(const[b,d]of table[n-h])visit(a,b,c,d)
}
const q=prime(61,5),r=prime(241,5)
const receipts=[]
for(const n of [1,5]) {
  const pairs=q.m*r.m
  const full=Array.from({length:4},()=>new Int32Array(pairs))
  const projected=Array.from({length:4},()=>new Int32Array(pairs))
  let total=0
  shell(n*q.v*r.v,(a,b,c,d)=>{
    ++total
    const Q=q.info(a,b,c,d,-1),R=r.info(a,b,c,d,-1)
    const sector=Number(Q===-2)+2*Number(R===-2)
    const j=Q===-2?q.info(a,b,c,d,1):Q, k=R===-2?r.info(a,b,c,d,1):R
    assert(j>=-1&&k>=-1,'unrestored projected image')
    if(j>=0&&k>=0)++full[sector][j*r.m+k]
  })
  for(let sector=0;sector<4;++sector) {
    const loseQ=!!(sector&1), loseR=!!(sector&2)
    shell(n*(loseQ?1:q.v)*(loseR?1:r.v),(a,b,c,d)=>{
      const j=q.info(a,b,c,d,loseQ?1:-1),k=r.info(a,b,c,d,loseR?1:-1)
      if(j>=0&&k>=0)++projected[sector][j*r.m+k]
    })
    assert(full[sector].every((count,j)=>count===projected[sector][j]),'sector '+sector)
  }
  const count=full.map(x=>x.reduce((a,b)=>a+b,0))
  const sig=n===1?1:6
  assert(total===12*sig*(q.v+1)*(r.v+1),'all ideals')
  for(let j=0;j<pairs;++j)assert(full.reduce((s,x)=>s+x[j],0)===12*sig*(q.v-1)*(r.v-1)/pairs,'rectangular Hecke bins')
  if(n===1)assert(full[3][q.J[q.s]*r.m+r.J[r.s]]===12,'double boundary')
  receipts.push([n,total,...count])
}
console.log(JSON.stringify({q:q.checkEuler(),r:r.checkEuler(),sectors:receipts}))
