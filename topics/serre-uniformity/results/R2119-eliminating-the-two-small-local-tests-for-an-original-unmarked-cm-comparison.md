# Eliminating the two small local tests for an original unmarked CM comparison

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。冻结源 blob `fb3133506113b962b2bba45d4873af2ca15d53d2`；root、global、kummer 全文独立核验，并分别运行正文的整数证书。证书枚举有限个模十八角色并分解明确非零的 Hasse 整数，不以扩大原异常素数扫描范围代替论证。


Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and let $p^h$ be an attained nonsplit Cartan normalizer layer at a prime $p>37$, with genuine quadratic quotient field $k$ of discriminant $-d$, where $d=7,8,11,19,43,67,163$. These are the seven imaginary quadratic fields of class number one with units $\{\pm1\}$. Put
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 V=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q.
$$
Assume $U=1$ and $V\mid d$. No tests of a local division field at two or three are imposed. Then at least one of the following holds.

* There is one rational maximal-order CM elliptic curve $A'$ with CM field $k$ such that $E[m]\simeq A'[m]$ as full rational Galois modules exactly for $m$ dividing the gcd $N$ of the original pole orders, for all $m\ge1$. There is a pole. The exceptional primes above $37$ are all the prime divisors of $N$ above $37$, their full attained prime powers divide $N$ with precisely the exponents in $N$, and their quotient fields are all $k$.
* $d=163$, $p=127$, $h=1$, there is an original pole $q$ with $v_{127}(-v_qJ)=1$, the actual cubic character is trivial, and the actual quadratic character on $G_k$ has real rational extension of squareclass $6,326$ or $489$.

Consequently if $J$ is integral, none of these seven fields can occur under the stated $U,V$ hypotheses, at **any** $p>37$. For nonintegral $J$ with $p^2$ dividing every pole order the exact CM comparison always occurs. In the first alternative the original condition of [the seven-field local criterion](../results/R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md) shows that both small-place tests hold; this implication is now obtained from the other hypotheses. The residual $127$ row is a necessary condition with no assertion of realization.

## 1. What has to be classified at conductor eighteen

Orient the genuine character $\lambda$ on $G_k$ and the CM character $\psi$ as in [the whole-modulus trace theorem, §1](../results/R2119-ordinary-trace-rigidity-and-the-cubic-contact-divisor-at-the-whole-cartan-modulus.md). At $W=p^h$ their ratio $\nu$ has $\nu^{12}=\nu^{p+1}=1$ and $\nu^c=\nu^{-1}$. Write $\beta=\nu^4$ and $\theta=\nu^6$. Over $k$, the restricted geometric inertia away from $p$ is cyclic at potentially good primes, with element orders $1,2,3,4,6$; the CM units are signs. The residual Tate unipotent is killed at poles, leaving a sign. The finite part at the coefficient $p$ has exact order $12/\gcd(12,v_p\Delta_{\min})$ by [R294](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). Thus the two support hypotheses make both $\beta$ and $\theta$ unramified over $k$ outside $2,3$. At odd ramified primes of $k$ an order-four geometric group restricts to signs; this is why $V$ may divide $d$. The full-layer statement uses [the actual full-depth character](../results/R2118-full-depth-inertia-and-principal-ideals.md); its finite factor is the unique lift of the residual twelfth root. If $\beta=\theta=1$, then $\nu^2=1$. The seven-field local criterion gives the entire first alternative from this at the single residual prime: restriction to $G_k$ becomes equal after a rational quadratic twist, complex conjugation is matched by Hilbert 90, and the full denominator theorem applies.

Extend $\theta$ to a real rational quadratic character by making complex conjugation act trivially. Its (possibly trivial) positive squarefree radicand $f$ divides $\operatorname{rad}(6d)$: at an odd prime unramified in $k$ the rational inertia lies in $G_k$, while at a ramified rational prime we allow either behavior. A real quadratic character trivial on $G_k$ must itself be trivial. A nontrivial $\theta$ requires $p=3\bmod4$, and a nontrivial $\beta$ requires $p=2\bmod3$, by the norm-one condition.

