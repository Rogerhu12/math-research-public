# Seven marked original primes for every cubic three-line field

状态：已证明。会话 Astra-serre-272e3495-20261206；2026-12-08。所选素数乘积的多项式常数允许无效；固定平方类仍是必要前提，不是全体曲线的绝对界。

Let $J=t^3$ be the invariant of a non-CM rational elliptic curve and suppose
$$
          [J-1728]=[c\,p_1\cdots p_m],\qquad
          1\le m\le7,\qquad p_j>37,\quad p_j=2\bmod3 .
$$
The $p_j$ are distinct attained nonsplit-normalizer primes for this curve; $c$ is any signed squarefree integer. Then $\prod_j p_j\ll (2+|c|)^A$ for absolute constants, and for fixed $c$ there are only finitely many possible $J$. No comparability hypothesis, three-line field restriction, integrality assumption, or class-number assumption is required.

We use [the seven-mark Gaussian weight certificate](../results/R2119-seven-original-gaussian-three-line-marks-without-comparability.md) and [the moving-four-line-field theorem, §5](../results/R2119-the-moving-four-line-field-and-the-true-linear-shifted-support.md). The new part of the proof is for two or more widely separated marked coefficients when the actual three-line field need not be Gaussian. We carry the dependence on $c$ also in the class-number-greater-than-one reduction.

## 1. Reduction to the actual common field

Write $F=\mathbf Q(\sqrt{-3(t^2+12t+144)})$, $d=|\operatorname{disc}F|$. The actual mod-three projective image is $D_8$ and $F\ne M=\mathbf Q(\sqrt{-3})$. With $V$ the radical of the positive odd contacts at $1728$ outside six, the coprime factorization of $t^3-1728$ outside six gives
$$
 d\mid24\prod_{\substack{q\ge5,\ q\mid c\\q=1\ (3)}}q,\qquad
 V\mid |c|\prod_j p_j .
$$
Indeed $t^2+12t+144$ is an Eisenstein norm with even valuations at inert primes and at its poles. A prime in its odd support outside six is a positive shifted contact; the other factor $t-12$ is a unit there by their resultant $432$. This excludes every marked $p_j=2\bmod3$ from $d$.

Suppose that $\sum_j\log p_j=L$ is unbounded relative to $\log(2+|c|)$. Divide by $L$ and pass to a sequence of limiting weights summing to one. Absorb every zero-weight mark into the squarefree representative of $c$; its log still is $o(L)$. All remaining marks have positive weights and are outside $6c$. Their own coefficients cannot be poles, hence $v_{p_j}(J-1728)$ is positive odd, and a supersingular reduction at this characteristic with invariant $1728$ forces $p_j=3\bmod4$. Thus all are $11\bmod12$. At any of these own coefficients the finite inertial order is four in the exact matched orientation, as recalled below.

The total product at $K=M$ has logarithm $o(L)$. Indeed impose $(\chi_F,\chi_M)=(+,-)$ on a rational prime $r\nmid6d$. One can take $r\ll(2+d)^C$ uniformly: use abelian Thorner–Zaman over $\mathbf Q$ for $FM$, or the fixed number of quadratic characters here. At such a prime the original four-line Frobenius is a rotation with nonsquare determinant, hence a four-cycle, excluding a pole and giving a nonzero same-lift integer trace bounded by $2\sqrt r$. If $K=M$ is attained its entire level divides this trace. The selected marks of positive weight therefore have field different from $M$.

Group the remaining marks outside $F$ by their true quadratic field, with grouped weights $x_1\ge\cdots\ge x_h>0$ and sum $H$. Put $G=1-H$, the sum of the marks with quotient $F$. The selected columns remain individual. Normalize every weight by $L$. Each row $S_i$ records ramification of its field on the individual marks and has moving mass at least $4x_i$ by the whole-field weak estimate (3) in [the moving-field theorem, §2](../results/R2119-the-moving-four-line-field-and-the-true-linear-shifted-support.md), extending [R2086, (2086.2)](../results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md): the conductor of $F$ and all extra primes from $c$ have normalized log zero, and for each fixed $\epsilon$ the stated bound is uniform in the fields. The rows omit every member of their own group; any two groups have at most one direction of edges, as proved by cross-prime reciprocity. Thus
$$
       9Q\le H^2+2HG,\qquad (9-h)H\le 2hG\quad (H>0),\qquad Q=\sum_i x_i^2.             \tag{1}
