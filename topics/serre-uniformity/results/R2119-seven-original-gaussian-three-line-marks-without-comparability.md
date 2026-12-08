# Seven original Gaussian three-line marks of arbitrary relative size

状态：已证明。会话 Astra-serre-272e3495-20261206；2026-12-08。固定支持的七个原异常素数族及其全层结论，不替代 README 中全体曲线的绝对完成标准。

Let $E/\mathbf Q$ be non-CM with $J=j(E)=t^3$, and suppose that its **actual** projective three-division rotation field is $I=\mathbf Q(i)$. Put $M=\mathbf Q(\sqrt{-3})$. Let $c$ be a signed squarefree integer. Suppose
$$
             [J-1728]=[c\,p_1\cdots p_m]\quad\text{in }\mathbf Q^\times/\mathbf Q^{\times2},
 \qquad 1\le m\le7 .
$$
Here the distinct rational primes $p_j>37$ are attained nonsplit-normalizer primes of this same $E$, with $p_j=11\bmod12$. There are absolute constants $C,A$ such that
$$
                 \prod_{j=1}^m p_j\ \le\ C(2+|c|)^A .
$$
The same assertion, with possibly different absolute constants, holds for the product of **all** the attained exceptional prime powers $>37$ of the curve. For fixed $c$ there are only finitely many possible $J$. Rational denominators and unequal sizes of the seven coefficients are allowed. The real quadratic special-value estimate in the sign-prime input is ineffective; an explicit numerical exceptional-prime threshold is not asserted.

We use the [Gaussian three-mark and sign-comparison theorem](../results/R2119-a-common-gaussian-three-mark-and-seven-comparable-original-primes.md), including its weighted six-mark corollary. Its seven-mark result imposed comparability. Below the seven-mark case uses **all nonzero binary sums** of the moving ramification rows; sums whose moving part cancels completely have a separate rule. A Gaussian comparison group is a group of marked coefficients at $I$ whose common Gaussian CM references are the same rational quadratic twist, in the orientation given by that theorem.

## 1. Exact conditions on a normalized limiting solution

The six-mark polynomial bound is available from the weighted six-mark corollary. If the displayed seven-mark bound fails, there is a sequence with $L=\sum\log p_j$ satisfying $L/\log(2+|c|)\to\infty$. Take a subsequence on which the normalized weights $w_j=(\log p_j)/L$ converge, and keep the same notation for the limits. They sum to one. **Every $w_j>0$**: a mark of zero limiting weight can be moved into $c$, with the log of its squarefree representative still $o(L)$, contradicting the six-mark polynomial bound for the remaining marks. In particular no mark divides $6c$ for large indices. The finite equality patterns of the sign fields, comparison groups and ramification bits may be fixed on the subsequence. We need no stabilization of the numerical discriminants.

Group the non-Gaussian marks by their actual field. Let $x_1,\ldots,x_h$ be the sums of weights in these groups, in decreasing order. The group field will be denoted $K_i$, with $K_i\ne I,M$. Indeed the character of every attained field is $+1$ at five by the true four-cycle argument below, whereas $M$ is inert at five. Let $y_1,\ldots,y_g$ be the decreasing sums in the Gaussian comparison groups. Put $H=\sum x_i$, $G=\sum y_j$, so $H+G=1$. Each bit column continues to stand for a single original mark. The row $S_i$ consists of the columns ramified in $K_i$. For a mask $S$ write $|S|_w=\sum_{j\in S}w_j$. All possible odd ramification of $K_i$ outside $3$ is in the positive odd contact divisor $V$ at $1728$, hence in the support of $c\prod p_j$. Each selected coefficient is unramified in its own sign field. Two groups cannot have arrows toward both of one another's groups: choosing the two corresponding individual vertices would give mutually ramified coefficients, forbidden by quadratic reciprocity for $p_i,p_j=3\bmod4$. These are the original signs of [the cross-prime theorem](../results/R2119-all-original-neighbor-characters-on-one-mordell-curve.md).

We record three weight inequalities.
   
