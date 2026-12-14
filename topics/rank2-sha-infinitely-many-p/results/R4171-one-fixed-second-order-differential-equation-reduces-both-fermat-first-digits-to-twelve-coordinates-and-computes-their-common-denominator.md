# R4171 — One fixed second-order differential equation reduces both Fermat first digits to twelve coordinates and computes their common denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-second-order-differential-equation-reduces-both-fermat-first-digits-to-twelve-coordinates-and-computes-their-common-denominator.md)。以下保留全部证明正文。

# One fixed second-order differential equation reduces both Fermat first digits to twelve coordinates and computes their common denominator

Use the fixed genus-one modular curve $X=X_0(27)$, its divisor $C$ of six cusps, and the normalized differential $\omega=f_0\,dq/q$ of the conductor-$27$ Fermat curve. Write $D=d/\omega$ and let $\partial_q=q\,d/dq$. For every sufficiently large inert prime $p$, let $H=A/f_0^{(p-1)/2}$ as in the [supersingular pairing for the two actual Fermat digits](../notes/2026-12-14-a-fixed-weight-two-supersingular-pairing-and-a-unit-inverse-square-trace-for-the-original-fermat-first-digits.md). That pairing uses the rational functions $R_{q,p}$ for the two colors $q=19,37$; in a Fourier expansion the letter $q$ continues to denote the parameter at infinity.

Define one rational function in characteristic zero by the Fourier expression
$$
 b=\frac{2f_0\,\partial_q^2 f_0-3(\partial_qf_0)^2}{4f_0^4},
 \qquad \mathscr L S=D^2S-bS .
$$
This defines a fixed map $\mathscr L:L(C)\to L(3C)$ on $X$ and a fixed rational vector space
$$
                 \mathcal V=L(3C)/\mathscr L L(C),
                           \qquad \dim\mathcal V=12.                   \tag{1}
$$
For every sufficiently large inert $p$ the two true numerators and the true denominator of the supersingular pairing can all be reduced to classes in $\mathcal V\bmod p$ by removing cusp poles with this same operator. In the whole stated pole range no leading coefficient in this reduction is divisible by $p$. The characteristic-$p$ trace that evaluates the resulting classes is the original signed trace on the supersingular set.

Fix any rational second-kind differential $\eta$ on $X$ with only a double pole at infinity and leading coefficient one in the parameter $q$. Write $a_p(\eta)=[q^{p-1}](\eta/dq)$. Then the denominator admits the separate evaluation
$$
             a_p(\eta)\ne0\bmod p,\qquad
             \sum_{H(P)=0}\frac1{D H(P)^2}=\frac1{a_p(\eta)}\bmod p.    \tag{2}
$$
Here and below $1/DH(P)^2$ means $1/(DH(P))^2$. In particular the one common denominator for the two original curves is determined by a fixed rational differential, with no Hecke projection.

## The fixed equation and the local supersingular residue

To verify that $b$ descends, in the complex upper half plane take $e(\tau)^2=f_0(\tau)$. The invariant differential of the genus-one curve has no zeros, hence this square root exists in the upper half plane. The functions $e,\tau e$ are transformed together by constant matrices under $\Gamma_0(27)$, since $e$ has weight one up to sign. Their Wronskian for $D$ is $e^2D\tau=1/(2\pi i)$. They consequently satisfy a scalar equation $D^2 y=b y$. Computing $D^2e/e$ gives the displayed Fourier expression. This proves modular invariance, and the rational Fourier expansion gives rational descent. Near any cusp use its local modular frame with $f_0$ of exact order one as a weight-two form. In the translated basis of solutions the first solution is a constant times $t^{1/2}$ times a unit in a uniformizer $t$. The second may include a logarithm. If $d_0=Dt(0)$, the leading term of $b$ is $-d_0^2/(4t^2)$. The operator and these leading terms spread out away from finitely many primes, also at the conjugate cusps.

At infinity in characteristic $p$ the Fourier expansion of $H$ is $f_0^{-(p-1)/2}=e^{1-p}$. The derivation kills $p$th powers, so the rational relation
$$
                              D^2 H=bH                               \tag{3}
$$
holds by the Fourier expansion principle. This also proves the equation without needing a comparison of integral Gauss–Manin frames in varying characteristic. Every zero of $H$ is simple. Using $H$ as uniformizer there, compute
$$
 \operatorname{Res}_P\frac{S\omega}{H^3}
  =\frac12\left(\frac{1}{DH}D\right)^2
                         \left(\frac{S}{DH}\right)(P)
  =\frac{(D^2S-bS)(P)}{2(DH(P))^3}.                                  \tag{4}
