// Check the lattice, all twelve-generator packets, the unsquared angle on each
// available signed orbit and the full simultaneous local-exponent cube.
// No choice of the finite R199 vector is needed for the orbitwise tests.
const assert = (ok, message) => { if (!ok) throw new Error(message) }
const mod = (x, n) => ((x % n) + n) % n
function power(x, k, n) {
  let result = 1
  while (k > 0) {
    if (k % 2) result = result * x % n
    x = x * x % n
    k = Math.floor(k / 2)
  }
  return result
}
function factors(n) {
  const out = []
  for (let l = 2; l * l <= n; ++l) {
    if (n % l) continue
    let e = 0
    do { n /= l; ++e } while (n % l === 0)
    out.push([l, e])
  }
  if (n > 1) out.push([n, 1])
  return out
}
function gaussianPrime(l) {
  for (let a = 1; a * a < l; ++a) {
    const b = Math.sqrt(l - a * a)
    if (Number.isInteger(b)) return [a, b]
  }
  throw new Error('split prime has no representation')
}
function gaussianValuation(x, y, prime) {
  const [a,b] = prime, l = a*a + b*b
  let e = 0
  for (;;) {
    const real = a*x + b*y, imag = a*y - b*x
    if (real % l || imag % l) return e
    x = real / l
    y = imag / l
    ++e
  }
}
const timesI = ([a,b,c,d]) => [-b,a,-d,c]
const timesOmega = ([a,b,c,d]) => [-c,-d,a-c,b-d]
const conj = ([a,b,c,d]) => [a-c,d-b,-c,d]
function unitKey(B) {
  let key
  for (let i = 0; i < 4; ++i) {
    let A = B
    for (let j = 0; j < 3; ++j) {
      const k = A.map(v => v || 0).join(',')
      if (key === undefined || k < key) key = k
      A = timesOmega(A)
    }
    B = timesI(B)
  }
  return key
}
function check(q) {
  let i = 1
  while (i*i % q !== q-1) ++i
  const inv = x => power(mod(x,q), q-2, q)
  const forms = Array.from({length:q+1}, () => [])
  const bound = Math.ceil(Math.sqrt(4*q/3))
  for (let a = -bound; a <= bound; ++a)
    for (let c = -bound; c <= bound; ++c) {
      const n = a*a - a*c + c*c
      if (n <= q) forms[n].push([a,c])
    }
  const byZ = new Map(), positivePairs = new Set(), zeroLines = new Set()
  let total = 0, maxE73 = 0, signedPairs = 0
  for (let n = 0; n <= q; ++n) for (const [a,c] of forms[n])
    for (const [b,d] of forms[q-n]) {
      ++total
      const z = b*c - a*d
      const real = a*a - b*b - a*c + b*d + c*c - d*d
      const imag = 2*a*b - a*d - b*c + 2*c*d
      assert(real*real + imag*imag === q*q-3*z*z, 'relative norm')
      assert(z%2 === 0, 'dyadic unit')
      const R = mod(real + i*imag,q), S = mod(real - i*imag,q)
      const V = mod(c + i*d,q), Vbar = mod(c - i*d,q)
      let x = mod(2*(a+i*b)-V,q), y = Vbar
      if (x === 0 && y === 0) {
        x = mod(-3*V,q)
        y = mod(2*(a-i*b)-Vbar,q)
      }
      assert(x !== 0 || y !== 0, 'primitive image')
      const slope = y === 0 ? q : x*inv(y)%q
      if (!z) {
        zeroLines.add(slope)
        if (slope !== 0 && slope !== q) assert(R===0 && S===0, 'zero slice')
        continue
      }
      if (z < 0) continue
      assert(R*S !== 0 && slope>0 && slope<q, 'nonzero slice units')
      assert(mod(3*R-slope*slope*S,q)===0,'angle')
      const B = [a,b,c,d], key = unitKey(B)
      if (!byZ.has(z)) byZ.set(z,new Map())
      const table = byZ.get(z)
      if (!table.has(key)) table.set(key,{B,real,imag,slopes:new Set(),count:0})
      const row = table.get(key)
      row.slopes.add(slope)
      ++row.count
    }
  assert(total===12*(q+1), 'whole shell')
  for (let z=1; z*z*3<q*q; ++z) {
    const n=q*q-3*z*z, table=byZ.get(z) || new Map()
    const fs=factors(n)
    const noLift=fs.some(([l,e])=> (l===2 || l%12===11) && e%2===1)
    const split=fs.filter(([l])=>l%12===1).map(([l,e])=>[l,e,gaussianPrime(l)])
    const size=noLift?0:split.reduce((a,[,e])=>a*(e+1),1)
    assert(table.size===size,'local ideal count at '+z)
    const cube=new Set()
    for (const [key,row] of table) {
      assert(row.count===12 && row.slopes.size===2,'unit orbit')
      const [u,v]=row.slopes
      assert(u+v===q,'left i pairs slopes')
      const ul=Math.min(u,v)
      assert(!positivePairs.has(ul),'positive section is injective')
      positivePairs.add(ul)
      const exps=split.map(([l,e,P])=>{
        const j=gaussianValuation(row.real,row.imag,P)
        assert(e>=j,'exponent')
        if(l===73)maxE73=Math.max(maxE73,e)
        return j
      }).join(',')
      assert(!cube.has(exps),'joint local multiplicity')
      cube.add(exps)
      const k2=unitKey(conj(row.B)), other=table.get(k2)
      assert(other!==undefined,'conjugate ideal')
      if(key>=k2)continue
      const [up,vp]=other.slopes
      const ratio = mod(row.real+i*row.imag,q)*inv(row.real-i*row.imag)%q
      assert(mod(u*v,q)*inv(up*vp)%q===ratio*ratio%q,'unsquared signed orbit')
      ++signedPairs
    }
  }
  assert(positivePairs.size*2+zeroLines.size===q+1,'all ideal image lines')
  return [q,total,zeroLines.size,positivePairs.size,signedPairs,maxE73]
}
const records=[41,157,317,677].map(check)
const expected=[[41,504,2,20,10,0],[157,1896,4,77,38,1],[317,3816,2,158,79,2],[677,8136,2,338,169,3]]
assert(JSON.stringify(records)===JSON.stringify(expected),'frozen complete orbit counts')
console.log(JSON.stringify(records))