Write $\omega=(1+\sqrt{-d})/2$ for odd $d$, and $\omega=\sqrt{-2}$ for $d=8$. By class number one, all the cubic possibilities are characters of $(\mathcal O_k/18)^\times$. Indeed at two all cubic characters are tame; at three every completion is unramified over $\mathbf Q_3$, and $(1+3\mathcal O)^3=1+9\mathcal O$ by logarithm. Global units are signs, killed by cubic characters. Anticyclotomicity kills the scalar rational part of odd order. At two there is just the residue copy of $\mathbf F_4^\times$ for $d=11,19,43,67,163$. The split ($d=7$) and ramified ($d=8$) places give none. In the inert cases write $c_2(\alpha)$ for the residue discrete log base $\omega\bmod2$. In all cases put
$$
 c_3(\alpha)=[\omega]\,\frac{\alpha^8-1}{3}\pmod3,\qquad
                  \alpha\in(\mathcal O_k/9)^\times.
$$
Here $[\omega]$ is the coefficient of $\omega$ in the integral basis $1,\omega$. Raising to the eighth power kills the residue unit groups, both inert and split at three. On the remaining first principal-unit quotient it is multiplication by $8$, giving an isomorphism. The displayed homomorphism has kernel the scalar line there and spans the anti-invariant dual line, since $\bar\omega=\operatorname{Tr}(\omega)-\omega$. On a prime ideal generated by $\alpha$, the cubic exponent has the form $i c_2(\alpha)+j c_3(\alpha)$, where coordinates and arithmetic versus inverse reciprocity can be absorbed once and for all in $i,j$. Conjugate generators for the other prime negate the exponent. Up to common inversion the pairs are $(0,0),(0,1)$ and, when $c_2$ exists, $(1,0),(1,1),(1,2)$.

If $i\ne0$ and the rational discriminant of $f$ is even, both an order-three and an order-four value would occur on the same restricted geometric inertia at two. Here $k$ is unramified at two so the rational ramification of $f$ persists. A cyclic geometric group with the listed element orders cannot have both. Similarly $j\ne0$ and ramification of $f$ at three are mutually exclusive. Neither assertion bounds the ramification index of a noncyclic un-restricted dyadic group.

We need one additional small-place exclusion just for $d=8,11$, where three splits and has a generator of norm three with absolute trace $2,1$ respectively. There is no pole at three by the original Tate criterion. Choose a totally ramified good-reduction extension for the original potentially good curve, preserving its residue field. Such an extension follows by taking a Frobenius section after quotienting by the kernel of finite geometric inertia and then applying Néron–Ogg–Shafarevich. If $v_3J>0$, its special fibre is supersingular of characteristic three, so its Frobenius trace is $0,\pm3$ by the supersingular trace divisibility and Hasse. For $T_0=2,T_1=t,T_n=tT_{n-1}-3T_{n-2}$, these traces have $T_{12}=1458$. The reference traces $2,1$ give $658,-1358$. On the chosen degree-one lift the twelfth-power trace must agree modulo $p$, since $\nu^{12}=1$ and a CM Frobenius at this split place generates the prime of norm three up to sign. The differences $800,2816$ have no prime divisor above $37$. Hence $v_3J=0$. The explicit unit model of [R20, §§5–6](../results/R20-exact-quotient-field-and-small-unit-tests.md) has good reduction, so the original cubic inertia there is trivial. This forces $j=0$ for the cubic ray coefficient $j$ in these two fields. R20's residue table also distinguishes the two possible unit residues of the invariant by the same recurrence, but that distinction is not needed here.

## 2. Trace restrictions on one fixed finite set of split primes

At a fixed rational prime $q\ge5$ splitting in $k$, outside $6d$, let $\pi=x+y\omega$ generate a prime above $q$, $t=\operatorname{Tr}\pi$. Thus $4q=t^2+dy^2$. All the probes below have these properties. Since $p$ is inert in $k$ a probe never equals $p$. Both finite characters are unramified there. Their evaluations at the chosen prime ideal determine two flags $C=(i c_2+j c_3\ne0\bmod3)$ and $V_-=\bigl((f/q)=-1\bigr)$. If $q$ is a true pole then $W\mid q-1$ by the Tate sign in the split case, which is explicitly allowed in the certificate. Otherwise a degree-one good Frobenius lift supplies an actual integral trace $a$, $|a|\le2\sqrt q$. Its reference value is $\pi$ up to sign, using a fixed CM type or its globally conjugate version; signs do not affect the following necessary conditions.
$$
\begin{array}{c|c|l}
 C&V_-&\text{a nonzero integer divisible by }W\\ \hline