1. $|S_i|_w\ge4x_i$. This is [R2086, (2086.2)](../results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md) at the whole field product, with its three-line field $I$ fixed. Valuations of the quadratic discriminant at two and three are bounded, and the omitted log contribution from $c$ is $o(L)$. Fix $\epsilon$, take the limit, and then send $\epsilon$ to zero.
2. For any nonempty index set $A\subset\{1,\ldots,h\}$ put $S=\triangle_{i\in A}S_i$. If $S\ne\varnothing$, then
$$
                     |S|_w\ge4\min_{i\in A} x_i.                    \tag{1}
$$
For $|A|=2$ this inequality holds even when $S=\varnothing$. To prove it let $\delta=\prod_{i\in A}\chi_{K_i}$. If $S\ne\varnothing$ its conductor has a genuinely moving prime outside six and its character is independent of $\chi_I,\chi_M$. If $A$ has two members, $\delta$ is a nontrivial even character and cannot equal $\chi_I\chi_M$: at five the latter is $-1$, while every actual quotient splits. To see this last assertion take any Frobenius lift at five. Its projective action on the original three-lines is a four-cycle (Gaussian rotation, determinant nonsquare), so its trace is nonzero modulo three and it cannot be potentially multiplicative. After totally ramified good reduction retaining the lift its integer trace has absolute value at most $2\sqrt5$. A negative sign at any original coefficient would force divisibility by that coefficient. Taking all lifts also excludes ramification at five. In both independent cases, apply the sign-prime argument in R2086, complete proof II, to $(\delta,\chi_I,\chi_M)$. The two lists of four quadratic characters still have conductor products bounded by a constant times the square of the odd conductor of $\delta$: at each ramified prime $>3$ exactly two entries per list ramify. The trivial constituent occurs once on the positive side. The same Burgess convolution therefore gives a rational $r=5\bmod12$, $\delta(r)=-1$, with $r\ll_\epsilon (2+|\operatorname{disc}\delta|)^{1/2+\epsilon}$. At $r$ any chosen Frobenius lift has a four-cycle on the three-lines and a nonzero integer trace $a$, $3\nmid a$, $|a|\le2\sqrt r$ after totally ramified good reduction. This excludes a true pole or an exceptional coefficient equal to $r$ (potential supersingularity). At least one negative field among $A$ for that lift contributes its entire attained product dividing $a$, even if individual fields ramify at $r$. The discriminant of $\delta$ outside the fixed small primes, the support of $c$, and the bits in $S$ is trivial. This gives (1). For sums of three or more with $S=\varnothing$ the proof below imposes no condition.
3. The Gaussian estimates in the comparison theorem give $y_1\le1/4-\sigma_0$ when $g>0$, and $G\le1/2-2\sigma_0$ (decreasing the absolute $\sigma_0>0$ if necessary). Here $d_2=|\operatorname{disc}\mathbf Q(\sqrt{J-1728})|\ll |c|\prod p_j$. For every two distinct Gaussian comparison groups the rational quadratic difference character has a moving ramification mask $D_{ab}$ such that
$$
                   |D_{ab}|_w\ge4\sqrt{\mathrm e}\min(y_a,y_b).
$$
Moreover $D_{ab}\triangle D_{bc}=D_{ac}$ by multiplication of the actual quadratic difference characters. We allow these masks to use any column, even their own marks. In computations we weaken $4\sqrt{\mathrm e}$ to $659/100$; the strict numerical inequality already follows by truncating the series for $\mathrm e$ at $1/5!$.

## 2. Reduction to three cases with seven individual groups

Write $Q=\sum x_i^2$. Multiplying the individual inequalities by $x_i$, the weighted outgoing incidence on the Gaussian columns is at most $HG$ and internal incidence at most $(H^2-Q)/2$, by the prohibition on double arrows. This bound remains true for groups containing several marks. Therefore
$$
                  9Q\le H^2+2HG,\qquad (9-h)H\le2hG\quad(h>0).       \tag{2}
