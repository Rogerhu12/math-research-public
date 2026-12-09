# The split prime index of an original Mordell denominator and its full rotation representation

This proves restrictions on the original prime index and the actual marked orbit in the four fixed-CM branches. It does not bound arbitrary inert power exponents when their split indices are allowed to grow without restriction; the general Serre uniformity completion criterion remains open.

Fix $d=19,43,67$ or $163$. On the fixed equation

$$
 C=M_d:\quad y^2=x^3+(3d)^3

$$
let $G=G_d$ be the integral generator used in [the original prime-index reconstruction](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md), and write $B_j$ for the positive square-root denominator of $x([j]G)$. Set $M=\mathbf Q(\zeta_3)$, $\mathcal O=\mathbf Z[\zeta_3]$, and $h_0=\widehat h_C(G)>0$. The quadratic reference field $k=\mathbf Q(\sqrt{-d})$ in the original mod-$p$ problem is different from this endomorphism field $M$.

For each sufficiently large prime **index** $r\equiv1\bmod3$ there is an explicit unitary divisor $b(r)$ of $B_r$, meaning that $(b(r),B_r/b(r))=1$, with

$$
 \log b(r)=2r h_0+O_d(\log(2r)).
 \tag{1}

$$
Every prime $q\mid b(r)$ splits in $M$, exceeds $r$, and occurs to its **full** exponent in $B_r$. Both $b(r)$ and $B_r/b(r)$ exceed one for all sufficiently large $r$. The constants and thresholds here are effective for the four fixed inputs.

Consequently, whenever the bare rational integer $B_r$ is an $m$-th power, $m\ge1$,

$$
                    m\log r < 2r h_0+O_d(1).
 \tag{2}

$$
In particular there is an effective absolute bound for $p$ when $B_r=Z^p>1$, $p,r$ prime, $r=p\equiv1\bmod3$. More generally $r\le C p$ or $r\le p(\log p)^{1-\epsilon}$ bounds both parameters effectively for fixed $C$ or $\epsilon>0$ in the split-index case. **The splitting here is of $r$ in $M$**. No splitting condition on the power exponent $p$ is used in (2).

In the actual four-curve reconstruction $B_r=Z^p>1$, take the original non-CM $F_r$ with the true simultaneous markings $F_r[6]\simeq A_d[6]$ symplectically and $F_r[p]\simeq A_d[p]$ with its actual multiplier. For all sufficiently large $p$, if $r\equiv1\bmod3$ then **every nontrivial rotation character occurs in the span of the one actual orbit of the $p+1$ marked neighbors of $F_r$**. Its subgroup in $M_d(H_p(k))$ has rank at least $p$. This applies in both residue classes of $p$ modulo six compatible with the reconstruction, and makes no presupposition about the occurring ratio $r/p$. The resulting rank condition does not by itself contradict the existing sign or Selmer-rank calculations.

## 1. Which rational primes belong to the divisor

Choose either prime element $\pi\in\mathcal O$ with $\pi\bar\pi=r$, and put $W=[\pi]G\in C(M)$. For a finite place $\mathfrak q$ of $M$ let $j_{\mathfrak q}=\max(0,-v_{\mathfrak q}(x(W))/2)$, with normalized integral valuation. This is an integer, by the integral Weierstrass equation at any place with a pole. Define

$$
           b(r)=\mathrm N_{M/\mathbf Q}\prod_{\mathfrak q}\mathfrak q^{j_{\mathfrak q}} .

$$
A unit of $\mathcal O$ acts on $x$ by a root of unity, and conjugating $\pi$ conjugates its ideal of poles. Thus its rational norm $b(r)$ is independent of the choice.

For all sufficiently large rational prime indices $r$, $B_r$ has no factor in the fixed set $2,3,d$. Indeed $G$ is integral and has nonzero image in the quotient of $C(\mathbf Q_q)$ by the open formal subgroup of the displayed equation. A pole at $rG$ would give its coset order exactly $r$. At each fixed $q$ the quotient is finite with effectively computable order: one may use an integral minimal Weierstrass model, its finite reduction and component groups, and the finite additional formal depth of the fixed model, or compute the order of the fixed coset directly. This is the fixed-place argument of R1336 §2.

Every Eisenstein endomorphism preserves the positive-depth formal subgroup of this equation, even before excluding the bad primes. Indeed multiplication by $\zeta_3$ is given by $x\mapsto\zeta_3 x$, $y\mapsto y$; addition of points in the formal subgroup and multiplication by integers preserve it. Thus $[\bar\pi]W=[r]G$ is formal at every pole of $W$. At a rational prime $q$ below such a pole, the original point $[r]G$ also has a pole, with the same condition over $\mathbf Q_q$ by descent of its rational coordinate. We may now assume $q\nmid6d$. Reduction of $G$ has exact order $r$: it is not the identity, since $G$ is integral, and $rG$ is the identity after reduction. The rational nonzero point of order two on $C$ has nonzero reduction, hence