1&0&a^2+ta+t^2-3q\ \text{or }a^2-ta+t^2-3q\\
0&1&a^2-dy^2\\
1&1&a^4-(t^2+2q)a^2+(t^2-q)^2 .
\end{array}
$$
If the cubic value is nontrivial and the quadratic one trivial, twisting $\pi$ by either primitive cubic root gives the two traces $(-t\pm y\sqrt{3d})/2$, up to sign. For a pure quartic value the eigenvalue multiplier is $\pm\sqrt{-1}$, so its trace squares to $dy^2$. For an order-twelve multiplier the square trace equals $(2q+t^2\pm t y\sqrt{3d})/2$; multiplying the conjugate linear factors gives the last polynomial. These eliminations work in the coefficient ring modulo every $W$. The integers in the three rows cannot vanish: $d,3d$ are nonsquares, $y\ne0$ and $t\ne0$ at all the probes. A zero in the last row would make $t y\sqrt{3d}$ rational. At $(C,V_-)=(0,0)$ there is no test. Finitely many trial divisions of explicit nonzero Hasse integers and $q-1$, followed by intersections, classify all coefficient primes at once. The prime list is an output from integer factorization.

## 3. Exact finite certificate and the orientation at forty-one

Use the following independent JavaScript program. The last integer in each surviving row is the first probe with nontrivial flags. Signs of a Hasse trace can be absorbed in the displayed list, and the loops use integer arithmetic exact throughout the given range.

```javascript
const probes = {
  7: [11, 23, 29, 43],
  8: [11, 17],
  11: [5, 23, 31, 59],
  19: [5, 7, 17],
  43: [11, 13, 17],
  67: [17, 19, 23, 29, 83],
  163: [41, 43, 47, 61, 131]
};

function mod(x, m) { return (x % m + m) % m; }

function legendre(x, q) {
  let a = mod(x, q), n = (q - 1) / 2, ans = 1;
  while (n > 0) {
    if (n % 2) ans = mod(ans * a, q);
    a = mod(a * a, q);
    n = Math.floor(n / 2);
  }
  return ans === q - 1 ? -1 : ans;
}

function primeFactors(x) {
  let n = Math.abs(x);
  if (!n) throw Error("vanishing obstruction");
  const out = [];
  for (let r = 2; r * r <= n; r++) {
    if (n % r) continue;
    out.push(r);
    while (!(n % r)) n /= r;
  }
  if (n > 1) out.push(n);
  return out;
}

// Return t, y, and the two cubic ray coordinates of a norm-q generator.
function probeValues(d, q) {
  const T = d === 8 ? 0 : 1;
  const n = d === 8 ? 2 : (1 + d) / 4;
  const lim = Math.ceil(2 * Math.sqrt(q));
  for (let y = 1; d * y * y <= 4 * q; y++) {
    for (let x = -lim; x <= lim; x++) {
      if (x * x + T * x * y + n * y * y !== q) continue;
      const c2 = d === 7 || d === 8 || y % 2 === 0 ? 0
                : mod(x, 2) === 0 ? 1 : 2;
      let u = x, v = y;
      for (let j = 0; j < 3; j++) {
        [u, v] = [mod(u*u - n*v*v, 9), mod(2*u*v + T*v*v, 9)];
      }
      if (mod(u, 3) !== 1 || mod(v, 3) !== 0) throw Error("unit");
      return {q, t: 2*x + T*y, y, c2, c3: v/3};
    }
  }
  throw Error("no split generator");
}

function rows(d) {
  const cubic = [[0,0], [0,1]];
  if (d !== 7 && d !== 8) cubic.push([1,0], [1,1], [1,2]);
  const fs = [1,2,3,6];
  if (d !== 8) fs.push(d,2*d,3*d,6*d);
  const qs = probes[d].map(q => probeValues(d, q));
  const remaining = [];
  let count = 0;
  for (const [i,j] of cubic) for (const f of fs) {
    if (!i && !j && f === 1) continue;
    const df = f % 4 === 1 ? f : 4*f;
    if ((i && df % 2 === 0) || (j && df % 3 === 0)) continue;
    if ((d === 8 || d === 11) && j) continue;
    count++;
    let candidates = null, active = [];
    for (const {q,t,y,c2,c3} of qs) {
      const C = mod(i*c2 + j*c3, 3) !== 0;
      const V = legendre(f, q) === -1;
      if (!C && !V) continue;
      // If the actual prime q is a pole in this split field, p divides q-1.
      const divisors = new Set(primeFactors(q-1));
      for (let a = 0; a*a <= 4*q; a++) {
        const values = C && V ? [a**4 -(t*t+2*q)*a*a +(t*t-q)**2]
                     : C ? [a*a+t*a+t*t-3*q, a*a-t*a+t*t-3*q]
                     : [a*a - d*y*y];
        for (const h of values) for (const p of primeFactors(h)) divisors.add(p);
      }
      active.push(q);
      candidates = [...divisors].filter(p => p>37 && legendre(-d,p)===-1
        && (!(i || j) || p%3===2) && (f===1 || p%4===3)
        && (candidates===null || candidates.includes(p))).sort((a,b)=>a-b);
      if (!candidates.length) break;
    }
    if (candidates===null) throw Error("no nontrivial probe");
    for (const p of candidates) remaining.push([i,j,f,p,active[0]]);
  }
  return {d,count,remaining};
}
for (const d of [7,8,11,19,43,67,163]) console.log(rows(d));
```

