# R1 — A genuine native convergence-radius gap for the fixed original Bernoulli differentials

2026-12-14. Proved local analytic obstruction and quantitative converse to the ordinary-integrality implication of BernoulliNative/CartierBernoulli. This is not the required infinite-prime theorem. The advantage over evaluating a single invariant derivative of increasing order is a *linear* lower bound on the logarithmic denominator of a native jet, at every ordinary place where the relevant original Mellin order is deficient.

## 1. Fixed objects and exact hypotheses

Use the actual two old Robert rows $f_d(z)=\sum_{n\ge2}A_{d,n}z^n$, $d=137,219$, in the invariant coordinate $z$ of $E_1$, native parameter $t=-x/y$, invariant differentiation $D=d/dz$. Keep the same fixed coefficient field and marking as BernoulliNative R1. Put
$$V_{j,d}(t)=\sum_{n\ge2}A_{d,n}(B_n/n)^j z(t)^n.$$
No p-dependent coefficients occur in V. The indices j of interest are 3 and 4, but the local theorem works for any positive fixed j.

At an eligible odd ordinary prime p, use the original integral Amice measure $\mu=\mu_{d,p}$ of R32 (original 053b R6), on additive $\mathbf Z_p$, so $f_d(\iota(X))=\int (1+X)^x\,d\mu(x)$. The ordinary integral formal isomorphism $\iota$ and its inverse are taken over the original completed unramified coefficient ring (enlarge it unramified if needed). Thus $z(\iota(X))=\Omega\log(1+X)$ with $\Omega$ a unit. Normalize $v_p(p)=1$. As in R32, the restriction to the units has Mellin transform on the trivial tame branch
$$M(T)=\int_{\mathbf Z_p^\times}(1+T)^{\log_p(x)/\log_p(1+p)}\,d\mu(x).$$
Let $\ell=\operatorname{ord}_{T=0}M\in\mathbf N\cup\{\infty\}$. Write $c=v_p([T^\ell]M)$ if $\ell<\infty$. All these are the original measures, not another tame character or an auxiliary twist. Use the actual full-function norm $f_d^\times=f_d-u f_d\circ[\pi]$ of R32, where u is a unit and $\pi$ is topologically nilpotent on the original ordinary formal group. The local implication from usual Sha-infinity to $\ell\ge4$, and the unconditional $\ell\ge2$, are inherited from R24/R30/R32, not reproved here.

**Theorem.** For every fixed j,s≥1 and eligible p:

(a) If $\ell\ge j$ (including $\ell=\infty$), then $D^sV_{j,d}$ is integral in the original native parameter.

(b) If $\ell<j$, set $h=v_p(\ell!)$. For every positive integer a>c, put $N=p^2(a+h)$. Then
$$\min_{0\le n<N}v_p([t^n]D^s V_{j,d})\le c-a. \tag{1}$$
In particular, its native p-adic radius of convergence satisfies
$$R_p(D^sV_{j,d})\le p^{-1/p^2}<1. \tag{2}$$
Hence the following three conditions are equivalent: $\ell\ge j$; bounded denominators of the full native series $D^sV_{j,d}$; radius of convergence of that series at least 1. The first condition in fact implies integral coefficients, not just bounded denominators.

There is also an exact check on the much sparser original invariant derivatives: for $n=(p-1)p^r$ and all sufficiently large r,
$$v_p(D^n V_{j,d}(0))=c+(\ell-j)(r+1)\quad(\ell<\infty). \tag{3}$$
Equation (1) is substantially stronger than the logarithmic-in-n obstruction obtainable from (3) alone.

## 2. The smoothed Bernoulli measure and its crucial *unit* at the actual trivial branch

Choose a positive integer b>1, congruent to 1 modulo the fixed marking level, whose residue mod $p^2$ is a primitive root (CRT). Its p-adic logarithm has valuation 1. We use the genuine measure $\nu_b$ of BernoulliNative R1 §2: write $Q=p^m$, $E(a+Q\mathbf Z_p)=a/Q-1/2$ for the Bernoulli distribution, $\mu_b(U)=E(U)-bE(b^{-1}U)$; restrict to the units and multiply by $-x^{-1}$. The bounded integral measure $\nu_b$ so obtained has moments
$$\int_\times x^n\,d\nu_b=(b^n-1)(1-p^{n-1})B_n/n,\qquad n\ge1. \tag{4}$$
This identity and integrality were proved from finite partitions in BernoulliNative R1, not assumed for the unsmoothed Bernoulli distribution.

