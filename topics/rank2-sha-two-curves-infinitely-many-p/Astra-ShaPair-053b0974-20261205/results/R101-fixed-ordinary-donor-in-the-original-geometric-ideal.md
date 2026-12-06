# A fixed theta section with a nonzero principal derivative in the geometric ideal of both original signed sections

Keep the algebraic differential, the real period and the signs of the [fixed polynomial sources](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md). Put $K=\mathbb Q(i)$, $\Lambda=\Omega\mathbb Z[i]$, $E:\ y^2=x^3-x$, $O=0$, and $T=(1+i)\Omega/2$. Write $\Sigma$ for the marked sigma function, $U$ for the fixed even degree-one theta, $s=\Sigma/U,\ t=s',\ X=s^4$. We use all the functions below in the same horizontal coordinate $z$, with $U(0)=1$. The actual signed source sections of degree $137,219$ are
$$
 P_{137}=U^{137}A_{137}(X),\qquad P_{219}=U^{219}t A_{219}(X),\qquad t^2=1-X .
$$
Here $A_{137},A_{219}$ are the registered integral polynomials of degrees $34,54$. At $O$ the two sections have exact vanishing order four, with fourth derivatives $32640,-23040$. The line of $P_{137}$ is $L^{137}$ where $L=\mathcal O_E(T)$ with the indicated frame. The line of $P_{219}$ is $L^{219}$ tensored with the two-torsion line of semicharacter $a+ib\mapsto(-1)^{a+b}$. Both sections are invariant under $z\mapsto iz$ in these frames. Their complete common divisor is
$$
 D_0=4[O]+[T]+\sum_{Q\in E[2+i]-\{O\}}[Q]+\sum_{Q\in E[2-i]-\{O\}}[Q].
\tag{1}
$$

Choose once and for all $\beta=1+100i,\ N=\beta\bar\beta=10001=73\cdot137$, and set
$$
 H(z)=U(\beta z)-U(\bar\beta z).
\tag{2}
$$
It is an algebraic theta section in the fixed horizontal trivialization, of degree $N$, invariant under $i$, vanishing on (1). There are *fixed* holomorphic algebraic theta sections $C_{137},C_{219}$, integral in the marked ordinary formal parameter away from finitely many primes, for which
$$
 H=C_{137}P_{137}+C_{219}P_{219}.
\tag{3}
$$
For every sufficiently large good split $p=\pi\bar\pi$, take $\pi$ connected and $\bar\pi$ its actual unit root, keep the actual ordinary frame and $\kappa=1+p$. If $M_F(T)=\int_{\mathbb Z_p^\times}(1+T)^{\log\langle x\rangle/\log\kappa}\,d\mu_F(x)$ denotes the full principal Mellin transform of the signed section $F$, then
$$
 M_H(0)=0,\qquad M_H'(0)=
 \frac{\log\langle\beta/\bar\beta\rangle}{\log\kappa}\,(1-\bar\pi^{-1})\ne0 .
\tag{4}
$$
The assertion in (4) is in characteristic zero for every such $p$. Its valuation may depend on $p$.

**Geometry and phases.** At $h=a+ib\in\mathbb Z[i]$ the multiplier of $w\mapsto U(\Omega w)$ is $(-1)^{ab}\exp(\pi\bar h w+\pi |h|^2/2)$. Since $\beta,\bar\beta\equiv1\bmod2$, the sections in (2) both have the multiplier of $U^N$, including its sign. They both vanish at $T$, since $\beta T=\bar\beta T=T$ modulo the period lattice. At any point in $E[10]$, write $w=a/10,\ a\in\mathbb Z[i]$, and let $h=(\beta-\bar\beta)w=20ia$. Its semicharacter is $1$. The real part in the exponential multiplier from $\bar\beta w$ to $\beta w$ vanishes since their norms are equal. Its phase is $\exp(i\pi\,\mathrm{Im}(\bar h\bar\beta w))=\exp(-2\pi i |a|^2)=1$. Thus the two values are equal in the stated frame, including at both norm-five kernels in (1). At $O$, $U(z)=1+z^4/12+O(z^8)$ by $\Sigma(z)\sqrt{\wp(z)}=U(z)$ and $g_2=4,g_3=0$. Consequently $H^{(4)}(0)=2(\beta^4-\bar\beta^4)\ne0$. This proves the required multiplicities at every common base point.

**Explicit algebraic identity.** The quotient $B=H/U^N$ is elliptic and invariant under $i$. The field of such rational functions is $\mathbb C(X)$, with $X=1/\wp^2$ of degree four and a unique pole at $T$. The pole order of $B$ there is at most $N-1=10000$. It follows that $B$ is a polynomial in $X$ of degree at most $2500$. Its coefficients lie in $K$ by comparing the marked formal expansions $X(z)=z^4+\cdots$ and $U(z)$ at zero. This also supplies a finite computation of the polynomial using the original sigma normalization. Let $G=X(X^2-2X+5)$. The divisor formula (1) and the quotient by $i$ give $G\mid B$: the two nonzero norm-five orbits lie over the two distinct roots of $X^2-2X+5$, as in the fixed-polynomial supplement, and $B(0)=0$.