$$
The Gaussian total bound excludes $h=0$, and (2) with $G<1/2$ excludes $h\le3$. If $g=0$ it excludes $h\le8$; if $g=1$ the strict $G<1/4$ excludes $h\le5$.

The case $h=4$, $g\le2$ requires a short weighted argument to cover repeated groups. Only $g=2$ remains. Then $y_1<1/4$, $y_2\le100/659$, so $.598<H\le8/13$ by (2). Write $\Lambda=Q-H^2/4$. We have
$$
   \Lambda\le H(8-13H)/36<.062^2,\qquad
   x_i\ge H/4-\sqrt{3\Lambda/4}>.095 .
$$
The unused weight in the maximal outgoing incidence is at most
$$
   HG+(H^2-Q)/2-4Q\le H(1-13H/8)<.017 .
$$
If $m_j$ is the number of rows omitting Gaussian column $j$, the unused Gaussian weight alone is at least $.095\sum m_jw_j$. Summing (1) over the six row pairs gives required distance at least $6H-4\sqrt{5\Lambda}>6H-.56$ (sort four numbers and center the coefficients $3,2,1,0$). Internal columns contribute distance at most $4H$, Gaussian columns at most $\sum m_j(4-m_j)w_j\le3\sum m_jw_j$. Thus $6H-.56<4H+3(.017)/(.095)$, impossible for $H>.598$. All decimals here are terminating rationals.

Since the count of groups is at most seven, the remaining pairs $(h,g)$ are $(4,3),(5,2),(6,1)$. Each has seven *individual* groups. Label the first $h$ bits by the $x_i$ in decreasing order, and the last $g$ by decreasing $y_j$.

## 3. An integer certificate for the three remaining configurations

For each $B=1,2,4,\ldots,256$ retain integral lower corners $l=(l_i)$ of boxes $l_i\le B w_i\le l_i+1$. Ordered weights can always follow a chain of ordered such boxes (use the compatible binary expansions within equal-weight ties). A necessary condition is $0\le s=B-\sum l_i\le7$. For $a>b>0$ and a mask $T$ the exact maximum of $b\sum_{j\in T}Bw_j-aBw_i$ in this unit box with the sum constraint, ignoring the order, is
$$
 b\sum_{j\in T} l_j-a l_i+
 \begin{cases}
 b\min(s,|T\setminus\{i\}|),&s<7,\\
 b|T|-a,&s=7 .
 \end{cases}                                                       \tag{3}
$$
Indeed there are $|T\setminus\{i\}|$ positive coefficients, then coefficients zero, then the single negative increment at $i$. Every test below using this maximum is necessary even when different tests attain their maxima at different points of the box.

Choose each non-Gaussian row $S_i$ in turn. Own bits are excluded. For a future row exclude double arrows and impose the two-row distance even for equal masks. In addition, for each $T$ in the binary span of previously chosen rows, if $T\ne S_i$ impose (1) on $T\triangle S_i$ using $x_i$: any prior subset has weights at least $x_i$. The empty prior subset is included. For the Gaussian rows require that one can simultaneously choose masks for $D_{12},D_{13}$ with $D_{23}=D_{12}\triangle D_{13}$ when $g=3$, and just $D_{12}$ when $g=2$. The simple preliminary bound $(659/100)(y_2+2y_3)\le2$ follows because each column contributes to either zero or two pairwise differences. These tests enlarge the true feasible region throughout.