We need its mass at n=0, not provided by merely substituting n=0 in (4). For $1\le c_0<p$, let $a_0$ be the standard representative of $bc_0\bmod p$, and $q_{c_0}=(bc_0-a_0)/p$. The exact value of $\mu_b$ on this disc is $-q_{c_0}+(b-1)/2$. Reducing the integral of $-x^{-1}$ mod p, and using $\sum_{a_0=1}^{p-1}a_0^{-1}=0$ in $\mathbf F_p$ for odd p, gives
$$\nu_b(\mathbf Z_p^\times)\equiv\sum_{c_0=1}^{p-1}\frac{q_{c_0}}{bc_0}\pmod p.$$
Taking the product of the exact quotients $a_0/(bc_0)$, the left product is $b^{-(p-1)}$ because the $a_0$ permute $1,\ldots,p-1$. The right expansion is $1-p\sum q_{c_0}/(bc_0)\bmod p^2$. Consequently
$$\nu_b(\mathbf Z_p^\times)\equiv(b^{p-1}-1)/p\not\equiv0\pmod p. \tag{5}$$
This proves a unit in the precise trivial tame branch of the genuine smoothing; no assertion about other tame branches is needed.

## 3. Integral case and the formal identity valid even in the nonintegral case

Write $P_\alpha=[\alpha]^*$ for precomposition by scalar multiplication and $\Delta_b=P_b-1$. Define the formal series
$$G=(1-p^{-1}P_p)^jV_{j,d}.$$
In invariant z-coefficients the centered series G has multipliers $((1-p^{n-1})B_n/n)^j$. Thus (4) gives the exact formal identity
$$\Delta_b^jG=\mathcal T_{\nu_b}^{\,j} f_d, \tag{6}$$
where $\mathcal T_\nu$ means integrating $f_d([x]Z)$ against the integral unit measure $\nu$. This right hand side is integral. The coefficient comparison includes the constant term since the original f is centered, and its absent linear term. Identity (6) holds for arbitrary $\ell$, without assuming G or V integral.

If $\ell\ge j$, the integral Iwasawa algebra on the units splits into tame branches. Since b topologically generates $\mathbf Z_p^\times$, $\Delta_b^j$ corresponds to a unit in every nontrivial tame branch and to a unit times the j-th power of the augmentation coordinate in the trivial branch. Thus $\mu^\times$ is the image of an integral measure under $\Delta_b^j$. Its Amice transform L gives $\Delta_b^jL=f_d^\times$. The centered full-function inverse is constructed as in R32:
$$Y=\sum_{a\ge0}u^a\big(L\circ[\pi^a]-L(0)\big).$$
Each positive fixed jet of $[\pi^a]$ tends to zero p-adically (in the multiplicative coordinate use the binomial coefficients of the contracting scalar). The series is integral and converges coefficientwise; commutation and the original full norm telescope to $\Delta_b^jY=f_d$. The centered solution is unique in characteristic zero, since its positive z-degree n is divided by $(b^n-1)^j$. Applying the actual j-fold smoothing of (4) to Y gives exactly G, so G is integral.

The centered series V starts in degree at least 2. The inverse Euler identity
$$V=\sum_{k\ge0}\binom{k+j-1}{j-1}p^{-k}P_p^kG$$
converges coefficientwise, by the contraction on each fixed jet and the absence of constant and linear terms (equivalently BernoulliNative R1 (8)). The equality $DP_p=pP_pD$ gives
$$D^sV=\sum_{k\ge0}\binom{k+j-1}{j-1}p^{(s-1)k}P_p^kD^sG.$$
For s=1, DG is centered, so its composed positive jets tend to zero. For s≥2 the additional p-factor ensures convergence. All terms are integral in t because $\omega/dt$ is an integral unit at good reduction. This proves (a).

## 4. Formal polynomial pairings without assuming a measure for the divided series

