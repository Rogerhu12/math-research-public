# R4571 — One fixed positive beta functional on the unit disc recovers the entire inert Fermat derivative and its first digit is a three-isogeny difference on one Frobenius line

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-positive-beta-functional-on-the-unit-disc-recovers-the-entire-inert-fermat-derivative-and-its-first-digit-is-a-three-isogeny-difference-on-one-frobenius-line.md)。以下保留全部证明正文。

# One fixed positive beta functional on the unit disc recovers the entire inert Fermat derivative and its first digit is a three-isogeny difference on one Frobenius line

Take $q=19,37$, $E=X_0(27):y^2=x^3-432$, $C=-432$, $\delta=\sqrt{-3}$, $\omega=dx/(2y)$. At every sufficiently large inert $p$, set $N=p+1$ and $Z=x^3/432$. Write $f=\beta/\omega$ for the actual [weighted sum of the three modular traces](../notes/2026-12-14-division-averages-of-the-original-inert-fermat-differential-interpolate-one-elliptic-function-on-a-fixed-global-point-lattice.md). Its proper cohomology class is $\lambda[\omega]$, where
$$
 \lambda=-\frac{288\deg\Phi}{q c_M}\frac{\log_p\gamma}{p^2\delta^2} B'_q(0).
$$
For a multiplier $a$ write $\mathcal B_a f(P)=(Na)^{-1}\sum_{[a]R=P}f(R)$, where $Na$ in this expression is the absolute norm of $a$. Define the genuine function
$$
        F(Z(P))=\frac16\sum_{\zeta\in\mu_6}
                    (\mathcal B_N f)([\zeta]P).
                                                                    \tag{1}
$$
For $N$ the divisor in the normalization of $\mathcal B_N$ is $N^2$. This function belongs to the one-variable overconvergent algebra $\mathbf Q_p\langle Z\rangle^\dagger$ (or after the fixed coefficient extension of the physical normalization). Write $F=\sum_{a\ge0}c_a Z^a$. Then
$$
                  \lambda=\sum_{a\ge0}c_a b_a,\qquad
 b_a=\frac{(1/3)_a}{(5/6)_a}
     =\frac1{B(1/3,1/2)}\int_0^1 u^{a-2/3}(1-u)^{-1/2}\,du.           \tag{2}
$$
Thus the rational moment sequence is fixed for all study primes and has a positive probability measure at the complex place. The actual inputs $F$ in (1) depend on $p$ and $q$. Equation (2) applies the fixed moments to their $p$-adic coefficients; a complex integral of an arbitrary $p$-adic function is not required.

For its first digit let $r=(p+1)/6$, $h_0=(p-1)/2$, and put $\tau_p=p b_r$, a $p$-unit. Denote by $\bar F$ the actual reduction of (1) on the closed unit disc. With $\eta$ the quadratic residue symbol extended by zero, one has
$$
 p\lambda\equiv(-1)^{h_0+1}\tau_p
           \sum_{z\in\mathbf F_p^\times} z^{(p-2)/3}\eta(1-z)\bar F(z)
             \pmod p.                                                  \tag{3}
$$
Equivalently, let $c^3=432$ in $\mathbf F_p$ (unique), and put
$$
 G(P)=\frac{\bar F(x(P)^3/432)-\bar F(0)}{x(P)},\qquad G(P)=0
 \quad\text{when }x(P)=0 .
$$
Then the finite-field sum in (3) is exactly
$$
   -\frac c2\sum_{P\in E(\mathbf F_p)\setminus\{O\}}
                         \big(G(P)-G([\delta]P)\big).                  \tag{4}
$$
All underlying points of the actual source needed for this expression are in the prime-to-study kernel $E[N^2]$ and lie in the ordinary modular open. The argument includes the full old $q$-color and the normalization of the genuine signed derivative.

## Pushing to one end

