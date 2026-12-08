# The order of a split prime above two or three in any actual Cartan quotient field

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。冻结源 blob `8b94bb9ccd0f706f99de3b023c6c553c3a31d6f6`；root、global、kummer 全文独审并运行正文精确整数证书。没有扫描原异常素数范围；先穷尽小素理想阶可能给出的有限范数关系，再用同一原曲线的实际 Frobenius 整数排除。


Let $E/\mathbf Q$ be non-CM and let $k$ be the actual imaginary quadratic quotient field at an exceptional prime $p>37$. No restriction on the invariant $J$, on the conductor, or on $p\bmod 12$ is required. Suppose $l=2$ or $3$ splits in $k$, and let $\mathfrak l$ be either prime above $l$. In the ordinary ideal class group of $k$ one has
$$
          \operatorname{ord}[\mathfrak l]=1
                  \quad\text{or}\quad \operatorname{ord}[\mathfrak l]\ge5 .
$$
For $l=2$ the first case forces $k=\mathbf Q(\sqrt{-7})$. For $l=3$ it forces $k=\mathbf Q(\sqrt{-2})$ or $\mathbf Q(\sqrt{-11})$. These three fields do have a principal prime at the indicated place. The two choices above one rational prime have the same order. In particular, if both two and three split, the ordinary class group of the **actual** $k$ contains an element of order at least five; both local classes have this property. This applies whenever $v_2J=v_3J=0$ by [the two small unit tests](../results/R20-exact-quotient-field-and-small-unit-tests.md). There is no restriction on denominator primes. A separate corollary excludes $h(k)=2$ even when neither small prime splits.

## 1. A joint integer divisor from principal powers at actual split primes

Write $D=|\operatorname{disc}k|$ and use the integral polynomials
$$
 T_0(t,Q)=2,\qquad T_1(t,Q)=t,\qquad
 T_{n+2}(t,Q)=tT_{n+1}(t,Q)-QT_n(t,Q).
$$
Take finitely many rational primes $q$ split in $k$ and prime ideals $\mathfrak q$ above them with relations $\mathfrak q^{e_q}=(\alpha_q)$. Put $t_q=\operatorname{Tr}(\alpha_q)$. The norm of the generator is $q^{e_q}$. The integer $t_q$ is prime to $q$: at $\mathfrak q$ the other term in $\alpha_q+\bar\alpha_q$ is a unit. Conversely a solution
$$
             t^2+D y^2=4q^e,\quad q\nmid t,\quad y\ne0,\quad
             \alpha=(t+y\sqrt{-D})/2\in\mathcal O_k                  \tag{1}
$$
exhibits such a relation at one of the two primes. The norm is a $q$-power and the coprime trace prevents any simultaneous valuation at both primes.

The following test works for arbitrarily many fields and primes by applying it separately to each genuine field. Within **one** field it keeps the whole modulus. Let $P$ be any product of actually attained powers $p^h$ with quotient $k$, let $N$ be the gcd of the actual pole orders (zero if $J$ integral), and use $v_p(0)=+\infty$, and set
$
              P^+=\prod_{p^h\parallel P}p^{\min(2h,v_pN)} .
$$
At a potentially good test prime there is one integral trace $a_q$, with $|a_q|\le2\sqrt q$, such that
$$
 P^+\mid T_{12e_q}(a_q,q)-T_{12}(t_q,q^{e_q}).                       \tag{2}
$$
Every true pole among the split test primes satisfies $P\mid q-1$, so in particular $P^+\mid(q-1)^2$. Thus the same original curve supplies a simultaneous tuple of entries, one per $q$, whose gcd is divisible by $P^+$. If $q<2\min(p:p\mid P)-1$ the pole option cannot occur.