For any formal H in the ordinary native coordinate, not necessarily integral, define a linear functional $L_H$ on polynomials over the local field by
$$L_H\left(\binom{x}{n}\right)=[X^n]H(\iota(X)).$$
No continuity or measure for H is asserted. Since the binomial polynomials form a basis in each finite degree, this is always a well-defined polynomial functional. For an integer $\alpha\ge1$ write $\tau_\alpha P(x)=P(\alpha x)$. Direct coefficient comparison in the multiplicative coordinate gives
$$L_{P_\alpha H}(P)=L_H(\tau_\alpha P),\qquad
L_{D^sH}(P)=\Omega^{-s}L_H(x^sP). \tag{7}$$
For the first identity, the formal relation $(1+X)^{\alpha x}$ implements the substitution $X\mapsto(1+X)^\alpha-1$; each coefficient is a polynomial in x. The second follows by applying $\Omega^{-1}(1+X)\partial_X$. These identities require only finite jets for each polynomial. They apply even if a formal inverse has very large denominators.

Let $\rho=\Omega^{-s}x^s(\nu_b^{*j}*\mu)$, an integral measure on additive $\mathbf Z_p$ (multiplication of a unit with the original additive argument, and multiplication of the resulting measure by $x^s$). Differentiating (6), using $DP_b=bP_bD$ and the exact formula for G, yields for every polynomial P
$$\int P\,d\rho
=L_{D^s V}\big((1-p^{s-1}\tau_p)^j(b^s\tau_b-1)^jP\big). \tag{8}$$
In particular only polynomial tests are used on the right hand side. The two displayed dilation operators preserve degree and integer-valued polynomials and also preserve the property of being everywhere divisible by $p^a$ for an integer a, since s≥1.

## 5. The actual obstruction test and its linear-size polynomial approximation

Assume $\ell<j$. Let $k_b(x)=\log_p x/\log_p b$ on the units. It is $\mathbf Z_p$-valued and $k_b(bx)=k_b(x)+1$. Define the continuous test on all $\mathbf Z_p$
$$\psi(x)=
\begin{cases}
x^{-s}\binom{k_b(x)}{\ell},&x\in\mathbf Z_p^\times,\\
0,&x\in p\mathbf Z_p.
\end{cases}$$
It is integer-valued, and the finite difference in k implies $(b^s\tau_b-1)^j\psi=0$ as a function, also off the units. On the true trivial tame branch, change coordinate from $1+p$ to b: the substitution between augmentation variables has unit linear coefficient, so the first nonzero coefficient of the original $\mu^\times$ still has degree $\ell$ and valuation c. By (5), multiplication by the j-fold Mellin transform of $\nu_b$ leaves both degree and valuation unchanged. Thus
$$v_p\left(\int\psi\,d\rho\right)=c. \tag{9}$$
The unit $\Omega^{-s}$ and the factors $x^{-s}$ cancel the derivative's weight without any division on the nonunits; this is the same original branch.

We now prove a quantitative approximation lemma for this specific test. Let $\mathcal A$ be the $\mathbf Z_p$-module of functions on $\mathbf Z_p$ which, on each residue disc $x=r+py$, $0\le r<p$, are represented by restricted power series in $y\in\mathbf Z_p$ with integral coefficients tending to zero. The shift E defined by $E F(x)=F(x+1)$ preserves $\mathcal A$: only a permutation of the discs and the possible translation $y\mapsto y+1$ are involved. Moreover $E^{p^2}-1$ maps $\mathcal A$ into $p\mathcal A$, since on each disc it is the difference for $y\mapsto y+p$. This follows termwise from the binomial theorem and convergence of restricted series.

On each unit disc,
$$k_b(r+py)=k_b(r)+\sum_{m\ge1}\frac{(-1)^{m+1}p^m}{m r^m\log_p b}y^m.$$
The coefficients have valuation $m-1-v_p(m)\ge0$ and tend to zero; the constant is integral. The series $(r+py)^{-s}$ has integral coefficients tending to zero. Thus $p^h\psi\in\mathcal A$, with $h=v_p(\ell!)$, because the binomial in k is an integral polynomial divided by $\ell!$. On the nonunit disc the series is zero.

