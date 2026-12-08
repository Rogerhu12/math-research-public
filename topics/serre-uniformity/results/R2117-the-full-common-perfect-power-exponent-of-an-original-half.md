# The common perfect-power exponent in the original half-point comparison

**状态：已证明。** R2117补充，Astra-serre-272e3495-20261206，2026-12-08 UTC。这里只给原有理half的必要条件，未强制一般原曲线存在half，也未完成绝对Serre一致性。

Let $p>37$ be an original exceptional prime in the negative-square case $K=k=\mathbf Q(\sqrt{-3})$. Write $u=a^{2p}$, $v=b^{2p}$ with distinct positive coprime $a,b$ prime to six. Set $S=u^2-v^2$. Assume $P_-=(-S,2uS)$ has a rational half on
$$
 C:\quad y^2=x^3-3S^2x+2(u^2+v^2)S^2 .
$$
For $P_+=(S,2vS)$ exchange $a,b$. The [fixed level and endpoint computations](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md) give coprime $X,Y>1$ of product $b$, an integer $z$ prime to $6b$, $j=1$ or $5$, and
$$
 3^jX^{4p}-Y^{4p}=2z^2,\qquad e=(z/3),\qquad
 E:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x,\quad E_*:y^2=x^3+4x^2+6x .
$$
Put
$$
 m=\gcd_{q\mid b}v_q(b),\qquad D=\prod_{\ell\ge7\ {\rm prime}}\ell^{v_\ell(pm)} .
$$
Then there is a linear $G_{\mathbf Q}$-isomorphism
$$
                E[D]\simeq E_*^{(e)}[D],\qquad (D,b)=1 .       \tag{1}
$$
All sign choices in the following tests come from the same equation. Write $t_q=a_q(E_*)$. Then $D$ divides each positive integer
$$
 q+1-(ez/q)t_q\quad(q\mid X),\qquad q+1-(-2ez/q)t_q\quad(q\mid Y).
 \tag{2}
$$
In particular each $q\mid b$ satisfies $q\ge(\sqrt{2D}-1)^2$. On the opposite endpoint put $B:y^2=x^3+8x^2-2x$. For $q\mid a$ the sign $\varepsilon_q$ of the actual local twist from $B$ or its two-isogenous quotient to $E$ gives
$$
    4D\mid (e/q)t_q-\varepsilon_q a_q(B),\qquad
        q<D^2\ \Longrightarrow\ t_q^2=a_q(B)^2 .                \tag{3}
$$
This includes $q\mid a$ dividing $D$. The same known five-isogeny on $E_*$ requires $a_q(B)^2-4q$ to be a square or zero modulo five at every such $q<D^2$.

### The hypotheses at each residue characteristic

Fix $\ell^s\Vert D$. The Frey equation has minimal discriminant $-2^9 3^{2j}X^{8p}Y^{4p}$ and conductor $768\operatorname{rad}(b)$; these formulas, proved at both small primes in the fixed-level calculation, use $j\in\{1,5\}$ and $(z,6b)=1$. Thus $M=\operatorname{rad}(b)$ is squarefree and prime to $N_0=768$, and $\ell^2\nmid N_0M$. At each $q\mid M$ the multiplicative discriminant exponent is divisible by $\ell^s$. At two and three the exponents $9$ and $2j$ are prime to $\ell$.

We first prove irreducibility at every residue characteristic used, without invoking an additional isogeny classification. The already proved comparison at the original exceptional prime $p>37$ is $E[p]\simeq E_*^{(e)}[p]$ for this same equation. Every prime of $b$ is at least $2p-1>73$, so $5,7,11$ are good. Hasse and $4\sqrt{11}<37$ imply exact integral trace equality at these primes; in particular the squared traces are $4,4,0$. Thus a characteristic polynomial of the original $E$ has discriminant $-16$ at $5$, $-24$ at $7$, and $-44$ at $11$.

For $\ell=7,11,19,23,31$, use the nonsquare $-16\bmod\ell$; for $\ell=13,17,37$, use $-24\bmod\ell$; for $\ell=29$, use $-44\bmod\ell$. In every case the testing prime differs from $\ell$, and a rational invariant line would make this characteristic polynomial split. Appendix B gives all nine exact Legendre calculations. For $\ell>37$, the Frey curve has a rational two-isogeny and is non-CM (it has a genuine multiplicative pole since $b>1$). Lemos's Theorem 1.1 therefore makes its mod-$\ell$ representation surjective.

