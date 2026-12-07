// Directed decimal intervals for the endpoint pursuit and four true Enneper contacts.
const S=10n**36n
const down=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b)
const up=(a,b)=>-down(-a,b)
const min=(a,b)=>a<b?a:b
const max=(a,b)=>a>b?a:b
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]]
const neg=a=>[-a[1],-a[0]]
const sub=(a,b)=>add(a,neg(b))
function mul(a,b){
  const x=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]
  return [down(x.reduce(min),S),up(x.reduce(max),S)]
}
function div(a,b){
  if(b[0]<=0n)throw Error('nonpositive interval divisor')
  return mul(a,[down(S*S,b[1]),up(S*S,b[0])])
}
function num(x){
  const value=String(x),sign=value.startsWith('-')?-1n:1n,raw=value.replace(/^[-+]/,'')
  const [a,b='']=raw.split('.')
  if(b.length>36||!a.match(/^\d*$/)||!b.match(/^\d*$/))throw Error('invalid fixed decimal')
  const p=sign*BigInt((a||'0')+b+'0'.repeat(36-b.length));return [p,p]
}
function isqrt(n){
  if(n<0n)throw Error('negative squared norm')
  if(n<=1n)return n
  let x=1n<<BigInt((n.toString(2).length+1)>>1)
  for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y}
}
function sqrt(a){
  if(a[0]<0n)throw Error('uncertain square root')
  const lo=isqrt(S*a[0]),hi=isqrt(S*a[1])
  return [lo,hi+(hi*hi<S*a[1]?1n:0n)]
}
function square(a){
  const x=mul(a,a)
  return [a[0]<=0n&&a[1]>=0n?0n:x[0],x[1]]
}
function sincos(x,odd){
  // Taylor remainder <=19^199/199! < 10^-100 on |x|<=19.
  if(x[0]<-19n*S||x[1]>19n*S)throw Error('argument reduction missing')
  let t=odd?x:num(1),sum=t
  for(let j=1;j<=99;j++){
    t=neg(div(mul(t,square(x)),num((2*j-1+Number(odd))*(2*j+Number(odd)))))
    sum=add(sum,t)
  }
  return [sum[0]-1n,sum[1]+1n]
}
function arctangent_inverse(k){
  const x=div(num(1),num(k)),x2=square(x);let term=x,total=term
  for(let j=1;j<=64;j++){term=neg(mul(term,x2));total=add(total,div(term,num(2*j+1)))}
  // The next alternating term has magnitude at most 1/(131*5^131).
  return [total[0]-1n,total[1]+1n]
}
const pi=sub(mul(num(16),arctangent_inverse(5)),mul(num(4),arctangent_inverse(239)))
const dot=(a,b)=>a.reduce((v,x,i)=>add(v,mul(x,b[i])),num(0))
const norm=a=>sqrt(a.reduce((v,x)=>add(v,square(x)),num(0)))
const scale=(a,c)=>a.map(x=>mul(x,c))
const minus=(a,b)=>a.map((x,i)=>sub(x,b[i]))
const plus=(a,b)=>a.map((x,i)=>add(x,b[i]))
const r=num('.435'),time=num('.30'),co=sincos(time,false),si=sincos(time,true)
function node(i,j){
  const p=div(mul(num('1.075'),num(i)),num(12)),u=div(mul(pi,num(j)),num(64)),w=add(num(1),square(p))
  const c=sincos(u,false),s=sincos(u,true),h=div(mul(square(p),p),num(3))
  const world=a=>[add(mul(co,a[0]),mul(si,a[1])),sub(mul(co,a[1]),mul(si,a[0])),a[2]]
  return [world([sub(mul(p,c),mul(h,sincos(mul(num(3),u),false))),add(mul(p,s),mul(h,sincos(mul(num(3),u),true))),mul(square(p),sincos(mul(num(2),u),false))]),
          world([div(mul(num(-2),mul(p,c)),w),div(mul(num(2),mul(p,s)),w),div(sub(num(1),square(p)),w)])]
}
const cases=[
{p:['1.4432230081644188','-.2955267588951005','.017450809130578726'],q:['1.33032744578379','-.35367020397821164','-.8697613205583641'],
time:'.125',eta:'.017',initial:'3.90',rows:[[[10,12,-1,'2.36368'],[10,116,-1,'.54353']],[[12,18,-1,'2.44287'],[12,110,-1,'1.51176']]]},
{p:['.07980714831167757','.35936335115641893','1.6250116101415628'],q:['-.1604188750200568','-.49447605255483773','1.640234524557848'],
time:'.10',eta:'.003',initial:'3.74',rows:[[[12,0,1,'.48513'],[12,64,1,'.80018']],[[12,4,1,'.19972'],[12,60,1,'.62224']]]}]
function prove(row,epsilon){
  const P=row.p.map(num),Q=row.q.map(num),d=minus(Q,P),c=norm(d),s=num(row.time),eta=num(epsilon),r2=square(r),two=num(2)
  const limits=[]
  for(let side=0;side<2;side++){
    let dir=scale(d,num(side?1:-1)),money=scale([eta],two)[0]
    for(const [i,j,sig,weight] of row.rows[side]){
      const [h,n]=node(i,j),v=minus(P,h),sign=num(sig),lam=num(weight)
      const a=minus(scale(v,mul(two,mul(r,sign))),scale(n,mul(two,r2)))
      const b=sub(sub(dot(v,v),mul(two,r2)),mul(mul(two,mul(r,sign)),dot(v,n)))
      // Both terminal positions may change by eta. Each hard position is fixed.
      const loss=add(mul(add(mul(two,norm(v)),mul(num(4),r)),eta),square(eta))
      money=add(money,mul(lam,add(b,loss)));dir=minus(dir,scale(a,lam))
    }
    limits.push(add(money,norm(dir)))
  }
  const H=[max(limits[0][0],limits[1][0]),max(limits[0][1],limits[1][1])]
  const dn=sub(c,mul(two,eta)),dp=add(c,mul(two,eta))
  const tang=sqrt(sub(square(dn),square(H)))
  const fly=add(sqrt(sub(add(square(dp),square(s)),mul(two,mul(s,tang)))),div(square(s),mul(two,r)))
  if(fly[1]>=2n*r[0])throw Error('unresolved flight')
  if(sub(div(num(row.initial),num('1.000002')),s)[0]<=mul(pi,r)[1])throw Error('unresolved intrinsic lower distance')
  return {upper_projection:limits.map(x=>Number(x[1])/1e36),terminal_flight_upper:Number(fly[1])/1e36}
}
for(const c of cases){
  const raw=prove(c,'0'),robust=prove(c,c.eta)
  console.log(JSON.stringify({radius:.435,end_displacement_budget:c.eta,exact_point:raw,perturbed_points:robust}))
}