Let $\delta=E-1$. Since p is odd and $p^2$ a power of p, the binomial expansion gives $\delta^{p^2}=E^{p^2}-1+pB(E)$ for an integer polynomial B. Hence $\delta^{p^2}\mathcal A\subset p\mathcal A$. Iteration and preservation by $\delta$ give
$$v_p(\delta^n\psi(0))\ge\lfloor n/p^2\rfloor-h.$$
Also all these difference values are integral since $\psi$ itself is integer-valued. For $N=p^2(a+h)$, use the actual polynomial
$$P_N(x)=\sum_{n=0}^{N-1}\delta^n\psi(0)\binom{x}{n}.$$
It has degree <N and is integer-valued. Newton's finite difference identity at each nonnegative integer x, and the displayed valuation estimate on every term of index n≥N, show $P_N(x)\equiv\psi(x)\bmod p^a$ on those integers. By continuity and density the congruence holds on all $\mathbf Z_p$. This proof uses no assumed finite-order distribution theorem or nonintegral polynomial approximation; the linear growth of N in a follows from the analytic structure on the original unit residue discs.

## 6. Quantitative native denominator and radius consequences

Take an integer a>c and P=P_N in (8). The left side has valuation c by (9) and the integral measure $\rho$. On the right define
$$Q=(1-p^{s-1}\tau_p)^j(b^s\tau_b-1)^jP_N.$$
Since the j-th weighted difference kills $\psi$ identically, the approximation proves that Q is everywhere divisible by $p^a$ on $\mathbf Z_p$; the remaining dilation factors preserve this property. It is a polynomial of degree <N. Its coefficients in the binomial polynomial basis are all divisible by $p^a$, as follows by taking finite differences at 0. If every coefficient of $D^sV(\iota(X))$ through degree N−1 had valuation >c−a, then the finite right side of (8) would have valuation >c. This contradiction proves (1) in X.

The integral change from X to t has integral inverse and unit linear coefficient. On any truncated jet the two triangular substitution matrices and their inverses are integral. Therefore the minimum valuation through degree N−1 is identical in the two coordinates, proving (1) for the original native coefficients. As a tends to infinity the offending indices tend to infinity (any fixed finite jet has bounded denominator), and each is <p²(a+h). Along a subsequence their negative valuations divided by their indices are at least $(a-c)/(p^2(a+h))$, which tends to $1/p^2$. The elementary p-adic power-series radius formula gives (2). This also proves the asserted equivalences, with the integral case from §3.

For (3), the n-th invariant derivative at 0 of $f_d$ is $\Omega^{-n}\int x^n\,d\mu=n!A_{d,n}$. For $n=(p-1)p^r$, the unit moment is $M((1+p)^n-1)$, whose valuation equals $c+\ell(r+1)$ for large r by dominance of the first nonzero coefficient of M; its argument has valuation r+1. The nonunit moment has valuation at least n, so cannot change this exact valuation for large r. By von Staudt–Clausen, $v_p(B_n)=-1$ when p−1 divides n, and $v_p(n)=r$. Multiplication by $(B_n/n)^j$ gives (3). This check does not depend on the polynomial approximation.

## 7. Global scope and remaining target

For j=4, the registered original usual-infinity implication forces (a) on that row. Conversely a native radius gap or the quantitative denominator growth (1) for either actual j=3 or j=4 implies $\ell<j\le4$, hence by that implication the original usual primary Sha is finite at the chosen p. No converse from $\ell\ge4$ to Sha-infinity is asserted. In particular it suffices for G1 to prove radius loss at infinitely many distinct original ordinary study primes on the two fixed rows. The theorem makes the failure of boundedness quantitative in the full native jet rather than just in isolated increasing invariant derivatives. It does **not** prove any such infinite support: local loss rate is of order 1/p², and summing such a rate need not diverge. The factorial archimedean growth and the current inert denominators do not force any particular distribution of ordinary radii. No claim about G2 follows. The already unconditional lower layers are integral by the same proof; the extra high layers remain the actual distinction.

Inputs, read in their registered proofs: 93e06dda R32 (results/R32-small-common-dilations-for-integral-original-divided-germs.md, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f), BernoulliNative R1 (85fc93d00d3bb2cdf7e13ab6965b222cabb84bd9), CartierBernoulli R1 (3c2bccea5ae5ee9a099b4a509ee12f7e46dc259e), original R24/R30 usual comparison as inherited in R32. The local radius proof, mass unit, formal pairing and approximation are proved above. No new external nonvanishing theorem is invoked.