Indeed every selected $p$ is inert in $k$, so differs from $q$. At a potentially good $q$ choose one degree-one Frobenius lift on the good special fibre over a totally ramified good extension. Such an extension retaining a lift exists by quotienting the local group by the kernel of the finite geometric inertia and taking a Frobenius section. Here $k_q=\mathbf Q_q$. The trace $a_q$ and determinant $q$ are those of the same geometric fibre for all coefficients. Up to the larger precision $p^{\min(2h,v_pN)}$ the actual diagonal character on $G_k$ and its conjugate give this trace and determinant. Its twelfth power is unramified away from $p$ and evaluates to $\alpha^{12}$ on the principal ideal $(\alpha)$, in a fixed local embedding of $k$. This is [the doubled principal-ideal formula](../results/R2118-effective-same-class-primes-and-all-original-Cartan-depths.md), §4, based on [the full-depth actual inertia formula](../results/R2118-full-depth-inertia-and-principal-ideals.md). Its conductor at the true poles disappears precisely at the stated precision. Taking the twelfth power first removes any ramification of the chosen good lift, also at two and three. Apply the formula to $\mathfrak q^{e_q}$, take the conjugate and add. The recurrence gives (2) even when the two residual Frobenius roots coincide. Conjugating the local embedding changes neither trace. At a split pole the primitive Tate line instead makes the full **attained** level divide $q-1$, and $P^+\mid P^2$ gives the stated safe enlargement.

When $\mathfrak q$ is nonprincipal, each Hasse integer difference in (2) is nonzero. In fact if $\gamma$ is a root of $X^2-a_qX+q$, equality of these traces and of the norms would give $\gamma^{12e_q}=\alpha_q^{12}$ or $\bar\alpha_q^{12}$. The latter powers are nonreal because their ideals are supported at just one of the two distinct primes. Hence the quadratic field $\mathbf Q(\gamma)$ would equal $k$, and the algebraic integer $\gamma$ of norm $q$ would generate a prime above $q$. This contradicts nonprincipality. In particular each specified nonprincipal test prime gives a finite list of integer divisors, with no prior estimate of the discriminant or size of $p$. The general same-class estimate in the cited R2118 gives an effective power bound in $D$; here the actual small ideal relations will remove every coefficient above $37$ at once.

## 2. All possible fields before the trace test

For $l=2,3$ and $e\le4$ the possible $D$ when $[\mathfrak l]^e=1$ follow just from (1). Run over integers $0<t<2l^{e/2}$, $l\nmid t$, and take the fundamental discriminant of $\mathbf Q(\sqrt{t^2-4l^e})$. This gives:
$$
\begin{array}{c|c|l}
 l&e&D\\ \hline
2&1&7\\
2&2&7,15\\
2&3&7,23,31\\
2&4&7,15,39,55\\ \hline
3&1&8,11\\
3&2&8,11,20,35\\
3&3&8,11,23,59,83,104,107\\
3&4&8,11,20,35,56,68,155,203,260,299,308,323 .
\end{array}
$$
Signs of $t$ give the same field. The list uses annihilation by $e$ so intentionally includes smaller orders. The first rows are principal, by their norm-$l$ elements.

Remove any $D$ in the table with a prime divisor $r=1\bmod4$ with $r<41^2+4$ by [R119](../results/R119-ramified-prime-gaussian-frobenius-square-bound.md): an actual ramified prime of that residue class has $r\ge p^2+4$. Such a prime is next to each of the removed $D$ in the following pairs:
$$
 (15,5),(20,5),(35,5),(39,13),(55,5),(68,17),(104,13),
 (155,5),(203,29),(260,5),(299,13),(323,17).
$$
For $D=56$ the squarefree radicand of $k=\mathbf Q(\sqrt{-14})$ has positive magnitude $14=6\bmod8$, excluded without any condition on $p\bmod12$ by [the ramified dyadic field theorem](../results/R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md). These are previously proved exclusions. It remains to deal with $D=23,31,59,83,107,308$.

## 3. A finite certificate on the original good fibres

