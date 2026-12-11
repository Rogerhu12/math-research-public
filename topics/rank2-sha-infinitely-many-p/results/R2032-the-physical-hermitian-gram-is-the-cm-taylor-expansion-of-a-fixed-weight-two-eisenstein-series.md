# R2032 — The physical Hermitian Gram is the CM Taylor expansion of a fixed weight-two Eisenstein series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-physical-hermitian-gram-is-the-cm-taylor-expansion-of-a-fixed-weight-two-eisenstein-series.md)。以下保留全部证明正文。

# The physical Hermitian Gram is the CM Taylor expansion of a fixed weight-two Eisenstein series

Let $\Lambda=\omega_0\mathcal O_K$, $\Omega=|\omega_0|$, be the marked lattice of $E_1$ for $K=\mathbf Q(\sqrt{-3})$, and put $A=\operatorname{area}(\mathbf C/\Lambda)=\sqrt3\,\Omega^2/2$. Write $d=90$, $c=\pi d/A$, and $\tau_0=i/(2d\sqrt3)$. Use the [moving split sphere](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md) with its actual $V=C\otimes R$, $C=a_{225}, R=a_{22500}/a_{22500}(0)$, and $F_s=\rho(s^{-1})V$ for the full norm-one subgroup $S_0$ in the old quaternion group modulo $180$. Thus
$$
 G_n=\sum_{s\in S_0}\sum_{i+j=n}\binom ni
       |(\partial_1^i\partial_2^j F_s)(0)|^2,\qquad G_0>0.
$$
The index here is the ordinary total order of the holomorphic jet. The finite scalar and the two marked unaries in $X_n=(D_*/\delta)u_n(C)\overline{u_n(S)}/G_n$ remain as in that source.

There is a fixed scalar holomorphic form $\Theta$ of weight two, at a fixed congruence level supported on $2,3,5$, such that
$$
 \sum_{n=0}^\infty \frac{G_n}{n!}t^n
   =\frac{1}{(1-ct)^2}\,
     \Theta\left(\tau_0\frac{1+ct}{1-ct}\right).
 \tag{1}
$$
The form is entirely Eisenstein and, after separating finitely many old dilations, all its primitive Eisenstein pairs have equal characters. Its coefficients up to one fixed positive scalar are algebraic. The Fourier weights and the analytic normalization in (1) are specified below. In particular $\Theta(\tau_0)=G_0$. We deduce a formula for the true external Gram in terms of a fixed finite list of Hecke characters with moving infinity type. The list and its coefficients come from this full old vector.

## The Fourier coefficients of the Hermitian density

Use the normalized flat volume on the compact square of the elliptic curve and the Hermitian metric $e^{-c|z|^2}$ in the reduced holomorphic frame of degree $d$. The multiplier formula for sigma on the hexagonal lattice gives this metric directly: its quasiperiod is $\pi\bar\lambda/A$ because the sixth-root symmetry eliminates the holomorphic quadratic correction. Write $S_y f(z)=e^{-c\bar y^t z-c|y|^2/2}f(z+y)$ for magnetic translation, and use the Hermitian inner product linear in its first argument. For $x=(r,s)\in\mathcal O_K^2$, define
$$
             h(x)=\sum_{v\in S_0}
           \langle S_{\omega_0 x/d}F_v,F_v\rangle .
 \tag{2}
$$
A displacement in $(1/d)\Lambda^2$ preserves the theta space. The commutator formula and the period multipliers show that (2) depends only on $x$ modulo $2d\mathcal O_K^2$: a displacement changed by twice a lattice vector has trivial Weyl phase. The theta-group metric is unique up to a positive constant, since the irreducible Schrödinger representation in the complete degree-$d$ space has scalar commutant. In the algebraic finite theta structure its invariant Hermitian form is defined up to that constant over a fixed number field (one may average a positive algebraic form over the finite Heisenberg group). All $F_v$ are the same algebraic sections as in the marked quotient. This proves the claimed common-scalar algebraicity for (2).

For clarity, the metric and its Fourier transform give an explicit normalization of this finite weight. The compact density is
$$
                D(z)=e^{-c|z|^2}\sum_v |F_v(z)|^2 .
$$
Write its Fourier characters as $e^{2\pi i\operatorname{Re}(\bar\lambda^t z)}$ for $\lambda$ in the real Euclidean dual of $\Lambda^2$. Orthogonal projection of $e^{-2\pi i\operatorname{Re}(\bar\lambda^t z)}f(z)$ to holomorphic sections is
$$
         e^{-\pi^2|\lambda|^2/(2c)}S_{-i\pi\lambda/c}f(z).