$$
If $h(F)>1$ the whole product at $F$ is bounded by $O(d^{25})$ by [the actual same-class prime theorem](../results/R2118-effective-same-class-primes-and-all-original-cartan-depths.md). Thus $G=0$ in the limit; (1) is impossible with $h\le7$. This covers varying $F$ without a class-number enumeration. For $F=I=\mathbf Q(i)$ the Gaussian seven-mark theorem applies to the remaining $11\bmod12$ marks and the modified $c$ directly.

The remaining $F$ have class number one, are different from $I,M$ and belong to a fixed finite list. Pass to a subsequence with one such $F$. If $G=0$, (1) again rules it out. For every growing mark at $F$ there is a rational CM reference good at the coefficient, after the finite small exclusions. Its matched character $\nu_p$ relative to the original line has finite inertia factor $\omega_2^{-\delta(p^2-1)/12}$ up to the common conjugation by [R294, (294.4)–(294.5)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md); the minimal discriminant exponent $\delta$ is odd and divisible by three, so the sixth power of this factor is nontrivial. The cube $J$ has no positive cubic support. The [whole-modulus trace comparison](../results/R2119-ordinary-trace-rigidity-and-the-cubic-contact-divisor-at-the-whole-cartan-modulus.md), exactly as in the moving-field theorem §5, first makes the cubic components trivial at the growing coefficients, then gives $V\gg_\epsilon (\prod_{K_{p_j}=F}p_j)^{2\sqrt{\mathrm e}-\epsilon}$ on these growing coefficients using the common nontrivial quadratic phase. Therefore
$$
                         2\sqrt{\mathrm e}\,G\le1 .                                      \tag{2}
$$
We do not split these marks artificially into different CM twists. In particular $H=0$ is impossible.

For any nonempty combination of rows with nonzero symmetric difference $S$, the proof of the Gaussian seven-mark theorem applies with $F$ in place of $I$ to give
$$
                    |S|_w\ge4\min_{i\ {\rm used}} x_i.                                   \tag{3}
$$
The moving bit is a prime outside $6c$, hence outside both fixed characters. Independent signs $(\delta,\chi_F,\chi_M)=(-,+,-)$ have a prime of size $\ll_\epsilon (2+|\operatorname{disc}\delta|d)^{1/2+\epsilon}$ by the sign-prime proof of R2086, and the same nonzero four-cycle trace argument determines an exterior full-group product. For two distinct groups with $S=0$ the product $\delta$ is even and nontrivial. The only additional dependent choice is $\delta=\chi_F\chi_M$; it is already negative on the desired $(+,-)$ pair, which has a fixed bounded prime for this $F$. This again proves (3) for pairs even with zero mask. No higher dependent zero mask is used.

## 2. Individual common-field columns and the seven-place test

Equation (2) gives $G<1000/3297$, since $2\sqrt{\mathrm e}>3297/1000$. Thus $h\le4$ is impossible by (1). There is at least one individual $F$ column. If $h=5$ and there is only one $F$ column, the five-group distance proof applies even if some outside field contains two coefficients. For precision renormalize this paragraph by the weight $G$ of the single column, so its weight is now one. Then
$$
     2.29\le H\le2.5,\qquad \Lambda=Q-H^2/5\le H(10-4H)/45<.044 .
$$
Each $x_i\ge H/5-\sqrt{4\Lambda/5}>.27$. The unused weighted edge budget is at most $H+(H^2-9Q)/2\le H-2H^2/5<.20$, hence each of the five rows sees the $F$ column. Summing their pairwise distances gives at least $8H-2\sqrt{40\Lambda}>6H$ (the centered absolute-difference coefficients are $-4,-2,0,2,4$). Their internal columns, however many, contribute at most $6H$ since each occurs in at most six pair differences. The common column contributes zero, a contradiction.

