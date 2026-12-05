# R17. The full two-weight determinant from one fixed cusp and a common Gaussian Fourier sequence

**已证明（中间结果）。主目标尚未证明。**

Use the actual conductor-800 weight-two vectors, the common $b=1$ source $S$, its marked origin $O$, and $X=T/B,\ H=t/X,\ M=p+1$ as in [R14](R14-four-fixed-germs-for-the-original-two-weight-determinant.md). The prime $p\equiv3\bmod4$ is sufficiently large and good. Let $f_{d,n}=[X^n]J_d$ for the actual based elliptic logarithms. We give a one-cusp computation of
$$
          W_p=f_{137,2M}f_{219,M}-f_{137,M}f_{219,2M}\pmod {p^4}.
$$
This is the threshold of the simultaneous usual-primary failure in [R28](../../Astra-ShaPair-94578025-20261204/results/R28-all-true-central-two-column-minors-and-bounded-cancellation.md). The formula retains all Fourier frequencies in its required precisions. Their unramified Hecke coefficients come from one elliptic theta series on both rows.

## Two integral level-one multipliers

Take the genuine odd angular parameter $Z(t)$ of tangent one and put $d_p=[X^{M+1}]t(X)$. Its expansion in the period coordinate is $Z=X(1+d_pX^M+O(X^{2M}))$. Write $\operatorname{pp}_t$ for the sum of *strictly negative* powers in the Laurent expansion at $t=0$. Define
$$
 \begin{split}
 Q_{1,p}&=\operatorname{pp}_t\frac{Z^{-M}}{M}
          =\operatorname{pp}_t\frac{(H/t)^M}{M},\\
 Q_{2,p}&=\operatorname{pp}_t\frac{Z^{-2M}}{2M}
          =\operatorname{pp}_t\left(\frac{(H/t)^{2M}}{2M}
                                      -d_p(H/t)^M\right).                \tag{1}
 \end{split}
$$
The right-hand expressions show these are global rational polynomials in $t^{-2}=cj/(j-1728)$, with no constant term and rational coefficients in this common primitive chart. Indeed the discarded formal terms are regular at $t=0$. The original $Z(t)$ is an *integral* odd uniformizer with integral inverse in $t$. The left sides of (1) therefore give $p$-integral coefficients, including the full cancellation in $Q_{2,p}$. The pole orders in the $t$-line are at most $M,2M$, respectively. These multipliers are regular at the cusps.

For any genuine pullback differential $\omega=dJ$ regular at $O$ with based primitive, the characteristic-zero residue rule yields
$$
 \operatorname{Res}_O(Q_{1,p}\omega)=[X^M]J,\qquad
 \operatorname{Res}_O(Q_{2,p}\omega)=[X^{2M}]J-Md_p[X^M]J.            \tag{2}
$$
This uses the coefficient of $Z^{-1}$ and the same change of coordinate for every input. No contact-order condition is needed. Hence the determinant of the second then first residue columns on the two actual rows is exactly $W_p$. Their first entries lie in $pW$ and the second entries are integral, where $W$ is the good unramified marking ring. The first assertion is the original torsion-numerator divisibility. The shear coefficient $d_p$ need not be integral: its possible $p$-denominator is retained in the full second expression in (2). In particular that term cannot be dropped merely because the first residue is divisible by $p$.

## A fixed cusp through the fourth power

Choose the common cusp $Q$ standard at $3$ and in the split Weyl frames at $137,73$ from [R15](R15-original-fourier-sectors-and-the-exact-219-projection.md). It lies over a discriminant value of $t$. Spread out one fixed separator $s$ on $S$ as in [the original fixed-cusp construction](../../Astra-ShaPair-94578025-20261204/results/R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md), with its only pole at $Q$, of some order $a$. At $O$ take $s=1+O(t^3)$, and at each other point $x$ of the fiber $t=0$ impose $\operatorname{ord}_x s\ge3\operatorname{ord}_x t$. Such a function exists by Riemann–Roch on the fixed projective fine curve. For $h=3,4$ let
$$
                      B_{p,h}=1-(1-s^p)^h.
$$
At $O$, the reduction of $s^p-1$ starts in degree at least $3p$. In $W[[t]]/(t^{2p+2})$ its image belongs to $pW[[t]]/(t^{2p+2})$, so $B_{p,h}-1$ belongs to $p^h$ there. This pays the entire principal part of either $Q_{r,p}$. At the other points of $t=0$, the polynomial $1-(1-u)^h$ is divisible by $u$; the zero of $s^p$ has order at least $3p\operatorname{ord}_x t>(2p+2)\operatorname{ord}_x t$. Thus the exterior residue theorem gives, for any of the fixed integral holomorphic differentials used here,
$$
 L_{r,h}(\omega):=-\operatorname{Res}_{Q}(B_{p,h} Q_{r,p}\omega)
        \equiv \operatorname{Res}_{O}(Q_{r,p}\omega)\pmod {p^hW}.       \tag{3}
