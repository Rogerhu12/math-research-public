# One rational center and simultaneous integral logarithm approximations on the native ordinary branches

Let $C(z)=\sigma(z)^{90}P_{225}(x(z)^3)$ be the original spherical section on $y^2=x^3+1$ in its fixed Néron marking. Set $u_j=D^jC(0)\in\mathbf Q$. In particular $u_0=0$ and $u_6=35\cdot 6!$. Fix $N>0$ divisible by six. Let $\mathcal P_N$ be the sufficiently large split rational primes $p=\pi\bar\pi$ with $p-1\mid N$, using the good markings of [the exact ordinary phase formula](2026-12-10-a-fixed-kloosterman-sum-and-the-exact-phase-of-the-marked-ordinary-tangent.md). We consider $N$ for which this set is nonempty. Write $e_p=1+v_p(N)$ and
$$
                      M_N=\prod_{p\in\mathcal P_N}p^{e_p}.
$$
A fixed finite set of primes may be excluded throughout. At each retained prime use its Igusa period $\Omega$, $\alpha=\pi/\bar\pi$, Euler scalar $\kappa$, whole bounded measure $\mu$ and restriction $\nu$ to the units. Put $w=x/\Omega$ and $I_p=\int\log_p(x)\,d\nu(x)$. The native tangent is $I_p/\log_p(1+p)$. The two exact moment identities, for $k>0$, are
$$
     \int w^k\,d\mu=u_k,\qquad \int w^k\,d\nu=(1-\kappa\alpha^k)u_k.
$$

## A common center to the full stride precision

The rational number
$$
                     b_N=\frac{u_{2N+6}}{u_{N+6}}                     \tag{1}
$$
is a unit at every $p\in\mathcal P_N$. There one has, uniformly on the unit support,
$$
                 w^N\equiv b_N\pmod {p^{e_p}}.                       \tag{2}
$$
Indeed $x^N\equiv1\bmod p^{e_p}$ on $\mathbf Z_p^\times$. Hence $w^N$ is congruent to the unit $\Omega^{-N}$ throughout that support, even though the period can live in the completed unramified field. The integral of $w^6$ over the units is a unit by the sixth moment and its Euler factor. Multiplying the integrand successively by $w^N$ proves that the unit integrals of $w^{N+6}$ and $w^{2N+6}$ are units and their ratio is $\Omega^{-N}\bmod p^{e_p}$. Both their Euler corrections are congruent to one at this precision, since $N+6\ge e_p$ and $\kappa$ is a unit. This proves (1) and (2), including the nonvanishing of the two fixed rational jets. Using $u_{N+6}/u_6$ also works modulo $p$; putting both indices above $N$ avoids any cap from the Euler correction at six.

Fix any coprime nonzero integers $A,B$ and exponents $1\le e'_p\le e_p$ on a subset $\mathcal S\subseteq\mathcal P_N$ such that $A/B\equiv b_N\bmod p^{e'_p}$ for $p\in\mathcal S$, with both integers units there. One may take $A/B=b_N$ and the full set and exponents. The following approximation also allows smaller representatives.

## One polynomial for the unit and nonunit parts

Take $d\ge2$, let $D_d=\operatorname{lcm}(1,\ldots,d)$ and choose $H\ge1$ with $NH\ge d\max_{p\in\mathcal S}e'_p$. Put $D=H+d-1$ and
$$
 P_{H,d}(t)=t^H\sum_{i=0}^{d-1}
     \left([z^i](1+z)^{-H}\log(1+z)\right)(t-1)^i
            =\sum_{j=H}^{D}P_j t^j.
$$
Then $D_dP_j\in\mathbf Z$ for every $j$. Define the single rational read
$$
                         V=\sum_{j=H}^{D}P_j(B/A)^j u_{Nj}.          \tag{3}
