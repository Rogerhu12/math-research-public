# R20 — Both original secondary digits in one explicit genus-three Cartier matrix

**已证明，中间结果。主目标尚未解决。** A nonzero first row below is a sufficient single-prime witness. No infinite-prime assertion, or converse from a zero first digit, is made.

Use the two genuine conductor-$800$ maps, with the original finite toric markings transported to the same $b=1$ source, from [R6](R6-single-original-secondary-reading-with-minimum-valuation.md). Work on their original target $A:y^2=x^3-5x$ with $\omega_A=dx/(2y)$ and target coordinate $w=-x/y$. No scale to the different Kronecker target is used. Write $J_d=\log_A P_d$ for their based primitives and $X$ for the fixed common period coordinate of tangent one in $t$. At each good inert $p$ put $M=p+1$, $s=M/4$ and $e=(p-1)/2$. Use the original integral angular coordinate $Z$, the marked radial first-node value $x_*$ and the actual secondary $T(J_d)$ in [R67, first divided digit](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-first-divided-digit-on-the-elliptic-miller-divisor.md), with its common-target application and signs in [R3](R3-fixed-characteristic-zero-germs-for-the-original-divided-elliptic-coefficient.md). Those results give $\overline{T(J_d)/(p^2 x_*^2)}=[Z^{2M}]J_d\bmod p$. In particular a nonzero value, via the original signed comparison and its usual local conditions, proves usual finiteness at this $p$. For each row define the fixed global unit formal series and finite polynomial
$$
 H_d(w)=w/X^4,\qquad d_p=[X^{M+1}]t(X),\qquad
 Q_{p,d}(u)=\left[\frac{(H_d^{2s}\bmod w^{2s})}{2s}
       -4d_p\, w^s(H_d^s\bmod w^s)\right]_{w=u^2}.
$$
Here $w=w(P_d)$ is used when expressing $H_d$ on the source, and the fourth-order symmetry makes $w$ an étale parameter in $X^4$. The coefficients lie in one fixed number field, and reduction is applied to the full displayed difference. The variable $u$ is the same target variable on both rows. Form
$$
 {\cal M}_p=
 \begin{pmatrix}
  [u^{p-1}]\,Q_{p,137}(u)(1+20u^8)^e&
  [u^{p-1}]\,Q_{p,219}(u)(1+20u^8)^e\\
  [u^{3p-1}]\,Q_{p,137}(u)(1+20u^8)^e&
  [u^{3p-1}]\,Q_{p,219}(u)(1+20u^8)^e
 \end{pmatrix}\bmod p .                                                    \tag{1}
$$
For all sufficiently large good inert primes (1) is the coefficientwise Frobenius of the actual Cartier matrix on two independent input differentials on the fixed curve
$$
                          D:\ v^2=1+20u^8 .
$$
The **first row** consists precisely of the original values $T(J_d)/(p^2x_*^2)\bmod p$. Thus a nonzero first row proves usual finiteness for at least one original curve at this prime. If both usual groups are infinite, the matrix has rank at most one and a nonzero polynomial combination of the two displayed inputs times $du/v$ is an exact rational differential on $D_{\overline{\mathbf F}_p}$. This is a rank implication for the actual common curve, not an assertion about the frequencies of these primes.

**Integrality and the actual marked jet.** In characteristic zero the finite angular average defining $Z$ is
$$
 Z(X)=M^{-1}\sum_{\zeta\in\mu_M}\zeta^{-1}t(\zeta X)
       =X(1+d_pX^M+O(X^{2M})).
$$
The coordinate $Z$ is integral with integral inverse in $t$. Write $z=Z^4$ and $w(P_d)=\psi(z)$; both $\psi$ and its inverse are integral by fourth contact and good reduction since the linear term is a unit. For $h(w)=w/\psi^{-1}(w)$ we have
$$
  h(w)^{2s}\equiv H_d(w)^{2s}-8s d_p w^s H_d(w)^s \pmod{w^{2s}}
$$
in characteristic zero, by $X^M=(w/H_d(w))^s$ and $h/H_d=(X/Z)^4$. Thus the whole $Q_{p,d}$ is integral, even when its separated terms are not, and its constant coefficient is $H_d(0)^{2s}/(2s)$, a unit. Moreover Lagrange inversion gives the exact identities
$$
    [u^{M-2m}]Q_{p,d}=\frac{1}{2s}[w^{2s-m}]h(w)^{2s}
                   =\frac{1}{m}[Z^{2M}]w(P_d)^m,\qquad 1\le m\le2s .
$$
All its other coefficients vanish.