In the following table an entry $(q,e,t,y)$ gives a generator (1). Every $q$ is too small to be an original pole or an exceptional coefficient. Take the product of all nonzero Hasse differences in (2) over $0\le a\le2\sqrt q$ for each entry, and the gcd over the entries of a row. The sign of $a$ is immaterial since $12e$ is even. The last column gives **all prime divisors greater than $37$** of that gcd.
$$
\begin{array}{r|l|l}
D &(q,e,t,y)&\text{prime divisors above }37\\ \hline
23&(2,3,3,1)&\varnothing\\
31&(2,3,1,1),(5,3,2,4),(7,3,16,6)&\varnothing\\
59&(3,3,7,1),(5,3,21,1)&59\\
83&(3,3,5,1),(7,3,25,3),(11,3,57,5)&83\\
107&(3,3,1,1),(11,3,9,7)&107,\ 313\\
308&(3,4,4,1),(13,4,212,15)&\varnothing
\end{array} .
$$
The primes $59,83,107$ in their own rows are ramified in $k$ and cannot be the original $p$. The remaining $313$ splits in the $D=107$ field: quadratic reciprocity gives $\left(\frac{-107}{313}\right)=\left(\frac{313}{107}\right)=\left(\frac{-8}{107}\right)=1$ since $107=3\bmod8$. These verifications exhaust the table; none of the six fields can be an actual quotient of a non-CM elliptic curve over $\mathbf Q$ at any $p>37$.

For instance at $D=23$ the choice $\alpha=(3+\sqrt{-23})/2$ gives norm eight. The three differences at the three possible absolute traces $0,1,2$ of the dyadic good fibre are $46575,-4000,-1002001$. Their absolute factorizations are $3^4 5^2\cdot23$, $2^5 5^3$, $7^2 11^2 13^2$. This **one** dyadic test excludes the field without needing an ordinary or a unit dyadic hypothesis. Below is full exact code for the entire determination. All trial divisors factor explicit integers; no interval of possible original exceptional primes is scanned.
```javascript
const rows = [
  [23, [[2,3,3,1]]],
  [31, [[2,3,1,1],[5,3,2,4],[7,3,16,6]]],
  [59, [[3,3,7,1],[5,3,21,1]]],
  [83, [[3,3,5,1],[7,3,25,3],[11,3,57,5]]],
  [107,[[3,3,1,1],[11,3,9,7]]],
  [308,[[3,4,4,1],[13,4,212,15]]]
];

function abs(x) { return x < 0n ? -x : x; }

function gcd(x, y) {
  x = abs(x); y = abs(y);
  while (y) [x, y] = [y, x % y];
  return x;
}

function trace(t, q, n) {
  const T = BigInt(t), Q = BigInt(q);
  let a = 2n, b = T;
  for (let j = 0; j < n; j++) [a,b] = [b,T*b-Q*a];
  return a;
}

function support(x) {
  const factors = [];
  for (let l = 2n; l*l <= x; l++) {
    if (x%l) continue;
    factors.push(l);
    while (x%l === 0n) x /= l;
  }
  if (x>1n) factors.push(x);
  return factors.filter(l=>l>37n).map(Number);
}

function fieldDisc(n) {
  let s = 1;
  for (let a=2; a<=n; a++) {
    let v=0;
    while (n%a === 0) { n/=a; v++; }
    if (v%2) s*=a;
  }
  return s%4 === 3 ? s : 4*s;
}

for (const l of [2,3]) for (let e=1; e<=4; e++) {
  const fields = new Set();
  for (let t=1; t*t<4*l**e; t++) {
    if (t%l) fields.add(fieldDisc(4*l**e-t*t));
  }
  console.log(l,e,[...fields].sort((a,b)=>a-b));
}

for (const [D, probes] of rows) {
  let g=0n;
  for (const [q,e,t,y] of probes) {
    if (t*t+D*y*y!==4*q**e || t%q===0 || D%q===0) throw Error("generator");
    if (D%4===0 ? t%2!==0 : (t-y)%2!==0) throw Error("nonintegral");
    const target=trace(t, BigInt(q)**BigInt(e), 12);
    let product=1n;
    for (let a=0; a*a<=4*q; a++) {
      const difference=trace(a,q,12*e)-target;
      if (difference===0n) throw Error("zero obstruction");
      product*=abs(difference);
    }
    g=gcd(g,product);
  }
  console.log(D,support(g));
}
```