For $d=7,8,11,19,43,67,163$ in that order the numbers of nontrivial character rows examined are $11,3,9,15,15,15,15$. The first five sets of surviving rows are empty. For $d=67$ the sole output is $(i,j,f,p,q)=(1,2,1,41,29)$. For $d=163$ the output is $\beta=1$, $p=127$, and $(f,q)=(2,43),(3,41),(6,41),(163,43),(326,47),(489,41),(978,41)$.

The $41$ candidate can be removed by retaining a single **oriented** cubic character across two probes. Take $q=29,37$, both split, each smaller than $2p-1$, so neither is a pole. Take the generators $-4+\omega,-5+\omega$ respectively (norms $29,37$, with $\omega=(1+\sqrt{-67})/2$). Their $(t,y,c_2+2c_3)$ data are $(-7,1,1)$ and $(-9,1,2)$, where the last entries are modulo three. On the fixed CM embedding, evaluation of $\psi$ at a prime generated by $\pi$ is $\pi$ up to sign, or its conjugate in the globally conjugated type. Indeed its infinity type is $(1,0)$ or $(0,1)$ and its finite correction on principal generators is a global unit of $k$. Simultaneously conjugating the type only interchanges the following two choices of $\delta$. The character $\beta$ is evaluated using the same cubic root throughout, and since $\theta=1$, $\nu/\beta=\nu^{-3}$ is a sign. Therefore there must be one choice $\delta=\pm18$, the two square roots of $3d=201\bmod41$, such that
$$
       a_q=\pm(-t+\delta y s_q)/2\bmod41,\qquad
       s_{29}=1,\quad s_{37}=-1.
$$
For $\delta=-18$ the centered residue at $29$ is $\pm15$, outside the Hasse interval. For $\delta=18$ the centered residue at $37$ is $\pm16$, again outside. This removes the entire $41$ row without a separate choice of orientation at each prime. In particular the first alternative holds in six of the seven fields at all actual $p>37$.

For $d=163$, $\xi=\nu^3$ has order four and $\xi^2=\theta$. Complex conjugation inverts $\xi$. The actual Galois extension defined by its kernel over $k$, normal over $\mathbf Q$, maps onto the dihedral group $\langle r,s:r^4=s^2=1,srs=r^{-1}\rangle$, with complex conjugation a reflection $s$. Set $x=\chi_f$, $y=\chi_{-163}$ in additive notation. The quotient coordinates of a lift are $x,y$ because $x(c)=0$ and its restriction to $G_k$ is $\xi^2$. Taking lifts $r^x s^y$ of these two coordinates gives the central exponent $x(g)x(h)+y(g)x(h)$, by multiplication modulo four. As the actual lift exists, its obstruction in the two-torsion of the rational Brauer group vanishes. In Hilbert symbols this is
$$
         (f,f)+(-163,f)=(f,163)=0.
$$
At $163$ the odd Hilbert formula requires $\left(\frac{f}{163}\right)=1$ if $163\nmid f$. If $f=163g$, it requires $\left(\frac{-g}{163}\right)=1$. As $(-1/163)=(2/163)=(3/163)=-1$, only $6,326,489$ remain.

Let $N$ be the gcd of the true pole orders, with $v_pN=+\infty$ for integral $J$. Put $W^+=p^{\min(2h,v_p N)}$. By [the doubled-character theorem](../results/R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), the actual diagonal character at $W^+$ on $G_k$ gives the trace (sum with its conjugate) and the norm of the original representation. Its twelfth power is unramified outside $p$, including at the true poles since $W^+\mid -v_qJ$, and on inertia at $p$ it is the corresponding twelfth Lubin–Tate power. The reference has the same twelfth powers on inertia everywhere. The ratio of their powers is globally trivial by $h(k)=1$. Thus the finite angle at $W^+$ is the unique twelfth root lifting its reduction already used. This argument applies also when $W^+>W$ although the full image has only been assumed to normalize a Cartan at $W$.