$$
The sole permitted remaining pole is at this same $Q$.

In the fixed Tate coordinate $q=\exp(2\pi iz/w_Q)$, with the same root choice for every object, write
$$
 B_{p,h}=\sum_{m\ge-hap} b_{p,h,m}q^m,\quad
 Q_{r,p}=\sum_{k\ge0}c_{r,p,k}q^{kw_Q},\quad
 \omega=\sum_{n\ge1}A_{\omega,n}q^n\,dq/q.
$$
The second expansion uses the level-one property. The coefficient formula is
$$
 L_{r,h}(\omega)=-\sum_{j=1}^{hap} b_{p,h,-j}
          \sum_{\substack{k\ge0\\j-kw_Q>0}}c_{r,p,k}A_{\omega,j-kw_Q}.
                                                                         \tag{4}
$$
Both frequency bounds are linear in $p$. Formula (4) counts distinct Fourier positions; direct evaluation can have quadratically many pairwise summands. The Laurent weights are those of the full $1-(1-s^p)^h$. In particular all $j$ in the range occur as candidates; the first-digit Frobenius restriction $p\mid j$ cannot be used at these precisions. Through the simultaneous-failure modulus one has
$$
 W_p\equiv
  L_{2,3}(\omega_{137})L_{1,4}(\omega_{219})
 -L_{1,4}(\omega_{137})L_{2,3}(\omega_{219})
                              \pmod {p^4W}.                           \tag{5}
$$
The second-column error $p^3W$ multiplies a first-column entry in $pW$, and the first-column error $p^4W$ multiplies an integral entry. The signed residues include the normalizations in (1).

## One dyadic vector for all the required marked coefficients

The normalized local test lines at $2$ can be combined without changing any entry in the residue matrix (2). The genuine finite toric character is $\xi_{d,0}=\chi_d\theta_5^{-1}$ on $I=\mathbf Q(i)$, with the rational quadratic character pulled back by norm. At $2$, both $137$ and $73$ are squares in $\mathbf Q_2^\times$; both primes are $1\bmod8$. Hence the ratio of the two toric characters at $2$ is $\chi_3\circ N=\chi_{-3}\circ N$. The equality holds because the character of $I/\mathbf Q$ is trivial on norms. The rational character of $-3$ at $2$ is unramified quadratic. Its norm pullback is still unramified quadratic on $I_2^\times$, since the residue degree of $I_2/\mathbf Q_2$ is one. In particular the two true test lines agree on compact Gaussian units and have opposite eigenvalues on $\beta_2=1+i$.

Fix compatible factorizations of the two pure tensors of [R67](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md) in the same Whittaker model; fixed constants of their original normalization are retained row by row. Let $v_{2,*}$ be the sum of the two specified dyadic factors in those factorizations. Consider first the rest of either row unchanged. The correct dyadic factor gives eigenvalue one on global $\beta_f$, by the original comparison's principal-idele calculation. Changing just its $2$-factor to the other one gives eigenvalue minus one there. Indeed $\beta$ is a unit at every other finite place, where the unchanged test has its given compact torus character. Automorphy at the marked square identifies translation by this rational torus element with rotation $X\mapsto iX$ or its inverse, also after $b=3$ transport. All $4\mid m$ positive coefficients of the based primitive of this extra component therefore vanish in characteristic zero. The same assertion holds for the contracted holomorphic differential, since the group operations and pullback of the invariant differential are linear. Thus replacing either original dyadic factor by $v_{2,*}$ preserves every such marked coefficient. The common framing at $2$ is the simultaneously transported Gaussian framing of the two genuine tensors.

For $219$, further replace its $3$-factor $w$ by the fractional projection $(1-e_U)w$ of R15 and multiply the differential by $3/2$. The same-mark even-coefficient proof there still applies to $v_{2,*}$: the two dyadic lines have identical action on the unit $i_2$, so the away-from-$3$ product on the global unit $i$ is still one. Hence all coefficients used in (2) remain the exact original ones. Call the resulting fixed differentials $\widetilde\omega_d$. They are again holomorphic forms in the original weight-two representation and are integral after omission of finitely many primes. By (2) and (3), both $\omega_d$ in (5) may equally be replaced by these $\widetilde\omega_d$. They need no Selmer interpretation of their own.