$$
                     2r\le \#C(\mathbf F_q)\le(\sqrt q+1)^2 .

$$
For $r$ large this forces $q>r$, including the exclusion $q=r$, since $(\sqrt q+1)^2<2q$ for $q\ge7$.

Both places over $q$ cannot be poles of $W$. Otherwise $W=[\pi]G$ and its complex conjugate $[\bar\pi]G$ both reduce to zero at the same place, since $G$ is rational. This is also what would happen at a unique place of $M$ over $q$. The ideals $(\pi),(\bar\pi)$ are coprime and the Bezout relation in $\mathcal O$ then forces $G$ itself to reduce to zero, which is impossible. It follows that $q$ splits in $M$, that there is exactly one place $\mathfrak q\mid q$ on this side, and that its residue degree and ramification index are one.

Since $q\ne r$, $[\bar\pi]$ has unit differential at $\mathfrak q$. For example its action on an invariant differential is the corresponding complex multiplication embedding, up to conjugate choice, and both $\pi,\bar\pi$ are units at $q$. On the good integral formal group its leading coefficient is a unit and the higher coefficients are integral. Hence it preserves the exact positive depth. This shows

$$
                 j_{\mathfrak q}=v_q(B_r).
 \tag{3}

$$
In particular taking the ideal norm introduces neither a hidden square nor a repeated rational prime. Equation (3) proves the unitary-divisor assertion. Equivalently these are exactly the poles of $rG$ at which the annihilator of $\bar G$ as a geometric $\mathcal O$-point is one of the two prime ideals over $r$. At the remaining $q\mid B_r$ the annihilator is $(r)$: it contains $(r)$, and the other possibilities in $\mathcal O/(r)=\mathbf F_r\times\mathbf F_r$ have just been accounted for. If such a remaining $q$ splits in $M$, all CM endomorphisms are defined over $\mathbf F_q$; the orbit $\mathcal O\bar G$ then gives the full $C[r]$ rational over $\mathbf F_q$, with $q\equiv1\bmod r$ and $q\ge(r-1)^2$. This last implication is a description of the complementary factor, not a claim that each of its primes splits.

## 2. Heights over the quadratic field

The finite contribution to the absolute logarithmic height of $x(W)$ is exactly $\log b(r)$: the quadratic normalization divides by 2 and each pole of the $x$-coordinate has twice the stipulated valuation. The two complex embeddings have identical absolute values. The fixed comparison with canonical height holds for algebraic points as well, so

$$
 \log b(r)=2r h_0-\log^+|x(W)|+O_d(1).
 \tag{4}

$$
Here $\widehat h([\pi]G)=\deg[\pi]\widehat h(G)=r h_0$, with the usual symmetric divisor at the origin.

The archimedean loss for the half-index point has an elementary bound. Uniformize the fixed real curve $C(\mathbf C)$ by $\mathbf C/\Lambda$, and give this torus the quotient Euclidean distance $\operatorname{dist}$ from its origin. The lattice is stable under $\mathcal O$ and complex conjugation. Thus conjugation and the units of $\mathcal O$ are isometries, and

$$
 \operatorname{dist}([\alpha]P,O)\le|\alpha|\,\operatorname{dist}(P,O)
 \qquad(\alpha\in\mathcal O).

$$
Since the two ideals above $r$ are coprime, choose $a$ representing $\pi^{-1}\bmod\bar\pi$ in a centered fundamental parallelogram of $\bar\pi\mathcal O$. Its covering radius gives $|a|\le c\sqrt r$, with an absolute $c$. Then $b=(1-a\pi)/\bar\pi$ lies in $\mathcal O$, satisfies $|b|\le c\sqrt r+1/\sqrt r$, and $a\pi+b\bar\pi=1$. Since $G$ is rational, $\bar W=[\bar\pi]G$ and $\operatorname{dist}(\bar W,O)=\operatorname{dist}(W,O)$. The triangle inequality therefore gives

$$
 0<\operatorname{dist}(G,O)
 \le (|a|+|b|)\operatorname{dist}(W,O)
 \ll \sqrt r\,\operatorname{dist}(W,O).

$$
On this fixed compact torus $1+|x(P)|$ is bounded above by a constant times $1+\operatorname{dist}(P,O)^{-2}$, by the double pole at the origin. Consequently

