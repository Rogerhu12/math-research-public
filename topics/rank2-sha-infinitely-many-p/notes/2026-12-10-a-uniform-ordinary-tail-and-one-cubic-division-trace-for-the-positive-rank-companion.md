# A uniform even-sphere bound and a single cubic trace on one elliptic division direction

Let $B=K+jK$, $K=\mathbf Q(\sqrt{-3})$, $j^2=-1$. Keep the original definite old marks of $E:y^2=x^3+225$. Fix a sufficiently large split ordinary study prime $p$ on the old ray, the original unit root $\alpha$ and $\beta=p/\alpha$. Choose a single split prime $l$ as in [the prime companion construction](2026-12-10-one-moving-split-prime-for-the-positive-rank-cubic-companions-of-the-original-ordinary-period.md), with $d=1$, $u=l$, $l$ a cube in $\mathbf Q_p$ and $p\nmid l(l-1)$. The curve $E_l:y^2=x^3+225l^2$ has a rational point of infinite order. Let $\nu$ be the cubic Kummer character of $l$ and use $\Pi_\nu=\mathrm{AI}_K(\vartheta\nu)^B$, $\Omega_\nu=\nu^{-1}$. Its two primitive curves are $E$ and $E_l$. Choose one split mark $\lambda\mid l$ and put $\nu_l=(\theta,\theta^{-1})$. The character on units is nontrivial of order three, with conductor $l$. Write $U=\mathbf Z_l^\times$.

We give a common integral second-moment congruence as $l$ varies and remove the full first-coordinate sum from the auxiliary test. The resulting expression consists of an actual cubic character sum along **one** $l$-division direction. It involves the original fixed theta sections at torsion points; their values still depend on the whole section.

## A uniform ordinary estimate using even vertices

For an integral study-spherical class vector $v$ in the stated toric character away from $p$, let $D_n(v)$ for $n\ge1$ denote the sum over the twelve generators per cyclic unit-slope image of norm $p^n$. Give each generator the weight $v(v_{n,t})\log_p(t)^2$, where $t$ is its selected lift of the slope. As usual take the first column if both entries are units, and the second otherwise. For every even $n\ge4$ one has
$$
 D_n(v)-\beta^2 D_{n-2}(v)
    \equiv 12\alpha^n(1+\beta/\alpha)
                 \int_\Gamma\log_p(t)^2\,d\Theta_v(t)
                                                    \pmod {p^{n+1}}. \tag{1}
$$
The bound is uniform in all the away-from-$p$ smooth data when the study-tree values are integral. Indeed the depth-$j$ terminal-parent identity of [the full norm-one shell calculation](2026-12-09-recovering-the-complete-native-ordinary-measure-from-three-norm-one-shells.md) gives
$D_j-\beta D_{j-1}=12\alpha^j\int\log_p^2\,d\Theta_v\bmod p^{j+1}$ for $j\ge2$. The logarithm-squared at two lifts agreeing modulo $p^j$ differs by a multiple of $p^{j+1}$. In summing the parent Taylor expansion the sums of the first and second powers of child digits both have a factor $p$, including the boundary $j=2$. Add the equation for $j=n$ and $\beta$ times that for $j=n-1$. This proves (1). For a binomial quadratic coefficient with zero mass and first coefficient, division by $2\log_p(1+p)^2$ costs two digits. Uniformity in (1) concerns the terminal values of the normalized global automorphic vectors. It does not follow from congruent eigenvalues at finitely many good primes.

We use only even shells to put the estimates in a single integral theta frame. For an even shell choose the norm-one rational element $q/p^{j/2}$ at a generator $q$ of norm $p^j$. Rational left reduction of its study vertex gives the inverse norm-one matrix at the other places. At the good places outside $l,p$ it fixes the spherical vacuum. At the original bad places its action belongs to the fixed compact old alphabet, and the compact archimedean target acts on the weight-two line. The $p$-part after reduction is spherical. Write $k_q=(q/p^{j/2})^{-1}$ in the split coordinates at $l$.

