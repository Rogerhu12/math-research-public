# R4091 — The signed Hadamard-square means of the two original Fermat tables are one common cusp mass times log nineteen and log thirty-seven

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-signed-hadamard-square-means-of-the-two-original-fermat-tables-are-one-common-cusp-mass-times-log-nineteen-and-log-thirty-seven.md)。以下保留全部证明正文。

# The signed Hadamard-square means of the two original Fermat tables are one common cusp mass times log nineteen and log thirty-seven

Let $Q=\{19,37\}$, $K=\mathbf Q(\sqrt{-3})$, $\omega=(-1+\sqrt{-3})/2$ and $y_0=\operatorname{Im}\omega$. Use the same fully depleted modulus at $3,19,37$ for every row of the [fixed weight-one Fermat tables](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md). At each $q\in Q$ choose either the trivial character or one of the two specified nontrivial cubic characters. Write $\xi$ for the resulting row, $S(\xi)\subset Q$ for its nontrivial places, and $0$ for the row trivial at both. In the common Hecke-trick normalization let
$$
 C_\xi(m)=[w^m]\frac{1}{1-w}
 E_\xi\!\left(\frac{\omega-\bar\omega w}{1-w}\right).
$$
For $6\mid m$ these are the genuine, commonly imprimitive central-value coefficients. The two choices with just the designated rank-two character at $19$ or $37$ include precisely the original curves $x^3+y^3=19,37$ of the [ordinary order comparison](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md).

There is a single constant $b>0$ and a $\delta>0$ such that, for $0<t<1$ tending to one,
$$
 (1-t^2)y_0\sum_{6\mid m,\ m\ge0}
     \left(|C_\xi(m)|^2-|C_0(m)|^2\right)t^{2m}
 =b\sum_{q\in S(\xi)}\log q+O\big((1-t)^\delta\big).                 \tag{1}
$$
In particular the two original signed square means have ratio $\log(19)/\log(37)$ in the limit. This real number is transcendental: multiplicative independence excludes a rational ratio, and Gelfond–Schneider applied to $37$ excludes an algebraic irrational ratio. Changing either nontrivial cubic character to its inverse gives the same mean. The alternating difference between the doubly active row, the two singly active rows and the passive row has power-saving normalized Abel mean. All moduli and projections in these comparisons are fixed.

## Selecting the actual sixfold angular progression

For a form $f$ let $f^{[6]}$ have Cayley series obtained by averaging the six rotations $w\mapsto\zeta w$, $\zeta^6=1$. This is an actual holomorphic form on one fixed congruence subgroup. Indeed $1-\omega$ acting on the CM lattice has determinant three and projective tangent rotation $(1-\omega)/(1-\bar\omega)=-\omega$, or its inverse according to the choice of action. The weight-one slash by its rational matrix in the Cayley chart is rotation followed by a constant unit scalar, which is removed before averaging the six powers. The required common subgroup may be taken principal, refining the level at $3$ only. At either split prime $q$ the matrix is in the integral split Cartan and acts on projective torus coordinates by a sixth root of unity. Since $q\equiv1\bmod9$, every cubic character there kills $\mu_6$. The finite vector at each $q$ is therefore unchanged in all six summands. This holds also for the Hecke-trick deformation: only the common factors away from $19,37$ can depend on the chosen summand. Normalize the deformation using the unitary weight-one slash and the factor $y^{1/2+s}$ in the primitive Eisenstein sum.

Choose the resulting principal level $\Gamma$ and put $Y=\Gamma\backslash\mathfrak H$, $d\mu=dx\,dy/y^2$. At each cusp $c$ take the usual integral scaling matrix, cusp width $w_c$, and let $A_{\xi,c}$ be the constant term of $E_\xi^{[6]}$ at the cusp. Set
$$
       B=\sum_c w_c|A_{0,c}|^2,\qquad b=B/\operatorname{vol}(Y).