$$
Indeed in the plane kernel $(c/\pi)^2 e^{c z^t\bar w}$ with measure $e^{-c|w|^2}\,dw$, replace $z$ by $z-i\pi\lambda/c$ and the holomorphic input by $e^{-i\pi\bar\lambda^t w}f(w)$. Gaussian integration reproduces this input at the new point. The same formula gives the compact projection: periodize the plane kernel in the integration variable with the theta multipliers, then unfold the fundamental parallelepiped. The sums converge normally on bounded sets since $e^{-c|w|^2/2}|f(w)|$ is bounded. The periodized kernel is Hermitian and reproduces every holomorphic section by that same integration, so its pairing with a holomorphic section computes the unprojected compact pairing. The compact volume chosen for the inner product appears on both sides. Since the real dual of $\Lambda$ is $i\omega_0\mathcal O_K/A$, putting $\lambda=i\omega_0 x/A$ gives
$$
              \widehat D(\lambda)=
               e^{-\pi^2|\lambda|^2/(2c)}h(x).
$$
For $0<t<1/c$ integrate the entire unitarily normalized Taylor series against $(\pi t)^{-2}e^{-|z|^2/t}$ on the plane square. Orthogonality of monomials gives the left side of (1), since their squared Gaussian moments are $i!j!t^{i+j}$. Equivalently expand $D(z)$ in its absolutely convergent Fourier series. The Fourier transform of the remaining Gaussian contributes $(1-ct)^{-2}\exp(-\pi^2t|\lambda|^2/(1-ct))$. Combining the two exponents and using $A=\sqrt3\,\Omega^2/2$ proves (1) with
$$
 \Theta(\tau)=\sum_{x=(r,s)\in\mathcal O_K^2}h(x)
                e^{2\pi i\tau(Nr+Ns)}.                                  \tag{3}
$$
Analytic continuation gives the germ identity at $t=0$. This computation is for the Hermitian contraction in $G_n$, including every old state and every binomial multiplicity.

## The exact old invariance and the Eisenstein part

