# Forced CM reductions and one large index on each of four original Mordell curves

Let $E/\mathbf Q$ be non-CM in the five simultaneous comparisons
$$
 K_p=\mathbf Q(\sqrt{j(E)-1728})=k=\mathbf Q(\sqrt{-d}),\qquad
 E[2p]\simeq A[2p],\qquad d\in\{11,19,43,67,163\},
$$
at an actual exceptional $p>37$, with $A$ of CM by the maximal order $\mathcal O_k$. Put $N=\gcd_{q\ {\rm pole}}(-v_qj(E))$, a multiple of $2p$. The [exact common level](../results/R2119-the-exact-largest-simultaneous-cm-level-in-the-five-fields.md) gives $E[N]\simeq A[N]$, and every prime dividing $N$ is inert in $k$. Use the same rational quadratic normalization as in that theorem, so that $A$ is good away from $d$ with $\Delta_A=-d^3$ and $E$ is good away from $d$ and its multiplicative poles. For global minimal equations write
$$
 a=c_4(A),\ b=c_6(A),\quad
 \Delta_E=-d^{3+6h}B^{2p},\quad
 w=\sqrt{\Delta_E/\Delta_A}=d^{3h}B^p,\quad h\in\{0,1\},\quad
 B=\prod_{q\ {\rm pole}}q^{-v_qj(E)/(2p)} .
$$

For every split prime $s\ge5$ with $4\sqrt s<N$, write
$$
 4s=t_s^2+dv_s^2,\qquad t_s=a_s(A),\qquad v_s>0 .
$$
Both curves are good ordinary at $s$ with equal traces. If $f_s$ is the conductor of the geometric endomorphism ring of $E\bmod s$ in $\mathcal O_k$, then
$$
                    f_s\mid {v_s\over \gcd(N,v_s)}.                          \tag{1}
$$
Whenever $v_s\mid N$ this forces an actual $\mathbf F_s$-isomorphism of the reductions. In that case $s$ divides exactly one of the two actual integers $C_\epsilon=c_6(E)-\epsilon wb$, $\epsilon=\pm1$, and for its sign
$$
             B\equiv\epsilon(-1)^h
                \pmod{(\mathbf F_s^\times)^6}.                             \tag{2}
$$
Here congruence means equality in the multiplicative quotient. In particular $B$ is a cube modulo each such prime, and a sixth power at every such $s\equiv1\bmod4$. The bounds and signs refer to the same original curve. In the four rows $d=19,43,67,163$ this includes the sixth-power tests at $s=61,13,73,97$, respectively. In the row $d=11$ it includes $B\equiv1$ or $4\bmod5$.

Suppose in addition that we are in the genuine rank-one six-level family of [R1335](../results/R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md) and [R1337](../results/R1337-original-CM-generators-of-four-Mordell-sequences.md), with $d=19,43,67,163$. Thus for the true curve with $E[6p]\simeq A[6p]$ on that branch the rational parameter is
$$
 M_d:\ y^2=x^3+27d^3,\quad
 G_d=(-dt_0/4,|b|/8),\qquad t_0=\sqrt[3]{j(A)}<0,\qquad
 j(E)=(-4x(nG_d)/d)^3,\qquad (n,6)=1.
$$
Use either sign of the generator consistently. Then necessarily
$$
                  n\equiv +1\ \text{or}\ -1\bmod L_d,                       \tag{3}
$$
with the following single modulus in each row.

| $d$ | $-t_0$ | ordinary split primes $s$ used | $L_d$ |
|---:|---:|---|---:|
| 19 | 96 | 347, 311, 137, 47, 17 | 1,248,624 |
| 43 | 960 | 353, 317, 251, 167, 101, 53 | 80,376,408 |
| 67 | 5280 | 359, 257, 227, 173, 149, 107, 47 | 255,884,400 |
| 163 | 640320 | 383, 347, 281, 251, 197, 113, 53 | 6,891,502,464 |

In particular, putting $J=j(E)$ and $h_{\rm abs}(u/v)=\log\max(|u|,|v|)$ in lowest terms, every such non-CM input satisfies
$$
 h_{\rm abs}(J)>
   2.7(L_d-1)^2-\log(27d^3)-1.794-3\log d .                               \tag{4}
