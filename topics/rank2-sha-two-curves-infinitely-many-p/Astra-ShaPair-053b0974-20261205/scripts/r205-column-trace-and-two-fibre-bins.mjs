// Exact residue Fourier bins and integer quaternion column-deletion identities.
const mod = (x, q) => ((x % q) + q) % q
function assert(ok, label) {
  if (!ok) throw new Error(label)
}
function pow(x, e, q) {
  let y = 1
  while (e > 0) {
    if (e % 2) y = y*x % q
    x = x*x % q
    e = Math.floor(e/2)
  }
  return y
}
function primeDivs(n) {
  const out = []
  for (let l=2; l*l<=n; ++l) if (n%l===0) {
    out.push(l)
    while (n%l===0) n/=l
  }
  if (n>1) out.push(n)
  return out
}
function discreteLogs(q,m) {
  let g=2
  const factors=primeDivs(q-1)
  while (factors.some(l=>pow(g,(q-1)/l,q)===1)) ++g
  const table=Array(q)
  let x=1
  for (let k=0;k<q-1;++k) {
    table[x]=k%m
    x=x*g%q
  }
  return table
}
function checkFourier(q,m,J) {
  // Simultaneous scaling of the dual column only permutes nonzero phases.
  const marked=[[0,0],[1,0],...Array.from({length:q},(_,r)=>[r,1])]
  for (const [R,S] of marked) {
    const bins=Array.from({length:m},()=>new Int32Array(q))
    for (let a=1;a<q;++a) for (let b=1;b<q;++b)
      ++bins[mod(J[a]-J[b],m)][mod(a*S-b*R,q)]
    for (let j=0;j<m;++j) {
      const bin=bins[j]
      for (let k=2;k<q;++k) assert(bin[k]===bin[1],'nonzero phases differ')
      let expected
      if (!R && !S) expected=(q-1)**2/m
      else expected=q*Number(!!R && !!S && j===mod(J[R]-J[S],m))-(q-1)/m
      assert(bin[0]-bin[1]===expected,'Fourier coefficient')
    }
  }
  return marked.length*m
}
function eisensteinPrime(q) {
  for (let k=1;k*k<=4*q/3;++k) for (let t=0;t<=2*Math.sqrt(q);++t)
    if (t*t-t*k+k*k===q) return [t,k]
  throw new Error('missing norm-q generator')
}
function forShell(n,visit) {
  const table=Array.from({length:n+1},()=>[])
  const bound=Math.ceil(Math.sqrt(4*n/3))
  for (let a=-bound;a<=bound;++a) for (let c=-bound;c<=bound;++c) {
    const value=a*a-a*c+c*c
    if(value<=n) table[value].push([a,c])
  }
  for(let j=0;j<=n;++j) for (const [a,c] of table[j])
    for(const [b,d] of table[n-j]) visit([a,b,c,d])
}
function sigma1(n) {
  let t=0
  for(let d=1;d<=n;++d) if(n%d===0) t+=d
  return t
}
function checkShell(q,m,J) {
  let I=1
  while(I*I%q!==q-1) ++I
  const [t,k]=eisensteinPrime(q)
  const s=mod((2*t-k)*pow(k,q-2,q),q)
  assert((s*s+3)%q===0,'F orientation')
  const cols=(v)=>{
    const [a,b,c,d]=v
    const X=2*(a+I*b)-(c+I*d), Y=c+I*d
    const Xbar=2*(a-I*b)-(c-I*d), Ybar=c-I*d
    return [s,-s].map(w=>[mod(w*X-3*Y,q),mod(Xbar+w*Ybar,q)])
  }
  const bin=([a,b])=>a*b ? mod(J[a]-J[b],m) : -1
  const rightG=([a,b,c,d])=>[t*a-k*c,t*b-k*d,k*a+(t-k)*c,k*b+(t-k)*d]
  let records=0
  for(const n of [1,5,7,11,25]) {
    const divided=new Map()
    forShell(n,v=>{
      const gv=rightG(v)
      const [plus]=cols(v),[mapped,kernel]=cols(gv)
      assert(!kernel[0]&&!kernel[1],'wrong kernel')
      assert(bin(plus)===bin(mapped),'column rescaling')
      divided.set(gv.join(','),bin(plus))
    })
    const expected=new Int32Array(m),kept=new Int32Array(m),full=new Int32Array(m)
    let total=0, zeroColumn=0
    forShell(q*n,v=>{
      ++total
      const [plus,minus]=cols(v)
      const zero=!minus[0]&&!minus[1]
      const imageBin=bin(zero?plus:minus)
      if(imageBin>=0) ++full[imageBin]
      if(!zero && imageBin>=0) ++kept[imageBin]
      if(zero) {
        ++zeroColumn
        const key=v.join(',')
        assert(divided.has(key)&&divided.get(key)===imageBin,'right division')
        divided.delete(key)
        if(imageBin>=0) ++expected[imageBin]
      }
    })
    assert(!divided.size && zeroColumn===12*sigma1(n),'lost integral matrix')
    assert(total===12*(q+1)*sigma1(n),'norm shell count')
    for(let j=0;j<m;++j) {
      assert(kept[j]+expected[j]===full[j],'restored bin')
      assert(full[j]===12*sigma1(n)*(q-1)/m,'full imprimitive Hecke bin')
      if(n===1) assert(expected[j]===12*Number(j===J[s]),'real boundary')
    }
    records+=total
  }
  return records
}
const receipts=[]
for(const [q,m] of [[13,1],[61,5],[157,13]]) {
  const J=discreteLogs(q,m)
  receipts.push([q,m,checkFourier(q,m,J),checkShell(q,m,J)])
}
console.log(receipts)