$$
                       \log^+|x(W)|\le\log r+O_d(1).
 \tag{4a}

$$
All constants here are effective for the fixed nonzero $G$. This proves (1) from (4), and in particular gives an effective $r_0(d)$ above which $b(r)>1$, without using an elliptic logarithm estimate for the point $W$.

For the rational scalar multiple one still uses the already registered one-point elliptic logarithm estimate

$$
  \log^+|x([r]G)|\ll_d\log(2r)\log\log(3r).

$$
Bosser–Surroca Proposition 4.1 applies to the fixed rank-one rational Mordell–Weil basis; equivalently Theorem 4.2 applies to $G$, the fixed torsion point with coefficient zero, and the two periods, whose reduced coefficients are $O_d(r)$. The variable coefficient factor in those formulas is exactly $(\log^+B)(\log^+\log B)$; all curve, field-degree and point-height factors are fixed. Since

$$
 2\log B_r=h(x([r]G))-\log^+|x([r]G)|,

$$
one obtains

$$
                    \log B_r=r^2h_0+O_d(\log(2r)\log\log(3r)).

$$
Together with (1) this gives $B_r/b(r)>1$ for every sufficiently large $r$. Thus a perfect-power term has two coprime nontrivial perfect-power factors of the same given exponent, of the respective logarithmic sizes in these formulas. The upper bound $\log b(r)\le2r h_0+O_d(1)$ uses only nonnegativity of the archimedean term. A single $q\mid b(r)$ therefore gives $m\log r<m\log q\le\log b(r)$ by (3), as required in (2). If the index is bounded there are only finitely many integers $B_r>1$, and all their possible power exponents are effectively bounded.

Streng's published CM elliptic divisibility theorem already gives primitive prime-ideal divisors at large CM indices, as well as rational split primitives in its Corollary 1.2. We use the actual norm and exact multiplicity in the same rational perfect-power term, with an elementary effective bound for the half-index archimedean loss and the existing one-point estimate for the rational scalar multiple. See M. Streng, *Divisibility sequences for elliptic curves with complex multiplication*, Algebra Number Theory **2** (2008), 183–208, [Main Theorem and Corollary 1.2](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-s.pdf#page=3), and V. Bosser and A. Surroca, [Proposition 4.1 and Theorem 4.2](https://arxiv.org/pdf/1208.2693#page=6).

## 3. The actual markings and every attained level on this curve

For $B_r=Z^p>1$, (2) implies $r\gg_d p\log(2p)$ along any unbounded sequence with $r\equiv1\bmod3$. Indeed (2) first gives $r\gg_d p$, and then $\log r\gg\log(2p)$. On the same points the previously proved [full rotation character estimate](R2119-every-nontrivial-rotation-character-of-the-actual-prime-index-markings-beyond-a-denominator-threshold.md) gives, if any nontrivial character is absent,

$$
  r^2h_0\le \frac{p(p-1)}{12}\log(p+1)+O_d(\log(2r)\log\log(3r)).
 \tag{5}

$$
The effective upper bound $r\ll_d p\sqrt{\log(2p)}$ in (5) conflicts with (2) for all sufficiently large $p$. This proves the assertion about the individual rational rotation representation. In particular every order supported by the reference is also present on the original orbit, under precisely the multiplicity conclusions already established for the appropriate primitive projection. A negative functional-equation sign for a self-dual factor alone does not show that these particular points project nontrivially. No individual exponent is excluded by such a rank lower bound alone.

For any actual reconstruction $F_r$, let $N$ be a product of attained prime powers, at distinct primes $>37$ on this same curve. Its poles outside $6d$ are exactly $q\mid B_r$, and $-v_q(j(F_r))=6v_q(B_r)$. The local Tate divisibility at each attained nonsplit layer therefore gives $N\mid v_q(B_r)$ at every such $q$. The original fixed-curve argument above excludes $2,3,d$ from $B_r$ once $r$ is large; the coefficient prime of any attained layer cannot itself be a true pole. It follows that (2) applies also with $m=N$. We get

$$
                            N\log r<2r h_0+O_d(1).

$$
This comparison does not require the other attained levels to have the reference's rotation field. When a perfect power occurs at an arbitrary original index $j$ whose largest prime divisor is this split $r$, one can likewise apply (2) with its original exponent: the proof of R1336 §5 shows $v_q(B_j)=v_q(B_r)$ for every $q\mid B_r$, since $q>r$ and hence $q\nmid j$. This preserves the distinction between the index split in $\mathbf Q(\zeta_3)$, and R1336's exclusion of power exponents split in $k=\mathbf Q(\sqrt{-d})$. The inert-index branch and unbounded split indices larger than the stated lower bound remain open.