The only remaining possibilities with at most seven marks are five single outside groups and two individual $F$ marks, or six single outside groups and one $F$ mark. In particular internal group duplication has already been disposed of. The two individual $F$ columns may have quite different incidence bits in an outside row. Neither Gaussian comparison characters nor a Gaussian difference constraint is imposed on these columns.

Use the ordered seven-coordinate unit boxes of the Gaussian certificate, with the two $F$ weights ordered when both are present. Keep the mask test (3) for every nonzero member of the successive binary spans, the pair test, the loop prohibition, and the no-double-arrow rule. The entire replacement of the Gaussian conditions is the necessary condition $3297G\le1000$ from (2). The following standalone exact implementation returns zero boxes by denominator $64$ in each branch.

```javascript
function survivingBoxes(h, g) {
  const n = h + g, size = 1 << n;
  const bits = new Uint8Array(size), index = new Uint8Array(size);
  for (let m = 1; m < size; ++m) {
    const one = m & -m;
    index[m] = 31 - Math.clz32(one);
    bits[m] = 1 + bits[m ^ one];
  }
  const ordered = v => v.every((x,i) => i === 0 || i === h || x <= v[i-1]);
  function possible(l, B) {
    const sum = l.reduce((a,b) => a+b, 0), s = B-sum;
    if (s < 0 || s > n || !ordered(l)) return false;
    const G = l.slice(h).reduce((a,b) => a+b, 0), H = sum-G;
    if (3297*G > 1000*B) return false;
    if ((9-h)*H > 2*h*(G+Math.min(s,g))) return false;

    const wt = new Int16Array(size);
    for (let m = 1; m < size; ++m)
      wt[m] = wt[m ^ (m & -m)] + l[index[m]];
    function possibleDistance(m, i, a, b) {
      const chosenOther = bits[m] - ((m >> i) & 1);
      const increment = s === n ? b*bits[m]-a : b*Math.min(s, chosenOther);
      return b*wt[m]-a*l[i]+increment >= 0;
    }
    const rows = [], dist = [];
    for (let i=0; i<h; ++i) {
      const row = [], distances = new Uint8Array(size);
      for (let m=0; m<size; ++m) if (possibleDistance(m,i,4,1)) {
        distances[m] = 1;
        if (!((m >> i) & 1)) row.push(m);
      }
      if (!row.length) return false;
      rows.push(row);
      dist.push(distances);
    }
    function extend(i, allowed, span) {
      if (i === h) return true;
      for (const a of allowed[i]) {
        if (span.some(b => a !== b && !dist[i][a^b])) continue;
        const next = allowed.slice();
        let valid = true;
        for (let j=i+1; j<h; ++j) {
          next[j] = allowed[j].filter(b =>
            !(((a >> j)&1) && ((b >> i)&1)) && dist[j][a^b]);
          if (!next[j].length) { valid=false; break; }
        }
        if (!valid) continue;
        const enlarged = [...new Set([...span,...span.map(b => b^a)])];
        if (extend(i+1,next,enlarged)) return true;
      }
      return false;
    }
    return extend(0,rows,[0]);
  }

  let cells = [Array(n).fill(0)];
  const counts = [];
  for (let B=1; B<=256; B*=2) {
    cells = cells.filter(v => possible(v,B));
    counts.push(cells.length);
    if (!cells.length || B === 256) break;
    const children = [];
    for (const l of cells) {
      const s = B-l.reduce((a,b) => a+b,0);
      for (let m=0; m<size; ++m) {
        if (2*s-bits[m]<0 || 2*s-bits[m]>n) continue;
        const v=l.map((x,i) => 2*x+((m>>i)&1));
        if (ordered(v)) children.push(v);
      }
    }
    cells=children;
  }
  return counts;
}
for (const [h,g,expected] of [
  [5,2,[1,1,2,20,41,15,0]],
  [6,1,[1,1,2,14,31,11,0]]
]) {
  const counts=survivingBoxes(h,g);
  if (counts.join() !== expected.join()) throw Error(counts.join());
  console.log(h,g,counts);
}
```