$$
The precise identity underlying (1) is
$$
 \int_Y y\left(\big|E_\xi^{[6]}(z)\big|^2
                   -\big|E_0^{[6]}(z)\big|^2\right)d\mu
                         =B\sum_{q\in S(\xi)}\log q.                     \tag{2}
$$
The integrand decays exponentially at every cusp. The integrals of the two squares separately require regularization.

## The finite calculation at a split old prime

In the compact picture of the unramified principal series on $\mathbf P^1(\mathbf F_q)$ use uniform probability measure. In a split projective coordinate the literal local functions are
$$
      \phi_\chi(x)=\chi(x)\quad (x\in\mathbf F_q^\times),\qquad
                 \phi_\chi(0)=\phi_\chi(\infty)=0 .
$$
Here the passive row uses $\chi=1$ with exactly the same two axes deleted. Grouping the defining lattice series by primitive pairs introduces the same scalar Dirichlet factor for all rows: the ratio character is trivial on rational scalars and the excluded primes are the same. At $q$ the inducing quotient character is unramified and its value on $q$ is $1$, since $\eta_{-3}(q)=1$. Thus the relative local intertwiner at parameter $s$ is computed in the ordinary two unramified inducing characters with ratio $|\cdot|^{2s}$. In the primitive flat section these compact functions are independent of $s$ at both old primes.

Write $P_0,P_1$ for projection onto constants and their mean-zero complement in this finite permutation representation. With the spherical eigenvalue divided out, the local scattering is
$$
       P_0+\rho_q(s) P_1,\qquad
       \rho_q(s)=\frac{q^{-2s}-q^{-1}}{1-q^{-1}q^{-2s}},
       \qquad
       \rho_q'(0)=-2\frac{q+1}{q-1}\log q.                               \tag{3}
$$
For completeness, in the integral over $\mathbf Q_q$ defining the unnormalized intertwiner, $\mathbf Z_q$ averages the $q$ directions other than the base direction. Its value there is $1$ for a constant input, and $-1/q$ times the base value for a mean-zero input. The shells $|x|_q=q^j$, $j\ge1$, all reduce to the base direction and add $(1-1/q)\sum_{j\ge1}q^{-2sj}$ times its value in either case. Dividing the two meromorphic eigenvalues gives (3). In particular the normalized local operator at zero is the identity, including on the passive row.

Every $\phi_\chi$ has squared norm $v_q=(q-1)/(q+1)$. A nontrivial character is entirely in $P_1$. For the passive character $\|P_0\phi_1\|^2=v_q^2$. Thus the increase in the fraction of norm in $P_1$ on activating a place is exactly $v_q$. This computation retains the two missing projective directions.

## Green's formula and its derivative

For the weight-one unitary Eisenstein deformation use the eigenvalue $1/4-s^2$, so its constant term in cusp coordinates is
$$
                   a_{\xi,c}(s)y^{1/2+s}
                     +d_{\xi,c}(s)y^{1/2-s}.
$$
Use the cusp inner product with weights $w_c$. The incoming primitive section is a common vector in the other places tensored with $\bigotimes_{q\in Q}\phi_{\xi_q}$. The outgoing term is the global standard intertwiner of that section. Factoring its spherical local scalars at $Q$ into the common part gives a common outgoing vector tensored with
$\bigotimes_{q\in Q}(P_0+\rho_q(s)P_1)\phi_{\xi_q}$. These factorizations follow either by unfolding the primitive-pair series and its constant term, or from the standard factorizable constant term of the Eisenstein series. In the full principal level each projective direction at $q$ has the same multiplicity, so the cusp inner product restricts to a common factor times the finite probability inner products above. Refining the level multiplies both sides of (2) by the same index. Common scalars and the other-place vectors can vary with $s$; their contributions will cancel. The Eisenstein deformation is regular at its unitary center here. The common primitive Dirichlet factor has nontrivial character $\eta_{-3}$ and is regular there.

