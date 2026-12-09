// Exact arithmetic for R626, including all the small divisors not covered by the norm bound.
const check = (condition, label) => { if (!condition) throw new Error(label) }
const q = 10n ** 11n
const lo = 65493434588n, hi = 65493434589n
const p = x => 1693n*x*x - 2228n*x*q + 733n*q*q
check(p(lo)>0n && p(hi)<0n && 3386n*hi<2228n*q, 'quadratic root enclosure')

let best = q, index = 0n
for (let j=1n; j<50n; ++j) {
  const left = j*lo, right = j*hi, k = left/q
  const lowerGap = left-k*q, upperGap = (k+1n)*q-right
  const bound = j*(lowerGap < upperGap ? lowerGap : upperGap)
  check(bound*10000n>1055n*q, 'small divisor at '+j)
  if (bound < best) { best = bound; index = j }
}
check(best===10559088699n && index===3n, 'small-divisor minimum')

// For d<=dN/dD, use sin(pi d)/d >= (333/106)(1-((22/7)d)^2/6).
function checkSineSlope(dN,dD,targetN,targetD) {
  const scale = 6n*(7n*dD)**2n
  check(333n*(scale-(22n*dN)**2n)*targetD > 106n*scale*targetN, 'sine slope')
}
checkSineSlope(15n,100n,302n,100n)
checkSineSlope(3n,1000n,31414n,10000n)
check(31414n*955n*10n > 3n*10000n*10000n, 'upper bound 0.0955 for j*d')
const dN = 955n, dD = 10000n*50n
check(1733n**2n > 3n*1000n**2n, 'sqrt(3) upper bound')
check(1693n*dN*dN*1000n*10000n + 6n*1733n*955n*dD*dD
     < dD*dD*1000n*10000n, 'quadratic norm is less than one')

// R623 phase magnitude > 0.4665974 cycles on the original constant.
check(333n*4665974n*10000n > 14658n*106n*10000000n, 'mean slope exceeds 1.4658')
console.log(JSON.stringify({smallIndices:49,minLowerNumerator:String(best),
  denominator:String(q),index:String(index),allScaledSinesAbove:'3/10'}))