All these residual representations are strongly irreducible in the sense required by Dahmen–Yazdani. The true multiplicative inertia at three has a transvection because $\ell\nmid2j$. Irreducibility and the conjugates of this transvection give $\mathrm{SL}_2(\mathbf F_\ell)$ in the image. This perfect subgroup remains in the image of the index-two subgroup defining strong irreducibility. Alternatively the semistable criterion recalled immediately before their Theorem 2 applies.

References: Pedro Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Transactions of the AMS 371 (2019), Theorem 1.1 ([author version](https://arxiv.org/pdf/1702.01985)); Sander Dahmen and Soroosh Yazdani, *Level lowering modulo prime powers and twisted Fermat equations*, §2, Definition 1, Theorem 2 and Remarks 3–4 ([author version](https://arxiv.org/pdf/1009.0284#page=3)).

When $\ell\mid b$, the input has multiplicative reduction at its own residue characteristic. After its unramified splitting twist, the Tate parameter has valuation divisible by $\ell^s$. Its Kummer class is represented by a unit after dividing by an $\ell^s$-th power of a uniformizer. The resulting extension of $\mathbf Z/\ell^s$ by $\mu_{\ell^s}$ extends as a finite flat group scheme over the integer ring: the Kummer torsors in the components are given by the $\ell^s$-th roots of consecutive powers of this unit, with the Tate multiplication. The unramified quadratic twist descends this construction. Theorem 2 permits $\ell\Vert N_0M$. When $\ell\nmid b$ the curve already has good reduction at $\ell$.

Residual level lowering gives a system at level $768$. The fixed norm-five Brandt computation, including the removal of old systems, leaves the nonrational characteristic polynomial $(T^2-8)^2(T^2-12)^2$. At $T=-2$ this is a power of two. The eight rational systems have traces in $\{0,2,-2\}$, and the only two with trace $-2$ are $E_*$ and $E_*^{(-1)}$. Directly $a_5(E)=-2$, and all the characteristics under consideration are different from five. At three the splitting sign of the node of $E$ is $(z/3)$; its inertia fixed line and that of either candidate are unique, because their multiplicative discriminant valuations are prime to $\ell$. Arithmetic Frobenius on that line has eigenvalue three times the splitting sign. Thus exactly $E_*^{(e)}$ remains. It is a rational coefficient system, with a single unramified coefficient prime above $\ell$. Theorem 2 now identifies the two full level-$\ell^s$ representations. On isogenous representatives the integral lattices give the same module: absolute residual irreducibility forces stable lattices in the common rational representation to be homothetic. Applying the Chinese remainder theorem proves the isomorphism in (1). [Fixed $768$ integral certificate and its input](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md)

### The residue characteristics on the two endpoints

Suppose $q=\ell\mid b$ divided $D$. Good supersingular reduction of $E_*^{(e)}$ would give two fundamental characters of level two on tame inertia, contradicting the two level-one characters $1,\chi_\ell$ of the Tate module modulo $\ell$. In the ordinary case its unramified quotient has Frobenius equal modulo $\ell$ to its good trace. On the Tate curve this quotient has Frobenius equal to the splitting sign. These quotients are intrinsic, since their inertia character differs from the cyclotomic character. Thus $\ell$ divides the difference of the good trace and $1$ or $-1$. The good trace is even by the rational two-point and has absolute value at most $2\sqrt{\ell}<\ell-1$ for $\ell\ge7$. This is impossible. This proves the coprimality in (1).

At $q\mid X$ the two tangents of the node have slopes $\pm\sqrt{4z}$. At $q\mid Y$ use the two-isogenous quotient $y^2=x^3-8zx^2-8Y^{4p}x$, with two tangents of slopes $\pm\sqrt{-8z}$. These are good tests of multiplicative splitting since $q\nmid 6z$. The local Frobenius trace modulo $D$ on the Tate representation is its splitting sign times $1+q$; the good reference has trace $(e/q)t_q$. This gives (2). Those integers are orders of good curves over $\mathbf F_q$ with rational two-points, hence positive and divisible by $2D$; Hasse gives the bound.

At $q\mid a$, the explicit comparison in Appendix A below identifies the reduction of $E$ with a quadratic twist of $B$ or $B':y^2=x^3-16x^2+72x$. The sign $\varepsilon_q$ is the Legendre symbol of the ratio of the two $x^2$-coefficients after choosing the matching value of $a_2^2/a_4$. It is computed once for this $q$. For each $\ell^s\Vert D$ with $\ell\ne q$, the two good integral traces are congruent by (1). If $\ell=q$, the two good curves have matching reduction type, since ordinary and supersingular residual inertia are distinct at $q\ge7$. The supersingular traces over $\mathbf F_q$ are both zero. In the ordinary case their maximal inertia-trivial quotients on level $q^s$ have the same unit-root Frobenius $\alpha\bmod q^s$. The cyclotomic line has a nontrivial tame inertia character already modulo $q$, which makes this quotient intrinsic at all levels. The formula for the good trace $\alpha+q/\alpha$ gives its congruence modulo $q^s$ as well.

Finally $(3/q)=1$ at these primes. In the rational two-isogeny pairs $(E_*,E_*')$ and $(B,B')$, the nontrivial two-point fields are respectively $(\sqrt{-2},\sqrt6)$ and $(\sqrt2,\sqrt{-2})$. Thus either both pairs contain a curve with full rational two-torsion or neither does. The common order in a two-isogeny pair is a multiple of four exactly in the first case, by mapping a rational point of order four to a point outside the dual kernel when required. Both traces are consequently even with the same residue modulo four, including after either sign change. This proves the divisibility by $4D$ in (3). Hasse bounds the difference by $4\sqrt q$.

The exponent $D$ records the common multiplicities in the given denominator. The argument gives a restriction on the two actual pole blocks even if only the first exceptional level at $p$ was supplied. The exponents at two, three and five are outside the definition of $D$.

### Simultaneous fourth-power lower bounds with the full exponent

For $\epsilon>0$ and all the same original inputs one has
$$
 \operatorname{sf}(X),\operatorname{sf}(Y)\gg_\epsilon D^{4-\epsilon},
 \qquad \operatorname{sf}(b)\gg_\epsilon D^{8-\epsilon}.              \tag{4}
$$
The constants may be ineffective. This allows $p$ to stay fixed while the common exponent varies.

Here are the modifications required in the fourth-power support proof of [R2117](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md). Use its two actual curves $A=E,E'$ with the corresponding fixed twists $A_0$, the two quadratic fields $J,J'$ and $s=\operatorname{sf}(Y),\operatorname{sf}(X)$ respectively. Write $\eta$ for the nontrivial additive character of $J'$ restricted to $G_J$. On $G_J$ the difference between the fixed part of the trace modulo sixteen and the reference trace, divided by eight, is a quadratic polynomial in finitely many fixed quadratic characters. If this polynomial does not vanish on $\ker\eta$, a prime of bounded size detects the discrepancy. There are only finitely many comparison frames. By (2) all primes of bad reduction outside six tend uniformly to infinity with $D$. At each fixed detecting prime the integral reference trace equals the actual one for $D$ sufficiently large, by (1) and Hasse. If the detecting prime itself divides $D$, use good ordinary or supersingular comparison as in (3). Thus on $G_J$ the trace difference has the same form $8\eta(\beta+e_s)\bmod16$ with $\beta$ one of finitely many fixed quadratic characters, for sufficiently large $D$.

The possibility of bounded $s$ as $D\to\infty$ is excluded independently. For fixed $s$ the correction restores an eight-division representation unramified outside $6s$, in a group of fixed order. Hermite gives finitely many such fields; all possible original eight-division fields for this $s$ lie in a fixed compositum. Over it a full marking gives a point of the genus-five curve $X(8)$. Faltings gives finitely many noncuspidal $j(A)$. For any given resulting $j(A)$, a prime of $b$ is a genuine multiplicative pole with positive valuation of its minimal discriminant divisible by $D$, since the two-isogeny only doubles or halves the two displayed exponents of the poles. Hence $D$ is bounded. Equivalently one can recover the finite possibilities for the primitive ratio from the rational map in $j$. This deals in particular with $s=1$.

In the remaining case use the product comparison over $J$ of the fixed-level note, with finite conductors of the two varying quadratic characters comparable to $s^2$. Delete the primes of $6s$ on both sides. It is unnecessary to delete any primes of $D$: at a prime where the target characters disagree, of rational norm $q$, good reduction gives an integral trace difference congruent to $8\bmod16$ and divisible by $D$ even for $q\mid D$ (the argument with ordinary unit roots and supersingular traces applies to the two good original and reference models). Thus $q\ge4D^2$. The derivation of the Burgess estimates on the fixed imaginary and real quadratic ideal lattices and the Brauer–Siegel lower bound are unchanged when the optional two prime ideals above $p$ are retained.

For the bad primes use the *same full exponent* in (2). For $q\le L$, (2) and Hasse give a positive integer $k$ with $|q+1-kD|\le2\sqrt q$. This is equivalent to
$$
                 (\sqrt{kD}-1)^2\le q\le(\sqrt{kD}+1)^2 .
$$
The interval contains $O(1+\sqrt{kD})$ integers, whose reciprocals are $O(1/(kD))$ for sufficiently large $D$. If $L<D/4$ no interval contributes for large $D$. Otherwise $k\ll L/D$, and
$$
           \sum_{\substack{q\mid b\\q\le L}}\frac1q\ll\frac{\sqrt L}D.
                                                                     \tag{5}
$$
Use $L=s^{1/2+3\delta}$ in the two-factor ideal-coefficient sums, with $\delta>0$ small. In the hypothetical range $s\le D^{4-\epsilon_0}$ choose $\delta$ so $L\le D^{2-\epsilon_1}$ with fixed $\epsilon_1>0$. The total contribution to the difference from all bad primes is $O_\sigma(L^{1+\sigma}\sqrt L/D)$ for arbitrarily small $\sigma>0$, using the divisor bound and the count of multiples of an ideal in a fixed quadratic field. It saves a fixed power of $D$. The short varying-variable sums and the fixed ideal lattice errors save a fixed power of $s$. The positive sum has its main term $\gg_\sigma Ls^{-\sigma}$, whereas the comparison has no main term. Taking $\sigma$ small gives a contradiction as $s$ tends to infinity. The two factors have disjoint support, giving (4) after relabeling $\epsilon$.


## Appendix A. The fixed curve at the other original endpoint

To justify the actual opposite-endpoint local model used in (3), put $x_0=X([N]G)$ on $y^2=x^3+3x$ in the unscaled coordinates. In the coprime chord parameters $c,d$ of the [opposite-endpoint calculation](../notes/2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md), a prime $q\mid a$ has $d$ a unit, $(c/d)^2=3$ modulo $q$. Its abscissa is
$$
 x_0=\frac{(c^2+4cd+d^2)^2}
 {(c^2+2cd+3d^2)(c^2-2cd-5d^2)}
       \equiv-\frac4{c/d}\pmod q ,
$$
so $x_0^2=16/3$. The [fixed-point factorization, (3)–(4)](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) on the model scaled by $(9,27)$ writes $9x_0=A^2/B_N^{*2}$, $C_0^2=A^4+243B_N^{*4}$, $z=A/3^\nu$, and $3^jX^{4p}=(C_0+A^2)/3^{2\nu}$. Hence with $t=C_0/A^2$ the coefficient ratio on the Frey equation is
$$
             t^2=1+3/x_0^2,\qquad a_2(E)^2/a_4(E)=8/(1+t).
$$
At $q\mid a$ this gives $t=\pm5/4$ and ratio $32/9$ or $-32$. These are the two ratios on the rational quotient $B':y^2=x^3-16x^2+72x$ and $B$, respectively. All relevant coefficients are units since $q\ge2p-1>73$. Matching $a_2$ by a quadratic twist matches $a_4$ as well. The curves $B,B'$ are two-isogenous, so the local curve has trace $\pm s_q$. After this twist and possible isogeny, its entire unramified $p$-torsion Frobenius is identified; squaring the traces gives (5)'s congruence.

For the stronger small-prime conclusion observe that $(3/q)=1$. The pairs of full-two-torsion fields of $E_*,E_*'$ and $B,B'$ are respectively $(\sqrt{-2},\sqrt6)$ and $(\sqrt2,\sqrt{-2})$, so existence of a split field in the pair is the same at this $q$. For curves related by a degree-two isogeny over an odd finite field, with rational two-kernel, their common group order is a multiple of four exactly when one curve has full rational two-torsion. Indeed if the source has just one nonzero two-point but its group order is divisible by four, a rational point of order four maps to a two-point outside the dual kernel (composing back gives its nonzero double). Thus $t_q,s_q$ have the same residue modulo four and are even. Both choices of the trace sign give this same residue. Their actual difference for the congruent sign is a multiple of $4p$. Hasse proves the equality if $q<p^2$. The five-isogeny on $E_*$ makes its discriminant $t_q^2-4q$ a square modulo five, including zero, proving the indicated exclusion.



The argument before (3) above upgrades this same comparison to $D$, including any $q\mid D$: it uses the intrinsic ordinary unit-root quotient, or the two supersingular traces zero. The parity argument is independent of $p$, so the divisibility becomes $4D$ with the same locally determined sign. No auxiliary sign is chosen separately for different prime divisors of $D$.

## Appendix B. The nine small residue characteristics

The following exact JavaScript was executed by the root session. It computes the three actual fixed traces, then tests a nonsquare characteristic discriminant for each prime $7\le\ell\le37$. The code is a fixed finite auxiliary certificate, not an original-prime scan.

~~~javascript
function DSmallIrreducibilityCertificate(){function chi(a,p){a=(a%p+p)%p;if(!a)return 0;let r=1,n=(p-1)/2;while(n){if(n&1)r=r*a%p;a=a*a%p;n=Math.floor(n/2);}return r===1?1:-1;}function t(q){let s=0;for(let x=0;x<q;x++)s-=chi(x*x*x+4*x*x+6*x,q);return s;}const traces=[5,7,11].map(q=>[q,t(q)]);const qs={7:5,11:5,13:7,17:7,19:5,23:5,29:11,31:5,37:7};const rows=Object.entries(qs).map(([l,q])=>{l=Number(l);const aq=t(q),disc=aq*aq-4*q;if(l===q||chi(disc,l)!==-1)throw Error("irreducibility");return[l,q,aq,disc,-1];});if(JSON.stringify(traces)!=="[[5,-2],[7,-2],[11,0]]")throw Error("traces");return{traces,columns:["ell","q","a_q(E_*)","discriminant","Legendre symbol"],rows};}
DSmallIrreducibilityCertificate();
~~~

Output:
~~~json
{
  "traces": [
    [
      5,
      -2
    ],
    [
      7,
      -2
    ],
    [
      11,
      0
    ]
  ],
  "columns": [
    "ell",
    "q",
    "a_q(E_*)",
    "discriminant",
    "Legendre symbol"
  ],
  "rows": [
    [
      7,
      5,
      -2,
      -16,
      -1
    ],
    [
      11,
      5,
      -2,
      -16,
      -1
    ],
    [
      13,
      7,
      -2,
      -24,
      -1
    ],
    [
      17,
      7,
      -2,
      -24,
      -1
    ],
    [
      19,
      5,
      -2,
      -16,
      -1
    ],
    [
      23,
      5,
      -2,
      -16,
      -1
    ],
    [
      29,
      11,
      0,
      -44,
      -1
    ],
    [
      31,
      5,
      -2,
      -16,
      -1
    ],
    [
      37,
      7,
      -2,
      -24,
      -1
    ]
  ]
}
~~~

## Appendix C. Why the prime-power theorem applies here

For $\ell^s\Vert D$ the level is $N=N_0M$ with $N_0=768$ and $M=\operatorname{rad}(b)$ squarefree and coprime to $N_0$. The hypotheses of Dahmen–Yazdani, Theorem 2 are verified above: $\ell$ is odd, $\ell^2\nmid N$, all minimal discriminant valuations at $q\mid M$ are divisible by $\ell^s$, those at the two primes of $N_0$ are prime to $\ell$, and the residual representation is strongly irreducible. The residual newform is unique with its coefficient prime and has rational coefficients, so this prime is unramified. Their Remarks 3–4 and the proof of the theorem specifically allow $\ell\Vert N$; a prime dividing the original denominator has not been omitted from the argument.

The local finite-flat construction at such a prime uses the actual Tate unit after removal of the valuation divisible by $\ell^s$. After the comparison is proved, the incompatible ordinary/supersingular inertia and the even Hasse trace force $(D,b)=1$. It would be circular to assume this coprimality before applying the prime-power theorem.

The complete fixed level-$768$ spectrum and the marked-four and trace-sixteen calculations used for (4) are in
[the previously proved R2117 theorem](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md).
The present strengthening changes the original modulus from $p$ to the actual prime-to-$30$ part of $pm$; it is not obtained by simply replacing a symbol in the old estimate. In particular, retaining good primes dividing $D$ requires the unit-root argument, and the bad-prime mass is now the interval bound (5), which depends on the full $D$. The bounded-support case uses the fixed genus-five full-level curve before applying the varying-character estimate.

Full source: [the common perfect-power note](../notes/2026-12-08-the-common-perfect-power-exponent-in-the-original-half-point-comparison.md), commit0db59b5db3b574573139e829cdd6d2993cf70816, blob5158b8b95a3061abb8b7e69294b53d97f7055f96. Appendix A is the actual endpoint calculation in [the extended fixed-five-isogeny note](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md), blob6b20404aefd93582024c9e9782dcb8c81efc0869. Both source proofs were read in full by the root session, together with the prime-power theorem and its stated local hypotheses.

The constants in (4) may be ineffective. The conclusion continues to allow arbitrarily large true support and a fixed original $p$ with unbounded $m$; it has not excluded those inputs.