The following complete standalone JavaScript uses integers of magnitude below one million throughout the box and mask tests. Its outputs are the counts of surviving boxes in increasing denominator, starting at one. Exhaustion of all boxes is a contradiction. No elliptic-curve coefficients or rational primes are enumerated.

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
    if (2*G > B || 4*l[h] > B) return false;
    if ((9-h)*H > 2*h*(G+Math.min(s,g))) return false;
    if (g >= 2 && 659*l[h+1] > 100*B) return false;
    if (g === 3 && 659*(l[h+1]+2*l[h+2]) > 200*B) return false;

    const wt = new Int16Array(size);
    for (let m = 1; m < size; ++m)
      wt[m] = wt[m ^ (m & -m)] + l[index[m]];
    function possibleDistance(m, i, a, b) {
      const chosenOther = bits[m] - ((m >> i) & 1);
      const increment = s === n ? b*bits[m]-a : b*Math.min(s, chosenOther);
      return b*wt[m]-a*l[i]+increment >= 0;
    }
    if (g >= 2) {
      const d12 = [];
      for (let m=0; m<size; ++m)
        if (possibleDistance(m,h+1,659,100)) d12.push(m);
      if (!d12.length) return false;
      if (g === 3) {
        let found = false;
        for (let m=0; m<size && !found; ++m) {
          if (!possibleDistance(m,h+2,659,100)) continue;
          found = d12.some(a => possibleDistance(m^a,h+2,659,100));
        }
        if (!found) return false;
      }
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
  [4,3,[1,1,2,21,109,151,125,7,0]],
  [5,2,[1,1,2,24,88,125,135,28,0]],
  [6,1,[1,1,2,14,31,4,0]]
]) {
  const counts=survivingBoxes(h,g);
  if (counts.join() !== expected.join()) throw Error(counts.join());
  console.log(h,g,counts);
}
```

## 4. All attained powers and the possible invariants

For clarity, one can get a polynomial estimate for the *total* level without multiplying an implied constant once per unmarked field. Let $V$ denote the positive odd contact radical at $1728$ outside $6$ and form the compositum $B$ of any finite set of actual sign fields with $I,M$. It is multiquadratic, and every Dirichlet character of $\operatorname{Gal}(B/\mathbf Q)$ has conductor at most $24V$, as every odd ramified prime outside three ramifies only tamely quadratically in this abelian compositum. For each element $g$ restricting to $(+,-)$ on $(I,M)$, the abelian-base case of [Thorner–Zaman, Theorem 1.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf#page=3) gives an unramified rational prime with Frobenius $g$ and $r\ll (2+V)^{C_1}$ for an absolute $C_1$. Here the abelian subgroup is the whole group, the base field is $\mathbf Q$ and the Hecke conductor parameter is the maximum of the single character conductors. In particular the bound is uniform in the number of chosen constituents. The rotation and determinant at $3$ once again give a true nonzero trace bounding the product of the entire attained powers in all the fields negative at this one $g$ by $2\sqrt r$. Every field outside $IM$ is negative for precisely half the elements in this affine coset, since its quadratic character is independent of the two restrictions. Averaging the logarithm of that product therefore bounds the product over *all* those fields by $(2+V)^{C_2}$ up to an absolute constant. The only imaginary subfields of $IM$ are $I,M$; $M$ cannot be attained. The whole Gaussian product, including every unmarked Gaussian prime, is already bounded by a fixed power of $2+d_2$ in the Gaussian comparison theorem. Since $V,d_2\ll (1+|c|)\prod p_j$, the polynomial bound proven above applies to every finite subsample of attained powers and hence to their product.

For fixed $c$ the selected primes and $V$ range over finite sets. Choose one selected $p_0>37$ from finitely many possibilities. A rational quadratic twist makes $E$ semistable outside $6V$: since $J$ is a cube, potentially good inertia at primes outside $6V$ has order dividing two, and the signs at the potentially multiplicative primes can also be killed by a prescribed squarefree twisting factor. Outside $6Vp_0$ any multiplicative pole order is divisible by $p_0$, so the twisted residual $p_0$-representation is unramified. Its degree and ramification set lie in fixed finite ranges, which give only finitely many representations by local finiteness and Hermite–Minkowski. For each representation there are only finitely many choices of the compatible alternating pairing. Their finitely many marked full-level twists of $X(p_0)$ have the same geometric genus as $X(p_0)$, namely $1+(p_0^2-1)(p_0-6)/24>1$. [G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. 73 (1983), 349–366](https://doi.org/10.1007/BF01388432), with the 1984 erratum, gives finiteness of rational points on each such curve and hence of the rational invariants. This latter step is a finiteness assertion, without an effective height bound for those invariants.