$$
For every $p\in\mathcal S$ it satisfies
$$
                  V\equiv N I_p
                    \pmod {p^{d e'_p-\lfloor\log_p d\rfloor}}.        \tag{4}
$$
To prove this, put $t=B w^N/A$. On the unit ball (2) gives $v_p(t-1)\ge e'_p$. In degree $i$ the series $(1+z)^{-H}\log(1+z)$ has denominator dividing $\operatorname{lcm}(1,\ldots,i)$, by direct series multiplication. Its discarded tail at $z=t-1$ therefore has valuation at least $de'_p-\lfloor\log_p d\rfloor$: the sequence $ie'_p-\lfloor\log_p i\rfloor$ is nondecreasing. Since $t$ is a unit, $P_{H,d}(t)$ approximates $\log_p(t)$ with the claimed precision. Its integral over the units approximates $NI_p$ because the remaining constant logarithms integrate to zero. On the complementary ball $v_p(t)\ge N$, and $P_{H,d}$ is divisible by $t^H$ as a polynomial with denominator $D_d$. Its integral over that ball has valuation at least $NH-\lfloor\log_p d\rfloor$. Finally the integral over the whole ball is exactly (3) by the whole-measure moment identities. Thus the connected Euler error is accounted for at every depth, including depths larger than $N$.

There is a fixed positive integer $D_0$ with $D_0u_j\in\mathbf Z$ for every $j$. In fact the sigma expansion is Hurwitz integral for this integral equation with $\mu_1=0$, by [Ônishi, *Universal elliptic functions*, Theorem 2.10](https://arxiv.org/pdf/1003.2927). The reduced hexagonal sigma coincides with the standard Weierstrass sigma here. Differentiation and multiplication preserve integral Hurwitz series and $x\sigma^2=(D\sigma)^2-\sigma D^2\sigma$. In each monomial of $P_{225}(x^3)$ the exponent of $x$ is at most 42, so $\sigma^{90}x^i$ has integral Hurwitz coefficients. Clearing the fixed polynomial denominator suffices. The integer
$$
                    Z_{N,H,d}=D_0D_d A^D V                            \tag{5}
$$
therefore uses one common denominator for all the nonconstant moments. Exclude primes dividing $D_0$. If $I_p=0$, (4) implies $v_p(Z_{N,H,d})\ge de'_p$ exactly as a lower bound, since $v_p(D_d)=\lfloor\log_p d\rfloor$. When $NI_p$ has smaller valuation than the precision in (4), one instead has $v_p(Z_{N,H,d})=\lfloor\log_p d\rfloor+v_p(NI_p)$. No division by a possibly zero reference moment at a varying index occurs in (3).

For fixed $N,d,A,B$ the integers (5) are nonzero for infinitely many $H$. Here is an independent characteristic-zero argument. If they vanished for all sufficiently large $H$, one would have a linear recurrence of order $d-1$ for $v_l=(B/A)^l u_{Nl}$ with coefficients polynomial in $H$, obtained by dividing (3) by the constant prefactor and expanding $t^{-H}P_{H,d}(t)$ in $t$. The coefficient of $t^{d-1}$ has degree $d-2$ and nonzero leading coefficient: in $[z^{d-1}](1+z)^{-H}\log(1+z)$ the term from the linear logarithm contributes $\binom{-H}{d-2}$. All other coefficients have degree at most $d-2$. Ratios to the leading coefficient are bounded on large positive integers. The recurrence would give $|v_l|\le C^l$. This contradicts the factorial-scale growth on the $N$-multiple progression of the original $C$. For this last fact one can use directly the finite rotation average $C_N(z)=N^{-1}\sum_{\xi^N=1} C(\xi z)$. It has entire order two by the magnetic-translation argument for each multiple-of-six progression in [the rational matrix for both reductions, “The complex order on every fixed progression”](2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md). The bound $|u_{Nl}|\le C_1^l$ would make $C_N$ an entire function of exponential type, hence of order at most one. This argument does not bound the first admissible $H$ uniformly with $d$.

## The cost of a single short representative

Take the full modulus $M=M_N$ and choose an integer representative $c\bmod M$ of (1). The lattice $A_0\equiv c B_0\bmod M$ has index $M$ in $\mathbf Z^2$. It contains a nonzero vector with $\max(|A_0|,|B_0|)\le 2\sqrt M$, by the box form of Minkowski's theorem. For $M>4$ both coordinates of such a vector are nonzero, since $c$ is a unit and a nonzero axial vector has size at least $M$. Let $g=\gcd(A_0,B_0)>0$, $A=A_0/g,B=B_0/g$ and $M'=M/\gcd(g,M)$. The reduced pair satisfies $A\equiv c B\bmod M'$. For each $p\mid M'$ the coordinates are both units, as their reductions are proportional by a unit and the two coordinates are coprime. This gives exactly the admissible exponents $e'_p=v_p(M')$ for (3). The logarithmic height satisfies the bound
$$
     \log M'-\log\max(|A|,|B|)
               \ \ge\ \tfrac12\log M-\log 2.                         \tag{6}
$$
Indeed the loss in the modulus is $\log\gcd(g,M)$ whereas reducing the two coordinates saves $\log g$ in height. This comparison permits loss of individual prime powers and states exactly which ones survive. Using (1) itself in (3) always retains the complete original modulus.

At the complex place (5) satisfies
$$
 \log^+|Z_{N,H,d}|\le O_C(H+d+\log D_d)
       +D\log\max(|A|,|B|)+\max_{H\le j\le D}\log^+|u_{Nj}|.
$$
This follows by the binomial bound on coefficients of $P_{H,d}$; for $i<d$, $|\binom{-H}{i}|\le2^{H+i}$. The theta transformation on its complex lattice gives $|C(z)|\le C_1\exp(C_2|z|^2)$, so Cauchy and Stirling give $\log^+|u_l|\le(l/2)\log(l+1)+O_C(l+1)$. Equation (6) reduces the common-center contribution to height. It does not remove this last growth of the actual jets. In particular a nonzero integer (5) with a height below its simultaneous divisibility threshold has not been established for an unbounded family here.