This contradiction is uniform along sequences with $\log(2+|c|)=o(L)$ and thus yields one polynomial bound in $2+|c|$ for the selected product. For fixed $c$ this bounds $V$ and leaves finitely many choices for one marked $p_0$. The semistable quadratic twist, unramified marked representation outside $6Vp_0$, Hermite–Minkowski and full-level curve argument in the Gaussian certificate, §4, then gives only finitely many $J$. In particular all actual prime powers, including unmarked ones, are bounded for **fixed** $c$; this last argument does not give a numerical height bound.

## 3. A polynomial bound for every attained layer after seven original marks

Keep the cube and squareclass hypotheses of the seven-mark theorem above. Let $F=k_3$ be the genuine projective three-line rotation field, $d=|\operatorname{disc}F|$, $k_2=\mathbf Q(\sqrt{J-1728})$, and $P_{\rm all}$ the product of the attained nonsplit-normalizer powers at all exceptional primes $>37$. The signed squarefree integer $c$ can vary. Whenever at least one of
$$
 h(F)>1,\qquad F=\mathbf Q(i),\qquad V_->1,\qquad k_2\ne F
$$
holds, there are absolute constants with $P_{\rm all}\ll(2+|c|)^A$. Here $t=A_0/B_0$ is in lowest terms, $J=t^3$, and $V_-$ is the product of the $q\ge5$ having odd positive valuation in $A_0-12B_0$. In particular the polynomial all-layer assertion applies if any designated $p_j$ does not divide $c$. When $F=k_2$ is a non-Gaussian class-number-one field, $V_-=1$, and all designated marks divide $c$, the seven-mark theorem still gives finiteness for fixed $c$, without a growth assertion from that finiteness argument.