## The common arithmetic sequence inside every convolution

Let $\ell_{137}=137,\ \ell_{219}=73,\ D_{137}=137^2,\ D_{219}=3\cdot73^2$. Use the Weyl frame at these two split primes and the standard $3$-frame at $Q$. At $5$ use the identical one-ramified-constituent Kirillov line of the two original vectors; the choice of split component is the same and the unramified character $\chi_d$ at $5$ does not change this test line. Let $W_{2,*},W_5$ denote the two fixed common Whittaker restrictions in the chosen cusp frame. All other primes outside $3,73,137$ are spherical, except a possible change of frame that can be taken to fix the specified vectors by the same tame congruences. Put
$$
           \Lambda(y)=2^{v_2(y)}5^{v_5(y)}W_{2,*}(y)W_5(y)
              \qquad(y\in\mathbf Q_{>0}).
$$
Write $\chi_\ell$ for the quadratic character of $\mathbf F_\ell^\times$. In row $d$, take the frequency $y=n/w_Q$ only if $v_{\ell_d}(y)=-2$, and in row $219$ require also $v_3(y)=-1$. Require $v_q(D_d y)\ge0$ at every prime $q\nmid10$. On this support define the positive integer
$$
                         m_d(y)=\prod_{q\nmid10}q^{v_q(D_d y)}.
$$
There exist fixed nonzero row constants $C_d$, incorporating the chosen differential, cusp width, rational contractions, and the active Gauss constants, such that
$$
 A_{\widetilde\omega_d,n}
 =C_d\,\chi_{\ell_d}(\overline{\ell_d^2y})\,
          \Lambda(y)\,a_{m_d(y)}(A).                                    \tag{6}
$$
Off the indicated support the coefficient is zero. The same $a_m(A)$ in both rows is the ordinary normalized weight-two coefficient of $A:y^2=x^3-5x$, for $m$ prime to $10$. Thus it is the sum of the algebraically normalized Gaussian CM ideal character of $A$ on integral ideals of norm $m$. This is the original automorphic induction underlying the conductor-800 comparisons.

For verification, at the active split prime the integral Weyl calculation in R15 gives a fixed Gauss constant times $\chi_{\ell_d}(\overline{\ell_d^2y})$, with exact valuation $-2$. At $3$ in row $219$ its fractional projection has one fixed nonzero Whittaker value on $v_3(y)=-1$, since $W^\circ(3y)=1$ and $W^\circ(y/3)=0$ there. At every other prime $q\nmid10$ the spherical restriction depends only on $v_q(y)=v_q(D_dy)$. For $q\mid D_d$ the modified factor just removed is at $v_q(D_dy)=0$, so it corresponds to the normalized spherical unit value of one in the following product. In the unitary adelic normalization, for a good unramified place $q$,
$$
          W_q^\circ(q^r)=\frac{a_{q^r}(A)}{q^r}\quad(r\ge0).
$$
This follows from the spherical recurrence and the weight-two Satake roots, or by comparing the archimedean factor $y e^{2\pi i y z}$ with the normalized newform's Fourier expansion. Hence the product away from $2,5$, after the displayed local changes, is $a_{m_d(y)}(A)/m_d(y)$. The same archimedean weight-two factor contributes $y$, and $y/m_d(y)=2^{v_2(y)}5^{v_5(y)}/D_d$. The conversion $dz=(w_Q/2\pi i)dq/q$ and $D_d^{-1}$ are fixed scalars. These identities prove (6). The Whittaker normalizations can equivalently be calibrated by one nonzero algebraic Fourier coefficient in each rationally normalized vector; the fixed constants cause no moving $p$-factor.

In the inner sum in (4), $y$ varies by integers from $j/w_Q$. The active negative valuations, and the residue of $\ell_d^2 y$ at $\ell_d$, are fixed throughout any surviving convolution. Thus the Gauss factor in (6) may be pulled out as $\chi_{\ell_d}(\overline{\ell_d^2j/w_Q})$. The remaining arithmetic factors are precisely the fixed function $\Lambda(j/w_Q-k)$ and the one Gaussian ideal sum at $m_d(j/w_Q-k)$. Neither the first-digit factor $\chi_{\ell_d}(p)$ nor the same $m$ for all $k$ is asserted. The rows sample the common sequence on different progressions, with different fixed denominator scales $D_d$. Together (3)–(6) compute the same original determinant modulo $p^4$; bounding the simultaneous cancellation in these actual finite sums for infinitely many $p$ remains open.


