# R2276 — A sharp multiplier-degree transition along prime-power scales of the actual theta ratios

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-sharp-multiplier-degree-transition-along-prime-power-scales-of-the-actual-theta-ratios.md)。以下保留全部证明正文。

# A sharp multiplier-degree transition along prime-power scales of the actual theta ratios

Fix $m\ge2$ and a finite nonempty set $S$ of retained ordinary or inert test places. Choose a further retained prime $\ell\notin S$. Take $N_0$ divisible by six, the relevant tame orders at $S$ and $\ell$, the $p-1$ at $p\in S$, and an ordinary tame order ensuring that the genuine unit reference has nonzero moments. Put
$$
                  N=N_0\ell^k,\qquad k=1,2,\ldots .
$$
Choose a single positive integer $A>1$ with $v_\ell A=1$ and $A\equiv1+p\bmod p^2$ at $p\in S$, by CRT. Write $U_a=A^{aN}$. The actual full theta ratios of $s_{225}$ and $a_{5625}/a_{5625}(0)$ at the positive weights are denoted by $q_{aN}$.

For a rational polynomial $P$ of degree at most $s$, integral at $S$ and with $P(1)=1$, consider the projective point
$$
                 y=[q_NP(U_1):\cdots:q_{mN}P(U_m)] .               \tag{1}
$$
Every coordinate is nonzero: at any $p\in S$ its multiplier is a unit and the actual moments are nonzero. In the lower bounds it suffices that the coordinates are nonzero and the polynomial degree bound holds, without the integrality and mass conditions. Let $h(y)$ be its absolute logarithmic projective height.

**Theorem.** At degree $m-1$, a single fixed positive primitive vector can be realized by (1) for every sufficiently large $k$ in an arithmetic progression. At every degree $s\le m-2$, for each real $B>0$ the set
$$
        E_B=\{k:\text{some admissible point (1) has }h(y)\le Bk\}
$$
has $O_{B,m,\ell,N_0,A}(1)$ elements in each interval $[K,2K]$. In particular $|E_B\cap[1,X]|=O(1+\log X)$ and $\sum_{k\in E_B}1/k$ converges. This estimate at $s=0$ applies to the untouched original vector itself.

There is also a bound on every individual sufficiently deep scale, including arbitrarily sparse sets. Write $f(z)=F_\ell(\exp(z\log u_\ell)-1)$ for the genuine principal ratio at the external place, and let $t_1=d<t_2<\cdots$ be its nonzero Taylor exponents. With $r=m-s$ one has
$$
                    h(y)\ \ge\ (t_r-d)k\log\ell-O(1)
                       \ \ge\ (m-s-1)k\log\ell-O(1).               \tag{2}
$$
All fixed data may enter the constant. The external prime supplies the constraint on the original ratios. It is distinct from the primes where the multiplier has prescribed integral mass.

## Compression at the external prime

Work at $\ell$ and use the primitive integer coordinates $y_a$ of (1). After a common nonzero rational rescaling of the polynomial, we can write $w_a=y_a/q_{aN}=P_*(U_a)$ with $\deg P_*\le s$. The genuine interpolation is $q_{aN}=f(aN)$ at an inert prime; at an ordinary one there is a relative factor $1+O(\ell^{aN})$. The positive multiples of the tame order and the separate ordinary factor are as in the [original two-type weight test](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md). Hence at fixed $m$ one has $v_\ell(q_{aN})=dk+O(1)$ uniformly in $a$, for large $k$.

Suppose $h(y)\le Bk$. Then the valuations of all $w_a$ are $O_B(k)$ in absolute value. Put $V=A^N$ and $\lambda=v_\ell V=N$. Interpolate $P_*$ on $V^i$, $1\le i\le s+1$, and denote the corresponding cardinal polynomial by $L_i(T)$. For $s+1\le b<c\le m$ one has
$$
             v_\ell(L_i(V^b)-L_i(V^c))\ge(b-s)\lambda .
 \tag{3}
$$
Indeed $v_\ell L_i(0)=\lambda\sum_{j=i+1}^{s+1}(j-i)$ and $L_i(T)/L_i(0)=\prod_{j\ne i}(1-T/V^j)$. All factors are integral on the stated nodes. For $i=s+1$ the difference of the products has valuation at least $(b-s)\lambda$ by telescoping. For $i<s+1$ the bound before multiplication by $L_i(0)$ is $(b-s-1)\lambda$, and $v_\ell L_i(0)\ge\lambda$. The constant-polynomial case gives zero difference directly.

