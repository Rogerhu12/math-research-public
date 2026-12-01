#!/usr/bin/env node
import {createHash} from 'node:crypto'
import {readFileSync} from 'node:fs'
const bytes = readFileSync(process.argv[2])
const digest = createHash('sha256').update(bytes).digest('hex')
if (digest !== '2ee0ccfc1bd2d7f02f008aac82ca6a9433829a0d317bf9c256fb5f17b3fa7a38') throw Error('Require the signed original 40 percent rerun')

// A pair [a,k] represents the exact rational a / 2**k, k >= 0.
function binary64(x) {
  if (!Number.isFinite(x)) throw Error('Nonfinite coefficient')
  if (x === 0) return [0n, 0]
  const bytes = new DataView(new ArrayBuffer(8))
  bytes.setFloat64(0, x)
  const bits = bytes.getBigUint64(0), exp = Number((bits >> 52n) & 2047n)
  let a = bits & ((1n << 52n) - 1n)
  if (exp) a += 1n << 52n
  if (bits >> 63n) a = -a
  let k = exp ? 1075-exp : 1074
  if (k < 0) return [a << BigInt(-k), 0]
  while (k && a % 2n === 0n) { a /= 2n; k-- }
  return [a,k]
}

function abs(a) { return a < 0n ? -a : a }
function above([a,k], num, den) { return a*den > (num << BigInt(k)) }
function common(arr) {
  const p = arr.map(binary64), k = Math.max(...p.map(a=>a[1]))
  return {c:p.map(([a,j])=> a << BigInt(k-j)), k}
}
function derivSquare({c,k}) {
  // Two physical theta derivatives supply (2j)(2l); sin(j phi)sin(l phi)
  // supplies half the difference of the cosines, with phi = 2 theta.
  const s = Array(2*c.length-1).fill(0n)
  for (let j=1;j<c.length;j++) for (let l=1;l<c.length;l++) {
    const v = BigInt(2*j*l)*c[j]*c[l]
    s[Math.abs(j-l)] += v
    s[j+l] -= v
  }
  return {c:s,k:2*k}
}

function chebyshevAt({c,k},z,d) {
  const n = c.length-1, q = 1n << BigInt(d), q2=q*q
  let previous=1n, current=z, value=c[0] << BigInt(d*n)
  for (let j=1;j<=n;j++) {
    value += (c[j]*current) << BigInt(d*(n-j))
    const next=2n*z*current-q2*previous
    previous=current
    current=next
  }
  return [value,k+n*d]
}

function bound({c,k},left,right,depth) {
  // Linear interpolation in x=cos(2 theta) has error <= h^2 ||P''||/8.
  const b=c.reduce((s,a,j)=>s+abs(a)*BigInt(j*j*(j*j-1)/3),0n)
  const errorExp=k+2*depth+1
  const exp=Math.max(left[1],right[1],errorExp)
  const lo=abs(left[0]) << BigInt(exp-left[1]), hi=abs(right[0]) << BigInt(exp-right[1])
  return [(lo>hi?lo:hi) + (b << BigInt(exp-errorExp)),exp]
}

function intervalProof(poly, low, high, squared=false) {
  let den = 10n**15n, a = BigInt(low), b = BigInt(high)
  if (squared) { den*=den; a*=a; b*=b }
  let lowerWitness=null,leaves=0,maxDepth=0
  const minus=chebyshevAt(poly,-1n,0),plus=chebyshevAt(poly,1n,0)
  const stack=[{z:-1n,d:0,l:minus,r:plus}]
  function record(point,z,d) {
    if (lowerWitness===null && above([abs(point[0]),point[1]],a,den)) lowerWitness={numerator:z.toString(),denominator_pow2:d}
  }
  record(minus,-1n,0);record(plus,1n,0)
  while (stack.length) {
    const {z,d,l,r}=stack.pop()
    if (!above(bound(poly,l,r,d),b,den)) { leaves++;maxDepth=Math.max(maxDepth,d);continue }
    if (d===32) throw Error('Unproved requested upper bound at x='+z+'/2**'+d)
    const zmid=z+1n,mid=chebyshevAt(poly,zmid,d)
    record(mid,zmid,d)
    stack.push({z:2n*zmid,d:d+1,l:mid,r},{z:2n*z,d:d+1,l,r:mid})
  }
  if (!lowerWitness) throw Error('No strict lower witness')
  return {lower_numerator:low,upper_numerator:high,decimal_scale:15,squared_polynomial:squared,
          lower_witness_x:lowerWitness,upper_linear_interpolation_leaves:leaves,maximum_dyadic_depth:maxDepth}
}

function check(joint) {
  if (joint.slope_gap_fourier.length!==33 || joint.second_gap_fourier.length!==33) throw Error('Require all M32 modes and their mean')
  const p=common(joint.slope_gap_fourier), q=common(joint.second_gap_fourier)
  const derivativeMargin=abs(p.c[1])-p.c.slice(2).reduce((s,v,i)=>s+BigInt((i+2)**2)*abs(v),0n)
  if (!(derivativeMargin>0n)) throw Error('No axis monotonicity proof for this field')
  return {slope_monotonicity_margin_exact:[derivativeMargin.toString(),p.k],
          slope:intervalProof(p,848074742574,848074742575),
          mixed:intervalProof(derivSquare(p),1385592579311,1385592579313,true),
          second:intervalProof(q,1462828520752,1462828520754)}
}

const record=JSON.parse(bytes.toString('utf8'))
if (record.complete_metric!=='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c' ||
    record.annular_field!=='f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975' ||
    record.new_shoulder!=='0180993252f0a8396e87223cfee0d8b79d1d5435e2876ab83467b14b3970f06e') throw Error('The stated finite fields differ')
console.log(JSON.stringify({joint_sha256:digest,metric:record.complete_metric,scope:'Signed finite scalar rim coefficients in the material angle.',...check(record)},null,2))
