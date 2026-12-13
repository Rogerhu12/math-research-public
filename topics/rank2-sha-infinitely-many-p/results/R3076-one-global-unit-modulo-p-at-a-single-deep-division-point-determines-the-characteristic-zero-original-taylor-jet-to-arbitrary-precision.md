# R3076 — One global unit modulo $p$ at a single deep division point determines the characteristic-zero original Taylor jet to arbitrary precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-global-unit-modulo-p-at-a-single-deep-division-point-determines-the-characteristic-zero-original-taylor-jet-to-arbitrary-precision.md)。以下保留全部证明正文。

# One global unit modulo $p$ at a single deep division point determines the characteristic-zero original Taylor jet to arbitrary precision

For $E:y^2=x^3+225$ fix a sufficiently large good split $p$, the ordinary place, a formal basis, and the normalizations of the [integral primitive cyclotomic reading](../notes/2026-12-13-one-physical-elliptic-unit-logarithm-generates-the-integral-primitive-cyclotomic-reading-at-every-wild-depth.md). Let $I$ be the completed unramified integer ring, $O_n=I[\zeta_{p^n}]$, $T_n=\iota(\zeta_{p^n}-1)$, and $\gamma=1+p$. The fixed $F_1\in K(E)$ takes global algebraic unit values at all these points.

For every $a\ge1$ and $1\le l\le p-1$, the one residue
$$
                   F_1(T_{a+1})\ \bmod pO_{a+1}                         \tag{1}
$$
determines the original one-sided measure
$$
                          C_p(X)\ \bmod (p^a,X^l).                       \tag{2}
$$
The fixed differential period and ordinary formal basis are part of the normalization of (2); the zero test is invariant under changing a compatible generator and the corresponding formal basis. The modulus in (1) is the rational prime in the ramified integer ring. All the lifts of that residue give the same answer in (2). The construction uses Galois traces of one local logarithm, the integral inverses on the primitive trace-zero lattices, and explicit rational projectors whose low Taylor coefficients are integral.

In particular take $l=4$. If the resulting degree-two or degree-three coefficient is nonzero modulo $p^a$ at some depth, the **entire usual** $\Sha(E/\mathbf Q)[p^\infty]$ is finite. The existence of such an $a$ is equivalent to $\operatorname{ord}_{X=0} C_p(X)\le3$, including when $\operatorname{ord}_X(C_p\bmod p)\ge4$. Indeed the [ordinary main-conjecture comparison and parity](../notes/2026-12-13-one-study-prime-elliptic-unit-logarithm-at-inverse-weight-bounds-the-original-usual-corank-and-gives-the-augmentation-of-every-angular-table.md) give $X^{2+t_p}\mid C_p(X)$, where $t_p$ is the even corank of this usual primary. The construction is for each ordinary study prime; it does not establish the required infinitude of detecting primes.

## Precision gained in relative traces

For $i=1,\ldots,a$, put
$$
  f_i(X)=\Phi_{p^i}(T),\quad T=\gamma(1+X),\quad
  M=\prod_{i=1}^a f_i,\quad L_i=I[[X]]/(f_i).
$$
First take the normalized $\theta$-projection of $\log_p F_1(T_{a+1})$. The fixed coordinate multiple converts this to $e_\theta A(T_{a+1})$ by a $p$-adic unit. This value is known up to $pO_{a+1}$ from (1), since the logarithm carries $1+pO_{a+1}$ into $pO_{a+1}$. The logarithm itself need not be integral.

For $n\ge2$ one has $\operatorname{Tr}_{n/n-1} O_n=pO_{n-1}$. An integral basis over $O_{n-1}$ is $1,\zeta_{p^n},\ldots,\zeta_{p^n}^{p-1}$, and only the first basis element has nonzero trace. By the divisor norm of $A$ with $\pi=\psi(\mathfrak p)$, $t(\pi)=1$, the relative trace of $e_\theta A(T_n)$ is $e_\theta A(\pi T_n)$. The latter argument differs from $T_{n-1}$ by the known unit scalar $\pi/p$ in the chosen formal coordinate. Its inverse acts by an automorphism and preserves precision. Descending from the top gives the undepleted reading at level $i+1$ with absolute precision $p^{1+a-i}O_{i+1}$.