Write $F=A_{137}/G,\ V=(1-X)A_{219}/G$. They are coprime because the exact monic gcd of the two original polynomials is $G$ and $A_{137}(1)=-68719476736$, by summing the registered coefficients. Take the unique polynomial $M$ of degree less than $\deg F=31$ with $VM=B/G\bmod F$. Take $L_0=(B/G-VM)/F$. Then $\deg L_0\le2466$. Multiplication of the exact polynomial identity by $U^N$ gives (3) with
$$
 C_{137}=U^{9864} L_0(X),\qquad C_{219}=U^{9782}tM(X).
\tag{5}
$$
At $T$, $U$ has a simple zero, $X$ has a pole of order four, and $t$ a pole of order two. Thus both (5) are holomorphic even at $T$. They have the quotient line multipliers prescribed by (3), including the order-two factor for $C_{219}$. The functions $X$ and $t$ in their respective frames are integral at the ordinary origin: on $t_E=-x/y$ one has $s=x^{-1/2}=t_E\cdot\mathrm{unit}$ and $t=ds/\omega$. The [ordinary sigma measure construction](R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md) gives $U(z_E(t_E))\in\mathbb Z_p[[t_E]]^\times$. Hence both (5) define bounded integral Amice transforms after the finitely many denominators of $L_0,M$ are excluded.

**Principal Mellin value.** Under the fixed ordinary isomorphism $\widehat{\mathbb G}_m\to\widehat E$, the substitution $z\mapsto\alpha z$, $\alpha\in\{\beta,\bar\beta\}$, acts by $(1+X_p)\mapsto(1+X_p)^{\alpha}$, where $\alpha$ denotes its image in the chosen $K_\pi=\mathbb Q_p$. On the corresponding measures this is pushforward by $x\mapsto\alpha x$. Both $\alpha$ are units away from $73,137$; thus the unit restriction gives the exact equality
$$
 M_H(T)=\left((1+T)^{\log\langle\beta\rangle/\log\kappa}
             -(1+T)^{\log\langle\bar\beta\rangle/\log\kappa}\right)M_U(T).
\tag{6}
$$
The all-depth theta cone for the unmarked $U$ gives the mass $c_0=\bar\pi^{-1}$ on $p\mathbb Z_p$, with total mass $U(0)=1$; see the horizontal Gaussian axis in the proof of the [full original toric measure formula](R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md). Thus $M_U(0)=1-\bar\pi^{-1}\ne0$. The Gaussian number $\beta/\bar\beta$ is not a root of unity, so its principal-unit logarithm is nonzero in either split completion. This proves (4).

**What a comparison with increasing isogeny support must pay.** The characteristic-zero derivative on the left of (3) does not automatically belong to the ideal of the two principal derivatives. Products in (3) act on the measures by additive convolution. A sufficient estimate illustrating the precise extra assertion is the following. For a fixed good split $p$, suppose there are infinitely many $k$ and exact ordinary Amice identities
$$
 H(z)B_k(\pi^kz)=\sum_a A_{a,k}(\pi^kz)P_{d(a)}(\alpha_{a,k}z),
 \qquad d(a)\in\{137,219\},\quad \alpha_{a,k}\in\mathbb Z_p^\times .
\tag{7}
$$
Each sum is finite, each $A_{a,k},B_k$ is bounded and invariant under $[i]$, and $B_k(0)=1$. Let $D_k$ be the smallest nonnegative integer for which multiplying every coefficient measure $A_{a,k},B_k$ by $p^{D_k}$ makes it integral. For $y\in p^k\mathbb Z_p,\ x\in\mathbb Z_p^\times$, the convergent identity
$$
 \frac{\log\langle x+y\rangle-\log\langle x\rangle}{\log\kappa}
 =\frac1{\log\kappa}\sum_{r\ge1}(-1)^{r-1}\frac{y^r}{r x^r}
$$
has only terms $4\mid r$ after integration in $y$ against any one of these scaled coefficient measures. This uses their genuine invariance under the fourth roots; membership in $\mathbb Z_p^\times$ is invariant under the same small shifts. For $p>5$, $kr-v_p(r)\ge4k$ when $4\mid r$. The measures of $H,P_{137},P_{219}$ are integral. By the non-Archimedean bound on the entire sum and by the zero unit masses of $P_d$, (7) therefore implies
$$
 M_H'(0)-\sum_a A_{a,k}(0)M_{d(a)}'(0)
       \in p^{4k-1-D_k}W,\qquad W=W(\overline{\mathbb F}_p).
\tag{8}
$$
In particular $4k-D_k\to+\infty$ on a subsequence would force at least one original principal derivative to be nonzero. The fixed holomorphic identity (3) supplies neither the restricted coefficient support in (7) nor this estimate on its denominators. At a finite isogeny level the nonreduced origin fiber and the other fibers must both be retained.