For $g$ in the old special-unitary group the finite Weil action conjugates $S_{\omega_0 x/d}$ to the magnetic translation at the transported $x/d$ (replace $g$ by $g^{-1}$ if using pullbacks). There is no unaccounted two-primary scalar. Indeed take a unitary rational lift $G$ with denominator prime to $2d$, as in the sphere and torus correspondences. Choose $x'\equiv x\bmod 2d$ divisible by that denominator, so $Gx'$ is integral. In the finite-index average giving the transfer, each displaced vector $y$ has $Gy\in\Lambda^2$. The commutator of its magnetic translation with the translation by $\omega_0 x'/d$ is $e^{2\pi i d[y,\omega_0 x'/d]}=1$, since $[Gy,G\omega_0 x']$ is integral in the principal lattice alternating form. Conjugation by the unitary isometry changes $\omega_0 x'/d$ to $G\omega_0 x'/d$ in the Weyl normalization. This is the same covariance for the opposite pullback, and the scalar used to normalize the transfer cancels under conjugation. Equivalently this is the defining Heisenberg covariance of the full $2d$ finite Weil action. Consequently (2), averaged over the whole $S_0$, satisfies $h(gx)=h(x)$. This also holds on all old nonunit orbits.

Identify $\mathcal O_K^2$ with the maximal quaternion order $\mathcal O_B=\mathcal O_K+j\mathcal O_K$, $j^2=-1$, with the actual multiplication matrices of the moving sphere. Its norm is $Nr+Ns$. Theta series of its residue cosets are modular of weight two at a common principal level with prime factors $2,3,5$: this is the positive integral rank-four lattice theta transformation, by Poisson summation on the sublattice $2d\mathcal O_B$ and its dual. The discriminant and the residues have these prime factors only. Since (3) has integral Fourier exponents, invariance by translation together with that principal subgroup gives a common $\Gamma_1(N)$ for the finitely many weights under consideration.

For any old class $g$ of invertible norm, let $h_g(x)=h(gx)$. These weights are well-defined under changing $g$ inside its norm class, since $S_0$ is the norm kernel. Diagonalize the resulting finite abelian action. In a component $h_\chi$ one has $h_\chi(gx)=\chi(Ng)h_\chi(x)$, where $\chi$ is a finite Dirichlet character on the norm image, extended to old units if necessary. In fact at each good rational prime $l$ a norm-$l$ representative exists, so every unit class in the rational modulus occurs by Dirichlet. Let $A_\chi(n)$ be the coefficient of the theta series with this weight.

At $l\nmid 180$ there are $l+1$ right ideals of norm $l$. They are principal: the displayed order is norm-Euclidean, since each of the two triangular lattice coordinates can be approximated with squared error at most $1/3$. Locally the index-$l$ column lines in $\mathbf F_l^2$ give the right ideals, using $\mathcal O_B\otimes\mathbf Z_l=M_2(\mathbf Z_l)$. If $l\nmid n$ each integral element $x$ of norm $ln$ belongs to exactly one such ideal, since modulo $l$ it has rank one. For each fixed ideal generator $m$, writing $x=my$ bijects this subset with the elements of norm $n$. This gives the full old coefficient equality
$$
              A_\chi(ln)=(l+1)\chi(l) A_\chi(n)
                    \quad(l\nmid 180n).                                 \tag{4}
$$
There is no restriction at the bad primes in $n$. If one counts all $n$, elements of $l\mathcal O_B$ belong to all $l+1$ ideals; the resulting extra contribution is $l\sum_{Ny=n/l}h_\chi(ly)$. In particular at $l\equiv1\bmod N$ the ordinary theta Hecke equation holds on every coefficient, as well as on the constant term.

For completeness one may detect the entire Hecke packet directly from (4). In this fixed weight-two space there is a $B$ such that the first $B$ *positive* Fourier coefficients are injective: a form with all positive coefficients zero is constant on the half-plane, and a nonzero constant cannot have weight two. The finite-dimensional descending chain of their kernels stabilizes at zero. For $l>B$ prime to the tame level the coefficient of $T_l$ at every $1\le n\le B$ is exactly the coefficient at $ln$; the diamond term occurs only at multiples of $l$. Hence the entire $h_\chi$ theta series has Hecke eigenvalue $(1+l)\chi(l)$ at all these primes. At primes $l\equiv1\bmod N$ this rules out a cuspidal component by the weight-two Ramanujan bound. In the classical decomposition of holomorphic Eisenstein series the good eigenvalues of a primitive pair $(\chi_1,\chi_2)$ are $\chi_1(l)+l\chi_2(l)$, also on each degeneracy. Comparing at two different large primes in each fixed reduced residue class identifies both characters with $\chi$ away from the level and hence as primitive characters. This proves the assertion for every component and for (3).

## The actual Hecke values in the Gram

The positive Fourier coefficients of the primitive equal-character series are $\chi(n)\sigma_1(n)$. Dirichlet twists are additive Fourier projections on the coefficients. The old dilations and these projections express (3) as a fixed finite sum $\sum_j e_j E_2(d_j\tau+b_j)$ with $d_j>0$ rational and $b_j$ rational. The trivial-character component uses the usual holomorphic differences of old $E_2$. Here $E_2(\tau)=1-24\sum_{n>0}\sigma_1(n)e^{2\pi i n\tau}$. To check a possible constant in an expression matched on positive coefficients, subtract its proposed sum from (3), transform with a fixed nonupper-triangular element of a sufficiently deep principal congruence group, and use the quasimodular law of $E_2$. The weight-two anomaly is a scalar multiple of $c_\gamma(c_\gamma\tau+d_\gamma)\sum e_j/d_j$ (conjugate each affine shift by that integral element). A constant difference has quadratic weight transformation. Comparing the quadratic and linear coefficients gives both zero constant difference and $\sum_j e_j/d_j=0$. Thus the sum is holomorphic modular and exact. All $e_j$ can be taken algebraic up to one common scalar by solving the finite coefficient equations. They are determined from (2),(3) in the fixed old space; choices between linearly dependent translates produce the same values below.

Put $\tau_j=d_j\tau_0+b_j$ and $L_j=\mathbf Z+\mathbf Z\tau_j\subset K$. On their union define the signed periodic weight as a sum of the indicators of the lattices with coefficients $e_j$. More explicitly choose a positive integer $D$ with $DL_j\subset\mathcal O_K$ for all $j$, and put $H(\alpha)=\sum_j e_j\mathbf1_{DL_j}(\alpha)$ on $\mathcal O_K$. This is periodic modulo an integral ideal supported above $2,3,5$, after choosing the old dilation and shift denominators and $D$ supported there. It has mean zero: the index of $DL_j$ in $\mathcal O_K$ is proportional to $d_j$, and $\sum_j e_j/d_j=0$. Set
$$
 {\cal L}_n=\sum_{\alpha\in\mathcal O_K\setminus\{0\}}
             H(\alpha)\frac{(\bar\alpha/\alpha)^{n+1}}{N\alpha}.
 \tag{5}
$$
The sum may be grouped into complete cells of a period lattice. In any far-away cell of fixed diameter, subtract the value of the kernel at its center. For fixed $n$, its real gradient is $O_n(|\alpha|^{-3})$, so the grouped sum converges absolutely. Cutoff by disks or by the usual horizontal Eisenstein rows gives the same value: the variation or the ungrouped boundary cells in a disk cost $O_n(R^{-1})$; at the two infinite horizontal edges of a strip of height $R$ the omitted cell strips cost $O(\int_{\mathbf R}(R^2+x^2)^{-1}dx)=O(R^{-1})$. Each lattice summand can use the same height cutoff, since its horizontal rows are absolutely summed and the row tail converges in the holomorphic Eisenstein ordering.

Indeed the ordered weight-two lattice sum for $E_2$ has universal multiplier $3/\pi^2$. Inserting $\tau_0(1+ct)/(1-ct)$ and multiplying by $(1-ct)^{-2}$ transforms the term for $\lambda=m\tau_j+k$ into
$$
               \lambda^{-2}(1-ct\,\bar\lambda/\lambda)^{-2}.
$$
Coefficient extraction at fixed $n$ commutes with the ordered rows. For $m\ne0$, expand $(\bar\lambda/\lambda)^n$ as a polynomial in $m/\lambda$. Each resulting inner sum over $k$ is a derivative of the row cotangent sum with exponential decay in $|m|$, times a fixed power of $m$. This proves, with the common scale including $3D^2/\pi^2$ cancelling at $n=0$,
$$
        \frac{G_n}{G_0}=(n+1)!\,c^n\,\frac{{\cal L}_n}{{\cal L}_0},
                  \qquad {\cal L}_0\ne0.                                 \tag{6}
$$

One may identify the full ray data explicitly from the finite Fourier coefficients of $H$. Let $\mathfrak m$ be a period ideal and partition $\alpha$ by $(\alpha,\mathfrak m)=\mathfrak d$. Fix $(\Delta)=\mathfrak d$ and write $\alpha=\Delta\beta$. Expand $H(\Delta\beta)$ in all the multiplicative characters $\nu$ on the units modulo $\mathfrak m/\mathfrak d$, with their actual finite Fourier coefficients. The six associate generators cancel unless $\nu(e)(\bar e/e)^{n+1}=1$ for every unit $e$. For $6\mid n$ this is a fixed condition independent of $n$. In every surviving summand, (5) is six times that Fourier coefficient times
$$
  \frac{(\bar\Delta/\Delta)^{n+1}}{N\Delta}
       L^{(\mathfrak m/\mathfrak d)}
          \left(1,\;(\beta)\longmapsto
                       \nu(\beta)(\bar\beta/\beta)^{n+1}\right).           \tag{7}
$$
Here primes in the indicated modulus are omitted, including any imprimitive local omissions. One may first insert $N(\alpha)^{-s}$ for $s>0$, expand the absolutely convergent ideal sums, and let $s\downarrow0$. The cancellation by whole cells above gives continuity of the left side by summation by parts, and the nonzero infinity type makes each Hecke character nontrivial. Thus (7) includes even the old strata with nonunit original elements. Fixed generators, the factors involving $\Delta$, and the complete finite Fourier transform specify the combination without assuming it has only one term.

As a check on the study place, the ordinary unit trace for $l=a\bar a$ in the [full split-ray Gram](../notes/2026-12-11-the-exact-ordinary-unit-mass-of-the-physical-four-variable-gram-on-every-split-ray.md) deletes the two factors $(1-\zeta_n/l)(1-\zeta_n)$, $\zeta_n=\eta_{144}(a)^{-2}(\bar a/a)^{n+1}$. For $6\mid n$ this is $(\bar\Pi/\Pi)^{n+1}$ with $\Pi=\psi_{144}((a))$. Its weight-zero residue is exactly the already determined trace-$-1$ exception. These factors are an exact statement about the same summed Gram. Formulas (5)–(7) alone give no upper bound for the numerators of the individual critical Hecke values; they identify the arithmetic quantities in the external denominator of the original quotient.