**Curve and matrix.** Set $u^2=-x/y$, $v=2u^4x-1$ in its function field. One gets $u^4x^2-x-5u^4=0$ and $v^2=1+20u^8$, with inverse $x=(1+v)/(2u^4)$, $y=-x/u^2$. The original identity branch at $u=0$ has $v=1$. Implicit differentiation gives $v dx=-4x\,du/u$, hence $\omega_A=dx/(2y)=2u\,du/v$. Therefore $\omega_A/(2u)=du/v$ and the Cartier readout of each map can be computed on $D$ itself; on the normalized two-target cover the relevant differential is its separable pullback, with the same local quotient parameter at the specified mark. The degree-eight polynomial is squarefree at the good primes, and the smooth compactification has genus three. Since $1/v=(1/v)^p(1+20u^8)^e$, the coefficient rule for Cartier gives
$$
  \operatorname{Car}(Q_{p,d} du/v)
       =({\cal M}_{1,d}^{\,1/p}+{\cal M}_{2,d}^{\,1/p}u^2)\,du/v .
$$
Indeed $Q_{p,d}$ has even powers and total degree at most $p-1$; the product has even powers and total degree at most $5p-5$, and the only exponents $kp-1$ possible are $p-1$ and $3p-1$. Both resulting forms are holomorphic on $D$. Evaluating at $(0,1)$ proves the first-row identity. The case of a simultaneous zero then follows from fixed-curve Cartier exactness once independence of the inputs is known: in a function field of one variable over a perfect field the kernel of Cartier on rational differentials consists of exact rational differentials. For example use a separating parameter and the basis $1,t,\ldots,t^{p-1}$ over $p$th powers; all the monomials in a differential except the $t^{p-1}dt$ coefficient integrate, and that last coefficient is exactly the one retained by Cartier.

**Independence of the two actual polynomial inputs.** Write $y=X^4$, $w(P_d(X))=W_d(y)$, $c_d=W_d'(0)\ne0$, and $H_d(w)=w/W_d^{-1}(w)$ with $H_d(0)=c_d$. Suppose the two characteristic-zero series $H_d(w)/c_d$ were equal. Formal inversion would then give $W_{219}(y)=W_{137}((c_{219}/c_{137})y)$, so for some $\alpha^4=c_{219}/c_{137}$ the actual based elliptic primitives would satisfy
$$
                              J_{219}(X)=J_{137}(\alpha X).                 \tag{2}
$$
Here both maps target the same $A$ with the same invariant differential, so one may compose the $W_d$ identity with its fixed formal elliptic logarithm.

In a complex embedding the common $X$ is the same nonzero constant times the Cayley coordinate on the upper half-plane, centered at the square. Each primitive has precisely that common centered-disk radius of convergence. Indeed its derivative is the pullback of a nonzero cuspidal modular differential. At any rational cusp with finite Cayley coordinate, approach from an interior radial direction. In a cusp parameter it has an exponential Fourier zero, and the rational coordinate factors coming from differentiation and from the cusp's fractional linear map grow at most polynomially in the inverse radial distance. Thus it decays faster than every power of that distance. If the derivative holomorphically extended through that point, all its Taylor coefficients there would vanish, contradicting nonvanishing. Rational cusps are dense on the bounding circle. Convergence on the interior follows from the analytic abelian primitive on the simply connected upper half-plane. This proves equality of the radii and hence $|\alpha|=1$ in (2).

Multiplication by $\alpha$ then corresponds to an element $h$ of $\mathrm{PSL}_2(\mathbf R)$ fixing the square point $i$. Equation (2) for the differentials forces $h$ to commensurate $\mathrm{PSL}_2(\mathbf Z)$. To check this, the stabilizer of a nonzero holomorphic modular differential as an actual differential on the upper half-plane is a closed discrete subgroup. Its Lie algebra is stable under the adjoint action of a finite-index congruence group of symmetries of the differential. This group contains nonzero powers of the two rational upper and lower elementary unipotents and so is Zariski dense; an adjoint-invariant Lie subspace is an ideal in the simple real Lie algebra. The full Lie algebra is impossible: already the circle isotropy at any point acts nontrivially on its cotangent line. The stabilizer is therefore discrete. It contains the two lattices of symmetries from (2) after conjugation. Both have finite index in it by finite hyperbolic area (a discrete supergroup of a lattice has positive-area fundamental domain). Thus $h$ preserves the common parabolic fixed-point set $\mathbf P^1(\mathbf Q)$. Its values at $0,1,\infty$ determine a positive rational projective fractional linear map. Fixing $i$ then makes it a rational Gaussian torus element.