$$
These conclusions hold throughout $p>37$, with no limiting qualification and no presupposed bound for $n$.

## 1. Recovering the order at an ordinary split prime

A split pole $s$ satisfies $s\ge (d+1)N^2/4-N+1$ by the split norm formula in the exact common-level theorem. This is at least $dN^2/4$. Thus a split $s$ in the stated range is good for $E$ as well as for $A$. A split $s$ cannot divide $N$. The $N$-module gives congruence of the two integer traces modulo $N$ and their difference has absolute value at most $4\sqrt s<N$. The traces are equal. CM gives ordinary reduction of $A$ here, so $E$ also is ordinary. Both geometric rational endomorphism algebras are $k=\mathbf Q(\pi)$, where $\pi$ is the Frobenius root of their common characteristic polynomial. Over $\mathcal O_k$ one can choose its conjugate so that
$$
  \pi=(t_s+v_s\sqrt{-d})/2=t'+v_s\omega,\qquad
  \omega=(1+\sqrt{-d})/2,\qquad t'=(t_s-v_s)/2\in\mathbf Z .
$$
Set $g=\gcd(N,v_s)$. On $A[g]$ the Frobenius is scalar $t'$, since the full maximal order acts. Reduction of prime-to-$s$ torsion and the isomorphism $E[g]\simeq A[g]$ give the identical scalar on $E_s[g]$. The endomorphism $\pi_{E_s}-[t']$ therefore kills the full geometric $g$-torsion. It factors through the quotient by this subgroup, namely $[g]$, since $s\nmid g$. Consequently $(\pi_{E_s}-t')/g$ belongs to the actual endomorphism ring. Under the rational algebra identification it generates the order $\mathbf Z+(v_s/g)\mathcal O_k$ over $\mathbf Z$; replacing $\pi$ by its conjugate gives the conjugate order, which is the same order. The conductor of an overorder divides the conductor of the contained order. This proves (1). In fact the maximum divisor of $N$ on which Frobenius is scalar is precisely $\gcd(N,v_s/f_s)$ on $E_s$ and $\gcd(N,v_s)$ on $A_s$. This follows by the same factorization in the order $\mathbf Z+f_s\mathcal O_k$ and shows what part of the level is used in (1).

For $v_s\mid N$ the geometric endomorphism ring is maximal on both curves. In an ordinary trace isogeny class over $\mathbf F_s$, the number of $j$-invariants having a given geometric order is its class number. With the same trace and the same $j$, two ordinary curves are isomorphic over $\mathbf F_s$ here: the only automorphisms over the closure are $\{\pm1\}$, and a nontrivial quadratic twist reverses the nonzero trace. The five maximal orders have class number one. See [Bisson–Sutherland, *Computing the endomorphism ring of an ordinary elliptic curve over a finite field*, §2.1, in particular immediately after Theorem 1](https://arxiv.org/pdf/0902.4670#page=3). The values $0,1728$ for the reduced $j$ would, at $s\ge5$, put $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$ in its geometric endomorphism algebra. Both are distinct from $k$.

## 2. The residue class at a forced contact

At a prime with $v_s\mid N$, all of $w,a,b,c_4(E),c_6(E)$ are units. The actual local isomorphism of reductions yields some $u\in\mathbf F_s^\times$ with
$$
        c_4(E)=u^4a,\qquad c_6(E)=u^6b,\qquad w^2=u^{12}
                       \quad\text{in }\mathbf F_s .
$$
Hence for exactly one sign $\epsilon$ we have $\epsilon w=u^6$. This is precisely the sign of the unique vanishing $C_\epsilon$. Now $\epsilon d^{3h}$ has order dividing two in $\mathbf F_s^\times/(\mathbf F_s^\times)^6$; raising to $p$ is an automorphism of this quotient and fixes all its elements of order at most two. Thus $\epsilon w$ sixth implies $[B]=[\epsilon d^{3h}]$. Since $s$ splits in $k$, $-d$ is a square, hence $[d^{3h}]=[(-1)^h]$. This proves (2). If $s\equiv1\bmod4$, $-1$ is both a square and a cube, hence a sixth power. The four displayed sixth-power probes are all $1\bmod12$. They satisfy $4s=t^2+d$ with $t=15,3,15,15$ respectively. In the remaining eleven row $4\cdot5=3^2+11$ and $5\equiv1\bmod4$. These elementary norm identities give $v_s=1$: a split prime in the maximal class-number-one order has exactly the two conjugate prime factors, up to the units $\{\pm1\}$. They also prove splitting and are independent of the sign of $a_s(A)$.

The product of all the primes in (2) divides the single nonzero integer
$$
 C_+C_-=c_4(E)^3-w^2a^3=\Delta_E\big(j(E)-j(A)\big).
$$
It is nonzero since $E$ is non-CM. No infinitude or distribution assumption on primes represented by a quadratic polynomial enters this divisibility statement. For the four displayed sixth probes, it already excludes infinitely many arithmetic candidate $B=q$: for any fixed $p>37$ inert in $k$, impose $q\equiv-1\bmod 18dp$ and impose at the displayed $s$ a non-sixth-power unit. These CRT conditions are compatible as $s$ is split, distinct from $2,3,d,p$. Dirichlet supplies primes $q$ in the resulting class. They are inert in $k$ by quadratic reciprocity for the fundamental discriminant $-d$ and obey $q\equiv-1\bmod 2p$. This illustrates the extra residue test on candidate denominator data; it asserts no elliptic curve realizing the excluded data.

## 3. A common sign on the Mordell generator

For each prime $s$ in the table, $s\equiv2\bmod3$, $4s=t^2+d$, and $s\le383$, so $4\sqrt s<82\le N$. We have just proved $j(E)\equiv j(A)\bmod s$. Since $s\nmid d$, the formula for $J$ gives integrality of $x(nG_d)$ at $s$. Cubing is injective on $\mathbf F_s$ and hence
$$
 x(nG_d)=x(G_d)\ \text{in }\mathbf F_s,\qquad
 nG_d=G_d\ \text{or}\ -G_d\ \text{in }M_d(\mathbf F_s).
$$
Every tabled prime is good for $M_d$, and the group has exactly $s+1$ points as $x\mapsto x^3+27d^3$ is a bijection of the residue field. The certificate below proves $G_d$ has the full order $s+1$. Thus $n\equiv\pm1\bmod(s+1)$ for each displayed $s$. These signs agree throughout a row: each $s+1$ is divisible by three and $1\ne-1\bmod3$. Their least common multiple gives exactly (3). Non-CM excludes $n=\pm1$ because these give $J=j(A)$, whence $|n|\ge L_d-1$.

The lower height in (4) uses the already established $2\widehat h(G_d)>0.9$ from R1337 §2. Voutier–Yabuta, [Theorem 1.3](https://arxiv.org/pdf/1305.6560#page=4), give $\frac12h_{\rm abs}(x(P))-\widehat h(P)>-\log(27d^3)/6-.299$ for this sixth-power-free short Mordell equation. Also $h_{\rm abs}(-4x/d)\ge h_{\rm abs}(x)-\log d$. Substituting $P=nG_d$ and $\widehat h(nG_d)=n^2\widehat h(G_d)$ gives (4).

The [six-level construction](../results/R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) gives genuine marked curves for the coprime-to-six indices, so these congruences exclude actual subfamilies from a further common large-prime marking. In particular infinitely many prime indices miss (3) in each row, by Dirichlet in any reduced class modulo $L_d$ other than $\pm1$; the moduli are divisible by six. The fixed-exponent EDS finiteness of R1336 also applies there once its implication from large perfect powers to a true common $[6p]$-marking is used. The earlier $d=163$ test $n\bmod9$ in R1337 compares supersingular reductions at the fixed inert prime $17$. Here the argument works at ordinary split primes in all four rows and forces the stated single full congruence on every original index of the specified family. The separate oriented-contact computation on four six-level progressions yields exact local Brauer invariants and valuation densities on those progressions. If a progression is discarded by both comparisons, its failure to admit the extra common large-prime marking is a single exclusion.

## 4. Verification with integers

The following code performs exact integer arithmetic on indices, checks primality and the norm identities of every fixed probe, reconstructs the $y$-coordinate of each characteristic-zero generator, and computes its first return to the identity over each residue field. Scalar arithmetic in the finite field uses exact JavaScript integers since its modulus is at most $383$ and every intermediate absolute value is below $2^{53}$.

~~~javascript
function requireTrue(condition) {
  if (!condition) throw new Error("failed arithmetic certificate")
}
function gcd(a,b) {
  while (b !== 0n) [a,b] = [b,a%b]
  return a
}
function floorSqrt(n) {
  if (n < 2n) return n
  let x = 1n << BigInt(Math.ceil(n.toString(2).length/2))
  for (;;) {
    const next = (x+n/x)/2n
    if (next >= x) return x
    x = next
  }
}
function prime(s) {
  for (let a=2; a*a<=s; a++) if (s%a === 0) return false
  return s>=2
}
function residue(x,s) { return (x%s+s)%s }
function inverse(x,s) {
  for (let i=1; i<s; i++) if (residue(i*x,s) === 1) return i
  throw new Error("noninvertible")
}
function sum(P,Q,s) {
  if (P === null) return Q
  if (Q === null) return P
  const [x,y]=P, [u,v]=Q
  if (x===u && residue(y+v,s)===0) return null
  const slope=x===u
    ? residue(3*x*x*inverse(2*y,s),s)
    : residue((v-y)*inverse(u-x,s),s)
  const nextX=residue(slope*slope-x-u,s)
  return [nextX,residue(slope*(x-nextX)-y,s)]
}
const rows=[
  [19,96,[347,311,137,47,17],1248624n,61],
  [43,960,[353,317,251,167,101,53],80376408n,13],
  [67,5280,[359,257,227,173,149,107,47],255884400n,73],
  [163,640320,[383,347,281,251,197,113,53],6891502464n,97]
]
for (const [d,root,primes,expected,sixth] of rows) {
  const D=BigInt(d), x=D*BigInt(root)/4n
  const square=x**3n+27n*D**3n, y=floorSqrt(square)
  requireTrue(y**2n===square)
  requireTrue(prime(sixth) && sixth%12===1 &&
              floorSqrt(BigInt(4*sixth-d))**2n===BigInt(4*sixth-d))
  let L=1n
  for (const s of primes) {
    const t=floorSqrt(BigInt(4*s-d))
    requireTrue(prime(s) && s%3===2 && s%2===1 &&
                16*s<82*82 && t>0n && t*t===BigInt(4*s-d))
    const G=[Number(x%BigInt(s)), Number(y%BigInt(s))]
    let P=null, order=0
    do {
      P=sum(P,G,s)
      order++
      requireTrue(order<=s+1)
    } while (P!==null)
    requireTrue(order===s+1)
    const factor=BigInt(order)
    L=L/gcd(L,factor)*factor
  }
  requireTrue(L===expected)
  console.log(d,String(L))
}
~~~


## 5. Root independent verification and scope

The root reviewer read the complete proof and the primary Bisson–Sutherland §2.1 and Voutier–Yabuta Theorem 1.3 statements. The full exact certificate in §4 was executed independently. The four least common multiples are exactly 1248624, 80376408, 255884400 and 6891502464. A separate evaluation of the height lower bounds at the given generators gives respectively more than 0.5297207708, 1.6810133173, 2.5333873634 and 4.9324083402 for their canonical heights, so the conservative inequality used in (4) has positive margin in every row.

The source proof was independently reviewed by the global and Kummer workers. The ordinary maximal-order argument uses the actual common module, not equality of traces alone. The residue tests, large-index constraint and the height lower bound are necessary conditions for the original non-CM curve; none bounds the possible index from above. The overlap with [the four genuine six-level contact families](R2119-nonzero-contact-brauer-classes-on-four-genuine-level-six-families.md) is counted only once when both results exclude the same further common marking. The latter result's exact nonzero Brauer invariant and local valuation densities remain separate conclusions.