For the three remaining $163$ characters, use the first active probe from the table, namely $q=41,47,41$ for $f=6,326,489$, respectively. It cannot be a pole as $q<2p-1$. At this $q$, $W^+\mid a^2-163y^2$, nonzero and of absolute value at most $4q<127^2$. Hence $h=1$ and $v_{127}N=1$. In particular the case of no poles is impossible for the second alternative, as is the case where all pole orders are divisible by $127^2$. For integral $J$ the first alternative is also impossible by the unmarked exact comparison.

## 4. A split probe at thirty-seven for a varying original curve

Here is a separate application with no restrictions on $U,V$. Suppose $v_2J=0$, every odd prime of positive odd valuation in $J-1728$ belongs to $\{7\}$ (including the place three in this assertion), and $v_{37}J>0$. Then **every** $p>37$ has surjective image for the original non-CM curve. Indeed [R1318, §4](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) puts all odd ramified primes of any true quotient field among just those odd positive odd valuations. Every possible pole of $J$ gives unramified quotient, so no support condition on denominator primes is needed. By [R20, §5](../results/R20-exact-quotient-field-and-small-unit-tests.md) the dyadic unit forces two to split in the imaginary field. Its only possible fundamental discriminant is therefore $-7$.

At $37$ the ordinary $j=0$ reduction on a degree-one good fibre has Frobenius $\pi_E$ of norm $37$ in $\mathbf Z[\zeta_3]$. The geometric endomorphism ring contains this whole order since the fibre has an order-three automorphism. Its Frobenius trace is one of $\pm1,\pm10,\pm11$: the equation $4\cdot37=t^2+3y^2$ gives exactly these for a norm-$37$ generator. A unit multiple or conjugate of $\pi_E$ has a trace in the same list. In $k$ the norm-$37$ generator can be chosen as $3+2\sqrt{-7}$, of trace $6$ and difference with its conjugate $4\sqrt{-7}$. The original $\lambda$ at this good lift is a root of the Frobenius polynomial of $E$ modulo $p$, thus is a reduction of $\pi_E$ or $\bar\pi_E$ after identifying the geometric roots. Its ratio to the reference root is a twelfth root, and the reference is the reduction of $\pm(3\pm2\sqrt{-7})$. Lift the sixth-root part of the ratio in the geometric Eisenstein order, changing $\pi_E$ by an actual unit. The remaining ratio is $1$ or a fourth root of square $-1$, up to sign. To take both conjugate eigenvalues here, use the determinant $37$ on both curves: the complementary root is $37$ divided by the chosen root, even in the case of a repeated residual eigenvalue. The resulting geometric trace $a$ must satisfy $a=\pm6\bmod p$ or $a^2=112\bmod p$. In the first case the nonzero difference has absolute value at most $17$. In the second, the only differences are $-111,-12,9$, also with no factor above $37$. This contradicts the existence of any exceptional prime.

For instance $J=1728-7[3(1+222t)]^2$ is an infinite integral family, with all but finitely many members non-CM. Its values have $v_2J=0$, $v_3J=2$, and $37\mid J$ because $3(1+222t)=3\bmod37$. The only odd prime of positive odd valuation in $J-1728$ is $7$. These values all fall outside the negative-seven norm application of R1318 §4, which requires $7\nmid\operatorname{num}(J-1728)$. The dyadic tables of [R2102](../results/R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) and the ordinary local sign and inertia statements of R1318 are used as previous results. The step at $37$ compares the true split CM angle, so it also applies when the positive $37$-contact has valuation divisible by three. The preceding class-number-one result is independent of this example and its support restrictions.


## 核验记录与边界

root 重算七组非平凡角色行数 $11,3,9,15,15,15,15$ 与全部剩余行；$67$ 行在 $41$ 处的共同有号平方根为 $\pm18$。取 $-18$ 时 $q=29$ 的中心余数为 $\pm15$，取 $18$ 时 $q=37$ 的中心余数为 $\pm16$，分别超出实际 Hasse 区间。这里两处不能各自重新选择三次根取向。$163$ 行的真实二面体提升给 Brauer 类 $(f,163)=0$，只留下 $f=6,326,489$；加深模数的迹与范数直接来自原对角角色，未假设原表示在该模数仍位于 Cartan 正规化子。因非零实际迹平方差严格小于 $127^2$，确需某个真极点的阶数具有恰一次 $127$，不能由无穷估值的整 $J$ 代替。分裂处 $37$ 的单独应用保留任意正接触阶，不需要 $3\nmid v_{37}J$。本结论允许 $127$ 的必要余项以及第一分支的任大极点最大公约数，未完成全体原曲线的绝对异常素数界。