The omitted centres for $f$ constitute a subset of the nonzero $E[N]$ on reduction. The normalized $[N]$-trace is consequently defined on the complement of the single residue disc of $O$. For a point of nonzero reduction none of its preimages has supersingular reduction as a moduli point. Because $p\nmid N$, this same assertion works on a strict neighbourhood, using finite étaleness and integral local parameters. In the true [elliptic expansion](../notes/2026-12-14-a-convergent-elliptic-partial-fraction-expansion-of-the-original-inert-differential-and-almost-a-prime-of-digits-on-one-wild-fibre.md), every translated column $X_n(P-s)$ is carried to $N^n X_n(P)$ and the sum of the coefficients of $X_0$ is zero. This gives the same overconvergence assertion directly. The single remaining end has zero residue. On differentials $(\mathcal B_N f)\omega=N^{-1}[N]_*(f\omega)$, whose proper class is $\lambda[\omega]$ because $[N]_*$ is $N$ on the first cohomology of an elliptic curve. Each function pullback in (1) preserves the coefficient of $[\omega]$; the pullback on differentials has its additional scalar $\zeta$. This explains the use of the ordinary average on functions.

On the integral elliptic curve with the residue disc of $O$ deleted, the affine coordinates satisfy $|x|,|y|\le1$. Taking the $\mu_6$ invariants gives exactly the closed unit disc with coordinate $Z$. For instance write the affinoid algebra as the free rank-two module in $1,y$ over the restricted series in $x$. Inversion kills the $y$ component and the cubic action on $x$ keeps precisely $x^{3j}$. The same argument on slightly larger discs gives the dagger assertion. Every $Z$ in the unit disc is attained after a finite scalar extension by solving the two integral equations for $x,y$. The fixed normalizations and the integral ordinary congruence for the input show that the coefficients in (1) are integral, even though $\lambda$ can have valuation $-1$.

Writing $D=d/\omega$ gives $D(y x^{3a-2})=(6a-1)x^{3a}+(6a-4)Cx^{3a-3}$ for $a\ge1$. Therefore $[Z^a\omega]=b_a[\omega]$. For any prime $v>3$, counting divisibility in the arithmetic progressions $6j+2,6j+5$, $0\le j<a$, gives
$$
                   v(b_a)\ge-\lfloor\log_v(6a+5)\rfloor.               \tag{5}
$$
Indeed at each prime-power level the counts differ by at most one. This proves convergence in (2). For completeness the polynomial identity modulo exact forms passes to the overconvergent sum: the coefficients of a primitive of $(Z^a-b_a)\omega$ are fixed scalars integral at $p$ times products of ratios $(6j-4)/(6j-1)$ over intervals and one inverse factor $6j-1$. The same prime-power count on an interval shows loss $O(\log_p(a+2))$. The powers of $-C$ are units at the study place. Thus the primitive series converges on a slightly smaller strict neighbourhood. The beta integral follows from the ratio of successive moments, including $b_0=1$.

## Global denominator and size at finite precision

Use the [torsion-pole replacement with bounds on all finite places](../notes/2026-12-14-uniform-external-denominators-on-an-entire-fixed-cm-torsion-tower-for-rational-approximants-to-the-original-inert-fermat-differential.md). In its notation $d=p^2-1$, $b=\lceil H/d\rceil$, $L=H-1+b$, $M=2NL$, $s_H=H-\lfloor\log_p H\rfloor-1$, $k_H=M+s_H$, $U=k_H(N^2-1)$. Take its actual rational approximant $g_H$ with precision $s_H$. Now form $P_H$ by replacing $f$ by $g_H$ in (1). Its only pole as a function on $E$ is $O$, of order at most $k_H$: pushing along an étale isogeny in characteristic zero does not increase the largest input pole order. All the input poles belong to $E[N]$. Hence
$$
     P_H\in\mathbf Q[Z],\qquad \deg P_H\le k_H/6,\qquad
               v_{\rm Gauss}(F-P_H)\ge s_H.                             \tag{6}