Consequently the last $r$ coordinates are projectively proportional to the analytic samples to the following precision:
$$
 v_\ell\left(\frac{y_b}{y_m}-\frac{f(bN)}{f(mN)}\right)
                      \ge c_0 N-O_B(k)\qquad (s+1\le b\le m)
 \tag{4}
$$
for a fixed $c_0>0$. Apply (3) to the interpolant and use the valuation bounds for $w_i$ and $q_{aN}$. At ordinary $\ell$ the separate Euler errors in the ratio have valuations at least $(s+1)N-O(1)$, which preserves (4).

To prove (2), choose fixed rational integers $\gamma_b$, $s+1\le b\le m$, annihilating the powers $b^{t_1},\ldots,b^{t_{r-1}}$ and with nonzero pairing against $b^{t_r}$. The generalized Vandermonde at distinct positive nodes has nonzero determinant: a nontrivial real polynomial with $r$ distinct monomials has at most $r-1$ distinct positive zeros, by Descartes' rule. The infinite list of exponents exists by boundedness of $F_\ell$ and the unbounded Gauss norms of $\log(1+T)$, as in the [reciprocal Hankel theorem](../notes/2026-12-12-a-reciprocal-hankel-determinant-of-the-original-weights-and-the-exact-contribution-of-a-multiple-center.md). Thus $\sum_b\gamma_b f(bz)/f(mz)$ has exact order $t_r-d$ at zero. Formula (4) shows that $\sum_b\gamma_b y_b/y_m$ is nonzero and has valuation $(t_r-d)k+O(1)$. The nonzero integer $\sum_b\gamma_b y_b$ has at least that valuation and absolute value at most $\exp(h(y))\sum_b|\gamma_b|$. This proves (2) for $h(y)\le Bk$; taking any fixed $B>(t_r-d)\log\ell$ gives it for all points.

## Transcendence of the dilated ratio at one external prime

For distinct positive integers $a,b$ the analytic germ at zero
$$
                         \Phi(z)=f(az)/f(bz)
$$
is transcendental over $\mathbf C_\ell(z)$. It has nonzero finite constant term. We give the separation argument because the dilation of positive indices, rather than a translation, is needed here.

At a sufficiently large split auxiliary norm $L_0=\pi\bar\pi$ in the old separating ray, work at the place where $\lambda_0=\bar\pi/\pi$ has positive valuation. The actual connected Euler formula on a fixed auxiliary tame class gives $q_j$ as its continuous unit-moment ratio times
$$
                    h(\lambda_0^j),\qquad
                    h(v)=\frac{1-B_0v/\pi}{1-A_0v/\pi}
$$
with $A_0\ne B_0$. These facts for the original two sections are established in the [ordinary Euler separation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). At positive multiples $n$ of a common fixed modulus, $\Phi(n)$ equals $q_{an}/q_{bn}$ times the corrections at the study place. The latter are one at inert $\ell$ and, at ordinary $\ell$, nonzero rational functions of a fixed algebraic base raised to $n$. They are continuous in the auxiliary $L_0$-adic variable after freezing its residue class modulo $L_0-1$. Choose the auxiliary place outside the norms and denominators of the fixed bases and constants and prime to the index modulus.

Suppose a polynomial in $n,\Phi(n)$ over $\overline{\mathbf Q}$ vanishes on all sufficiently large permissible $n$. At such a fixed $n$ replace $\lambda_0^n$ by a free variable $v$ in the two Euler factors, giving the ratio $h(v^a)/h(v^b)$. To justify freeing it, fix the occurring index class modulo the original modulus and $L_0-1$. Clear the rational and continuous moment denominators on that class, giving a polynomial $\sum_i G_i(z)v^i$ with continuous coefficients on an auxiliary ball through $n$. For each $z$ in a sufficiently small such ball there are arbitrarily large indices $n'$ in the class tending to $z$ there. Then $v=\lambda_0^{n'}$ tends to zero and is nonzero at each sample. This first forces $G_0(z)=0$ throughout the ball. Division by $v$ and repetition kills all the coefficients. At the fixed sample the original denominators are nonzero, so the asserted algebraic relation holds with the free factor. The rational function $h(v^a)/h(v^b)$ is nonconstant, since the term of smallest positive degree is nonzero. Each coefficient polynomial in $n$ must therefore vanish at this $n$. Repeating on the positive progression proves that every coefficient is zero. This argument uses only integer progressions and the actual ordinary unit moments, as in the [additive-shift proof](../notes/2026-12-12-additive-shift-independence-of-the-actual-theta-ratios-and-many-distinct-unit-tame-centers.md).