Translation by this rational torus element cannot identify the two specified differential tensors on this component. By automorphy the rational fractional linear pullback is the finite right translation by the corresponding rational adelic matrix or its inverse in the reciprocal convention. At $137$ it commutes with the embedded split Gaussian compact torus. It retains the nontrivial compact quadratic character of the actual $F_{137}$ Gauss test, even if the local rational diagonal is not integral. In the unramified principal series at this prime, the $\mathrm{SL}_2(\mathbf Z_{137})$ average in the unramified principal series is the projector onto the spherical line, and it commutes with $\mathrm{GL}_2(\mathbf Z_{137})$. Indeed the smooth $\mathrm{SL}_2(\mathbf Z_{137})$-invariant vectors decompose under $\mathrm{GL}_2(\mathbf Z_{137})$ into characters of its determinant. Restriction of the unramified principal series to that compact group is induction of the trivial character on its upper triangular compact subgroup, so only the trivial determinant character occurs, since that subgroup realizes every unit determinant. The projector therefore has the stated spherical image. It kills this translated nontrivial unit-torus character and fixes the $F_{219}$ spherical input. These determinant-one transformations preserve the chosen component on a sufficiently deep common level, so equality there would imply its nonzero $F_{219}$ differential vanished. This contradicts fourth contact and excludes (2).

Now take the first coefficient at which the normalized $H_d/c_d$ differ, a fixed finite index $n$. By the defining fixed-jet polynomial formula above, upon dividing $Q_{p,d}$ by its constant coefficient its jets through degrees $w^{s-1}$ are exactly those of $(H_d/c_d)^{2s}$. For all sufficiently large $p$, $s>n$, the fixed jets through $n$ reduce integrally and their first difference remains a unit. Raising these two constant-one jets to the power $2s$ multiplies that first difference by the unit $2s$. Thus the normalized reduced polynomials differ and the two unnormalized inputs are linearly independent over the algebraic closure of the residue field, as asserted.

**The complementary coordinate.** For $p\equiv3\bmod8$ Cartier on the span of $du/v,u^2du/v$ exchanges the two lines by units. This follows from the same coefficient selection on $(1+20u^8)^e$: $3p-1\equiv0\bmod8$ and $p-1\equiv2\bmod8$, and the selected binomial coefficients lie strictly inside $0,\ldots,e<p$ at all sufficiently large such $p$. For $p\equiv7\bmod8$ Cartier kills both lines. In the former case if the first original row vanishes, any nonzero image of either input is a multiple of $u^2du/v$. Its only zeros are the two order-two zeros above $u=0$; for instance at either point at infinity $u^2du/v$ is nonvanishing. A separate zero of the image, or the vanishing of its next Cartier evaluation at the original mark, would impose a new constraint. Original usual infinity has so far supplied only the first row in (1).

## Inversion and the two target two-torsion translations

For $a=\sqrt5$ or $-\sqrt5$ put $T_a=(a,0)$. The addition law on $A$ gives
$$
  x(P+T_a)=a(x+a)/(x-a),\qquad
  y(P+T_a)=-2a^2y/(x-a)^2,\qquad
  w(P+T_a)=-1/(2a\,w(P)).
$$
Indeed $y^2=x(x^2-a^2)$ and $w=-x/y$. Fix $\lambda^2=-1/(2a)$ and $\kappa=1/(2a)$. On $D$ one lift is
$$
                  \rho_a(u,v)=(\lambda/u,\,\kappa v/u^4).
$$
The $v$-identity follows either from $v=2u^4x-1$ or from the displayed $x(P+T_a)$ (this selects the sign). It satisfies
$$
 \rho_a^*(du/v)=-(\lambda/\kappa)\,u^2du/v,\qquad
 \rho_a^*(u^2du/v)=-(\lambda^3/\kappa)\,du/v .
$$
Thus the coefficient $B$ of a fixed output $A\,du/v+B\,u^2du/v$ is detected by transporting that very output from the selected point at infinity back to $(0,1)$. For a fixed polynomial input the transported differential is
$$
              -(\lambda/\kappa)\,u^2 Q_{p,d}(\lambda/u)\,du/v .
$$
This differs as a rational differential from the original input even up to scalar for every sufficiently large study prime. In fact $\deg_u Q_{p,d}>2$ then: if $(H_d/c_d)^{1/2}$ had no coefficient past linear degree in $w$, then $X^4=w/H_d(w)$ would be rational in $w$. The function $w(P_d(X))$ would be algebraic in $X$, making the pullback of the algebraic elliptic differential algebraic in $X$. Its common Cayley-circle natural boundary just proved excludes this. Choose a fixed nonzero coefficient of $(H_d/c_d)^{1/2}$ at some degree $k\ge2$. For sufficiently large inert $p$ the normalized $Q_{p,d}$ through $w^k$ is $(H_d/c_d)^{2s}$, which reduces there to $(H_d/c_d)^{1/2}$: $2s=(p+1)/2\equiv1/2\bmod p$ and all relevant binomial denominators are units. Hence $\deg_u Q_{p,d}\ge2k$. The reciprocal input has a pole at $u=0$, while the given input is regular there. This argument does not purport to decide equivalence modulo exact differentials.