At $s=0$ put $A_\xi=a_\xi(0)+d_\xi(0)$. By (3) its local functions at $Q$ are just $\phi_{\xi_q}$, so $|A_{\xi,c}|=|A_{0,c}|$ at each cusp and $\|A_\xi\|^2=B$. The constant term theorem and the central scattering isometry give $\|a_\xi(0)\|=\|d_\xi(0)\|$. The latter also follows directly by applying the zero-flux Green identity to the eigenfunction at $s=it$, $t$ real and nonzero, then letting $t\to0$. It follows that
$$
              \operatorname{Re}\langle A_\xi,d_\xi(0)\rangle=B/2.        \tag{4}
$$
Moreover $B>0$. The projected passive form has its original nonzero value at $\omega$. If all cusp constants vanished it would be a cusp form. A Hecke-trick Eisenstein series, and each of the finitely many translates and their projection here, pairs to zero with cusp forms by unfolding in the convergence half-plane and continuation. This would force the nonzero form to have zero Petersson norm.

Here are the signs in (2). Apply Green's identity on a surface cut off at height $T$ to the central vector and the weight-one vector at real parameter $s$. Before the limit in $s$, the constant-term boundary contribution to their inner product is
$$
 \frac1s \operatorname{Re}\langle A_\xi,\,
                         a_\xi(s)T^s-d_\xi(s)T^{-s}\rangle .
$$
The sign follows from the eigenvalue difference $-s^2$ and the positive outward normal at the upper boundary. The usual truncated identity removes the nonconstant tails. Equivalently apply Green to the full matched pair, retaining the exponentially decaying Fourier tail integrals at each cusp; these and their parameter derivatives vanish as $T\to\infty$. At $s=0$ the real $s^{-1}$ term vanishes by isometry. The finite term is
$$
  B\log T+\operatorname{Re}\langle A_\xi,a_\xi'(0)-d_\xi'(0)\rangle.
$$
Subtract the passive row. The logarithmic truncation terms cancel; every derivative of a common other-place vector or scalar cancels by the equal local norms. For the derivative of each local factor in the outgoing term, (4), tensor factorization and the change of $P_1$ norm fraction give exactly
$$
                          -\rho_q'(0)\,\frac B2\,v_q=B\log q
$$
if that place is active, and zero otherwise. This proves (2). This use of the Maass–Selberg boundary calculation takes a difference for which the original integral already converges. [Garrett, *Truncation and Maaß–Selberg Relations*](https://www-users.cse.umn.edu/~garrett/m/v/maass_selberg.pdf)

## The real angular mean

By Parseval in the disk, the left side of (1) is the angular average of the integrand in (2) over the hyperbolic circle of radius $R=\log((1+t)/(1-t))$ about $\omega$. Indeed $\operatorname{Im}(z(w))=y_0(1-|w|^2)/|1-w|^2$. The fixed smooth rapidly decaying difference and its invariant Laplacian powers lie in $L^2(Y)$. The circle averages converge to the normalized surface mean with a power saving in $1-t$. To see the rate, the nonconstant spectrum of the fixed finite-volume surface has a positive gap above zero. The normalized circle operator on each spectral component has the radial spherical multiplier, bounded on that spectrum by $O((1+R)e^{-\delta_0R})$ for some $\delta_0>0$. This follows by integrating the spherical kernel $(\cosh R+\sinh R\cos\theta)^{-1/2+it'}$ on the principal series and using the gap on the complementary parameters. Applying the same bound to two fixed Laplacian powers and local Sobolev evaluation at $\omega$ gives the stated bound upon decreasing $\delta_0$. Equation (2) now gives (1).

The marked ordinary order in the cited comparison is read from the $p$-adic variation in $m$ of the ratio $C_\xi(m)/C_0(m)$, with the appropriate common old Euler factors. Here the squares use those very coefficients before division by the passive row. The derivatives in (3) are in the radial inducing parameter of a fixed Eisenstein representation. The sixfold angular weight changes its CM torus test. No equality of the radial derivative with the original ordinary angular coefficient is asserted; (1) gives an archimedean signed mean and does not establish infinitely many primes of finite usual primary.