## 4. Two independent global consequences

As an application without a specified quotient field, suppose $v_2J=0$ and that all odd rational primes at which $J-1728$ has positive **odd** valuation belong to $\{23\}$; three is included in this condition. Then every residual representation at $p>37$ is surjective. Indeed [the odd ramification inclusion](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), including the Tate and wild-three cases, permits only $23$ for the odd ramification of any actual $k$. Two splits by R20. The only candidate imaginary quadratic field is then that of fundamental discriminant $-23$, excluded above. This gives the conclusion, for example, for every non-CM member of
$$
              J=1728\pm23(a/b)^2,\qquad (a,b)=1,\quad a,b\ {\rm odd}.
$$
Arbitrarily many factors of either numerator or denominator are permitted. One can take $7\mid a$ and $7\nmid b$; then the prime seven divides the numerator of $J-1728$, outside the earlier fixed-seven norm application of R1318 §4. The class-order argument itself did not need a specialization or a finite range of denominators.

There is also an unconditional application of the two *old local* ramification theorems to ordinary class number two in the unrestricted original problem. The absolute negative fundamental discriminants for class number two are
$$
 15,20,24,35,40,51,52,88,91,115,123,148,187,232,235,267,403,427.
$$
For the exhaustion use M. Watkins, *Class numbers of imaginary quadratic fields*, Math. Comp. 73 (2004), 907–938, end of §8 and summary table, the row $N=2$: there are eighteen and the greatest absolute discriminant is $427$. The list itself may be recovered by enumerating fundamental discriminants to $427$ and counting the reduced primitive positive forms: take $1\le a\le\sqrt{D/3}$, $-a\le b\le a$, $c=(D+b^2)/(4a)$ integral, $c\ge a$, $\gcd(a,b,c)=1$, and on a boundary $|b|=a$ or $a=c$ count only $b\ge0$. [Watkins, published PDF, p. 936, Table 4](https://www.ams.org/mcom/2004-73-246/S0025-5718-03-01517-5/S0025-5718-03-01517-5.pdf).

Except for $24$ and $88$, every field in this list has a rational ramified prime $r=1\bmod4$ with $r\le89$, impossible by R119. In the two remaining fields the positive squarefree magnitudes of the radicands are $6$ and $22$, both $6\bmod8$, impossible by R2097. Thus **no actual quotient field of an exceptional $p>37$ on any non-CM $E/\mathbf Q$ has ordinary class number two**. The calculations at the split dyadic and ternary primes are not needed for this last corollary. [R1272](../results/R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md) already excluded class number two on the integral entangled $p=1\bmod3$ family. Here the two ramification exclusions apply without those assumptions.


## 核验与适用范围

root 重跑八行完整范数分类与六行 BigInt 共同迹差证书，输出的大于 $37$ 的素因子支撑依次为 $\varnothing,\varnothing,\{59\},\{83\},\{107,313\},\varnothing$。最后的 $313$ 在判别式 $-107$ 的域分裂，不能成为原系数；三个自判别式素均分歧，也不能成为原系数。root 另直接读 Watkins 已发表原文末 §8 和第936页 Table 4 的 $N=2$ 行，并自行枚举所有 $D\le427$ 的负基本判别式及约化本原正定型，恰得正文十八项。穷尽界来自已发表分类，有限表来自独立精确枚举，两者没有互相替代。已证 R119 与 R2097 的原量词用于去掉旧局部不可能域；新内容是任实际商域的二、三分裂理想阶门槛、整加深模数的共同迹关系以及相应全部原输入的排除。阶至少五的非主类、类数一比较及变化的大域仍未排除。