Translating the target point of the original map by $T_a$ still gives the same based logarithm after subtraction of its new center. Its integral parameter at that center is $w_T(Q)=w(Q-T_a)$ and $w_T(P_d+T_a)=w(P_d)$. Thus its polynomial formula in the moved chart uses $u_T^2=w_T$, with $u_T=\lambda/u$ after a compatible lift. The moved calculation reproduces the original marked evaluation by transport. It does not supply $T$-vanishing for the *unchanged* polynomial differential at a new point on $D$. In the independence proof above it is the complete compact unit torus at $137$, including determinants of nonsquare residue, which has the nontrivial character. The norm character restricted to the determinant-one torus is trivial; the projector argument instead uses the normalization of $\mathrm{SL}_2(\mathbf Z_{137})$ by that full compact torus.

## The second matrix row is the square of the same primitive at the original angular coefficient

For $s=(p+1)/4$ define the nonzero residue $C_p=20^s\binom{2s-1}{s}\bmod p$. In exactly the coordinates of (1) its two rows satisfy, for each original numerator,
$$
             {\cal M}_{1,d}=[Z^{2M}]J_d\bmod p,\qquad
             {\cal M}_{2,d}=C_p[Z^{2M}]\,J_d^2/2\bmod p .                 \tag{3}
$$
There is no vanishing hypothesis in this identification of the second row. It concerns an algebraic coefficient near the original mark. It does not replace the regularized secondary of $J_d^2$ by its coefficient without checking its own first mean.

To see (3), let $w=w(P_d(Z))$, $L(w)=\log_A w$, $e=(p-1)/2$, and $F(w)=1+20w^4$. As already proved, exactly at the good place,
$$
          [u^{M-2m}]Q_{p,d}=\frac{[Z^{2M}]w^m}{m},\qquad 1\le m\le2s.
$$
There are no other coefficients, and $2s<p$. The calculation on $D$ gives $L'(w)=F(w)^{-1/2}$ at the origin. Through degree $<4p$ this derivative reduces to $F(w)^e$, since their quotient is $F(w)^{-p/2}$ with first nonconstant term of degree $4p$ after reduction. Equivalently the binomial coefficients at the needed indices $<p$ reduce by $e\equiv-1/2\bmod p$.

For the first output extract $[w^{m-1}]F(w)^e$ and multiply by the displayed coefficient of $Q_{p,d}$. This is $[w^{m-1}]L'(w)$ in the range, giving the first equality in (3). For the second output the corresponding index is $p-1+m$. The latter occurs only for $m=4j+2$. Its coefficient is
$$
                       B_{s+j}=20^{s+j}\binom{e}{s+j}.
$$
Here $j\ge0$ and $4j+2\le2s$, hence $s+j\le e$ at the sufficiently large primes. We have $B_s=C_p$, and for $j\ge1$
$$
                  B_{s+j}/B_{s+j-1}
                      \equiv -20\,\frac{4j-1}{4j+1}\pmod p .
$$
Indeed the ordinary binomial ratio is $20(s-j)/(s+j)$ since $e=2s-1$, and $s\equiv1/4\bmod p$. All denominators are units in this range.

In characteristic zero put $g=L L'$. Differentiation gives
$$
                          Fg'+40w^3g=1,\qquad g=w+O(w^5).
$$
Writing $g=\sum_{j\ge0}b_jw^{4j+1}$ yields $b_0=1$, $(4j+1)b_j=-20(4j-1)b_{j-1}$. Therefore $[w^{p-1+m}]F^e\equiv C_p[w^{m-1}](L L')$ for all required $m$, including the congruence classes in which both sides are zero. Summing the contributions of $Q_{p,d}$ gives $C_p[Z^{2M}]L(w)^2/2$, as claimed. Integrality of this coefficient also follows from the small degree range $m\le2s<p$.

The same calculation applies to a genuine fixed Gaussian combination of the two maps with nonzero fourth tangent, excluding its fixed bad primes. Its true logarithm is the corresponding linear combination of $J_{137},J_{219}$. Normalizing the second output by $C_p$ thus gives the actual symmetric bilinear term $[Z^{2M}]J_{137}J_{219}$ by polarization, on the common original source. For instance if the sum has nonzero fourth tangent, subtract the two individual outputs from its output. If the sum has zero tangent, use any fixed nonzero Gaussian integer $a$ for which the tangent of $J_{137}+aJ_{219}$ is nonzero and subtract the individual quadratic outputs with coefficients $1,a^2$, then divide by $a$. No assertion that the square or this mixed term vanishes under simultaneous usual infinity follows from the linear first-row condition.