The samples $\Phi(n)$ are algebraic, including the fixed ordinary correction when needed. For each finite list of distinct monomials in $z,\Phi$, the preceding independence gives a finite full-rank evaluation minor in $\overline{\mathbf Q}$. Its image in $\mathbf C_\ell$ is nonzero. A polynomial relation of germs at zero can be cleared of powers of the analytic denominator $f(bz)$ and extended on the unit disk by the identity principle. It would give the same relation at every permissible nonzero sample, contradicting this minor. This proves transcendence of the germ.

## An arithmetic determinant on a dyadic interval of depths

Use $a=m-1$, $b=m$ in $\Phi$ and take $R_k=y_{m-1}/y_m$ for one small window at each putative $k\in E_B$. These are rational numbers of height at most $Bk$. By (4) the valuation of their approximation error, in the convention $v_\ell(\ell)=1$, is bounded below by $c_0N-O_B(k)$. Both $R_k$ and $\Phi(N)$ are bounded locally. For any fixed $D$ the $J=(D+1)^2$ germs $z^i\Phi(z)^j$, $0\le i,j\le D$, are linearly independent. A fixed invertible column change over the coefficient field gives a basis with distinct vanishing orders $e_1<\cdots<e_J$, $e_i\ge i-1$. This follows by eliminating consecutive leading terms in the finite-dimensional space of germs. At each large depth, the valuations of the resulting evaluations at $N$ are exactly $e_j k+c_j$ for fixed constants $c_j$.

Take $J$ different $k_1<\cdots<k_J$ from $[K,2K]$. Form the rational matrix of monomials $N_i^a R_{k_i}^b$, $0\le a,b\le D$. After the same column change, each entry still has valuation $e_j k_i+c_j$ for large $K$. Indeed replacement of $\Phi(N_i)$ by $R_{k_i}$ costs at least $c_0N_i-O_B(k_i)$ digits, which exceeds every one of these fixed-order valuations. In the determinant expansion the permutation of least valuation is unique by the strict order of both the $k_i$ and $e_j$. Its valuation is the sum in reverse order, plus the fixed column constants. Undoing the column change proves that the rational determinant is nonzero and has valuation at least
$$
                         K{J\choose 2}-O(1).
$$
Multiplying its row at $k_i$ by the positive denominator of $R_{k_i}$ to power $D$ gives a nonzero integer determinant with at least that valuation. Its absolute logarithm is at most
$$
          \log(J!)+\sum_i D\big(\log N_i+h(R_{k_i})\big)
            \le 2KDJ(\log\ell+B)+O(1).
$$
Choose $D$ so large that $\binom J2\log\ell>2DJ(\log\ell+B)$. This is impossible for large $K$. There are at most $J-1$ exceptions in each sufficiently late dyadic interval. Summing those bounds gives the counting and reciprocal-sum assertions. No bound on how early the estimate becomes valid is used.

## Degree $m-1$ on a full progression

At each $p\in S$ the numbers $f_p(aN_0)$, $1\le a\le m$, are nonzero, by the true moment relation including its nonzero split factor. Choose a positive rational $G$ with $v_pG=\min_a v_p(f_p(aN_0))$ for all $p\in S$. For $k$ in multiples of a suitable fixed positive integer, $\ell^k$ is as close to one in each $\mathbf Z_p$ as any specified finite precision requires. At such $k$, $f_p(aN)/G$ is arbitrarily close to $f_p(aN_0)/G$ by continuity; at ordinary primes the remaining relative Euler errors tend to zero as $N$ tends to infinity. Thus, on a sufficiently refined single progression and after a finite initial segment, the valuations and any specified finite residues of $q_{aN}/G$ are fixed. These local reference values lie in $\mathbf Q_p$, by rationality of the positive samples and continuity, or by the ordinary formula in the split embedding.

The depth $1+v_p N=1+v_p N_0$ is constant for $p\in S$. Choose fixed positive integer coordinates by the simultaneous residue condition (3) of the [degree-$m-1$ interpolation](../notes/2026-12-12-saturation-at-low-multiplier-degree-and-one-projective-saving-in-the-original-integer-window.md), using these stabilized data and initial multiplier one. Interpolation on the $m$ positive nodes at each $k$ and division by its value at one give an admissible rational polynomial of degree at most $m-1$. Its projective output is the same fixed positive point throughout the progression. The polynomial may depend on $k$.

The sparse lower bound (2) uses the original Taylor support; the stronger superlinear-in-$k$ conclusion holds off a set with convergent reciprocal sum. Proving superlinear growth on every arbitrarily sparse infinite subsequence would require a further estimate. The degree transition does not determine which original centers are simple.