At this level apply $1-p^{-1}\operatorname{Tr}_{i+1/i}$, with the lower field embedded naturally. It preserves the integral lattice by the trace computation and gives the primitive reading. After dividing by the fixed unit scalar, the integral isomorphism of the primitive reading recovers
$$
                  C_p\bmod f_i\quad\text{in }L_i/p^{1+a-i}L_i.          \tag{3}
$$
One may first project an arbitrary logarithm lift to the tame character and use the same trace projection, which lands in the trace kernel exactly. No loss of a power of $p$ occurs when inverting the primitive lattice isomorphism.

## The low coefficients of the rational projectors

In the rational quotient by $M$ define
$$
 D_i=\prod_{j=i+1}^a f_j/p\quad(1\le i\le a),\qquad
 e_1=D_1,\qquad e_i=D_i(1-f_i/p)\quad(2\le i\le a).
$$
At a primitive $p^h$th root substituted for $T$, $D_i$ is one for $h\le i$ and zero for $h>i$. Indeed $f_j$ there is $p$ for $j>h$, and $f_h=0$. Thus $e_i$ projects to just the $i$th component. Consider these as explicit polynomials in $X$ with rational $p$-adic coefficients, before any reduction.

Write $S=I[X]/X^l$. The truncated $f_1/p$ is integral, with unit constant coefficient. To see integrality set $Z=T-1$. In
$$
 \frac{\Phi_p(1+Z)}p
   =\sum_{h=0}^{p-2}\frac{\binom p{h+1}}p Z^h+\frac{Z^{p-1}}p
$$
the last numerator is divisible by $p$ in $S$, since $Z$ has constant term $p$ and $l\le p-1$. For $i\ge2$ instead put $Z=T^{p^{i-1}}-1$. Its constant term has valuation $i$ and all its positive coefficients of degrees $<l$ are divisible by $p^{i-1}$ since these degrees are $<p$. The same identity gives
$$
              f_i/p\in1+p^{i-1}S\quad(i\ge2).
$$
The constant term of every $f_i$ has exact valuation one, by the binomial valuation of $\gamma^{p^i}-1$. Consequently the image of $M$ in $S$ is $p^a$ times a unit. In $S$ each $D_i$ is integral and each $e_i$ for $i\ge2$ belongs to $p^{i-1}S$. Before truncation the denominators of $e_i$ divide $p^{a-i+1}$ for $i\ge2$ and the denominator of $e_1$ divides $p^{a-1}$.

Choose integral polynomial lifts $A_i$ of the readings (3). Form the rational polynomial $\sum e_i A_i$ and take its unique remainder modulo $M$, whose leading coefficient is a unit. This is a constructive prescription for (2) by taking the low coefficients of that remainder. For the exact component readings the remainder equals the integral Weierstrass remainder of $C_p$ since it agrees at every primitive component. This follows also by distinct irreducible Eisenstein factors over $\operatorname{Frac}(I)$ and uniqueness of a polynomial remainder. The difference between $C_p$ and its integral remainder belongs to $(M)$, hence vanishes in (2).

To check precision, choose representatives for the errors at component $i$ of the form $p^{1+a-i}B_i$ with $B_i\in I[X]$. Multiples of $f_i$ in this choice make no change to the remainder. The interpolant of the errors,
$$
                         J=\sum_{i=1}^a p^{1+a-i} e_i B_i ,
$$
is an integral polynomial before truncation by the denominator bounds. Its image in $S$ is divisible by $p^a$, using $e_i\in p^{i-1}S$ for $i\ge2$ and the displayed error at $i=1$. Dividing the integral polynomial $J$ by $M$ changes its truncation only by $p^a S$. Its remainder therefore vanishes in (2). This proves the single-residue assertion at the stated precision.