## Every nonzero Fourier input in the full determinant range is a study-prime unit

In (4) one has $1\le n=j-kw_Q\le4ap$. Hence $m=m_d(n/w_Q)\le C p$ for a constant depending only on the fixed level and the two $D_d$. Indeed $v_2(n/w_Q),v_5(n/w_Q)$ have fixed lower bounds. The same assertion holds for the two replaced differentials in (5), for which (6) has one common unramified arithmetic sequence.

For all $m$ coprime to $10$ one has $\lvert a_m(A)\rvert\le \tau(m)\sqrt m$: in the CM ideal sum each summand has absolute value $\sqrt m$ and there are at most $\tau(m)$ ideals. The elementary divisor bound $\tau(m)\ll_\epsilon m^\epsilon$ with $\epsilon<1/2$ shows $\lvert a_m(A)\rvert<p$ in the whole range for sufficiently large $p$. These coefficients of the rational elliptic newform are rational integers. Moreover $a_m(A)=0$ precisely when an inert Gaussian prime occurs in $m$ to an odd power. At an inert $q$, the Euler factor is $(1+qT^2)^{-1}$. At a good split $q$, the roots $\alpha,\bar\alpha$ of the Euler factor generate the two distinct primes of $I$ over $q$, up to units and conjugation. Thus $\alpha/\bar\alpha$ is not a root of unity and $(\alpha^{r+1}-\bar\alpha^{r+1})/(\alpha-\bar\alpha)\ne0$ for each $r\ge0$. Multiplicativity proves the characterization. In particular every nonzero $a_m(A)$ in (4) is a $p$-unit.

The fixed exceptional factor introduces no moving prime divisors on its nonzero values. The conductor $800=2^5\cdot5^2$ gives local exponent five at $2$ and the central character is trivial. A principal series with trivial central character has exponent $a(\chi)+a(\chi^{-1})=2a(\chi)$; a Steinberg twist has exponent one when its character is unramified and $2a(\chi)$ otherwise. Neither is five, so the generic local representation is supercuspidal. See [R. Schmidt, *Some remarks on local newforms for GL(2)*, conductor table at the end of §1.2, p. 8, and §2.4 on the Kirillov model](https://math.ou.edu/~rschmidt/papers/gl2.pdf#page=8). Its Kirillov model is compactly supported on $\mathbf Q_2^\times$, so the smooth $W_{2,*}$ has only finitely many nonzero values and the possible $v_2(y)$ in its support also form a finite set. At $5$, in the chosen frame the test is $\mu(y)|y|_5^{1/2}1_{\mathbf Z_5}(y)$, up to a fixed scalar; the cusp at $5$ may be chosen in that integral split diagonalization simultaneously with the other prescribed frames, adjusting a diagonal unit to obtain determinant one. The unit character takes finitely many values. The factor at $5$ in $\Lambda(y)$ is therefore, on its support, a fixed unit-character value times a nonnegative power of the single algebraic number $\sqrt5\,\mu(5)$. All fixed constants and all these finitely many nonzero algebraic values are units outside a fixed finite set of rational primes.

Consequently, for every sufficiently large good inert $p$ and *each* Fourier input of the two common-sequence rows in the complete $p^4$ computation (4)–(5), $A_{\widetilde\omega_d,n}$ is either zero or a $p$-unit. Its zero set is given by the support in (6), the fixed local exceptional factors there, and the inert odd-exponent criterion just proved. If $p\mid n$ then $p\mid m_d(n/w_Q)$ on the putative support, and $m_d(n/w_Q)\le Cp<p^2$ for large $p$, so this input is exactly zero. This removes individual nonzero Gaussian coefficients as a source of extra divisibility. The residue kernels and signed sums in (4) can still cancel modulo the study prime.

## Registered source versions and scope

The marked two-weight determinant is #52 R28, `e8fd78dfa270c68b10a3340138f45b57851714cb`; the actual first-digit separator and signed residue comparison are #52 R20 supplement, `a4e4e66999d21d0674e979f0dbad5a11340d0708`. Our [R15](R15-original-fourier-sectors-and-the-exact-219-projection.md), `55c07fb619da2bd041dae8e7ccb4436f815b7d06`, supplies the exact finite test-vector identities. The independent global integral form of the same determinant is [R16](R16-global-integral-operators-for-the-original-two-weight-determinant.md), `f796f7e5d2d459a9af91fd731de9600c85d8d0a3`. All modified differentials here are used only through their proved equalities with the original marked coefficients. No claim about a changed Selmer group is substituted for the usual groups of the problem.