$$
In particular the degree in this last step is $O(pH)$, even though the construction prior to pushing uses $U=O(p^3H)$ cusp coefficients. This distinction matters for the archimedean budget.

The coefficients of $P_H$ have common denominator dividing
$$
 \mathcal D_H=C_q^{\,U+dL+H+1}\,p d\ \operatorname{lcm}(1,\ldots,H)\ N^{k_H+2},
                                                                        \tag{7}
$$
for a fixed sufficiently divisible integer $C_q$. Indeed at the vertical generic point of a good integral elliptic curve the division polynomial $\psi_N$ has content between zero and $v(N)$, as proved using its leading coefficient. The numerator of $g_H$ has the global denominator proved there. The finite flat isogeny $[N]$ is dominant on the special fibre even in residue characteristics dividing $N$. The unnormalized trace therefore preserves the generic integral bound: the preimage of the vertical generic valuation consists of vertical generic valuations, or equivalently one can work with the trace of the finite integral algebra there. Normalizing loses at most $2v(N)$. Away from the fixed old primes the vertical valuation of a polynomial in $Z$ is its coefficient Gauss valuation since $Z$ has nonconstant reduction. At an old place use the fixed potentially good model and its integral basis of $L(k_H O)$; changing back to the fixed Weierstrass basis costs at most a fixed number to the power $O(k_H)$, absorbed by $C_q^U$. Taking the six-term average costs only a fixed denominator. This proves (7) also when $\ell\mid N$ is inseparable on the special fibre.

On the complex curve take $|Z|=2$. The corresponding output points stay in a compact set away from $O$. For each $[N]R=P$ the same division-polynomial Green identity as in the torsion-pole replacement bounds $\log^+|g_H(R)|$ by
$$
                       O_q(U\log(p+2)+dL\log(U+2)+H).
$$
Here $\lambda_\infty([N]R)$ is bounded independently of $N$, and the pole degree of the numerator at $O$ cancels the higher $N^2\lambda_\infty(R)$ term. Taking the normalized traces, averaging, and using Cauchy's estimate on this fixed circle proves the same bound for $\log^+\sup_{|Z|\le1}|P_H(Z)|$. Since the beta measure has total mass one, it bounds also the logarithmic absolute value of the rational number $L_H=\Lambda(P_H)$, where $\Lambda(Z^a)=b_a$. By (5) an integer clearing the denominator of $L_H$ is
$$
                 \mathcal D_H\,\operatorname{lcm}(1,\ldots,k_H+5).
                                                                        \tag{8}
$$
The primes two and three are harmless in (5), since every linear denominator $6j+5$ is prime to both. These conclusions have no auxiliary division tower or auxiliary spectral-polynomial denominator.

For the precision, successive polynomials in (6) differ by a multiple of $p^{s_H}$ coefficientwise and have degree at most $k_{H+1}/6$. Thus
$$
 v_p(\lambda-L_H)\ge
       \inf_{j\ge H}\{s_j-\lfloor\log_p(k_{j+1}+5)\rfloor\}
                   =H-O(\log_p(H+1)+1).                               \tag{9}
$$
The equality specifies the growth of the stated lower bound, with absolute implied constants for large $p$. For the passage to $\Lambda(F)$ one can use overconvergence and (5) directly: for $a>\deg P_j$ the first subsequent polynomial of large enough degree has coefficients divisible by $p^{s_j}$, and $k_j=O(pj)$, giving a uniform convergent tail after applying $\Lambda$. In particular the lower bound in (9) is nonnegative at $H=2$ for $p$ sufficiently large. For example $k_{j+1}+5\le 4(p+1)(j+2)$, which for $2\le j<p$ is strictly below $p^j$ for large $p$. For $j\ge p$ use $j-\lfloor\log_p j\rfloor\ge j/2$. Equations (7)–(9) give a rational finite reading of the signed original scalar with a global denominator and archimedean bound. They make no assumption about its nonvanishing and are not sufficiently small to force it by the product formula.

