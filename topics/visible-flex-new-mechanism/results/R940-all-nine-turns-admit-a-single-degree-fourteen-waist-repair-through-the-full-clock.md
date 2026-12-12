# A single degree-fourteen correction restores every waist on the wider nine-position clock

**Proved.** Keep all nine actual turns and the scale in the last output of the [two-disk expansion](../notes/R940-varying-the-reference-and-the-normal-velocity-of-real-closed-disks-through-the-nearby-poses.md#two-separately-optimized-physical-disks-on-opposite-sides-of-disk-nine). The original common waist curvature fails the focal test, already at one specified longitude of disk 4. The modified law
$$
             J_{\rm new}=J+\sin^{14}(2\phi)/100
$$
gives strict focal ratio below .990 for $R=.298670$ on the entire waist at every time, including between positions. The frequency cutoff stays the same. The corresponding physical Gaussian curvature is $J_{\rm new}/\sigma^2$. This changes a common metric jet and the actual meridian accelerations. The geometry away from the waist has to be solved again.

## Inputs and clock

Use [script](https://github.com/Rogerhu12/math-research-public/blob/a046a9aa1dfd3c1018f20656a0311591f7bb85b5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a046a9aa1dfd3c1018f20656a0311591f7bb85b5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48923701320. The input is annulus/pivot-1.npz, SHA-256 8559010450def5b7131a7cc39d0963eb1c315e3675a1effb920adb5bdf9761cb. Output archive 16597482992 SHA-256 ba7284d771701f643829c8dfe27190f310b0ea989d9562824705db894afaba87. pivot-0.npz SHA-256 a66d32b2df352665305a4ef4d1f12639efac0e403176e1042c4116c913b4479a, pivot-1.npz SHA-256 469d730cdfe506b243afb25ad1173087aec99053f16b55fa4f7dda951a072e72, pivot-2.npz SHA-256 b49dccd927f5e3b64eafb1277590270c47b0978ccb9463fbeea7a1e12f49eb73, pivot-3.npz SHA-256 aa29e34ca32b6e2b19851818390ee48db5504eb0cee137742ba3e32bc528fffb, pivot-4.npz SHA-256 0c6abc4ad551e2c1bd25681901cd5465aa415f6798281731481a9661becf136c, pivot-5.npz SHA-256 1f5382fba640b4a80c59955efec905ee288f44d7e016827b37665f4d37d28388. Use its six PIVOT_END records, sorted by zero-based stage. The shared vector gives $\log\sigma$ then eight cosine coefficients $J_j$ and an unused pole value. The checked turns use the actual twelve coefficients $w_i$ including the first coefficient of the inner disk. The script prints the binary64 inputs to these formulas directly, so parse the decimal strings back to binary64 and then use rational arithmetic.

As in the [five-position construction](./R940-five-scaled-closed-spheres-with-a-single-full-metric-at-116-ppm.md) write
$$
 q=1+\sum_{i=1}^{12}w_i\cos(2i\phi),\quad
 J=\sum_{j=0}^{7}J_j\cos(4j\phi),\qquad C=1.0477 .
$$
Visit the first five in the order $0,4,9,14,18$, and the others by quarter rotation in reverse order. Interpolate the turns linearly. The middle turn has the quarter symmetry. The two principal curvatures at the waist are $q/(\sigma C)$ and $CJ/(\sigma q)$, with $J$ replaced as indicated in the last row below.

## Bounds

For the original stage 2, 3 and 5 fields use $R_0=.298648$. In each case take disk 4 and the indicated value $x=\cos(2\phi)$. Direct integer substitution gives $q>0$ and the following lower bounds on $-R_0 C J/(\sigma q)$.

|stage|$x$|strict lower bound|
|---:|---:|---:|
|2|134/800|1.070|
|3|153/800|1.122|
|5|198/800|1.011|

Thus all three focal failures are genuine for the specified radius. Here are full positive tests using $R=.298670$. The last line uses the changed law. The columns count terminal polynomial tests and largest bisection depth, with $f$ the claimed strict upper bound on both absolute focal ratios.

|stage|law|$f$|leaves|depth|
|---:|---|---:|---:|---:|
|0|original|.996|142|8|
|1|original|.999|139|8|
|4|original|.992|149|8|
|5|changed|.990|152|8|

For each of five independent disks the checked polynomials are
$$
          q-.063,\quad f\sigma C-Rq,\quad
                      f\sigma q\pm RCJ .
$$
They have degree at most 14 in $x$. Positivity at all intermediate times follows by linearity, including the other half by reflection. The correction vanishes at both mirror longitudes and fills a single Bernstein slot in $y=(1+x)/2$, since $(1-x^2)^7=2^{14}y^7(1-y)^7$. This choice keeps the rest of the Bernstein rows unchanged.

One can use the new $J$ in the upper first-span jet of the middle surface. It still gives a regular common metric on a sufficiently short analytic upper collar by the nondegenerate first derivatives at the waist. Its Gaussian curvature on the waist is exactly the prescribed value by the unchanged turn and changed normal acceleration. The [sign-changing continuation](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md) therefore gives an exact open common belt through the full clock. This local statement does not give full reach on the closed surface.

## Reproduction

Save the following JavaScript as a local file and invoke Node with the decoded job log as its first argument. All stored inputs here are multiples of $2^{-100}$, tested directly. With $z=-\log\sigma$ in $(0,.1)$, the upper scale bound is the quadratic Taylor sum rounded up termwise, and the lower one the cubic sum rounded down as indicated. The script uses the recurrence for $T_i(2y-1)$ and converts the monomial $y^j$ to the degree-fourteen Bernstein entries $\binom{i}{j}/\binom{14}{j}$. A common positive denominator is retained. Right shift in de Casteljau subdivision rounds down even for negative integers. Thus positive lower coefficients prove the tests on full intervals. The separate point tests use the recurrence scaled by $800^i$ before homogenization to degree fourteen.

```js
const log=require("node:fs").readFileSync(process.argv[2],"utf8")
let D=1n<<100n,C=10477n,B=10000n, R=298670n,V=1000000n
let w=x=>{if(!Number.isInteger(x*2**100))throw Error("limb "+x);return BigInt(x*2**100)}
let mul=(f,n)=>f.map(x=>x*n)
let add=(a,b)=>a.map((v,i)=>v+b[i])
function bin(i,j){let z=1n;for(let v=1;v<=j;v++)z=z*BigInt(i+1-v)/BigInt(v);return z}
const n=14
let T=[[1n,...Array(n).fill(0n)],[-1n,2n,...Array(n-1).fill(0n)]]
for(let i=2;i<=n;i++)T.push(add(T[i-1].map((v,j)=>-2n*v+4n*(j?T[i-1][j-1]:0n)),mul(T[i-2],-1n)))
let den=1n;for(let i=0;i<=n;i++)den*=bin(n,i)
let P=T.map(row=>row.map((v,i)=>row.slice(0,i+1).reduce((s,x,j)=>s+x*bin(i,j)*(den/bin(n,j)),0n)))
let stats={}
function test(L,id,depth=0){
 if(L.every(x=>x>0n)){stats[id].passes++;stats[id].depth=Math.max(stats[id].depth,depth);return}
 if(depth===20||L[0]<=0n||L[n]<=0n)throw Error("FAIL "+id)
 let A=[],B=[]
 for(let h=0;h<=n;h++){A.push(L[0]);B.push(L.at(-1));L=L.slice(1).map((v,i)=>(v+L[i])>>1n)}
 test(A,id,depth+1);test(B.reverse(),id,depth+1)
}
let rows=log.split(/\r?\n/).filter(x=>x.includes("PIVOT_END {"))
    .map(t=>JSON.parse(t.slice(t.indexOf("PIVOT_END {")+10)))
    .sort((a,b)=>a.stage-b.stage)
if(rows.length!==6 || !rows.every((v,i)=>v.stage===i))throw Error("log")

for(let i of [0,1,4,5]){
 let row=rows[i],z=-w(row.shared[0]);if(!(0n<z&&z<D/10n))throw Error("sig")
 let sig=D-z+(z**2n)/(2n*D)-(z**3n+6n*D**2n-1n)/(6n*D**2n)
 let js=row.shared.slice(1,-1).map(w),j=js.reduce((s,v,i)=>add(s,mul(P[2*i],v)),mul(P[0],0n))
 let factor=i===5?100n:1n
 if(i===5)j=add(mul(j,100n),Array.from({length:15},(_,i)=>i===7?den*16384n/bin(14,7)*D:0n))
 let f=[996n,999n,0n,0n,992n,990n][i];stats[i]={passes:0,depth:0}
 for(let p of row.check){
  let ws=p.w.map(w), q=ws.reduce((r,x,t)=>add(r,mul(P[t+1],x)),mul(P[0],D))
  test(add(mul(q,1000n),mul(P[0],-63n*D)),i)
  test(add(mul(P[0],sig*C*f*V),mul(q,-1000n*B*R)),i)
  for(let a of [-1n,1n])test(add(mul(q,factor*f*sig*V*B),mul(j,a*1000n*R*C*D)),i)
 }
}
for(let [i,t,f] of [[2,134,1070],[3,153,1122],[5,198,1011]]){
 let row=rows[i],z=-w(row.shared[0]);if(!(0n<z&&z<D/10n))throw Error("sig")
 let sig=D-z+(z**2n+2n*D-1n)/(2n*D)
 let r=298648n;let v=BigInt(t),b=800n,U=[1n,v]
 for(let j=2;j<=n;j++)U.push(2n*v*U[j-1]-b*b*U[j-2])
 U=U.map((x,j)=>x*b**BigInt(n-j))
 let q=row.check[4].w.map(w).reduce((s,x,j)=>s+x*U[j+1],U[0]*D)
 let J=row.shared.slice(1,-1).map(w).reduce((s,x,j)=>s+x*U[2*j],0n)
 if(!(q>0n&&-1000n*r*C*D*J>sig*q*V*B*BigInt(f)))throw Error('witness')
}
console.log(stats)
```