$$
Indeed $D^2H(P)=0$ and $D^3H(P)=b(P)DH(P)$ by (3). In particular this calculation retains the denominator cube of the actual trace.

## The uniform reduction of both actual inputs

Let $h=(p+1)/2$ and consider $S\in L((h-2)C)$. At each cusp $H$ has a pole of order $h-1$, and $\omega$ neither vanishes nor has a pole. Thus $S\omega/H^3$ is regular at the cusps and has no poles outside the zeros of $H$. The global residue theorem in (4) gives
$$
   \sum_{P\colon H(P)=0}
              \frac{(\mathscr L S)(P)}{(DH(P))^3}=0.                  \tag{5}
$$
Each $R_{q,p}$ has poles of order at most $h$ at $C$: it is a weight-$p+3$ cusp form divided by $f_0^{(p+3)/2}$. The same pole bound holds for $DH$.

At a cusp the coefficient of $t^{-j-2}$ in $\mathscr L S$ for leading term $s\,t^{-j}$ is $s d_0^2(j+1/2)^2$. This is a unit times $s$ for $0\le j\le h-2$. For $2\le j\le h-2$, the leading coefficients in $L(jC)$ at all six cusps can be prescribed independently: the obstruction is in $H^1(X,\mathcal O((j-1)C))=0$. This works over the ground field as well, using the residue algebras of the cusps. Successively subtract $\mathscr L S$ to lower all poles of an input in $L(hC)$ to order at most three. If the image under $\mathscr L$ of an element of $L((h-2)C)$ has order at most three everywhere, the same leading-coefficient computation shows that this element belongs to $L(C)$. The latter operator is injective: any pole of order one forces a pole of order three, and a nonzero constant gives a pole of order two. This proves the field-level isomorphism, in every such characteristic,
$$
       L(hC)/\mathscr L L((h-2)C)
                      \simeq L(3C)/\mathscr L L(C).
$$
The map from the right to the left is induced by inclusion. The characteristic-zero right-hand side has dimension $18-6=12$ by genus-one Riemann–Roch. The fixed two spaces and the fixed injective map commute with reduction outside a finite set, by the cohomology of positive-degree line bundles and the displayed leading-coefficient test. Equations (4)–(5) therefore compute the true numerator and denominator of the original pair from (1). The resulting two numerator classes and the trace functional on (1) still depend on $p$.

## A fixed differential evaluates the denominator

At the cusp infinity, $q$ is a uniformizer with $\omega=(1+O(q))dq$. The trace of Frobenius of $X$ is zero at an inert good prime, since its weight-two eigenform is the original CM form. In particular $[q^{p-1}](\omega/dq)=a_p(f_0)=0$. By the genus-one principal-parts residue criterion there exists a rational function $x_p$ over $\mathbf F_p$ with its only pole at infinity and
$$
                             x_p=q^{-p}+O(q).
$$
The obstruction to the specified principal part is its residue against $\omega$, which vanishes as just computed, and the constant term may then be set to zero. Its differential is holomorphic, so $D x_p=c_p$ is constant. If $c_p=0$, perfection of the ground field would make $x_p$ a $p$th power in the curve's function field. Its root would have a single simple pole, impossible on an elliptic curve. Thus $c_p$ is a unit. The expansion is $x_p=q^{-p}+c_p q+O(q^2)$.

Apply (4) to $S=x_pH$, now accounting for its cusp contribution. Equation (3) gives $\mathscr L(x_p H)=2c_p DH$. The differential there is $x_p\omega/H^2$. It is regular at all other cusps. At infinity $H=q^{-(p-1)/2}(1+O(q))$ and its residue is exactly one. Summing residues gives $\sum(DH(P))^{-2}=-1/c_p$. Finally $\eta=(q^{-2}+O(1))dq$, since its single pole has residue zero. Such a fixed rational $\eta$ exists by Riemann–Roch. The sole possible pole of $x_p\eta$ is at infinity, so
$$
            0=\operatorname{Res}_\infty(x_p\eta)=a_p(\eta)+c_p .
$$
This proves (2), independent of the choice of $\eta$: adding a multiple of $\omega$ changes its indicated coefficient by a multiple of $a_p(f_0)=0$. One also has the exact Cartier identity $\operatorname{Cartier}(\omega/H^2)=\omega$ by the expansion $f_0^p\,dq/q$ at infinity.

If $[R_{q,p}]$ denotes the reduced class and $\tau_p$ the trace of its values divided by $(DH)^3$, the original signed first digit is $-a_p(\eta)\tau_p([R_{q,p}])$. The common prefactor is nonzero at every sufficiently large inert prime. Establishing nonvanishing of the two marked numerator evaluations on an infinite set of primes remains necessary for the original usual Tate–Shafarevich finiteness conclusion at these study primes.