## The first digit and its fixed three-isogeny

For $H=2$ we have $k_2=4N+1$ and $\deg P_2\le4r$. Write $P_2=\sum_{a=0}^{4r}u_a Z^a$. In the product for $b_a$, the denominator first contains $p$ at $a=r$, the numerator first contains $p$ at $a=4r$, and no other multiple occurs in either progression before these cutoffs. More explicitly the first divisible terms are $6(r-1)+5=p$ and $6(4r-1)+2=4p$; the next denominator multiple is $7p$. Hence at $a=r+j$, $0\le j\le3r-1=h_0$, the reduction of $p b_a$ is
$$
   \tau_p\,\frac{(1/2)_j}{j!}
       =\tau_p\,(-1)^j{h_0\choose j}\quad\text{in }\mathbf F_p.
$$
All other coefficients $p b_a$ in this finite range vanish on reduction. By (9), $p\lambda\equiv p\Lambda(P_2)\bmod p$. Reversing the binomial coefficients shows this digit equals $(-1)^{h_0}\tau_p$ times the coefficient of $Z^{4r-1}$ in $(1-Z)^{h_0}P_2$. Multiply by $Z^{2r-1}$ and sum over $\mathbf F_p^\times$. The lowest resulting exponent is positive and the highest is below $2(p-1)$. Thus only exponent $p-1$ contributes, with multiplier $-1$. Now $2r-1=(p-2)/3$, $P_2(z)\equiv F(z)\bmod p$ by (6), and $(1-z)^{h_0}=\eta(1-z)$. This proves (3).

Apply the same polynomial calculation to the constant one: its signed sum in (3) vanishes exactly in the residue field. One may therefore replace $\bar F$ by $\bar F-\bar F(0)$ in that sum. Because $p\equiv2\bmod3$, cubing is bijective on $\mathbf F_p^\times$ and $z^{(p-2)/3}$ is the inverse of its unique cube root. Put $z=x^3/432$. Its inverse cube root is $c/x$. The identity $-432=-3\cdot12^2$ gives $\eta(1-z)=-\eta(x^3-432)$, since $-3$ is a nonsquare. The difference of the numbers of solutions over $\mathbf F_p$ to $y^2=x^3-432$ and $-3y^2=x^3-432$ is $2\eta(x^3-432)$. Both $x=0$ contributions are zero with our definition of $G$. Identifying the second curve over $\mathbf F_{p^2}$ by $(x,y)\mapsto(x,\delta y)$, the sum in (3) becomes $-c/2$ times the difference of the $G$-sums over the $+1$ and $-1$ Frobenius eigengroups, omitting $O$ on each. Both groups have order $N=p+1$ by the inert trace zero. Their points all belong to $E[N]$.

The CM isogeny $[\delta]$ anticommutes with geometric or arithmetic $p$-Frobenius on these groups. Its nontrivial kernel points have $x=0$, $y=\pm12\delta$, and are on the minus line. Consequently it induces an isomorphism from the full plus *group of points* to the full minus group, even on their $3$-primary parts. This gives (4). With the conventions above its induced map on $Z$ is
$$
              Z\longmapsto-\frac{(Z-4)^3}{27Z^2}.
$$
Indeed $x([\delta]P)=-(x^3+4C)/(3x^2)$ by the three-isogeny formula with kernel $x=0$ and leading multiplier $\delta^{-2}=-1/3$. Finally (1) at any of the nonzero output points in (4), or at $Z=0$, only uses true values at reductions of $N^2$-torsion: $Z=0$ itself corresponds to points in $E[\delta]\subset E[N]$. Every such nonzero output has preimages disjoint from the excluded centres $S$. One can take the canonical prime-to-$p$ lifts when computing its reduction. Thus (4) is a sum of the original, fully marked source values with the stated fixed weight. It remains open to prove that this particular sum, or the full reading (2), is nonzero at infinitely many study primes.