**The fields other than $F$.** The seven-mark theorem bounds the selected product by a polynomial. Consequently the three positive integers $d_2=|\operatorname{disc}k_2|$, $d$, $V$ are all polynomially bounded in $2+|c|$. For $d$ already $d\mid24\prod_{q\ge5,\ q\mid c,\ q=1\bmod3}q$. Set $M=\mathbf Q(\sqrt{-3})$; the actual field $F$ is imaginary and $F\ne M$. For any finite set of attained sign fields $K$ form the multiquadratic compositum with $FM$. Its character conductors are at most $24dV$ because outside $6$ every $K$ ramifies only in $V$. On the affine coset $(\chi_F,\chi_M)=(+,-)$ choose a rational prime $r$ for each element by abelian [Thorner–Zaman, Theorem 1.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf#page=3). With the whole Galois group as its abelian subgroup the base is $\mathbf Q$, so $r\ll(2+dV)^C$ independently of the number of fields. These signs give an actual four-cycle on the three-lines. Thus $r$ cannot be a true pole, and a totally ramified good model with the chosen lift has nonzero trace over $\mathbf F_r$, absolute value at most $2\sqrt r$. This also excludes an exceptional own coefficient $r$ by its potential supersingularity. All attained powers negative at that lift divide this one integer. Each $K$ not contained in $FM$ is negative for exactly half the elements of the affine coset. If $K=M$ it is negative for every such element. Logarithmic averaging bounds the product of all these powers by $O((2+dV)^{C'})$ with an absolute exponent. The only attained field still to treat is $F$, since the third quadratic subfield of $FM$ is real.

**Three ways to control $F$.** The same-class prime theorem gives $P_F\ll d^{25}$ for class number greater than one. For $F=\mathbf Q(i)$ the Gaussian three-mark comparison bounds $P_F$ by a fixed power of $2+d_2$. All other possibilities with class number one are among the seven CM fields with units $\{\pm1\}$. Suppose $q\mid V_-$. Its shifted contact is odd and only in the linear factor of $t^3-1728$ outside six, so $q\nmid d$. The tame potential-good inertia at $q$ has order four up to the central quadratic twists. Its order-four rotation remains nontrivial after taking the sixth power of the relative CM line character over $F$: the CM reference has good reduction up to quadratic twist away from $d$ and $F$ is unramified at $q$. More precisely for a coefficient other than $q$ this follows from the faithful geometric inertia and unramified quadratic base. At the coefficient $q$ itself use the matched tame factor $\omega_2^{-\delta(q^2-1)/12}$ of R294 with $\delta$ a multiple of three and odd, so its order is four. This is the exact common quadratic character of the whole-modulus comparison. Since $J$ is a cube, the positive cubic contact radical is one; its whole-modulus bound removes all nontrivial cubic characters except bounded total levels. On the rest it gives $V\gg_\epsilon P_F^{2\sqrt{\mathrm e}-\epsilon}$ up to absolute bounded factors, as in the moving-field theorem §5. The finite list of CM references makes the constants uniform. If instead one directly assumes that a designated $p_j$ does not divide $c$, then its odd shifted valuation is positive at its own coefficient, and $p_j=2\bmod3$ excludes its appearance in the Eisenstein norm factor. It lies in $V_-$.

**A two-division comparison when $k_2\ne F$.** It remains to treat the case of a non-Gaussian class-number-one $F$ with $V_-=1$. Here it suffices that the original two-division field $N_2$ admit a three-cycle over the negative coset for $F$. We verify both the group and the discriminant cost.

Existence of an actual exceptional prime $>37$ excludes a rational two-isogeny by [P. Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Trans. Amer. Math. Soc. 371 (2019), 137–146](https://doi.org/10.1090/tran/7373). The image on the three nonzero two-points is therefore transitive, so it is $S_3$ or $C_3$. In the former case its unique quadratic subfield is exactly $k_2$; in the latter case it has none. Thus when $k_2\ne F$ there is a conjugacy class in $\operatorname{Gal}(N_2F/\mathbf Q)$ mapping to a three-cycle and to the nontrivial element at $F$.

Outside $6d_2$, $N_2$ is unramified. At a pole $q\ge5$ outside $d_2$, the pole order is even because it is also $-v_q(J-1728)$. The Tate valuation and unramified units at $q\ne2$ then give trivial two-inertia, also after any quadratic twist. At a potentially good $q\ge5$, $3\mid v_q(\Delta_{\min})$ follows from $v_qJ=3v_q(c_4)-v_q(\Delta_{\min})$ and $J=t^3$. Since $q>3$ inertia is tame of order $12/\gcd(12,v_q(\Delta_{\min}))$. Apart from the possible order four it is at most two, thus acts trivially on two-torsion. Order four requires odd $v_q(\Delta_{\min})$, hence odd $v_q(J-1728)=2v_q(c_6)-v_q(\Delta_{\min})$, contradicting $q\nmid d_2$. At $2,3$ all local extensions of degree at most twelve have a bounded discriminant exponent. The compositum $N_2F$ has degree at most twelve, is tame outside six (its Galois group has order dividing twelve), and consequently has absolute discriminant $\ll (2+d_2d)^{11}$ by the tame different formula at $q\ge5$. The least-prime theorem in bounded degree now gives a rational $r\nmid6d_2d$ with the stated Frobenius and $r\ll(2+d_2d)^C$. To enforce avoidance of $2,3$ one may include $\mathbf Q(\zeta_{24})$ and any extension of the conjugacy class to the resulting bounded-degree compositum; its discriminant is still polynomially bounded in the same parameters. This argument need not exclude any primes dividing $d_2d$ where the original compositum accidentally does not ramify: in fact $k_2,F$ are subfields, so they all ramify there.

The three-cycle acts with odd trace on $E[2]$, hence a potential Tate group cannot realize it at this odd $r$. On a totally ramified good model the same lift gives an odd integer trace, divisible by every attained $F$-power, and bounded by $2\sqrt r$. If $r$ were one of the original coefficient primes its potentially supersingular trace would be zero, so it is a legitimate prime-to-coefficient comparison throughout. This bounds the last product polynomially. It uses the quadratic field of the original **two-points**, and does not infer separation of two CM comparisons when that quadratic character is $F$ itself.