Use the algebraic normalization of the positive-weight-two compact unitary theta construction. Concretely the norm-one source has representatives in the product of the finite compact units and the real circle, modulo $\mu_6$, by principality of all split ideal ratios. Take the same probability volume, the same old Schwartz preimages of the original toric lines and the same archimedean Gaussian throughout. The global compact source character at a split unit $(s,s^{-1})$ at $l$ has extra factor $\theta(s)^2$. Each Schwartz test below has the inverse simultaneous-dilation character. They cancel in the integral, also after the norm-one target action. At the other finite compact units the extra source character is trivial; the old and archimedean source characters already match. Thus the global source integral is the theta functional on the full test with its common volume. This is the compact calculation of [the integral Jacobi realization](2026-12-09-a-finite-elliptic-section-forced-by-all-balanced-conductor-seven-tests-on-one-hamilton-shell.md), applied to the definite Hermitian form $|x|^2+|y|^2$ and its original old vectors. The unitary theta identification is [Chan, §6.1 and Theorem 6.15](https://doi.org/10.1017/fms.2020.21): at three the transfer and torus line are the original ones, and the only altered source or target type is at the split place treated explicitly below.

Here are the integral features needed from this construction. The fixed finite old alphabet gives theta sections on the same CM abelian surface with a fixed polarization, after one old scalar normalization. To obtain this normalization compare the finite Schrödinger representation of the chosen lattice with the algebraic theta group on its space of sections: the nonzero theta intertwiner is unique up to one common scalar. Away from finitely many fixed primes the sections and their rigidifications are integral. The symmetric theta structure at prime-to-$p$ torsion is integral on the ordinary good model after unramified extension; one may evaluate in an integral fiber frame, with root-of-unity transition factors. Equivalently use the canonical lattice lifts on the split isotropic direction and its finite theta group. Prime-to-$p$ torsion is finite étale there, and its roots of unity are units. Translates by all the $l$-primary Heisenberg elements below therefore have integral evaluations, including when the prime and the depth vary. A discrete Fourier transform at $l$ contributes only powers of $l$ as denominators. This produces one normalization of the **actual lifted vectors**, with integral values on all even study vertices. The values at the odd vertices are integral as well: every adjacent vertex is even and the spherical adjacency eigenvalue $a_p=\alpha+\beta$ is a $p$-unit. The degree-one old scalar and the finite exceptional primes depend only on the original lattice and old tests. No division by the Petersson norm of a varying new vector is required for (1).

## Two genuine toric vectors separate the axis from the full column

Use the Fourier convention $\psi_l(A/l^h)=\zeta_{l^h}^A$ compatibly on rational integer labels. On a split row let $M_{A,B}^{(h)}$ denote multiplication by $\psi_l((AX+BY)/l^h)$ on the vacuum $\Phi^{\rm vac}=1_{\mathbf Z_l^2}$. The conductor-one indicator test of the companion comparison is
$$
       \Phi_{\rm ann}(X,Y)=1_U(X)1_U(Y)\theta(Y)^{-2}.
$$
Its exact additive Fourier expansion is
$$
 \Phi_{\rm ann}
  =\frac{\tau(\theta^{-2})}{l^2}
        \sum_{B\in\mathbf F_l^\times}\theta^2(-B)
             \left(lM_{0,B}^{(1)}
                        -\sum_{A\in\mathbf F_l}M_{A,B}^{(1)}\right)
                      \Phi^{\rm vac}.                                \tag{2}
$$
Here $\tau(\theta^{-2})=\sum_{v\in\mathbf F_l^\times}\theta(v)^{-2}\zeta_l^v$; its product with the inverse-character Gauss sum is $l$, so it is a unit at $p$. The zero Fourier frequency of the $Y$-factor is exactly zero. The two coefficients $l-1,-1$ of the $X$-factor in (2) come from its full unit mask.

One can use a different local vector in the very same representation and with the very same toric character. For every $r\ge0$ take
$$
 \Phi_r(X,Y)=1_{\mathbf Z_l}(X)\,1_{l^rU}(Y)\,
                                      \theta(Y/l^r)^{-2}.
$$
Its normalized homogeneous section is obtained by the same Godement integral as for $\Phi_{\rm ann}$. Write $\alpha_l=\mu_1\theta$ for the unitary inducing character at the first split place. In the torus open orbit use the matrix with bottom row $(t,1)$ and determinant $t$. The integration scalar is $l^r u$ with $u\in U$; the first coordinate condition says $v_l(t)\ge-r$. The $\theta(u)^2$ from the induction cancels $\theta(u)^{-2}$. For the toric character $\xi=(\Omega_\nu\chi)_l$ at a finite study specialization, $\alpha_l\xi$ is unramified. Put $z=(\alpha_l\xi)(l)/\sqrt l$. The *ratio* to the unit-annulus period is exactly
$$
                  \frac{(\alpha_l(l)^2/l)^r z^{-r}}{1-z}.           \tag{3}
$$
Indeed the section value is $(\alpha_l(l)^2/l)^r\alpha_l(t)|t|^{1/2}$ on that range, and the torus sum runs over all valuations $-r,-r+1,\ldots$. Neither the numerator nor the denominator of (3) vanishes at the trivial character, since $|z(0)|_\mathbf C=l^{-1/2}$. The compact unit eigencharacter remains $\theta$ on the target and $\theta^{-2}$ on simultaneous source dilation. For the complementary test $1_{l\mathbf Z_l}(X)1_U(Y)\theta(Y)^{-2}$ the corresponding ratio is $z/(1-z)$. Thus (2) separates into two actual toric tests whose difference is $\Phi_{\rm ann}$.

Local uniqueness gives the same ratios of global toric measures on primitive study characters whenever the initial period is nonzero; equivalently use the equality of toric linear functionals with the denominator cleared, which also covers zero values. The factor $z$ varies by a single unramified study group element. Comparing bounded measures gives the equalities after clearing $1-z$. Therefore under the original infinite-primary hypothesis every measure with one of the $\Phi_r$ has vanishing quadratic moment. The disk test removes the entire first-coordinate sum in (2), independently of any estimate on that sum. Even without the hypothesis the mass and first moment vanish: the first primitive Katz factor has order at least two for the original rank-two curve, the second has zero augmentation by its actual rational point, and the order of their product square is even. In particular (3) makes the quadratic moments at successive $r$ scalar multiples of the one at $r=0$; deep traces are exact alternate readings of the same projected coefficient.

## The single-direction congruence

On the coordinate group modulo $l^{r+1}$ let $\theta(B)$ on a unit depend on its residue modulo $l$. The exact Fourier expansion of the disk test is
$$
 \Phi_r=\frac{\tau(\theta^{-2})}{l^{r+1}}
          \sum_{B\in(\mathbf Z/l^{r+1})^\times}
                 \theta^2(-B)\,M_{0,B}^{(r+1)}\Phi^{\rm vac}.        \tag{4}
$$
Indeed the only nonzero $Y$-classes in the test are $Y=l^r v$ with $v\in\mathbf F_l^\times$. At a nonunit frequency the sum over $v$ vanishes; at a unit frequency it is the indicated primitive Gauss sum. The first variable is the whole integral vacuum. All factors outside the sum are $p$-units.

For an even index $j$ put $J_j(R)$ equal to the true weighted sum over all the primitive study generators, using the original old letter of each generator and the theta-functional evaluation of the one-column modulation indexed by $R$. In this notation $R=B/l^{r+1}$ records the chosen split dual additive direction. More explicitly, at $l$ use $\omega(k_q)M_{0,B}^{(r+1)}\Phi^{\rm vac}$ and at the original bad places use their actual transforms under $(q/p^{j/2})^{-1}$. Multiply that theta value by the chosen $\log_p(t_q)^2$ and sum. Each term is an evaluation of the corresponding old Jacobi section at the transported division point, with its Heisenberg frame: right action on the row sends the modulation column $(0,B/l^{r+1})^{\rm t}$ to $k_q(0,B/l^{r+1})^{\rm t}$. The modular parameter and Gaussian are the fixed ones. The source projection is taken on the *complete* sum in (4); the individual modulations need not have source character $\nu$.

Combining the common compact source evaluation, (1), (3) and (4) gives the following simultaneous necessary condition for the original usual primary group to be infinite:
$$
 \sum_{B\in(\mathbf Z/l^{r+1})^\times}\theta^2(-B)
       \bigl(J_n(B/l^{r+1})-\beta^2 J_{n-2}(B/l^{r+1})\bigr)
                 \ \in\ p^{n+1}\mathcal O_{\mathbf C_p}
           \qquad(n\ge4\ {\rm even},\ r\ge0).                      \tag{5}
$$
The bound is uniform in both $r$ and the new prime in the prime companion family. All torsion arguments occur on one fixed CM-coordinate direction before transport by the rational generator. The full first-coordinate compensator from (2) has its own congruence by using the complementary $X$-disk test. Thus it is possible to examine (5) without assuming cancellation against that column or transfer of a raw local point into the global theta functional.

The arithmetic support of the prime-values construction gives $30\in(\mathbf F_l^\times)^3$. Hence the residual angular weight in (5) is unchanged by $B\mapsto30B$ at every depth. The group $\langle30\rangle$ in $(\mathbf Z/l^{r+1})^\times$ has order prime to the study prime since $p\nmid l(l-1)$. Formula (5) may equivalently be written using probability averages on each such orbit, multiplied by its unit size. The cubic sum still has zero total weight and excludes the zero frequency. Congruence of finitely many Frobenius values of the normalized modular eigenform controls neither these whole orbit averages nor the moving division values. In particular the uniform tail in (1) applies after evaluating the true theta input. It does not assert continuity of toric periods merely from finite agreement of good-prime Hecke coefficients. Establishing a nonzero reading of (5) modulo its indicated precision for infinitely many study primes would give the desired nonvanishing for those primes.

